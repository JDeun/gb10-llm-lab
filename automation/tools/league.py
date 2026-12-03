#!/usr/bin/env python3
"""Aggregate every pairwise judgment into a league table.

Reads results/_shared/judgments/*.json (each file is one ordered pair) and builds
a symmetric comparison matrix, then fits Bradley-Terry strengths so that models
judged against different opponents stay comparable.

Writes results/LEAGUE.md and results/_shared/league.json.
"""
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
JUDGMENTS = REPO / "results" / "_shared" / "judgments"


def short_label(bundle: str) -> str:
    """Drop the leading date and the redundant 'quality-' / 'sweep-' prefixes."""
    name = bundle
    parts = name.split("-")
    if len(parts) > 3 and parts[0].isdigit():
        name = "-".join(parts[3:])
    for prefix in ("quality-", "sweep-", "issue14-", "confirm-"):
        if name.startswith(prefix):
            name = name[len(prefix):]
    return name or bundle


def load_pairs(judgments_dir: Path) -> list[dict]:
    """One record per judgment file, with ties already split in half."""
    pairs = []
    for path in sorted(judgments_dir.glob("*.json")):
        try:
            data = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError) as exc:
            print(f"skipping unreadable {path.name}: {exc}")
            continue
        summary = data.get("summary") or {}
        total = summary.get("judgments", 0)
        if not total:
            continue
        pairs.append({
            "a": data["candidate"],
            "b": data["reference"],
            "a_wins": summary.get("win", 0) + summary.get("tie", 0) / 2,
            "n": total,
            "consistent": summary.get("position_consistent_items", 0),
            "items": summary.get("items", 0),
        })
    return pairs


def build_matrix(pairs: list[dict]) -> tuple[list[str], dict, dict]:
    """wins[(i, j)] = credited wins of i over j; games[(i, j)] = comparisons."""
    wins: dict[tuple[str, str], float] = defaultdict(float)
    games: dict[tuple[str, str], float] = defaultdict(float)
    models: set[str] = set()
    for p in pairs:
        a, b, n = p["a"], p["b"], p["n"]
        models.update((a, b))
        wins[(a, b)] += p["a_wins"]
        wins[(b, a)] += n - p["a_wins"]
        games[(a, b)] += n
        games[(b, a)] += n
    return sorted(models), wins, games


def bradley_terry(models: list[str], wins: dict, games: dict,
                  iterations: int = 500, tol: float = 1e-10) -> dict[str, float]:
    """Minorization-maximization fit. Returns strengths normalised to mean 1."""
    strength = {m: 1.0 for m in models}
    total_wins = {m: sum(wins[(m, o)] for o in models if o != m) for m in models}
    for _ in range(iterations):
        updated = {}
        for m in models:
            denom = 0.0
            for o in models:
                if o == m or not games[(m, o)]:
                    continue
                denom += games[(m, o)] / (strength[m] + strength[o])
            # A model with no wins (or no games) keeps its previous strength:
            # Bradley-Terry is undefined for it and 0 would poison the others.
            updated[m] = total_wins[m] / denom if denom and total_wins[m] else strength[m]
        scale = sum(updated.values()) / len(updated)
        updated = {m: v / scale for m, v in updated.items()}
        delta = max(abs(updated[m] - strength[m]) for m in models)
        strength = updated
        if delta < tol:
            break
    return strength


def connected_groups(models: list[str], games: dict) -> list[set[str]]:
    """Bradley-Terry only ranks within a connected component of the graph."""
    seen: set[str] = set()
    groups = []
    for start in models:
        if start in seen:
            continue
        stack, group = [start], set()
        while stack:
            node = stack.pop()
            if node in group:
                continue
            group.add(node)
            stack.extend(o for o in models if o != node and games[(node, o)] and o not in group)
        seen |= group
        groups.append(group)
    return groups


