"""Add Magnitude entries for the GGUFs we already measure on the other GGUF engines.

Magnitude runs the same files from the shared Hugging Face cache, so these cost no extra download when
they follow the llama.cpp / ik_llama.cpp / colibri entry for the same file. Only the families Magnitude
supports are included (`magnitude models families`): Qwen 3.5-3.8, Gemma 4, Nemotron 3, DeepSeek V4.1,
GLM-5.3 Flash, Muse Glimmer.
"""
import json, os, sys

SPECS = [
    ("magnitude-gemma4-26b-udq4kxl", "unsloth/gemma-4-26B-A4B-it-GGUF", ["gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf"],
     16500000000, "standard", ["512", "2k", "8k", "32k", "60k"],
     "Same file as llamacpp/ikllama/inferssd: the engine is the only variable."),
    ("magnitude-qwen36-35b-udq4kxl", "unsloth/Qwen3.6-35B-A3B-GGUF", ["Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf"],
     22400000000, "standard", ["512", "2k", "8k", "32k", "60k"],
     "Same file the Strata run used; the backbone of the current recommendation."),
    ("magnitude-qwen38fn-iq4xs", "bartowski/Qwen3.8-Flash-Next-GGUF", ["Qwen3.8-Flash-Next-IQ4_XS/*"],
     97700000000, "slow", ["512", "2k", "8k", "32k"],
     "Quality leader's family at a larger quant than the Strata IQ3_S run; tests tiering above GPU memory."),
    ("magnitude-nemotron3-ultra-550b-udiq2xxs", "unsloth/NVIDIA-Nemotron-3-Ultra-550B-A55B-GGUF", ["UD-IQ2_XXS/*"],
     193800000000, "capacity", ["512", "2k"],
     "193.8 GB against 121.6 GiB of memory: the SSD-streaming case, head to head with colibri."),
]


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/llm/queue.json")
    queue = json.load(open(path))
    have = {e["id"] for e in queue["entries"]}
    added = []
    for eid, repo, include, size, profile, context, why in SPECS:
        if eid in have:
            continue
        added.append({"id": eid, "engine": "magnitude", "profile": profile, "vision": False,
                      "repository": repo, "hf_include": include, "size_bytes": size, "context": context,
                      "quality": True, "quality_max_tokens": 16384, "license_class": "free",
                      "start_timeout_s": 21600,
                      "notes": ["Magnitude 0.3.8 (Apache 2.0): tiers a model across GPU, RAM and SSD and prefetches "
                                "the experts it predicts will be needed; vendor benchmarks include the DGX Spark.",
                                "Reuses the GGUF in the shared Hugging Face cache, so no extra download when it "
                                "follows another engine's entry for the same file.", why]})
    queue["entries"] += added
    tmp = path + ".tmp"
    json.dump(queue, open(tmp, "w"), indent=1, ensure_ascii=False)
    os.replace(tmp, path)
    print("added:", [e["id"] for e in added], "->", len(queue["entries"]))


if __name__ == "__main__":
    main()
