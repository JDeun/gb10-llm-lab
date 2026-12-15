"""Read the fields that decide how a model behaves on one GB10, from a GGUF header over HTTP.

Three numbers decide it, and the HF API exposes none of the last two: total parameters say whether
the weights fit in 121.6 GiB, active parameters dominate decode speed on a 273 GB/s bus, and the
head_count/head_count_kv ratio sets how much KV cache a 128k context costs, hence how many requests
can be in flight at once.

They all live in the GGUF key-value header at the front of the file, so a range request for the
first few MB is enough -- the weights, which are the whole point of not downloading, come after.
The parser stops as soon as it has what it needs, and skips array values (the tokenizer vocabulary
is the big one) by walking them rather than materializing them.
"""
from __future__ import annotations

import json
import struct
import sys
import urllib.request

# GGUF value type ids -> struct format for the fixed-width ones
FIXED = {0: "<B", 1: "<b", 2: "<H", 3: "<h", 4: "<I", 5: "<i", 6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}
STRING, ARRAY = 8, 9
WANT_SUFFIX = ("expert_count", "expert_used_count", "block_count", "embedding_length",
               "attention.head_count", "attention.head_count_kv", "feed_forward_length",
               "expert_feed_forward_length", "vocab_size", "context_length")


class Reader:
    """Byte stream over an HTTP object, fetched in windows so the tail is never pulled."""

    def __init__(self, url: str, window: int = 1 << 20, cap: int = 64 << 20):
        self.url, self.window, self.cap = url, window, cap
        self.buf, self.base, self.pos = b"", 0, 0

    def _fetch(self, upto: int) -> None:
        while self.base + len(self.buf) < upto:
            start = self.base + len(self.buf)
            if start >= self.cap:
                raise EOFError("header exceeded cap")
            req = urllib.request.Request(self.url, headers={"Range": f"bytes={start}-{start + self.window - 1}"})
            with urllib.request.urlopen(req, timeout=60) as fh:
                chunk = fh.read()
            if not chunk:
                raise EOFError("short read")
            self.buf += chunk

    def take(self, n: int) -> bytes:
        self._fetch(self.pos + n)
        out = self.buf[self.pos - self.base:self.pos - self.base + n]
        self.pos += n
        if self.pos - self.base > 8 << 20:      # drop what is already parsed
            self.buf = self.buf[self.pos - self.base:]
            self.base = self.pos
        return out

    def u32(self) -> int:
        return struct.unpack("<I", self.take(4))[0]

    def u64(self) -> int:
        return struct.unpack("<Q", self.take(8))[0]

    def string(self) -> str:
        return self.take(self.u64()).decode("utf-8", "replace")

    def value(self, t: int):
        if t in FIXED:
            fmt = FIXED[t]
            return struct.unpack(fmt, self.take(struct.calcsize(fmt)))[0]
        if t == STRING:
            return self.string()
        if t == ARRAY:
            et, n = self.u32(), self.u64()
            if et == STRING:
                for _ in range(n):
                    self.take(self.u64())       # walk past, never build the list
            elif et == ARRAY:
                raise ValueError("nested array")
            else:
                self.take(struct.calcsize(FIXED[et]) * n)
            return f"<array:{n}>"
        raise ValueError(f"unknown value type {t}")


def read_tensors(r: "Reader", n: int) -> dict:
    """Split the tensor index into the buckets that decide how many bytes a token actually reads.

    Three buckets, because "parameter" and "parameter read per token" are not the same thing:

      expert  -- routed experts (llama.cpp names them ffn_*_exps). Only expert_used_count of
                 expert_count are read per token, so these are scaled by that ratio.
      gather  -- embedding lookup tables. A token reads one row, not the tensor, so counting them
                 as active is simply wrong. per_layer_token_embd is the one that matters here: in
                 Qwen4-35B-A3B it is 20.5B parameters sitting alone in shard 2, and counting it
                 made the computed active count 24.4B against the 3B the model's own name states.
      dense   -- everything else: attention, norms, shared experts, and the LM head, all read whole.

    token_embd is the awkward case. When output.weight is absent the embedding is tied and doubles
    as the LM head, which IS a full matmul, so it counts as dense; when output.weight is present
    token_embd is a lookup and nothing more. The caller resolves this after seeing every tensor.
    """
    out = {"expert": 0, "dense": 0, "gather": 0, "token_embd": 0, "has_output": False}
    for _ in range(n):
        name = r.string()
        dims = [r.u64() for _ in range(r.u32())]
        r.u32()                                 # ggml type
        r.u64()                                 # offset
        count = 1
        for d in dims:
            count *= d
        if name == "output.weight":
            out["has_output"] = True
            out["dense"] += count
        elif name == "token_embd.weight":
            out["token_embd"] += count
        elif "_exps" in name:
            out["expert"] += count
        elif "token_embd" in name:              # per_layer_token_embd and friends: pure lookup
            out["gather"] += count
        else:
            out["dense"] += count
    return out


def read_header(url: str, tensors: bool = True) -> dict:
    r = Reader(url)
    if r.take(4) != b"GGUF":
        raise ValueError("not a GGUF file")
    r.u32()                                     # format version
    n_tensors = r.u64()
    out = {}
    for _ in range(r.u64()):
        key = r.string()
        val = r.value(r.u32())
        if key.endswith(WANT_SUFFIX) or key == "general.architecture" or key.startswith("split."):
            out[key] = val
    if tensors:
        for k, v in read_tensors(r, n_tensors).items():
            out["_" + k] = (out.get("_" + k) or 0) + v if k != "has_output" else (out.get("_has_output") or v)
    return out


if __name__ == "__main__":
    print(json.dumps(read_header(sys.argv[1]), ensure_ascii=False, indent=1))
