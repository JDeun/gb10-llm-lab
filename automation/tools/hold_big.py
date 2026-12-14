"""Hold the 120 GB+ engine-coverage entries until the benchmark design is settled.

A review of the delivery write-up rejected its framing rather than its numbers: a speed table that
does not say which decision it informs cannot be read, however correct each figure is. Until the
design says what is being measured and what counts as passing, measuring more is speculative.

Priority 70 and 90 are the giant SSD-tiered files queued by the engine-coverage backfill: about
4.7 TB of downloads, eight weeks of the weekly budget, all resting on that unsettled framing.
Priorities 20/30/40 (~500 GB) stay runnable because those files are small and already delivery
candidates, so they are worth measuring under any framing.

A hold is one field and reverses in one line, so nothing is lost if the design keeps them.
"""
import json
import sys
from pathlib import Path

QUEUE = Path.home() / "llm/queue.json"
REASON = ("벤치마크 구성 확정까지 보류 (2026-12-10). 무엇을 재는 측정인지가 정해지기 "
          "전에는 측정을 늘려도 판단에 쓸 수 없다. 우선순위 70·90은 120GB 초과 "
          "항목으로 다운로드만 약 4.7TB·8주치다. 구성이 정해지면 해제한다.")

queue = json.loads(QUEUE.read_text(encoding="utf-8"))
hit = [e for e in queue["entries"] if e.get("priority", 50) >= 70 and not e.get("hold")]
for e in hit:
    e["hold"] = REASON
if "--apply" in sys.argv:
    tmp = QUEUE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(QUEUE)
dl = {}
for e in hit:
    dl.setdefault(e["repository"], e.get("size_bytes", 0))
print(f"보류 대상 {len(hit)}개 / 파일 {len(dl)}개 / 다운로드 {sum(dl.values()) / 1e12:.2f} TB")
print("적용됨" if "--apply" in sys.argv else "(미적용)")
