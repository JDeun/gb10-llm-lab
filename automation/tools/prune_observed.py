"""Hold engine x model combinations that this lab has already watched fail, and never seen work.

prune_queue.py holds combinations an engine refuses up front, read from allowlists and the errors
the engines print. This is the other half: pairs where the only evidence is the runs themselves.

colibri and magnitude are at 38% and 50%, but neither is broken the way InferSSD is -- both finish
some models and refuse others, so pulling either engine wholesale would throw away real results.
The dividing line is the model's architecture, not the engine:

    magnitude   runs inkling2_loop, refuses gpt-oss ("no registered model family recognizes ...")
    colibri     refuses inkling2_loop ("architecture 'inkling2_loop' is not supported")

So the unit held here is (engine, architecture), and only when that pair has failed at least once
and succeeded exactly never. One success anywhere in the pair's history is enough to leave every
pending entry of that pair alone -- a flaky run is not a refusal, and this must not quietly bury a
combination that works. magnitude's registry is not readable from the CLI binary, which is why this
reads the record of what happened instead of a list of what is meant to happen.
"""
import json
import sys
from pathlib import Path

LLM = Path.home() / "llm"
sys.path.insert(0, str(LLM / "tools"))
from prune_queue import hf_arch  # noqa: E402

QUEUE, STATE = LLM / "queue.json", LLM / "queue-state.json"
CACHE = LLM / "hf-arch-cache.json"


def engine_of(eid: str) -> str:
    return eid.split("-")[1] if eid.startswith("quality-") else eid.split("-")[0]


def main() -> int:
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    done = json.loads(STATE.read_text(encoding="utf-8"))
    done = done.get("entries", done)
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    by_id = {e["id"]: e for e in queue["entries"]}

    # what actually happened, keyed by (engine, architecture)
    outcome: dict[tuple[str, str], dict[str, int]] = {}
    detail: dict[tuple[str, str], str] = {}
    for eid, rec in done.items():
        entry, status = by_id.get(eid), rec.get("status")
        if not entry or status not in ("done", "failed"):
            continue
        arch = hf_arch(entry["repository"], cache)
        if not arch:
            continue
        slot = outcome.setdefault((engine_of(eid), arch), {"done": 0, "failed": 0})
        slot[status] += 1
        if status == "failed":
            detail[(engine_of(eid), arch)] = str((rec.get("failure") or {}).get("detail", ""))[:600]

    # One failure is not proof. A single server_exited can be an OOM, a disk hiccup or a bad
    # download, and llama.cpp -- an 86% engine -- has several pairs sitting at exactly one loss.
    # So a pair is only doomed when the engine said in words that it will not take the model, or
    # when it has lost twice with no win. REFUSAL holds the phrases the engines actually print.
    REFUSAL = ("not supported", "unsupported", "no registered model family",
               "unknown pre-tokenizer", "unknown model architecture", "has no token")
    doomed = {k for k, v in outcome.items()
              if v["failed"] and not v["done"]
              and (v["failed"] >= 2 or any(s in detail.get(k, "").lower() for s in REFUSAL))}
    held = []
    for entry in queue["entries"]:
        if entry.get("hold") or done.get(entry["id"], {}).get("status") in ("done", "running"):
            continue
        arch = hf_arch(entry["repository"], cache)
        key = (engine_of(entry["id"]), arch) if arch else None
        if key in doomed:
            entry["hold"] = (f"관측 보류 (2026-12-15) — {key[0]} x {key[1]} 조합이 "
                             f"{outcome[key]['failed']}회 실패, 성공 0회. 관측된 오류: {detail.get(key, '')[-160:]}")
            held.append((entry["id"], key))

    if "--apply" in sys.argv:
        tmp = QUEUE.with_suffix(".tmp")
        tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(QUEUE)
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"관측된 (엔진 x 아키텍처) 쌍: {len(outcome)}  | 전패한 쌍: {len(doomed)}")
    for key in sorted(doomed):
        o = outcome[key]
        why = "거부문구" if any(s in detail.get(key, "").lower() for s in REFUSAL) else f"{o['failed']}패"
        print(f"  보류  {key[0]:<10} x {key[1]:<18} {why}")
    spared = {k: v for k, v in outcome.items() if v["failed"] and not v["done"] and k not in doomed}
    for key, o in sorted(spared.items()):
        print(f"  1패만 {key[0]:<10} x {key[1]:<18} 거부문구 없음 -> 보류 안 함")
    mixed = {k: v for k, v in outcome.items() if v["failed"] and v["done"]}
    for key, o in sorted(mixed.items()):
        print(f"  혼재  {key[0]:<10} x {key[1]:<18} {o['done']}승 {o['failed']}패  (보류 안 함)")
    print(f"\n새로 보류한 항목: {len(held)}")
    for eid, key in held:
        print(f"   {eid}  ({key[1]})")
    print("적용됨" if "--apply" in sys.argv else "(미적용)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
