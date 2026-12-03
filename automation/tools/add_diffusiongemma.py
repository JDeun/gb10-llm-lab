"""DiffusionGemma — a different way of generating text, not another model size.

Gemma 4 26B-A4B generates one token at a time. DiffusionGemma uses the same MoE backbone but denoises a
256-token block in parallel, producing 15-20 tokens per forward pass. Google reports over 1100 tok/s per
user at small batch on an H100, which is the axis where every combination we have measured is weakest
(16-95 tok/s single-request). The trade is quality: Google's own table has it below Gemma 4 26B-A4B on
every text and vision benchmark (MMLU-Pro 77.6 vs 82.6, AIME 69.1 vs 88.3).

So this measures whether the speed gain survives on a GB10 and what it costs in answer quality. It runs
on our vLLM v0.32.0 (the registry already carries DiffusionGemmaForBlockDiffusion).
"""
import json, os, sys

NOTE = ["DiffusionGemma 26B-A4B (Google DeepMind, Apache 2.0): same Gemma 4 MoE backbone, but text is generated "
        "by denoising 256-token blocks instead of one token at a time (25.2B total / 3.8B active).",
        "Google reports >1100 tok/s per user at small batch (H100 FP8); the single-request speed axis is where "
        "every combination measured so far is weakest.",
        "Google's own table puts quality below Gemma 4 26B-A4B everywhere (MMLU-Pro 77.6 vs 82.6), so the "
        "question is how much speed is bought with how much quality.",
        "NVFP4 (18.9 GB) runs on our vLLM v0.32.0: the registry already maps DiffusionGemmaForBlockDiffusion."]
ARGS = ["--max-model-len", "65536", "--trust-remote-code", "--gpu-memory-utilization", "0.6",
        "--max-num-seqs", "16", "--enable-prefix-caching"]
SPECS = [
    ("vllm-diffusiongemma-26b-nvfp4", "full", ["512", "2k", "8k", "32k", "60k"], [1, 4, 8, 16], True,
     "Full profile: the speed claim is the point, so context, throughput and concurrency all matter."),
    ("quality-vllm-diffusiongemma-26b-nvfp4-nothink", "quality", [], None, False,
     "Thinking off, to pair with quality-llamacpp-gemma4-26b-nothink (0.905) on the same backbone."),
]


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/llm/queue.json")
    queue = json.load(open(path))
    have = {e["id"] for e in queue["entries"]}
    added = []
    for eid, profile, context, conc, vision, why in SPECS:
        if eid in have:
            continue
        entry = {"id": eid, "engine": "vllm", "profile": profile, "vision": vision,
                 "repository": "nvidia/diffusiongemma-26B-A4B-it-NVFP4", "size_bytes": 18900000000,
                 "context": context, "quality": True, "quality_max_tokens": 16384, "license_class": "free",
                 "vllm_args": ARGS, "notes": NOTE + [why]}
        if conc:
            entry["concurrency_levels"] = conc
        else:
            entry["extra_body"] = {"chat_template_kwargs": {"enable_thinking": False}}
        added.append(entry)
    queue["entries"] += added
    tmp = path + ".tmp"
    json.dump(queue, open(tmp, "w"), indent=1, ensure_ascii=False)
    os.replace(tmp, path)
    print("added:", [e["id"] for e in added], "->", len(queue["entries"]))


if __name__ == "__main__":
    main()
