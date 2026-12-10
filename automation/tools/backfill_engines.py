#!/usr/bin/env python3
"""Queue the engines that were never run on weights we already measure (tier A: files <= 40 GB).

Each new entry inherits repository/hf_include/size_bytes/context/licence from a sibling entry for
the same file, so the measurement conditions match what was already published for that file; only
the engine and its own start flags differ.

Combinations known to be impossible are left out rather than queued to fail:
  - Raon-1-mini (final): llama.cpp reads only the preview architecture (PR #32176), and every
    engine here is a llama.cpp derivative, so all of them would fail the same way. The preview
    file, which llama.cpp does read, is included.
  - Magnitude on any Gemma 4 GGUF: it rejects them on blk.0.ffn_gate_inp.scale (measured 12-01).
  - Vendor tensor formats (Ternary PTQ1_0/PQ2_0, NariQ *bpw): only their own fork loads them.

No quality step: the project's repeated finding is that the engine does not move the score, and
the file's quality is already measured under llama.cpp. sanity and context still grade answers,
so an engine that loads the weights wrongly cannot pass silently.
"""
import json
from pathlib import Path

QUEUE = Path.home() / "llm/queue.json"
NOTE = "엔진 전개 백필: 같은 파일을 keep_for로 넘겨써서 다운로드는 파일당 1회."
ARGS = {
    "ikllama": {"llama_args": ["-c", "65536"]},
    "llamacpp": {"llama_args": ["-c", "65536"]},
    "inferssd": {},
    "colibri": {"colibri_args": ["--ctx", "65536"], "start_timeout_s": 21600},
    "magnitude": {"start_timeout_s": 21600},
}
CHAIN = ["ikllama", "inferssd", "colibri", "magnitude", "llamacpp"]
INHERIT = ("repository", "hf_include", "size_bytes", "context", "vision", "license_class", "may_evict")

# (sibling id to inherit from, base name for the new ids, engines to add, why this file)
PLAN = [
    ("llamacpp-bonsai2-27b-ternary-q2_0", "bonsai2-27b-ternary-q2_0",
     ["ikllama", "inferssd", "colibri", "magnitude"], "표준 Q2_0이라 삼진 전용 커널 없이도 로드된다."),
    ("magnitude-gemma4-26b-udq4kxl", "gemma4-26b-qat-q4_0",
     ["llamacpp", "ikllama", "inferssd", "colibri"], "구글 QAT 26B는 magnitude 항목 하나뿐이고 그마저 Gemma 4 거부로 보류 상태다."),
    ("llamacpp-gemma4-26b-udq4kxl", "gemma4-26b-udq4kxl",
     ["colibri"], "magnitude는 Gemma 4를 거부하므로 colibri만 남는다."),
    ("llamacpp-inkling2mini-udq4kxl", "inkling2mini-udq4kxl",
     ["colibri", "magnitude"], "ikllama/inferssd는 이미 실패 기록이 있어 별도 조사 대상이다."),
    ("llamacpp-gemma4-31b-qat-q4_0", "gemma4-31b-qat-q4_0",
     ["colibri", "inferssd"], "현재 코딩 품질 1위 파일인데 엔진 두 개가 비어 있다."),
    ("llamacpp-raon1-mini-preview-q4km", "raon1-mini-preview-q4km",
     ["ikllama", "inferssd", "colibri", "magnitude"], "프리뷰 아키텍처는 llama.cpp가 읽으므로 파생 엔진도 가능하다."),
]


def build(queue: dict) -> list[dict]:
    by_id = {e["id"]: e for e in queue["entries"]}
    have = set(by_id)
    out = []
    for sib_id, base, engines, why in PLAN:
        sib = by_id[sib_id]
        chain = [g for g in CHAIN if g in engines]
        for pos, engine in enumerate(chain):
            eid = f"{engine}-{base}"
            if eid in have:
                print(f"  건너뜀(이미 있음): {eid}")
                continue
            entry = {"id": eid, "engine": engine, "profile": "standard"}
            entry.update({k: sib[k] for k in INHERIT if k in sib})
            entry.update(ARGS[engine])
            rest = chain[pos + 1:]
            if rest:
                entry["keep_for"] = rest
            entry["notes"] = [NOTE, why, f"필드는 {sib_id} 에서 상속."]
            out.append(entry)
            have.add(eid)
    return out


def main() -> int:
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    added = build(queue)
    dl = {}
    for e in added:
        dl.setdefault(e["repository"], e.get("size_bytes", 0))
    print(f"\n신규 {len(added)}개, 파일 {len(dl)}개, 다운로드 {sum(dl.values()) / 1e9:.0f} GB")
    for e in added:
        print(f"  {e['id']:38} {e['engine']:10} keep_for={e.get('keep_for', [])}")
    import sys
    if "--apply" not in sys.argv:
        print("\n(미적용: --apply 를 붙여야 기록)")
        return 0
    queue["entries"].extend(added)
    tmp = QUEUE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(QUEUE)
    print(f"\n기록 완료: 큐 {len(queue['entries'])}개")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
