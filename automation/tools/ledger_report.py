import json, time
from pathlib import Path
L = Path.home() / "llm/download-ledger.json"
# same place lab_runner.py:617 reads it, so the report cannot drift from the enforced cap again
weekly = json.loads((Path.home() / "llm/queue.json").read_text())["defaults"]["download_budget"]["weekly_bytes"]
now = time.time()
WEEK = 7 * 86400
d = json.loads(L.read_text())["downloads"]
recent = [x for x in d if now - x["at"] < WEEK]
recent.sort(key=lambda x: x["at"])
print(f"{'when':<13} {'GB':>6}  id / repo")
for x in recent:
    when = time.strftime("%m-%d %H:%M", time.localtime(x["at"]))
    print(f"{when:<13} {x['bytes']/1e9:>6.0f}  {x['id']}")
    print(f"{'':<13} {'':>6}  {x.get('repo')}")
used = sum(x["bytes"] for x in recent)
print(f"\nledger this week: {used/1e9:.0f} GB of {weekly/1e9:.0f} GB")
if recent:
    oldest = min(x["at"] for x in recent)
    print(f"oldest rolls off: {time.strftime('%m-%d %H:%M', time.localtime(oldest + WEEK))}")
