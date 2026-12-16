"""공개 큐 스냅샷을 만드는 치환기를 검증한다.

이 도구의 실패는 조용하다. 규칙 파일을 못 찾아도, 규칙이 빗나가도, 결과 파일은 그럴듯하게
만들어진다 -- 사내 문자열만 그대로 담은 채로. 그래서 여기서 보는 것은 "치환이 됐는가"보다
**"안 됐을 때 멈추는가"** 쪽이다.

규칙 자체는 저장소 밖에 있으므로(그게 설계다) 테스트는 임시 규칙 파일을 만들어 쓴다.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "automation" / "tools" / "export_queue_public.py"

QUEUE = {
    "defaults": {"download_budget": {"weekly_bytes": 600000000000.0}},
    "entries": [
        {"id": "a", "engine": "llamacpp", "hold": "비밀제품 구성 확정까지 보류."},
        {"id": "b", "engine": "ikllama", "notes": ["비밀제품 과 무관한 줄"]},
    ],
}


def run(src: Path, rules: Path | None, cwd: Path):
    env = dict(os.environ)
    env["LAB_QUEUE_REDACTIONS"] = str(rules) if rules else str(cwd / "없는파일.txt")
    return subprocess.run([sys.executable, str(TOOL), str(src)],
                          capture_output=True, text=True, env=env, cwd=cwd)


class QueueExport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.src = self.dir / "queue-live.json"
        self.src.write_text(json.dumps(QUEUE, ensure_ascii=False), encoding="utf-8")
        self.rules = self.dir / "rules.txt"
        self.rules.write_text("# 주석\n\n비밀제품\t납품 대상 제품\n", encoding="utf-8")
        self.out = ROOT / "configs" / "queue.json"
        self.before = self.out.read_text(encoding="utf-8")

    def tearDown(self):
        self.out.write_text(self.before, encoding="utf-8")  # 저장소 파일을 원래대로 돌려놓는다
        self.tmp.cleanup()

    def test_substitutes_every_site_string(self):
        r = run(self.src, self.rules, ROOT)
        self.assertEqual(r.returncode, 0, r.stderr)
        text = self.out.read_text(encoding="utf-8")
        self.assertNotIn("비밀제품", text)
        self.assertIn("납품 대상 제품", text)

    def test_keeps_the_queue_itself_intact(self):
        run(self.src, self.rules, ROOT)
        public = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertEqual([e["id"] for e in public["entries"]], ["a", "b"])
        self.assertEqual(public["defaults"]["download_budget"]["weekly_bytes"], 600000000000.0)

    def test_missing_rules_file_stops_the_export(self):
        """규칙이 없으면 사내 문자열이 그대로 실릴 뿐이므로, 만들지 않는 편이 맞다."""
        r = run(self.src, None, ROOT)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(self.out.read_text(encoding="utf-8"), self.before)

    def test_empty_rules_file_stops_the_export(self):
        empty = self.dir / "empty.txt"
        empty.write_text("# 주석뿐\n\n", encoding="utf-8")
        r = run(self.src, empty, ROOT)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(self.out.read_text(encoding="utf-8"), self.before)

    def test_a_rule_that_breaks_the_json_stops_the_export(self):
        bad = self.dir / "bad.txt"
        bad.write_text('비밀제품\t따옴표 " 가 든 치환\n', encoding="utf-8")
        r = run(self.src, bad, ROOT)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(self.out.read_text(encoding="utf-8"), self.before)

    def test_a_rule_that_edits_the_data_stops_the_export(self):
        """치환은 문장을 고치는 것이지 큐를 고치는 것이 아니다."""
        bad = self.dir / "ids.txt"
        bad.write_text('"id": "a"\t"id": "z"\n', encoding="utf-8")
        r = run(self.src, bad, ROOT)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(self.out.read_text(encoding="utf-8"), self.before)


if __name__ == "__main__":
    unittest.main()
