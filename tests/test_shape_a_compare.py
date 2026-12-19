"""여러 실행을 한 표로 모으고 동거 점유와의 관계를 내는 부분을 본다.

단독 조건을 만들 수 없는 박스에서는 이 계산이 유일한 구분 수단이다 -- 관계가 없다고 나오면
동거 작업은 용의선상에서 내려가고 범인을 다른 데서 찾아야 한다.
"""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "automation" / "tools"))
spec = importlib.util.spec_from_file_location("sac", ROOT / "automation" / "tools" / "shape_a_compare.py")
sac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sac)


class ForeignMemory(unittest.TestCase):
    def test_our_own_server_is_not_counted_as_a_neighbour(self):
        gpu = {"gpu_processes": [{"name": "VLLM::EngineCore", "memory_mib": "23545"},
                                 {"name": "python3", "memory_mib": "18806"}]}
        self.assertEqual(sac.foreign_memory_mib(gpu), 18806)

    def test_every_engine_we_start_is_known(self):
        for name in ("llama-server", "ik_llama-server", "colibri-serve", "strata"):
            self.assertFalse(sac.is_foreign(name), name)

    def test_no_telemetry_is_not_zero(self):
        """계측이 없는 실행과 혼자 쓴 실행은 다른 사실이다."""
        self.assertIsNone(sac.foreign_memory_mib(None))
        self.assertEqual(sac.foreign_memory_mib({"gpu_processes": []}), 0)

    def test_clocks_without_a_process_list_is_still_no_telemetry(self):
        """프로세스 목록을 적기 전 판으로 돈 실행을 0 으로 세면 없는 사실이 만들어진다."""
        self.assertIsNone(sac.foreign_memory_mib({"sm_clock_mhz_mean": 2400.0}))

    def test_an_unreadable_memory_value_is_skipped_not_crashed(self):
        gpu = {"gpu_processes": [{"name": "python3", "memory_mib": "[N/A]"},
                                 {"name": "python3", "memory_mib": "100"}]}
        self.assertEqual(sac.foreign_memory_mib(gpu), 100)


class Correlation(unittest.TestCase):
    def test_a_clean_negative_relation_is_found(self):
        self.assertEqual(sac.correlation([1.0, 2.0, 3.0], [30.0, 20.0, 10.0]), -1.0)

    def test_too_few_samples_give_no_number(self):
        self.assertIsNone(sac.correlation([1.0, 2.0], [3.0, 4.0]))

    def test_a_constant_column_gives_no_number(self):
        """동거 점유가 내내 같았다면 그 변수로는 아무것도 설명할 수 없다."""
        self.assertIsNone(sac.correlation([5.0, 5.0, 5.0], [1.0, 2.0, 3.0]))


class Report(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def bundle(self, name, calls, foreign, throttle=()):
        d = self.root / name
        d.mkdir()
        (d / "shape-a-summary.json").write_text(json.dumps({"runs": [{
            "sessions": 8, "steady_state": {"calls_per_hour": calls},
            "output_tokens_per_s": 40.0, "latency_s_p50": 50.0,
            "gpu": {"sm_clock_mhz_mean": 2400.0, "power_w_mean": 90.0, "temp_c_max": 70,
                    "throttle_words": list(throttle),
                    "gpu_processes": [{"name": "VLLM::EngineCore", "memory_mib": "23000"},
                                      {"name": "python3", "memory_mib": str(foreign)}]}}]}),
            encoding="utf-8")
        return d / "shape-a-summary.json"

    def test_the_spread_and_the_relation_are_both_reported(self):
        paths = [self.bundle("rep1", 322.0, 18000), self.bundle("rep2", 791.0, 0),
                 self.bundle("rep3", 335.0, 17000)]
        data = sac.rows(paths)
        text = sac.report(data)
        self.assertIn("최대/최소 2.46배", text)
        self.assertIn("드라이버 스로틀 보고: 없음", text)
        rho = sac.correlation([r["foreign_mib"] for r in data], [r["calls_per_hour"] for r in data])
        self.assertLess(rho, -0.8)   # 옆 작업이 클수록 우리 처리량이 낮다는 방향

    def test_throttling_is_named_by_run(self):
        paths = [self.bundle("rep1", 322.0, 0, ("0x4",)), self.bundle("rep2", 400.0, 0)]
        self.assertIn("드라이버 스로틀 보고: rep1", sac.report(sac.rows(paths)))

    def test_two_measured_runs_are_not_enough_for_a_relation(self):
        paths = [self.bundle("rep1", 322.0, 18000), self.bundle("rep2", 791.0, 0)]
        self.assertIn("상관을 내기엔 부족하다", sac.report(sac.rows(paths)))


class KvCacheSize(unittest.TestCase):
    """엔진이 기동 때 정한 KV 캐시 크기 — 그 실행의 처리량을 수명 내내 묶는 값."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.summary = self.dir / "shape-a-summary.json"

    def tearDown(self):
        self.tmp.cleanup()

    def write_engine(self, *lines):
        (self.dir / "shape-a-engine.json").write_text(
            json.dumps({"lines": list(lines)}), encoding="utf-8")

    def test_the_token_count_is_read_from_the_engine_log(self):
        self.write_engine("INFO [core.py:99] GPU KV cache size: 1,160,730 tokens")
        self.assertEqual(sac.kv_cache_tokens(self.summary), 1160730)

    def test_the_last_report_wins(self):
        """엔진이 여러 번 적으면 마지막이 실제로 쓰인 값이다."""
        self.write_engine("GPU KV cache size: 100 tokens", "GPU KV cache size: 679,682 tokens")
        self.assertEqual(sac.kv_cache_tokens(self.summary), 679682)

    def test_a_bundle_without_an_engine_log_gives_nothing(self):
        self.assertIsNone(sac.kv_cache_tokens(self.summary))


if __name__ == "__main__":
    unittest.main()
