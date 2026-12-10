#!/usr/bin/env python3
"""Queue the missing engines for the files over 40 GB, ordered by how deployable the model is.

Priority (lab_runner.order_key, lower first; everything already queued ties at the default 50):
  30  a file that backs a current recommendation -- the answer changes a delivery decision
  40  the rest of 40-120 GB: still one model plus the other services on 121.6 GiB
  70  120-250 GB: serves one agent at a time at best
  90  over 250 GB: a whole week of download budget each, and SSD-tiered throughput

Files whose sibling entry names no file are skipped on purpose. A Strata entry carries a feed label such as
"unsloth/Qwen3.8-Flash-Next-GGUF (Q2_0)", not a path any other engine can fetch, and the matching
Hugging Face file name has to be looked up per file before an entry can be written. Queuing them
from the label would produce downloads that 404.

Fields are inherited from a sibling entry for the same file so the measurement conditions match
what was already published; no quality step, for the reason given in backfill_engines.py.
"""
import collections
import json
import re
import sys
from pathlib import Path

QUEUE = Path.home() / "llm/queue.json"
GEN = ["ikllama", "inferssd", "colibri", "magnitude", "llamacpp"]
ARGS = {
    "ikllama": {"llama_args": ["-c", "65536"]},
    "llamacpp": {"llama_args": ["-c", "65536"]},
    "inferssd": {},
    "colibri": {"colibri_args": ["--ctx", "65536"], "start_timeout_s": 21600},
    "magnitude": {"start_timeout_s": 21600},
}
INHERIT = ("repository", "hf_include", "size_bytes", "context", "vision", "license_class", "may_evict")
VENDOR = re.compile(r"PTQ1_0|PQ2_0|NariQ-[0-9.]+bpw", re.I)
# files behind a live recommendation: gpt-oss-120b is the coding pick, Qwen3.8-Flash-Next the quality one
BUMP = ("gpt-oss-120b", "Qwen3.8-Flash-Next")
NOTE = "엔진 전개 백필(40GB 초과): 같은 파일을 keep_for로 넘겨써서 다운로드는 파일당 1회."


def priority(size: float, repo: str) -> int:
    if size <= 120e9:
        return 30 if any(b in repo for b in BUMP) else 40
    return 70 if size <= 250e9 else 90


def main() -> int:
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    groups = collections.defaultdict(lambda: {"eng": set(), "sz": 0, "sib": {}})
    for e in queue["entries"]:
        key = (re.sub(r" \(.*\)$", "", e["repository"]), tuple(e.get("hf_include") or []))
        g = groups[key]
        g["eng"].add(e["engine"])
        g["sz"] = max(g["sz"], e.get("size_bytes", 0))
        g["sib"].setdefault(e["engine"], e)
    have = {e["id"] for e in queue["entries"]}
    added, skipped = [], []
    for (repo, inc), g in sorted(groups.items(), key=lambda kv: kv[1]["sz"]):
        if g["sz"] <= 40e9 or "gguf" not in (repo + "".join(inc)).lower() or VENDOR.search("".join(inc)):
            continue
        missing = [x for x in GEN if x not in g["eng"]]
        if not missing:
            continue
        sib = g["sib"].get("llamacpp") or next(iter(g["sib"].values()))
        if sib["engine"] == "strata" or not sib.get("hf_include"):
            skipped.append(f"{g['sz'] / 1e9:6.1f}GB {repo} (파일명 미지정: Strata 피드 라벨 또는 InferSSD -hf 방식 — HF 경로를 찾아야 항목 생성 가능)")
            continue
        base = re.sub(r"^[a-z]+-", "", sib["id"], count=1)
        prio = priority(g["sz"], repo)
        for pos, engine in enumerate(missing):
            eid = f"{engine}-{base}"
            if eid in have:
                continue
            entry = {"id": eid, "engine": engine, "profile": "standard", "priority": prio}
            entry.update({k: sib[k] for k in INHERIT if k in sib})
            entry.update(ARGS[engine])
            if missing[pos + 1:]:
                entry["keep_for"] = missing[pos + 1:]
            entry["notes"] = [NOTE, f"우선순위 {prio}: {g['sz'] / 1e9:.0f} GB.", f"필드는 {sib['id']} 에서 상속."]
            added.append(entry)
            have.add(eid)
    per_file = {}
    for e in added:
        per_file.setdefault(e["repository"], e.get("size_bytes", 0))
    by_prio = collections.Counter(e["priority"] for e in added)
    print(f"신규 {len(added)}개 / 파일 {len(per_file)}개 / 다운로드 {sum(per_file.values()) / 1e9:.0f} GB")
    for p in sorted(by_prio):
        gb = sum(v for k, v in per_file.items() if priority(next(e['size_bytes'] for e in added if e['repository'] == k), k) == p)
        print(f"  우선순위 {p}: {by_prio[p]:3d}개  {gb / 1e9:5.0f} GB")
    for s in skipped:
        print(f"  건너뜀: {s}")
    if "--apply" not in sys.argv:
        print("(미적용)")
        return 0
    queue["entries"].extend(added)
    tmp = QUEUE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(QUEUE)
    print(f"기록 완료: 큐 {len(queue['entries'])}개")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
