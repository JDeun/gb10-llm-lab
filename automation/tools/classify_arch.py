"""Classify every measured model by the three things that decide how it behaves on one GB10.

Why this exists: the results so far are keyed on model x engine and ordered by file size, and size
alone cannot say which role a model suits. Decode speed is set by how many bytes a token
actually reads, not by how many the file holds, and on a sparse mixture-of-experts those two
numbers differ by an order of magnitude. A size-ordered table cannot show that. The axis asked for was architecture;
the label MoE-or-dense is only the visible part of it, so this records the mechanism instead:

  total parameters      -> does it fit in 121.6 GiB (MoE does NOT shrink this: every expert resides)
  active parameters     -> decode speed, which the 273 GB/s bus dominates
  head_count/kv ratio   -> KV cache per token, hence how many requests fit at 128k context

Each row carries the source it came from, because the three sources are not equally trustworthy and
a reader has to be able to tell a figure read out of a tensor index from one read off a config file.
No measurement is repeated and no weights are downloaded: GGUF facts come from the file's header via
range requests, safetensors facts from the repo's config.json.
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gguf_head import read_header  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
CACHE = Path(__file__).resolve().parent.parent / "data" / "architecture-cache.json"
API = "https://huggingface.co/api/models/"
RESOLVE = "https://huggingface.co/{repo}/resolve/main/{path}"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "gb10-llm-lab"})
    with urllib.request.urlopen(req, timeout=60) as fh:
        return json.load(fh)


def repo_files(repo: str) -> list[str]:
    try:
        tree = fetch_json(f"{API}{repo}/tree/main?recursive=1")
    except urllib.error.HTTPError:
        return []
    return [e["path"] for e in tree if e.get("type") == "file"]


def pick_shards(files: list[str], hint: str | None) -> list[str]:
    """Choose the GGUF file set the run actually used.

    The quantization field was written by hand and comes in three shapes -- a bare file name, a
    directory glob like "UD-Q4_K_XL/*", and None -- so each is narrowed in turn and the first shard
    set that survives wins. Split files are returned whole: part one's tensor index covers only its
    own tensors, so summing parameters from it alone undercounts the model.
    """
    ggufs = [f for f in files if f.endswith(".gguf") and "mmproj" not in f]
    if not ggufs:
        return []
    if hint:
        token = hint.split("/")[0].split()[0].strip("*")
        narrowed = [f for f in ggufs if token and token.lower() in f.lower()]
        if narrowed:
            ggufs = narrowed
    first = sorted(ggufs)[0]
    if "-00001-of-" in first:
        stem = first.split("-00001-of-")[0]
        return sorted(f for f in ggufs if f.startswith(stem))
    return [first]


def from_gguf(repo: str, shards: list[str]) -> dict | None:
    buckets = {"expert": 0, "dense": 0, "gather": 0, "token_embd": 0}
    tied = True
    meta: dict = {}
    for path in shards:
        head = read_header(RESOLVE.format(repo=repo, path=path))
        for k in buckets:
            buckets[k] += head.pop("_" + k, 0) or 0
        if head.pop("_has_output", False):
            tied = False
        meta = {**head, **meta}
    arch = meta.get("general.architecture")
    if arch is None:
        return None
    g = lambda k: meta.get(f"{arch}.{k}")  # noqa: E731
    count, used = g("expert_count"), g("expert_used_count")
    # a tied embedding is also the LM head, so it is read in full once per token; an untied one is
    # only ever indexed, and counting it would inflate active parameters by the whole vocab table
    dense = buckets["dense"] + (buckets["token_embd"] if tied else 0)
    total = buckets["expert"] + buckets["dense"] + buckets["gather"] + buckets["token_embd"]
    active = dense + (buckets["expert"] * used / count if count and used else buckets["expert"])
    return {
        "arch": arch, "source": f"gguf header ({len(shards)} shard)",
        "total_params": total, "active_params": int(active),
        "expert_count": count, "expert_used": used, "tied_embedding": tied,
        "gather_params": buckets["gather"] + (0 if tied else buckets["token_embd"]),
        "heads": g("attention.head_count"), "heads_kv": g("attention.head_count_kv"),
        "blocks": g("block_count"), "ctx_max": g("context_length"),
    }


def from_config(repo: str) -> dict | None:
    try:
        cfg = fetch_json(RESOLVE.format(repo=repo, path="config.json"))
    except (urllib.error.HTTPError, urllib.error.URLError, ValueError):
        return None
    text = cfg.get("text_config") or cfg          # VLM repos nest the language model
    count = text.get("num_experts") or text.get("num_local_experts") or text.get("n_routed_experts")
    used = text.get("num_experts_per_tok") or text.get("num_experts_per_token")
    try:
        total = fetch_json(f"{API}{repo}?expand[]=safetensors").get("safetensors", {}).get("total")
    except (urllib.error.HTTPError, urllib.error.URLError):
        total = None
    return {
        "arch": text.get("model_type") or cfg.get("model_type"), "source": "config.json",
        "total_params": total,
        # config.json gives no tensor index, so the expert share cannot be measured here: the
        # active count is left out rather than guessed from hyper-parameters
        "active_params": None,
        "expert_count": count, "expert_used": used,
        "heads": text.get("num_attention_heads"), "heads_kv": text.get("num_key_value_heads"),
        "blocks": text.get("num_hidden_layers"), "ctx_max": text.get("max_position_embeddings"),
    }


def classify(repo: str, hint: str | None, cache: dict) -> dict | None:
    key = repo
    if key in cache:
        return cache[key]
    files = repo_files(repo)
    shards = pick_shards(files, hint)
    info = None
    if shards:
        try:
            info = from_gguf(repo, shards)
        except Exception as exc:                  # a malformed or unreachable header must not stop the sweep
            info = {"error": f"{type(exc).__name__}: {exc}"[:90]}
    if not info or "error" in info:
        fallback = from_config(repo)
        info = fallback or info or {"error": "no gguf and no config.json"}
    cache[key] = info
    return info


def main() -> None:
    models: dict[str, str | None] = {}
    for man in sorted((ROOT / "results").glob("*/manifest.json")):
        try:
            mod = (json.loads(man.read_text(encoding="utf-8")).get("model") or {})
        except ValueError:
            continue
        repo = mod.get("repository")
        if repo and "(" not in repo:              # feed labels like "repo (IQ3_S)" are not repo ids
            models.setdefault(repo, mod.get("quantization"))

    CACHE.parent.mkdir(parents=True, exist_ok=True)
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    for i, (repo, hint) in enumerate(sorted(models.items()), 1):
        info = classify(repo, hint, cache)
        mark = "ok " if info and "error" not in info else "err"
        print(f"[{i:>2}/{len(models)}] {mark} {repo}", flush=True)
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n분류 완료: {sum(1 for v in cache.values() if 'error' not in v)}/{len(cache)}")


if __name__ == "__main__":
    main()
