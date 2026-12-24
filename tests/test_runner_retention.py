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



class DraftModel(unittest.TestCase):
    """투기 디코딩용 드래프트 모델도 실행기가 받고, 세고, 치운다.

    엔진에 맡기면 기동할 때 제가 알아서 내려받는다 -- 아무도 세지 않은 주간 예산을 쓰고,
    아무도 지우지 않는 디렉터리를 남긴다.
    """

    def test_a_draft_repository_is_part_of_the_entry(self):
        entry = {"id": "x", "repository": "vendor/Model", "draft_repository": "vendor/Model-draft"}
        self.assertEqual(lab_runner.repositories(entry), ["vendor/Model", "vendor/Model-draft"])

    def test_an_entry_without_one_is_unchanged(self):
        self.assertEqual(lab_runner.repositories({"id": "x", "repository": "vendor/Model"}), ["vendor/Model"])

    def test_sharing_only_the_draft_repo_still_keeps_the_files(self):
        """드래프트를 같이 쓰는 항목이 뒤에 있으면 그 파일도 남겨야 한다."""
        self.queue([{"id": "first", "engine": "vllm", "repository": "vendor/A", "draft_repository": "vendor/D"},
                    {"id": "second", "engine": "vllm", "repository": "vendor/B", "draft_repository": "vendor/D"}])
        self.assertTrue(lab_runner.repo_still_queued(
            {"id": "first", "engine": "vllm", "repository": "vendor/A", "draft_repository": "vendor/D"}))

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.saved = (lab_runner.QUEUE, lab_runner.STATE)
        lab_runner.QUEUE, lab_runner.STATE = self.dir / "queue.json", self.dir / "state.json"

    def tearDown(self):
        lab_runner.QUEUE, lab_runner.STATE = self.saved
        self.tmp.cleanup()

    def queue(self, entries):
        lab_runner.QUEUE.write_text(json.dumps({"entries": entries}), encoding="utf-8")
        lab_runner.STATE.write_text("{}", encoding="utf-8")


class ShardSelection(unittest.TestCase):
    """서빙할 파일과 드래프트 파일을 이름순 우연이 아니라 명시로 가른다."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.snap = Path(self.tmp.name) / "snap"
        self.snap.mkdir(parents=True)
        self.saved = lab_runner.hf_snapshot
        lab_runner.hf_snapshot = lambda repo: self.snap

    def tearDown(self):
        lab_runner.hf_snapshot = self.saved
        self.tmp.cleanup()

    def make(self, *names):
        for n in names:
            (self.snap / n).write_bytes(b"")

    def test_the_draft_file_is_never_served_as_the_model(self):
        self.make("aaa-draft.gguf", "Model-Q4.gguf")   # 이름순으로는 드래프트가 먼저다
        entry = {"id": "x", "repository": "v/R", "draft_file": "aaa-draft.gguf"}
        self.assertEqual(lab_runner.first_shard(entry).name, "Model-Q4.gguf")
        self.assertEqual(lab_runner.draft_shard(entry).name, "aaa-draft.gguf")

    def test_a_missing_draft_file_fails_loudly(self):
        self.make("Model-Q4.gguf")
        with self.assertRaises(lab_runner.EntryFailed):
            lab_runner.draft_shard({"id": "x", "repository": "v/R", "draft_file": "nope.gguf"})

    def test_no_draft_asked_for_means_none_used(self):
        self.make("Model-Q4.gguf")
        self.assertIsNone(lab_runner.draft_shard({"id": "x", "repository": "v/R"}))


if __name__ == "__main__":
    unittest.main()


class DoryEngine(unittest.TestCase):
    """새 엔진은 바이너리·포트·시작 함수가 모두 등록돼야 한다 -- 하나라도 빠지면 조용히 다른 엔진으로 샌다."""

    def test_engine_is_wired_everywhere(self):
        self.assertIn("dory", lab_runner.PORTS)
        self.assertIn("dory", lab_runner.STARTERS)
        self.assertIn("dory", lab_runner.HF_ENGINES)
        self.assertNotIn(lab_runner.PORTS["dory"],
                         [p for e, p in lab_runner.PORTS.items() if e != "dory"])

    def test_binary_is_its_own_fork_not_mainline(self):
        self.assertIn("dory-llama.cpp", str(lab_runner.DORY_SERVER))
        self.assertNotEqual(lab_runner.DORY_SERVER, lab_runner.LLAMA_SERVER)