def render(models: list[str], wins: dict, games: dict, strength: dict,
           groups: list[set[str]]) -> str:
    order = sorted(models, key=lambda m: -strength[m])
    lines = ["# 정성 평가 리그전", ""]
    lines.append("Codex가 한국어 자유 답변 12문항을 A/B 위치를 바꿔가며 비교한 결과입니다.")
    lines.append("무승부는 0.5승으로 셉니다. **공식 벤치마크 점수가 아닙니다.**")
    lines.append("")

    if len(groups) > 1:
        lines.append(f"> 주의: 대진 그래프가 {len(groups)}개 그룹으로 끊겨 있습니다. "
                     "서로 맞붙은 적 없는 그룹 사이의 순위는 비교할 수 없습니다.")
        lines.append("")

    lines.append("## 순위 (Bradley-Terry)")
    lines.append("")
    lines.append("| # | 조합 | BT 강도 | 총 판정 | 상대 수 |")
    lines.append("|---|---|---|---|---|")
    for rank, m in enumerate(order, 1):
        played = sum(1 for o in models if o != m and games[(m, o)])
        total = sum(games[(m, o)] for o in models if o != m)
        lines.append(f"| {rank} | {short_label(m)} | {strength[m]:.2f} | {int(total)} | {played} |")
    lines.append("")

    lines.append("## 상대 전적 (행이 열에게 거둔 승률)")
    lines.append("")
    header = "| | " + " | ".join(short_label(m)[:18] for m in order) + " |"
    lines.append(header)
    lines.append("|" + "---|" * (len(order) + 1))
    for row in order:
        cells = []
        for col in order:
            if row == col:
                cells.append("·")
            elif games[(row, col)]:
                cells.append(f"{wins[(row, col)] / games[(row, col)]:.2f}")
            else:
                cells.append("")
        lines.append(f"| **{short_label(row)[:18]}** | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("빈 칸은 아직 맞붙지 않은 대진입니다.")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--judgments", type=Path, default=JUDGMENTS)
    parser.add_argument("--only", type=Path,
                        help="a league-finalists.json: rank only those bundles, so models with "
                             "11 opponents are not tabled next to carry-overs with 1")
    parser.add_argument("--out-md", type=Path, default=REPO / "results" / "LEAGUE.md")
    parser.add_argument("--out-json", type=Path, default=REPO / "results" / "_shared" / "league.json")
    args = parser.parse_args()

    pairs = load_pairs(args.judgments)
    if not pairs:
        raise SystemExit(f"no judgment files found in {args.judgments}")
    if args.only:
        keep = {e["bundle"] for e in json.loads(args.only.read_text())["finalists"]}
        pairs = [p for p in pairs if p["a"] in keep and p["b"] in keep]
        if not pairs:
            raise SystemExit(f"no judgments among the bundles listed in {args.only}")
    models, wins, games = build_matrix(pairs)
    strength = bradley_terry(models, wins, games)
    groups = connected_groups(models, games)

    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.write_text(render(models, wins, games, strength, groups))

    payload = {
        "models": [
            {
                "bundle": m,
                "label": short_label(m),
                "strength": round(strength[m], 4),
                "judgments": int(sum(games[(m, o)] for o in models if o != m)),
                "opponents": sum(1 for o in models if o != m and games[(m, o)]),
            }
            for m in sorted(models, key=lambda x: -strength[x])
        ],
        "cells": [
            {
                "row": a,
                "col": b,
                "win_rate": round(wins[(a, b)] / games[(a, b)], 4),
                "n": int(games[(a, b)]),
            }
            for a in models for b in models
            if a != b and games[(a, b)]
        ],
        "pairs_played": len([1 for a in models for b in models if a < b and games[(a, b)]]),
        "pairs_possible": len(models) * (len(models) - 1) // 2,
        "groups": len(groups),
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2))

    print(f"models {len(models)} · pairs {payload['pairs_played']}/{payload['pairs_possible']} "
          f"· groups {len(groups)}")
    print(f"wrote {args.out_md} and {args.out_json}")


if __name__ == "__main__":
    main()
