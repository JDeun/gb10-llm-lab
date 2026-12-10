#!/usr/bin/env python3
"""Hold the Qwen4 GGUF across think32k's cleanup, then queue the remaining engines.

quality-llamacpp-qwen4-35b-udq4kxl-think32k was already running when we learned it has no
keep_for, and lab_runner hands run_entry the dict it loaded at the top of that loop, so editing
queue.json now cannot stop its cleanup from deleting the 36.2 GB repo. The re-fetch would be
charged again -- download_allowed exempts a *resume*, not a re-fetch of evicted weights -- and
this week's 600 GB is already spent, so the chain would stall for days.

The weights themselves are safe: ~/llm/hold/blobs holds a hard link to each shared-store blob,
so the bytes survive the unlink at no extra disk cost. This waits for the repo dir to go, puts
the links and the symlink skeleton back where the HF cache expects them, and only then appends
the engine entries. Appending them earlier would race the runner into starting a real download
the moment the directory vanished.
"""
import json
import os
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path

HOME = Path.home()
HUB = HOME / ".cache/huggingface/hub"
REPO = HUB / "models--unsloth--Qwen4-35B-A3B-GGUF"
HOLD = HOME / "llm/hold"
QUEUE = HOME / "llm/queue.json"
LOG = HOME / "llm/logs/qwen4-hold-restore.log"
POLL_S = 3
TIMEOUT_S = 48 * 3600

COMMON = {
    "profile": "standard",
    "vision": False,
    "repository": "unsloth/Qwen4-35B-A3B-GGUF",
    "hf_include": ["UD-Q4_K_XL/*"],
    "size_bytes": 36240000000,
    "context": ["512", "2k", "8k", "32k", "60k"],
    "license_class": "free",
}
# No quality step: llama.cpp already measured this model's quality three ways (16k, nothink,
# think32k) and the project's own repeated finding is that the engine does not move the score.
# What an engine does move is speed, context reach and memory, and sanity+context still grade
# answers, so a broken engine cannot pass silently.
NOTE = "Qwen4 엔진 전개: 같은 GGUF를 keep_for로 넘겨쓴다(추가 다운로드 0). 품질은 llama.cpp에서 이미 3회 측정."
ENTRIES = [
    {"id": "ikllama-qwen4-35b-udq4kxl", "engine": "ikllama", "llama_args": ["-c", "65536"],
     "keep_for": ["inferssd", "colibri", "magnitude", "prism", "nariq"],
     "notes": [NOTE, "ik_llama 바이너리(11-13)에 qwen4exp와 MTP 동반 레이어 처리가 들어 있어 본체보다 먼저 지원했다."]},
    {"id": "inferssd-qwen4-35b-udq4kxl", "engine": "inferssd",
     "keep_for": ["colibri", "magnitude", "prism", "nariq"],
     "notes": [NOTE, "InferSSD 카탈로그(catalog.py)에 qwen4exp가 등록돼 있다."]},
    {"id": "colibri-qwen4-35b-udq4kxl", "engine": "colibri", "colibri_args": ["--ctx", "65536"],
     "start_timeout_s": 21600, "keep_for": ["magnitude", "prism", "nariq"],
     "notes": [NOTE, "2분할 GGUF라 12-04의 colibri 멀티샤드 패치(staged_shards/colibri_import_done)가 처음으로 실측 검증된다."]},
    {"id": "magnitude-qwen4-35b-udq4kxl", "engine": "magnitude", "start_timeout_s": 21600,
     "keep_for": ["prism", "nariq"],
     "notes": [NOTE, "magnitude 0.3.20 바이너리에서 qwen4 문자열을 찾지 못했다. 지원 여부가 불명이라 실행으로 확인한다."]},
    {"id": "prism-qwen4-35b-udq4kxl", "engine": "prism", "llama_args": ["-c", "65536"],
     "keep_for": ["nariq"],
     "notes": [NOTE, "Prism 포크의 libllama.so에 qwen4exp가 있지만, 이 포크의 존재 이유는 삼진 커널이다. 표준 Q4_K_XL에서는 사실상 llama.cpp 측정의 재확인에 가깝다."]},
    {"id": "nariq-qwen4-35b-udq4kxl", "engine": "nariq", "llama_args": ["-c", "65536"],
     "notes": [NOTE, "NariQ 포크도 qwen4exp를 싣고 있으나 본래 목적은 자사 trellis PTQ 텐서다. 체인의 마지막이라 keep_for가 없고 여기서 파일이 정리된다."]},
]


def log(msg: str) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    line = f"[{datetime.now():%m-%d %H:%M:%S}] {msg}"
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line, flush=True)


def restore() -> None:
    for src in sorted((HOLD / "blobs").rglob("*")):
        if not src.is_file():
            continue
        dest = HUB / "blobs" / src.parent.name / src.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            log(f"blob already in place: {src.name[:12]}")
            continue
        os.link(src, dest)
        log(f"blob restored: {src.name[:12]} ({src.stat().st_size / 1e9:.1f} GB)")
    if REPO.exists():
        log("repo dir already present; leaving it alone")
    else:
        shutil.copytree(HOLD / "qwen4-repo", REPO, symlinks=True)
        log(f"repo skeleton restored at {REPO}")
    on_disk = sum(t.stat().st_size for t in REPO.rglob("*.gguf") if t.exists())
    log(f"on disk after restore: {on_disk / 1e9:.1f} GB (need >= {0.95 * COMMON['size_bytes'] / 1e9:.1f} GB)")


def append_entries() -> None:
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    have = {e["id"] for e in queue["entries"]}
    added = [dict(COMMON, **e) for e in ENTRIES if e["id"] not in have]
    if not added:
        log("entries already queued; nothing to append")
        return
    queue["entries"].extend(added)
    tmp = QUEUE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(QUEUE)
    log(f"queued {len(added)}: {', '.join(e['id'] for e in added)}")


def main() -> int:
    if "--now" in sys.argv:
        restore()
        append_entries()
        return 0
    log(f"watching {REPO.name} (poll {POLL_S}s, timeout {TIMEOUT_S // 3600}h)")
    deadline = time.time() + TIMEOUT_S
    while REPO.exists():
        if time.time() > deadline:
            log("timed out: repo dir still present, hold left in place for a later restore")
            return 1
        time.sleep(POLL_S)
    log("repo dir gone -- restoring")
    try:
        restore()
        append_entries()
    except OSError as exc:
        log(f"restore failed: {exc}. Hold kept at {HOLD}; restore by hand with --now")
        return 1
    shutil.rmtree(HOLD, ignore_errors=True)
    log("hold released")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
