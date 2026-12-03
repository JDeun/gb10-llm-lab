import json, os, sys, copy
P = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/llm/queue.json")
q = json.load(open(P)); by = {e["id"]: e for e in q["entries"]}

# 1) Magnitude cannot load any Gemma 4 GGUF: both unsloth UD and Google's own QAT carry
#    blk.0.ffn_gate_inp.scale, a tensor it does not recognise. Park them with the reason.
for eid in ("magnitude-gemma4-26b-udq4kxl", "magnitude-gemma4-31b-qat-q4_0"):
    if eid in by:
        by[eid]["hold"] = ("Magnitude rejects every Gemma 4 GGUF tried (blk.0.ffn_gate_inp.scale), "
                           "including Google's official QAT build; waiting for Magnitude to add the tensor")

# 2) Raon final needs llama.cpp tensors we do not have (expected 736, got 731); only the preview
#    architecture is merged upstream (PR #32176).
for eid in ("llamacpp-raon1-mini-q4km", "quality-llamacpp-raon1-mini-q4km-nothink",
            "quality-llamacpp-raon1-mini-q4km-effort-medium"):
    if eid in by:
        by[eid]["hold"] = ("llama.cpp loads only the Raon preview architecture (PR #32176); the final "
                           "Raon-1-mini GGUF needs 736 tensors and our build reads 731")

# 3) The preview does run today and the vendor's own table reports it at 92.9 on Korean chat
#    (the final model is 92.7), so it is a usable stand-in until the final model is supported.
PREVIEW_NOTE = ["Raon-1 mini preview (KRAFTON, Apache 2.0): the architecture llama.cpp supports today.",
                "KRAFTON's table scores the preview 92.9 on their internal Korean chat benchmark, next to "
                "92.7 for the final model, so it stands in for the Korean-quality question.",
                "The final Raon-1-mini entries stay on hold until llama.cpp reads its tensor layout."]
base = {"engine": "llamacpp", "vision": False, "repository": "KRAFTON/Raon-1-mini-preview-gguf",
        "hf_include": ["raon-1-mini-preview-Q4_K_M.gguf"], "size_bytes": 19700000000,
        "quality": True, "quality_max_tokens": 16384, "license_class": "free",
        "llama_args": ["-c", "65536"]}
new = [
    {"id": "llamacpp-raon1-mini-preview-q4km", **base, "profile": "standard",
     "context": ["512", "2k", "8k", "32k", "60k"], "keep_for": ["llamacpp"],
     "notes": PREVIEW_NOTE + ["Default reasoning effort."]},
    {"id": "quality-llamacpp-raon1-mini-preview-nothink", **base, "profile": "quality", "context": [],
     "extra_body": {"reasoning_effort": "none"},
     "notes": PREVIEW_NOTE + ["Thinking off."]},
    {"id": "quality-llamacpp-raon1-mini-preview-effort-medium", **base, "profile": "quality", "context": [],
     "extra_body": {"reasoning_effort": "medium"},
     "notes": PREVIEW_NOTE + ["Middle effort: on Bonsai and Inkling the middle setting beat both extremes."]},
]
q["entries"] += [e for e in new if e["id"] not in by]
t = P + ".tmp"; json.dump(q, open(t, "w"), indent=1, ensure_ascii=False); os.replace(t, P)
print("hold:", [e["id"] for e in q["entries"] if e.get("hold")])
print("entries:", len(q["entries"]))
