"""큐에 같은 파일을 쓸 항목이 남아 있으면 가중치를 지우지 않는지 본다.

2026-12-17 에 실제로 샌 것을 막는 규칙이다: 한 항목이 실패하면서 나가는 길에 가중치를 지웠고,
같은 저장소를 쓰는 다음 항목이 66.6 GB 를 다시 받았다 -- 주간 예산의 11% 를, 몇 분 전까지
디스크에 있던 파일에 썼다. keep_for 를 손으로 다는 방식은 두 번 놓쳤으므로 큐에 묻는다.
"""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "automation" / "tools"))
spec = importlib.util.spec_from_file_location("lab_runner", ROOT / "automation" / "tools" / "lab_runner.py")
lab_runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab_runner)

REPO = "vendor/Model-GGUF"


class RepoStillQueued(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.saved = (lab_runner.QUEUE, lab_runner.STATE)
        lab_runner.QUEUE, lab_runner.STATE = self.dir / "queue.json", self.dir / "state.json"

    def tearDown(self):
        lab_runner.QUEUE, lab_runner.STATE = self.saved
        self.tmp.cleanup()

    def queue(self, entries, state=None):
        lab_runner.QUEUE.write_text(json.dumps({"entries": entries}), encoding="utf-8")
        lab_runner.STATE.write_text(json.dumps(state or {}), encoding="utf-8")

    @staticmethod
    def entry(eid, repo=REPO, **extra):
        return {"id": eid, "engine": "vllm", "repository": repo, **extra}

    def test_weights_are_kept_for_a_later_entry_on_the_same_repo(self):
        self.queue([self.entry("first"), self.entry("second")])
        self.assertTrue(lab_runner.repo_still_queued(self.entry("first")))

    def test_an_entry_that_is_already_finished_does_not_count(self):
        self.queue([self.entry("first"), self.entry("second")],
                   {"second": {"status": "done"}})
        self.assertFalse(lab_runner.repo_still_queued(self.entry("first")))

    def test_a_held_entry_does_not_count(self):
        """보류 항목은 영영 안 돌 수 있다 — 그걸 위해 큰 파일을 쥐고 있으면 디스크가 막힌다."""
        self.queue([self.entry("first"), self.entry("second", hold="엔진 미지원")])
        self.assertFalse(lab_runner.repo_still_queued(self.entry("first")))

    def test_another_repo_does_not_count(self):
        self.queue([self.entry("first"), self.entry("second", repo="vendor/Other-GGUF")])
        self.assertFalse(lab_runner.repo_still_queued(self.entry("first")))

    def test_the_entry_itself_does_not_count(self):
        self.queue([self.entry("only")])
        self.assertFalse(lab_runner.repo_still_queued(self.entry("only")))

    def test_an_entry_without_a_repository_keeps_nothing(self):
        self.queue([self.entry("first", repo=None), self.entry("second")])
        self.assertFalse(lab_runner.repo_still_queued({"id": "first", "engine": "strata"}))


if __name__ == "__main__":
    unittest.main()
