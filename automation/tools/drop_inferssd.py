"""Take InferSSD out of the queue, and repair the keep_for chains it was part of.

InferSSD has finished 2 of 14 runs (14%). The 12-08 split-GGUF fix was correct but was not its main
failure: since that patch went live on 12-12 it has still died with server_exited on glm53, qwen38fn,
ling-3.0, raon1 and gemma4-31b -- every model, not a class of them. Until somebody debugs the engine
itself, the downloads queued to feed it are a 14% bet against a nearly full weekly budget.

The keep_for repair is the part that must not be skipped. lab_runner's cleanup reads

    reuse = any(name not in ENGINE_BINARIES or ENGINE_BINARIES[name].exists() for name in keep_for)

which asks whether the engine BINARY exists, not whether a run is still queued. The InferSSD binary
stays on disk, so a predecessor still listing "inferssd" would keep its weights forever for a run
that can no longer happen. Dropping the name from every list -- and dropping keep_for entirely when
that empties it, so the last entry in a chain cleans up -- is what makes the hold safe.
"""
import json
import sys
from pathlib import Path

QUEUE = Path.home() / "llm/queue.json"
STATE = Path.home() / "llm/queue-state.json"
REASON = ("InferSSD 보류 (2026-12-15) — 전체 이력 성공률 2/14. 12-12에 분할 GGUF 패치가 적용된 "
          "뒤에도 모델을 가리지 않고 server_exited. 엔진 자체를 디버깅하기 전까지 다운로드 예산을 "
          "걸지 않는다.")

queue = json.loads(QUEUE.read_text(encoding="utf-8"))
state = json.loads(STATE.read_text(encoding="utf-8"))
done = state.get("entries", state)

held = []
for e in queue["entries"]:
    if (e["id"].startswith("inferssd") and not e.get("hold")
            and done.get(e["id"], {}).get("status") not in ("done", "running")):
        e["hold"] = REASON
        held.append(e["id"])

repaired, emptied = [], []
for e in queue["entries"]:
    kf = e.get("keep_for")
    if not kf:
        continue
    kf = [kf] if isinstance(kf, str) else list(kf)
    if "inferssd" not in kf:
        continue
    rest = [n for n in kf if n != "inferssd"]
    if rest:
        e["keep_for"] = rest
        repaired.append(e["id"])
    else:
        del e["keep_for"]  # now the last of its chain: cleanup must delete the weights
        emptied.append(e["id"])

if "--apply" in sys.argv:
    tmp = QUEUE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(QUEUE)

print(f"보류한 inferssd 항목: {len(held)}")
print(f"keep_for에서 inferssd 제거: {len(repaired)}  (사슬에 뒤가 더 있음)")
print(f"keep_for 통째로 삭제: {len(emptied)}  (이제 사슬의 마지막 -> 정리됨)")
for i in emptied[:5]:
    print("   ", i)

left = [e for e in queue["entries"]
        if done.get(e["id"], {}).get("status") != "done" and not e.get("hold") and not e.get("deferred")]
dl = {}
for e in left:
    dl.setdefault(e["repository"], e.get("size_bytes", 0))
print(f"남은 실행가능 {len(left)}개 / {sum(dl.values()) / 1e9:.0f} GB")
print("적용됨" if "--apply" in sys.argv else "(미적용)")
