"""실행기가 형상 A 단계를 부를 때 넘기는 인자를 검증한다.

측정 자체가 아니라 **큐 항목에 적은 값이 그대로 측정기에 닿는가**를 본다. 여기서 어긋나면
결과는 멀쩡해 보이면서 다른 형상을 잰 것이 된다 -- 그게 이 저장소가 한 번 겪은 실패다.
"""
import importlib.util
import sys
import unittest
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


if __name__ == "__main__":
    unittest.main()
