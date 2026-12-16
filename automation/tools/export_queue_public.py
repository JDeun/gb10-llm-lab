#!/usr/bin/env python3
"""Write `configs/queue.json` from the queue the runner actually reads, with site strings removed.

The runner's queue is an internal working file. Its `hold` reasons explain *why* an entry is
parked, and those reasons name internal things: the product the measurements feed, review numbers,
sentences quoted out of internal review decisions. The published snapshot must carry none of that,
and the snapshot drifted for eleven days (2026-12-05 to 2026-12-16) because copying the file by
hand was the only way to refresh it and copying it by hand was unsafe.

**Every substitution is read from a file outside the working tree** (default
`~/.config/gb10-lab/leak-redactions.txt`, override with `LAB_QUEUE_REDACTIONS`), for the same
reason `check_public_leak.py` keeps its site list outside: a redactor committed next to the strings
it removes would publish them itself. A missing rules file is a hard stop, never a silent pass --
an export that quietly succeeds without its rules publishes exactly what the rules existed to hide.

What stays here describes shapes, not organisations, so publishing it tells nobody anything.

Usage:
    export_queue_public.py [live-queue.json]     # default ~/llm/queue.json

Run `check_public_leak.py` afterwards: this script removes what it was told to remove, and the
checker is the independent second opinion on whether anything else got through.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "configs" / "queue.json"
RULES = Path(os.environ.get("LAB_QUEUE_REDACTIONS",
                            Path.home() / ".config" / "gb10-lab" / "leak-redactions.txt"))


def load_rules(path: Path) -> list[tuple[str, str]]:
    """Read `regex<TAB>replacement` lines. Blank lines and `#` comments are ignored."""
    if not path.exists():
        raise SystemExit(f"치환 규칙 파일이 없습니다 ({path}) — 공개 스냅샷을 만들지 않습니다.")
    rules = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        pattern, _, replacement = line.partition("\t")
        if pattern.strip():
            rules.append((pattern, replacement))
    if not rules:
        raise SystemExit(f"치환 규칙이 비어 있습니다 ({path}) — 공개 스냅샷을 만들지 않습니다.")
    return rules


def redact(text: str, rules: list[tuple[str, str]]) -> tuple[str, list[int]]:
    """Apply the rules in order. Returns the text and how many times each rule fired."""
    counts = []
    for pattern, replacement in rules:
        text, hits = re.subn(pattern, replacement, text)
        counts.append(hits)
    return text, counts


def budget(queue: dict):
    return queue.get("defaults", {}).get("download_budget", {}).get("weekly_bytes")


def check_shape(source: dict, public: dict) -> None:
    """The redaction must not change the queue itself -- only the words inside it."""
    if [e["id"] for e in source["entries"]] != [e["id"] for e in public["entries"]]:
        raise SystemExit("치환 뒤 항목 목록이 달라졌습니다 — 규칙이 데이터를 건드리고 있습니다.")
    if budget(source) != budget(public):
        raise SystemExit("치환 뒤 예산 값이 달라졌습니다 — 규칙이 숫자를 건드리고 있습니다.")


def main(argv: list[str]) -> int:
    src_path = Path(argv[1]) if len(argv) > 1 else Path.home() / "llm" / "queue.json"
    if not src_path.exists():
        raise SystemExit(f"원본 큐가 없습니다 ({src_path}).")
    rules = load_rules(RULES)
    source = json.loads(src_path.read_text(encoding="utf-8"))
    text, counts = redact(json.dumps(source, ensure_ascii=False, indent=2), rules)
    public = json.loads(text)  # 치환이 JSON 을 깨뜨리지 않았는지
    check_shape(source, public)
    OUT.write_text(json.dumps(public, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)} ← {src_path}  (항목 {len(public['entries'])}개)")
    # 0 회는 둘 중 하나다: 걸릴 일이 없었던 안전망이거나, 원본 문장이 바뀌어 규칙이 빗나갔거나.
    for (pattern, _), hits in zip(rules, counts):
        print(f"  {hits:4d}회  {pattern[:70]}")
    print("이제 check_public_leak.py 로 확인하세요.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
