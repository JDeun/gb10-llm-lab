"""Assemble one JSON the site reads, so the pages hold no measurement logic of their own.

Every number here already exists somewhere in this repo -- speed and quality come from the same
functions that build RECOMMENDATION.md, structure from the architecture cache, head-to-head from
the league. Recomputing any of it in JavaScript would let the site drift from the tables, and then
two published numbers would disagree with no way to tell which is right.

What this does add is the join: a bundle knows its model repository, the repository knows its
architecture and its licence, and only joined do they answer "which model suits which role".
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from recommend import bundle_metrics, usable_bundles  # noqa: E402

ARCH = ROOT / "automation" / "data" / "architecture-cache.json"
LICENSE = ROOT / "automation" / "tools" / "license-data.json"
LEAGUE = ROOT / "results" / "_shared" / "league.json"
OUT = ROOT / "docs" / "data" / "site.json"

# Licence classes drive a status colour on the site, so the mapping is explicit rather than
# inferred from the SPDX string at render time: a model that cannot be shipped must never be
# able to look merely "unknown" because a new identifier appeared.
FREE = {"apache-2.0", "mit", "bsd-3-clause", "cc-by-4.0", "llama3.1", "gemma"}
BLOCKED = {"exaone"}


def licence_class(raw: str | None, repo: str) -> str:
    if raw and any(tok in raw.lower() for tok in BLOCKED):
        return "blocked"
    if "EXAONE" in repo:
        return "blocked"
    if not raw:
        return "unknown"
    return "free" if raw.lower() in FREE else "conditional"


# A chart cannot carry sixteen colours -- the validated palette guarantees three on a scatter --
# so the family travels as a word, not a hue. Order matters: the first match wins, and the longer
# names come first so "gpt-oss" is not swallowed by a shorter token.
FAMILIES = [
    ("gpt-oss", "GPT-OSS"), ("deepseek", "DeepSeek"), ("nemotron", "Nemotron"),
    ("hyperclova", "HyperCLOVA"), ("minicpm", "MiniCPM"), ("granite", "Granite"),
    ("exaone", "EXAONE"), ("mistral", "Mistral"), ("inkling", "Inkling"),
    ("bonsai", "Bonsai"), ("ornith", "Ornith"), ("kanana", "Kanana"),
    ("falcon", "Falcon"), ("qwen", "Qwen"), ("gemma", "Gemma"), ("llama", "Llama"),
    ("solar", "Solar"), ("raon", "Raon"), ("mimo", "MiMo"), ("muse", "Muse"),
    ("seed", "Seed"), ("midm", "Mi:dm"), ("glm", "GLM"), ("phi", "Phi"),
    ("ling", "Ling"), ("yi", "Yi"),
]


def family_of(repo: str, label: str) -> str | None:
    name = (repo.split("/")[-1] if repo else label).lower()
    for token, pretty in FAMILIES:
        if token in name:
            return pretty
    return None


def engine_of(manifest: dict, name: str) -> str | None:
    """Prefer what the bundle recorded; the folder name is a guess that can invent an engine.

    Parsing the name alone turned a pilot run called "stage0-1-pilot" into an engine named
    "stage0" and put it on a chart beside real ones.
    """
    recorded = ((manifest.get("engine") or {}).get("name") or "").strip()
    if recorded:
        return recorded.lower()
    head = name.split("-")[0]
    guess = name.split("-")[1] if head in ("quality", "sweep", "confirm", "issue14") else head
    return guess if guess and not guess.startswith("stage") else None


def main() -> int:
    arch = json.loads(ARCH.read_text(encoding="utf-8")) if ARCH.exists() else {}
    lic_rows = json.loads(LICENSE.read_text(encoding="utf-8")) if LICENSE.exists() else []
    lic = {r["repo"]: r.get("license") for r in lic_rows if isinstance(r, dict) and r.get("repo")}

    models = []
    for bundle in usable_bundles():
        m = bundle_metrics(bundle)
        try:
            man = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            man = {}
        mod = man.get("model") or {}
        repo = mod.get("repository") or ""
        info = arch.get(repo) or {}
        models.append({
            "bundle": bundle.name, "label": m["name"], "engine": engine_of(man, m["name"]),
            "repo": repo,
            "speed": m["single"], "aggregate": m["aggregate"], "quality": m["quality"],
            "quality_sets": m["quality_sets"], "longest": m["longest"],
            "family": family_of(repo, m["name"]),
            "arch": info.get("arch"), "total_params": info.get("total_params"),
            "active_params": info.get("active_params"),
            "experts": (f"{info['expert_used']}/{info['expert_count']}"
                        if info.get("expert_count") else None),
            "licence": licence_class(lic.get(repo), repo),
        })

    # The speed/size relationship is reciprocal, not linear, so rank correlation is the honest
    # summary; Pearson on the raw values would understate it and invite a straight-line reading.
    def spearman(pairs: list[tuple[float, float]]) -> float | None:
        if len(pairs) < 4:
            return None
        def ranks(vals: list[float]) -> list[float]:
            order = sorted(range(len(vals)), key=lambda i: vals[i])
            out = [0.0] * len(vals)
            i = 0
            while i < len(order):
                j = i
                while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
                    j += 1
                avg = (i + j) / 2 + 1
                for k in range(i, j + 1):
                    out[order[k]] = avg
                i = j + 1
            return out
        rx, ry = ranks([p[0] for p in pairs]), ranks([p[1] for p in pairs])
        n = len(pairs)
        mx, my = sum(rx) / n, sum(ry) / n
        num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
        den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
        return round(num / den, 3) if den else None

    corr = {
        "active_vs_speed": spearman([(m["active_params"], m["speed"]) for m in models
                                     if m["active_params"] and m["speed"]]),
        "total_vs_speed": spearman([(m["total_params"], m["speed"]) for m in models
                                    if m["total_params"] and m["speed"]]),
    }

    league = json.loads(LEAGUE.read_text(encoding="utf-8")) if LEAGUE.exists() else {}
    # 리그 행에도 패밀리를 실어 둔다. 조합 이름만 보고 어느 계열인지 세는 것은 사람 몫이
    # 아니라 그림 몫이다.
    #
    # 묶음 -> 저장소로만 잇는다. 조합 이름에서 읽으면 엔진을 패밀리로 착각한다 --
    # llamacpp-raon1-mini 는 llama.cpp 로 돌린 Raon 이지 Llama 가 아니다.
    # 한 묶음에 서로 다른 계열이 섞여 있으면 고르지 않고 비운다.
    fam_by_bundle: dict[str, set[str | None]] = {}
    for m in models:
        fam_by_bundle.setdefault(m["bundle"], set()).add(m["family"])
    league_models = [
        dict(m, family=next(iter(fams)) if len(fams := fam_by_bundle.get(m.get("bundle"), set())) == 1
             else None)
        for m in league.get("models", [])
    ]
    payload = {
        "models": models,
        "corr": corr,
        "league": {"models": league_models, "cells": league.get("cells", []),
                   "pairs_played": league.get("pairs_played"),
                   "pairs_possible": league.get("pairs_possible")},
        "counts": {
            "bundles": len(models),
            "with_quality": sum(1 for m in models if m["quality"] is not None),
            "with_speed": sum(1 for m in models if m["speed"] is not None),
            "repos": len({m["repo"] for m in models if m["repo"]}),
            "judgments": sum(c.get("n", 0) for c in league.get("cells", [])),
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    c = payload["counts"]
    print(f"wrote {OUT.relative_to(ROOT)} — 묶음 {c['bundles']} (품질 {c['with_quality']}, "
          f"속도 {c['with_speed']}) · 저장소 {c['repos']} · 판정 {c['judgments']} · "
          f"상관 활성 {corr['active_vs_speed']} / 총 {corr['total_vs_speed']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
