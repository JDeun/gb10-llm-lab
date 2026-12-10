"""Wait for the current run to end, restart lab-runner, then queue the InferSSD Qwen4 retry.

The order is the whole point. lab_runner.py holds three patches that are on disk but not in the
running process (priority ordering, InferSSD split-GGUF staging, the hard-link cleanup leak), and
systemd only picks them up on restart. Restarting now would kill magnitude-inkling2mini's quality
step, which has been going since 09:41.

And the retry must come after the restart, never before: inferssd-qwen4-35b-udq4kxl is marked
failed because the old code handed InferSSD a content-hash blob and lost the second shard. Its
weights were deleted, so the retry costs 36.2 GB of the weekly budget. If the sleeping runner woke
and took it with the old code still loaded, that 36.2 GB would buy the same failure -- the exact
trap avoided on 12-08 by pulling this entry out of queue-reset.txt.
"""
import json
import subprocess
import time
from pathlib import Path

STATE = Path.home() / "llm/queue-state.json"
RESET = Path.home() / "llm/queue-reset.txt"
RETRY = "inferssd-qwen4-35b-udq4kxl"
LOG = Path.home() / "llm/logs/restart-when-idle.log"


def say(msg: str) -> None:
    line = f"[{time.strftime('%m-%d %H:%M:%S')}] {msg}"
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def running() -> list[str]:
    try:
        state = json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ["<unreadable>"]  # never treat a transient read failure as "idle"
    entries = state.get("entries", state)
    return [k for k, v in entries.items() if v.get("status") == "running"]


say("watcher start")
while True:
    busy = running()
    if not busy:
        break
    time.sleep(120)

say("idle -- restarting lab-runner")
res = subprocess.run(["systemctl", "--user", "restart", "lab-runner"], capture_output=True, text=True)
say(f"restart rc={res.returncode} {res.stderr.strip()[:120]}")
if res.returncode != 0:
    say("restart failed -- NOT queueing the retry, old code may still be live")
    raise SystemExit(1)

time.sleep(5)
active = subprocess.run(["systemctl", "--user", "is-active", "lab-runner"], capture_output=True, text=True)
say(f"is-active: {active.stdout.strip()}")
if active.stdout.strip() != "active":
    say("not active after restart -- NOT queueing the retry")
    raise SystemExit(1)

existing = RESET.read_text(encoding="utf-8").split() if RESET.exists() else []
if RETRY not in existing:
    with RESET.open("a", encoding="utf-8") as fh:
        fh.write(RETRY + "\n")
    say(f"queued retry: {RETRY}")
else:
    say(f"retry already queued: {RETRY}")
say("watcher done")
