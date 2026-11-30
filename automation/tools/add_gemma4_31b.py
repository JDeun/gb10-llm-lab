"""Gemma 4 31B (dense) — the sibling of the 26B-A4B MoE we already measure.

26B-A4B activates 4B per token; 31B is dense, so every parameter runs on every token: slower but often
better per byte. Google ships a quantization-aware-trained (QAT) q4_0 GGUF and a compressed-tensors
W4A16 build for vLLM, both Apache 2.0, so the 4-bit numbers are not a community quant's guesswork.

Thinking is off in every entry: on the 26B-A4B that took llama.cpp from 0.689 to 0.905 (docs/quality.md).
"""
import json, os, sys

NOTE = ["Gemma 4 31B dense (Apache 2.0), the counterpart of the 26B-A4B MoE already measured.",
        "Google's own QAT quant, so 4-bit quality should sit close to BF16.",
        "Thinking off: the 26B-A4B went from 0.689 to 0.905 with the same change on llama.cpp."]
NOTHINK = {"chat_template_kwargs": {"enable_thinking": False}}
SPECS = [
    ("llamacpp-gemma4-31b-qat-q4_0", "llamacpp", "google/gemma-4-31B-it-qat-q4_0-gguf",
     ["gemma-4-31B_q4_0-it.gguf"], 18900000000, "standard", ["512", "2k", "8k", "32k", "60k"],
     {"llama_args": ["-c", "65536"], "keep_for": ["ikllama", "magnitude"]},
     "Official QAT q4_0 (18.9 GB); same engine and settings as the 26B-A4B run."),
    ("ikllama-gemma4-31b-qat-q4_0", "ikllama", "google/gemma-4-31B-it-qat-q4_0-gguf",
     ["gemma-4-31B_q4_0-it.gguf"], 18900000000, "standard", ["512", "2k", "8k", "32k"],
     {"llama_args": ["-c", "65536"], "keep_for": ["magnitude"]},
     "Same file on ik_llama.cpp."),
    ("magnitude-gemma4-31b-qat-q4_0", "magnitude", "google/gemma-4-31B-it-qat-q4_0-gguf",
     ["gemma-4-31B_q4_0-it.gguf"], 18900000000, "standard", ["512", "2k", "8k", "32k"],
     {"start_timeout_s": 21600},
     "Same file on Magnitude; gemma4 is a supported family."),
    ("vllm-gemma4-31b-qat-w4a16", "vllm", "google/gemma-4-31B-it-qat-w4a16-ct",
     None, 23300000000, "full", ["512", "2k", "8k", "32k", "60k"],
     {"vllm_args": ["--max-model-len", "65536", "--gpu-memory-utilization", "0.6", "--max-num-seqs", "16",
                    "--enable-prefix-caching"], "concurrency_levels": [1, 4, 8, 16], "vision": True},
     "Google's compressed-tensors W4A16 build (23.3 GB) for vLLM; the concurrency axis the GGUF engines cannot show."),
]


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/llm/queue.json")
    queue = json.load(open(path))
    have = {e["id"] for e in queue["entries"]}
    added = []
    for eid, engine, repo, include, size, profile, context, extra, why in SPECS:
        if eid in have:
            continue
        entry = {"id": eid, "engine": engine, "profile": profile, "vision": False, "repository": repo,
                 "size_bytes": size, "context": context, "quality": True, "quality_max_tokens": 16384,
                 "license_class": "free", "extra_body": NOTHINK, "notes": NOTE + [why]}
        if include:
            entry["hf_include"] = include
        entry.update(extra)
        added.append(entry)
    queue["entries"] += added
    tmp = path + ".tmp"
    json.dump(queue, open(tmp, "w"), indent=1, ensure_ascii=False)
    os.replace(tmp, path)
    print("added:", [e["id"] for e in added], "->", len(queue["entries"]))


if __name__ == "__main__":
    main()
