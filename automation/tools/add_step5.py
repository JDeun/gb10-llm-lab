"""Step-5-Preview — a 1M-context agentic MoE, queued for the oversized-model round.

Every GGUF engine we build already knows its architecture (`step35` is in llama.cpp, ik_llama.cpp,
the Prism fork and the Nari fork), so this is a real capacity test rather than a guess: 286 GB of
weights against 121.6 GiB of memory, streamed from the SSD like the Kimi K3 and Qwen3.8-2.4T entries.

The licence is StepFun Community, not Apache: commercial delivery needs a reading of its terms, so the
entries are tagged `conditional` and run after the unrestricted models.
"""
import json, os, sys

NOTE = ["Step-5-Preview (StepFun, 2026-09): MoE with 95 blocks and 352 experts (8 active), built for "
        "agentic coding and long context; the GGUF header reports architecture step35.",
        "Q3_K_M is 286 GB across 7 shards against 121.6 GiB of memory, so almost everything streams from "
        "the SSD: the point is whether it runs and how slowly, not whether it is a serving candidate.",
        "Licence is stepfun-community-license (conditional), so it is not a delivery candidate without "
        "a legal reading; see docs/licenses.md.",
        "BF16 is 1,215 GB and NVFP4 394 GB; neither fits this machine, so only the 3-bit GGUF is queued."]
SPECS = [
    ("llamacpp-step5-preview-q3km", "llamacpp", {"llama_args": ["-c", "8192", "--cpu-moe"],
                                                 "keep_for": ["ikllama", "colibri"]}),
    ("ikllama-step5-preview-q3km", "ikllama", {"llama_args": ["-c", "8192", "-ot", "exps=CPU"],
                                               "keep_for": ["colibri"]}),
    ("colibri-step5-preview-q3km", "colibri", {"colibri_args": ["--ctx", "8192"]}),
]


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/llm/queue.json")
    queue = json.load(open(path))
    have = {e["id"] for e in queue["entries"]}
    added = []
    for eid, engine, extra in SPECS:
        if eid in have:
            continue
        entry = {"id": eid, "engine": engine, "profile": "capacity", "vision": False,
                 "repository": "SHSLab/Step-5-Preview-GGUF", "hf_include": ["Q3_K_M/Step5-Preview-Q3_K_M.gguf-*"],
                 "size_bytes": 286000000000, "context": ["512"], "license_class": "conditional",
                 "may_evict": ["strata-qwen38fn-iq3s"], "start_timeout_s": 21600,
                 "notes": NOTE + [f"{engine}: same shards as the other Step-5 entries."]}
        entry.update(extra)
        added.append(entry)
    queue["entries"] += added
    tmp = path + ".tmp"
    json.dump(queue, open(tmp, "w"), indent=1, ensure_ascii=False)
    os.replace(tmp, path)
    print("added:", [e["id"] for e in added], "->", len(queue["entries"]))


if __name__ == "__main__":
    main()
