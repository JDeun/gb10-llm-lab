"""실행기가 형상 A 단계를 부를 때 넘기는 인자를 검증한다.

측정 자체가 아니라 **큐 항목에 적은 값이 그대로 측정기에 닿는가**를 본다. 여기서 어긋나면
결과는 멀쩡해 보이면서 다른 형상을 잰 것이 된다 -- 그게 이 저장소가 한 번 겪은 실패다.
"""
import importlib.util
import json
import shutil
import sys
import tempfile
import types
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "automation" / "tools"))  # lab_suite 가 export_public 을 찾게 한다
spec = importlib.util.spec_from_file_location("lab_suite", ROOT / "automation" / "tools" / "lab_suite.py")
lab_suite = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab_suite)

ENTRY = {"id": "shape-a-demo", "engine": "vllm", "profile": "shape-a",
         "shape_a": {"sessions": [8, 16], "window_s": 90, "input_tokens": 6479, "output_tokens": 256}}


def flags(command):
    return {command[i]: command[i + 1] for i in range(len(command) - 1) if command[i].startswith("--")}


class ShapeAStep(unittest.TestCase):
    def test_queue_values_reach_the_harness(self):
        command = lab_suite.shape_a_command(ENTRY, "alias", 8001, Path("/base"), "", [])
        self.assertTrue(command[1].endswith("benchmarks/shape_a.py"))
        f = flags(command)
        self.assertEqual(f["--sessions"], "8,16")
        self.assertEqual(f["--window-s"], "90")
        self.assertEqual(f["--input-tokens"], "6479")
        self.assertEqual(f["--output-tokens"], "256")
        self.assertEqual(f["--model"], "alias")
        self.assertEqual(f["--base-url"], "http://127.0.0.1:8001")
        self.assertEqual(f["--output-dir"], "/base/shape-a")

    def test_base_path_engines_keep_their_prefix(self):
        command = lab_suite.shape_a_command(ENTRY, "alias", 8080, Path("/base"), "/api", [])
        self.assertEqual(flags(command)["--base-url"], "http://127.0.0.1:8080/api")

    def test_defaults_fill_in_what_the_entry_omits(self):
        entry = {**ENTRY, "shape_a": {}}
        f = flags(lab_suite.shape_a_command(entry, "alias", 8001, Path("/base"), "", []))
        self.assertEqual(f["--sessions"], "8,16,32,64")
        self.assertEqual(f["--input-tokens"], "6479")
        self.assertEqual(f["--output-tokens"], "256")

    def test_entry_extra_body_is_passed_through(self):
        """항목의 extra_body(생각 끔 같은 것)가 형상 A 요청에도 실려야 같은 설정을 잰다."""
        command = lab_suite.shape_a_command(ENTRY, "alias", 8001, Path("/base"), "",
                                            ["--extra-body", "/base/extra_body.json"])
        self.assertEqual(flags(command)["--extra-body"], "/base/extra_body.json")

    def test_profile_runs_no_standard_steps(self):
        """shape-a 프로필은 표준 단계를 돌리지 않는다 -- 같은 서버를 두 형상이 나눠 쓰지 않게."""
        self.assertEqual(lab_suite.plan_steps({"profile": "shape-a", "context": []}), [])
        self.assertFalse(lab_suite.PROFILES["shape-a"]["conc"])



class FlattenOutput(unittest.TestCase):
    """공개 내보내기는 결과 디렉터리의 최상위만 훑는다 — 중첩된 채로 두면 빈 폴더만 올라간다."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.out = self.base / "shape-a"
        (self.out / "sessions-8").mkdir(parents=True)
        (self.out / "sessions-8" / "results.jsonl").write_text("{}\n", encoding="utf-8")
        (self.out / "sessions-16").mkdir()
        (self.out / "shape-a-summary.json").write_text("{}", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_runs_and_summary_move_up_one_level(self):
        lab_suite.flatten_shape_a(self.out, self.base)
        self.assertTrue((self.base / "shape-a-summary.json").exists())
        self.assertTrue((self.base / "shape-a-sessions-8" / "results.jsonl").exists())
        self.assertTrue((self.base / "shape-a-sessions-16").is_dir())
        self.assertFalse(self.out.exists())

    def test_a_missing_directory_is_not_an_error(self):
        """측정기가 시작도 못 하고 죽은 경우에도 정리 단계가 항목을 실패시키면 안 된다."""
        lab_suite.flatten_shape_a(self.base / "없음", self.base)



class EngineLogExcerpt(unittest.TestCase):
    """엔진 로그에서 실행마다 갈릴 수 있는 줄만 결과 옆에 남긴다."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name) / "bundle"
        self.base.mkdir()
        self.logs = Path(self.tmp.name) / "logs"
        self.logs.mkdir()
        self.original, lab_suite.LLM = lab_suite.LLM, Path(self.tmp.name)

    def tearDown(self):
        lab_suite.LLM = self.original
        self.tmp.cleanup()

    def write(self, text):
        (self.logs / "demo.server.log").write_text(text, encoding="utf-8")

    def read(self):
        return json.loads((self.base / "shape-a-engine.json").read_text(encoding="utf-8"))

    def test_only_the_telling_lines_are_kept(self):
        self.write("시작합니다\nCUDA graph capturing 끝\n무관한 줄\nAvg prompt throughput: 100\n")
        kept = lab_suite.engine_log_excerpt({"id": "demo", "engine": "vllm"}, self.base)
        self.assertEqual(kept, 2)
        self.assertEqual(self.read()["lines"],
                         ["CUDA graph capturing 끝", "Avg prompt throughput: 100"])

    def test_a_long_log_keeps_both_ends(self):
        """기동 때의 설정과 끝 무렵의 처리량이 둘 다 필요하다 — 가운데를 버린다."""
        self.write("\n".join(f"Avg prompt throughput: {i}" for i in range(50)))
        lab_suite.engine_log_excerpt({"id": "demo", "engine": "vllm"}, self.base, limit=10)
        kept = self.read()
        self.assertEqual(kept["matched_lines"], 50)
        self.assertEqual(kept["lines"][0], "Avg prompt throughput: 0")
        self.assertEqual(kept["lines"][-1], "Avg prompt throughput: 49")
        self.assertEqual(len(kept["lines"]), 10)

    def test_a_missing_log_is_not_an_error(self):
        self.assertEqual(lab_suite.engine_log_excerpt({"id": "없음", "engine": "vllm"}, self.base), 0)
        self.assertFalse((self.base / "shape-a-engine.json").exists())


