import json, os, sys
P = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/llm/queue.json")
q = json.load(open(P))
NOTE = ["MemT-1.0-Nano (MemTensor, Apache 2.0): Qwen3.6-35B-A3B with a native memory block bolted on (451M trainable memory params, 10M dynamic state).",
        "The point is persistent memory, not speed: the vendor claims a fixed-size state replaces about 66x the KV cache at 128K history.",
        "Same backbone as our current recommendation, so this isolates what the memory block changes.",
        "Transformers only (custom_code): no vLLM or llama.cpp support, so it is served the way HyperCLOVAX was and will be slow.",
        "MemT-1.0-Pro (554B, 1,129 GB) and Flash (288B) do not fit this machine and are not queued."]
new = [{"id": "vllm-memt-1.0-nano-transformers", "engine": "vllm", "profile": "quality",
        "repository": "MemTensor/MemT-1.0-Nano", "vision": False, "size_bytes": 70300000000,
        "context": [], "quality": True, "quality_max_tokens": 16384, "license_class": "free",
        "vllm_args": ["--max-model-len", "32768", "--trust-remote-code", "--gpu-memory-utilization", "0.75",
                      "--max-num-seqs", "4", "--model-impl", "transformers"],
        "notes": NOTE}]
ids = {e["id"] for e in q["entries"]}
q["entries"] += [e for e in new if e["id"] not in ids]
t = P + ".tmp"; json.dump(q, open(t, "w"), indent=1, ensure_ascii=False); os.replace(t, P)
print("queue entries:", len(q["entries"]))
