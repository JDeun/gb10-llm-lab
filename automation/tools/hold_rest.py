"""Hold the remaining 120 GB+ downloads for the same reason as the 12-10 priority 70/90 hold.

Those were the engine-coverage backfill's giants. The original queue has its own, at the default
priority 50, and they cost the same: DeepSeek-V4.1-Flash and Muse-Spark-816B are about 505 GB each,
a week of the weekly budget apiece. They answer a real research question ("does a model this size
run at all on 121.6 GiB"), which is why they were not caught by the priority sweep -- but that
question is not what AIMI has to decide, and the budget is one pool. Approved by the user 12-10.

Threshold is the same 120 GB the backfill used, so the rule reads the same in both places.
"""
import json
import sys
from pathlib import Path

QUEUE = Path.home() / "llm/queue.json"
STATE = Path.home() / "llm/queue-state.json"
LIMIT = 120e9
REASON = ("AIMI 벤치마크 구성 확정까지 보류 (2026-12-10). 우선순위 70·90 보류와 같은 기준(120GB 초과). "
          "박스에서 돌기는 하는가라는 질문은 남아 있으나 예산이 한 통이라 구성이 정해진 뒤에 돌린다.")

queue = json.loads(QUEUE.read_text(encoding="utf-8"))
state = json.loads(STATE.read_text(encoding="utf-8"))
done = state.get("entries", state)

hit = [e for e in queue["entries"]
       if not e.get("hold") and not e.get("deferred")
       and done.get(e["id"], {}).get("status") not in ("done", "running")
       and e.get("size_bytes", 0) > LIMIT]
for e in hit:
    e["hold"] = REASON
if "--apply" in sys.argv:
    tmp = QUEUE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(QUEUE)

files = {}
for e in hit:
    files.setdefault(e["repository"], e.get("size_bytes", 0))
for repo, size in sorted(files.items(), key=lambda kv: -kv[1]):
    print(f"  {size / 1e9:5.0f} GB  {repo}")
print(f"보류 {len(hit)}개 / 파일 {len(files)}개 / {sum(files.values()) / 1e12:.2f} TB")

left = [e for e in queue["entries"]
        if not e.get("hold") and not e.get("deferred")
        and done.get(e["id"], {}).get("status") != "done"]
dl = {}
for e in left:
    dl.setdefault(e["repository"], e.get("size_bytes", 0))
print(f"남은 실행가능 {len(left)}개 / 다운로드 {sum(dl.values()) / 1e9:.0f} GB")
print("적용됨" if "--apply" in sys.argv else "(미적용)")

info = done.get("inferssd-qwen4-35b-udq4kxl", {})
print("inferssd-qwen4 상태:", info.get("status", "없음(미실행)"), "|", str(info.get("error", ""))[:70])
