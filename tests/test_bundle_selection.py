"""리그에 들어가면 안 되는 묶음을 걸러내는지 본다.

형상 A 는 다른 하네스다 — sanity·품질·단일 스트림 속도 단계가 아예 없다. 리그 행으로 올리면
전부 빈 칸이라 **측정에 실패한 모델처럼** 보인다. 빈 행은 틀린 행보다 덜 위험하지 않다.
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("recommend", ROOT / "automation" / "tools" / "recommend.py")
recommend = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recommend)


class UsableBundles(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.results = Path(self.tmp.name)
        self.original, recommend.RESULTS = recommend.RESULTS, self.results

    def tearDown(self):
        recommend.RESULTS = self.original
        self.tmp.cleanup()

    def bundle(self, name: str, **files):
        d = self.results / name
        (d / "runs").mkdir(parents=True)
        for filename, text in files.items():
            (d / filename).write_text(text, encoding="utf-8")
        return d

    def names(self):
        return [b.name for b in recommend.usable_bundles()]

    def test_a_plain_bundle_is_kept(self):
        self.bundle("2026-12-01-vllm-demo")
        self.assertEqual(self.names(), ["2026-12-01-vllm-demo"])

    def test_a_shape_a_bundle_is_left_out_of_the_league(self):
        self.bundle("2026-12-16-shape-a-demo", **{"shape-a-summary.json": "{}"})
        self.assertEqual(self.names(), [])

    def test_an_explicitly_excluded_bundle_is_left_out(self):
        self.bundle("2026-12-01-vllm-demo", EXCLUDED="잘못된 서버가 답했다")
        self.assertEqual(self.names(), [])

    def test_only_the_newest_bundle_of_an_entry_counts(self):
        """같은 항목을 다시 재면 날짜만 다른 묶음이 쌓인다 — 옛 수치를 표에 남기지 않는다."""
        self.bundle("2026-12-01-vllm-demo")
        self.bundle("2026-12-09-vllm-demo")
        self.assertEqual(self.names(), ["2026-12-09-vllm-demo"])


if __name__ == "__main__":
    unittest.main()
