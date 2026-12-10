#!/usr/bin/env python3
"""Hold the queued combinations that cannot load their weights, before they spend a run slot.

The 2026-12-08 engine-coverage backfill was filtered on "does this engine's binary contain the
architecture symbol". That check turned out to be necessary but not sufficient: of 18 entries run
since, 10 failed, on three axes the symbol says nothing about.

  colibri     refuses anything outside an allowlist it prints in its own error, so the list here
              is quoted from the engine, not guessed:
                architecture 'gemma4' is not supported yet (supported: qwen35moe, ... olmoe, qwen4exp)
  the forks   ik_llama / Prism / NariQ carry the qwen4exp architecture but not the matching
              pre-tokenizer: llama-vocab.cpp has "qwen4" only in mainline (104 pre entries vs
              92/98/101), and all three died on `unknown pre-tokenizer type: 'qwen4'`.
  inferssd    is NOT pruned here. Its catalog.py is a per-model fact table, not a capability list,
              and it failed on `inconsistent split.tensors.count` -- the split-GGUF path bug that
              was already fixed for colibri on 12-04, so it is a bug to fix, not a limit to honour.

Architectures come from the Hugging Face API (`?expand[]=gguf` -> gguf.architecture), which is what
the file actually declares, cached so a re-run costs no requests. Entries are put on "hold" rather
than deleted: a hold is reversible and keeps the record of why, and these all become runnable again
if the engine is updated.

Usage: python3 prune_queue.py [--apply]
"""
import json
import subprocess
import sys
import time
from pathlib import Path

LLM = Path.home() / "llm"
QUEUE, STATE = LLM / "queue.json", LLM / "queue-state.json"
CACHE = LLM / "hf-arch-cache.json"
SRC = LLM / "src"

# quoted verbatim from colibri's own refusal message
COLIBRI_ARCHS = {"qwen35moe", "qwen35", "qwen3moe", "qwen3", "flint", "muse-spark", "lfm3",
                 "deepseek4", "inkling", "glm5-next", "glm-dsa", "mistral-large4", "mimo2",
                 "deepseek41", "kimi-k3", "olmoe", "qwen4exp"}
FORK_SRC = {"ikllama": "ik_llama.cpp", "prism": "prism-llama.cpp", "nariq": "nari-llama.cpp",
            "llamacpp": "llama.cpp"}


def fork_archs(name: str) -> set[str]:
    text = (SRC / name / "src/llama-arch.cpp").read_text(encoding="utf-8", errors="ignore")
    out = set()
    for line in text.splitlines():
        if "LLM_ARCH_" in line and '"' in line:
            parts = line.split('"')
            if len(parts) >= 2 and parts[1] and all(c.islower() or c in "0123456789_.-" for c in parts[1]):
                out.add(parts[1])
    return out


def fork_has_pre(name: str, pre: str) -> bool:
    return f'"{pre}"' in (SRC / name / "src/llama-vocab.cpp").read_text(encoding="utf-8", errors="ignore")


def hf_arch(repo: str, cache: dict) -> str | None:
    if repo in cache:
        return cache[repo]
    url = f"https://huggingface.co/api/models/{repo}?expand[]=gguf"
    r = subprocess.run(["curl", "-s", "-A", "gb10-llm-lab/1.0", "--max-time", "20", url],
                       capture_output=True, text=True)
    try:
        cache[repo] = (json.loads(r.stdout).get("gguf") or {}).get("architecture")
    except json.JSONDecodeError:
        cache[repo] = None
    time.sleep(0.3)
    return cache[repo]


def main() -> int:
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    state = json.loads(STATE.read_text(encoding="utf-8"))
    done = state.get("entries", state)
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    caps = {eng: fork_archs(src) for eng, src in FORK_SRC.items()}
    caps["colibri"] = COLIBRI_ARCHS
    print({k: len(v) for k, v in caps.items()})

    holds, unknown = [], []
    for e in queue["entries"]:
        if e.get("hold") or done.get(e["id"], {}).get("status") == "done":
            continue
        eng = e["engine"]
        if eng not in caps:
            continue
        repo = e["repository"].split(" (")[0]
        arch = hf_arch(repo, cache)
        if not arch:
            unknown.append((e["id"], repo))
            continue
        if arch not in caps[eng]:
            holds.append((e, f"{eng}가 아키텍처 '{arch}'를 지원하지 않는다 "
                             f"({'colibri 자체 오류 메시지의 허용목록' if eng == 'colibri' else 'llama-arch.cpp'} 기준, 2026-12-10 확인)."))
        elif eng in ("ikllama", "prism", "nariq") and arch == "qwen4exp" and not fork_has_pre(FORK_SRC[eng], "qwen4"):
            holds.append((e, f"{eng} 포크에 'qwen4' pre-tokenizer가 없다 (llama-vocab.cpp). "
                             f"아키텍처는 있으나 12-08 실행이 unknown pre-tokenizer type으로 종료됐다."))
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n차단 대상 {len(holds)}개 / 아키텍처 미확인 {len(unknown)}개")
    for e, why in holds:
        print(f"  {e['id']:38} {why[:76]}")
    for eid, repo in unknown[:6]:
        print(f"  (미확인) {eid:32} {repo}")
    if "--apply" not in sys.argv:
        print("\n(미적용)")
        return 0
    for e, why in holds:
        e["hold"] = why
    tmp = QUEUE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(QUEUE)
    print(f"\n보류 설정 완료: {len(holds)}개")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
