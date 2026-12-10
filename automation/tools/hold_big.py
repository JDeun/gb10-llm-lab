"""Hold the 120 GB+ engine-coverage entries until AIMI's benchmark design exists.

chann closed MR !1515 on 2026-12-08 without merging: the numbers were not disputed, the frame was.
"무엇을 정하려는 측정인지가 먼저 있어야 함 ... AIMI 에서 LLM 을 쓰는 용도별로 무엇을 잴지
(용도 · 입력 길이 · 동시 사용 · 합격 기준)를 먼저 정함. 측정은 그 구성 위에서 다시."

Priority 70 and 90 are the giant SSD-tiered files queued by the 12-08 engine-coverage backfill:
about 4.7 TB of downloads, eight weeks of the weekly budget, all of it sitting on the frame that
was just rejected. Priorities 20/30/40 (~500 GB) stay runnable: those files are small and are
already delivery candidates, so they are worth measuring under any frame.

A hold is one field and reverses in one line, so nothing is lost if the design keeps them.
"""
import json
import sys
from pathlib import Path

QUEUE = Path.home() / "llm/queue.json"
REASON = ("AIMI 벤치마크 구성 확정까지 보류 (2026-12-10). MR !1515가 12-08에 '무엇을 정하려는 "
          "측정인지가 먼저'라는 이유로 머지 없이 닫혔다. 우선순위 70·90은 그 틀 위에 쌓인 "
          "120GB 초과 항목으로 다운로드만 약 4.7TB·8주치다. 구성이 정해지면 해제한다.")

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
