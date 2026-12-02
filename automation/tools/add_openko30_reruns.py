#!/usr/bin/env python3
"""Queue an open-ko-only re-run for every league finalist, on the 30-question set.

The finalists were measured when open-ko held 12 questions. Re-running only that set gives
them answers to all 30 without repeating MMLU-Pro / KMMLU / GSM8K / HumanEval, which are
unaffected. Entries are parked with `hold` so they do not jump ahead of the main queue;
release them with --release once the queue drains.

Entries that share a repository are chained with `keep_for` so the weights are downloaded once.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

HOLD = "open-ko 30문항 재측정 대기: 본 큐가 끝난 뒤 해제"
PREFIX = "openko30-"
# Copied verbatim from the original entry; everything else is dropped so the re-run
# only serves the model and answers open-ko.
CARRY = [
    "engine", "repository", "hf_include", "hf_exclude", "size_bytes", "vision",
    "llama_args", "vllm_args", "colibri_args", "inferssd_args", "vllm_image",
    "extra_body", "omit_params", "license_class", "launch", "start_timeout_s",
    "quality_max_tokens", "quality_timeout_factor", "quality_workers", "cached",
]


def entry_id_for(bundle: str) -> str:
    """Bundle directories are '<YYYY>-<MM>-<DD>-<entry id>'."""
    return "-".join(bundle.split("-")[3:])


def load_queue(path: Path) -> tuple[dict | list, list, str]:
    raw = path.read_text()
    data = json.loads(raw)
    entries = data if isinstance(data, list) else data["entries"]
    return data, entries, raw


def build(original: dict) -> dict:
    new = {k: original[k] for k in CARRY if k in original}
    new["id"] = PREFIX + original["id"]
    new["profile"] = "quality"
    new["quality"] = True
    new["quality_sets"] = ["open-ko"]
    new["context"] = []
    new["concurrency_levels"] = []
    new["hold"] = HOLD
    new["notes"] = [
        "정성 리그전 결선 재측정. open-ko 30문항만 받습니다.",
        f"원본 항목: {original['id']} (당시 open-ko 12문항).",
        "객관 세트는 문항이 그대로이므로 다시 재지 않습니다.",
    ]
    return new


def chain_downloads(new_entries: list[dict]) -> None:
    """Entries sharing a repository keep the weights for the engines that follow."""
    by_repo: dict[str, list[dict]] = defaultdict(list)
    for e in new_entries:
        if e.get("repository"):
            by_repo[e["repository"]].append(e)
    for group in by_repo.values():
        if len(group) < 2:
            continue
        for position, entry in enumerate(group[:-1]):
            followers = sorted({g["engine"] for g in group[position + 1:]})
            entry["keep_for"] = followers


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--queue", type=Path, default=Path.home() / "llm" / "queue.json")
    ap.add_argument("--finalists", type=Path, default=Path.home() / "llm" / "league-finalists.json")
    ap.add_argument("--release", action="store_true",
                    help="drop the hold from entries already queued, instead of adding new ones")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    data, entries, original_raw = load_queue(args.queue)
    by_id = {e["id"]: e for e in entries}

    if args.release:
        freed = [e for e in entries if e["id"].startswith(PREFIX) and e.get("hold")]
        for e in freed:
            e.pop("hold", None)
        print(f"released {len(freed)} entries")
    else:
        finalists = json.loads(args.finalists.read_text())["finalists"]
        added = []
        for f in finalists:
            eid = entry_id_for(f["bundle"])
            original = by_id.get(eid)
            if original is None:
                print(f"!! no queue entry named {eid} — skipping {f['bundle']}")
                continue
            new_id = PREFIX + eid
            if new_id in by_id:
                print(f"   already queued: {new_id}")
                continue
            added.append(build(original))
        chain_downloads(added)
        entries.extend(added)
        total_gb = sum(e.get("size_bytes", 0) for e in added) / 1e9
        chained = sum(1 for e in added if e.get("keep_for"))
        print(f"added {len(added)} entries · 다운로드 약 {total_gb:.0f} GB "
              f"(공유 다운로드 {chained}건은 중복 없음)")

    if args.dry_run:
        print("dry run — queue not written")
        return
    backup = args.queue.with_suffix(".json.bak-openko30")
    backup.write_text(original_raw)  # the queue as it was before this run
    args.queue.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print(f"wrote {args.queue} (backup {backup})")


if __name__ == "__main__":
    main()