if __name__ == "__main__":
    unittest.main()


class EngineRevision(unittest.TestCase):
    """컨테이너 엔진은 소스 트리가 없다 -- 이미지가 곧 리비전이고, 항목이 자기 이미지를 지정할 수 있다."""

    def setUp(self):
        self.calls = []

        def fake_run(cmd, **kw):
            self.calls.append(cmd)
            digest = "vllm/vllm-openai@sha256:abc123" if "inspect" in cmd else ""
            return types.SimpleNamespace(stdout=digest, returncode=0)

        self.patch = unittest.mock.patch.object(lab_suite.subprocess, "run", fake_run)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def test_entry_image_wins_over_default(self):
        rev = lab_suite.engine_revision("vllm", {"vllm_image": "vllm/vllm-openai:nightly-aarch64"})
        self.assertIn("nightly-aarch64", rev)
        self.assertNotIn("v0.32.0", rev)

    def test_digest_recorded_because_a_tag_can_move(self):
        rev = lab_suite.engine_revision("vllm", {"vllm_image": "vllm/vllm-openai:nightly-aarch64"})
        self.assertIn("sha256:abc123", rev)

    def test_falls_back_to_default_image_when_entry_pins_none(self):
        self.assertIn("v0.32.0", lab_suite.engine_revision("vllm", {}))

    def test_non_container_engine_untouched(self):
        rev = lab_suite.engine_revision("magnitude", {"vllm_image": "vllm/vllm-openai:nightly-aarch64"})
        self.assertNotIn("vllm", rev)


class StandardStepTelemetry(unittest.TestCase):
    """표준 형상에도 계측이 붙어야 한다 -- 인자가 같은 두 번이 2배 갈린 것을 설명할 수 없었다."""

    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, True)

    def test_summary_keeps_its_numbers_and_gains_the_card(self):
        summary = self.dir / "concurrency8-summary.json"
        summary.write_text(json.dumps({"aggregate_completion_tokens_per_s": 374.7}), encoding="utf-8")
        lab_suite.attach_gpu(summary, {"gpu": {"samples": 12, "gpu_processes_max_concurrent": 2}})
        data = json.loads(summary.read_text(encoding="utf-8"))
        self.assertEqual(data["aggregate_completion_tokens_per_s"], 374.7)
        self.assertEqual(data["gpu"]["gpu_processes_max_concurrent"], 2)

    def test_missing_summary_is_not_an_error(self):
        lab_suite.attach_gpu(self.dir / "absent.json", {"gpu": None})

    def test_step_telemetry_written_even_when_the_step_made_no_directory(self):
        lab_suite.write_gpu(self.dir / "fresh" / "gpu.json", {"gpu": None, "gpu_note": "표본 없음"})
        data = json.loads((self.dir / "fresh" / "gpu.json").read_text(encoding="utf-8"))
        self.assertEqual(data["gpu_note"], "표본 없음")


class SharedSampler(unittest.TestCase):
    """두 형상이 같은 필드를 적어야 비교가 된다 -- 복사본이 갈라지면 비교가 깨진다."""

    def test_shape_a_uses_the_shared_module(self):
        here = Path(__file__).resolve().parents[1] / "benchmarks"
        sys.path.insert(0, str(here))
        import gpu_telemetry
        spec = importlib.util.spec_from_file_location("shape_a_mod", here / "shape_a.py")
        shape_a = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(shape_a)
        self.assertIs(shape_a.GpuSampler, gpu_telemetry.GpuSampler)
        self.assertIs(shape_a.tenants, gpu_telemetry.tenants)

    def test_sampling_always_hands_back_a_block(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
        import gpu_telemetry
        with unittest.mock.patch.object(gpu_telemetry.GpuSampler, "sample", side_effect=OSError("nvidia-smi 없음")):
            with gpu_telemetry.sampling(0.01) as seen:
                pass
        self.assertIn("gpu", seen)
        self.assertIsNone(seen["gpu"])
