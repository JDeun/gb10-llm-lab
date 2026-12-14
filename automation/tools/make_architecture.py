"""Build the architecture table, and test whether it predicts anything.

The second half is the point. A table was once rejected for not saying what decision it
served, so adding an architecture column and stopping there would earn the same answer. A grouping
is only worth having if it predicts behaviour, so this joins the classification to the decode rates
already measured and asks a falsifiable question:

    does active parameter count explain decode speed better than total size does?

If it does, the axis is justified and role assignment can lean on it. If it does not, that is the
more interesting result -- it would mean our harness is not measuring the thing the axis describes,
and the finding belongs in the open benchmark-design issue rather than in a recommendation.

Spearman rank correlation is used rather than Pearson because the relationship is expected to be
reciprocal (speed falls as bytes-per-token rises), not straight, and rank correlation does not care.
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_summary import load, single_rate  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
CACHE = Path(__file__).resolve().parent.parent / "data" / "architecture-cache.json"
OUT = ROOT / "results" / "ARCHITECTURE.md"


def spearman(xs: list[float], ys: list[float]) -> float | None:
    """Rank correlation, with ties averaged. None when there is not enough spread to mean anything."""
    n = len(xs)
    if n < 5:
        return None

    def ranks(vs: list[float]) -> list[float]:
        order = sorted(range(n), key=lambda i: vs[i])
        out = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vs[order[j + 1]] == vs[order[i]]:
                j += 1
            shared = (i + j) / 2 + 1
            for k in range(i, j + 1):
                out[order[k]] = shared
            i = j + 1
        return out

    rx, ry = ranks(xs), ranks(ys)
    mx, my = statistics.fmean(rx), statistics.fmean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else None


def decode_only(runs: Path) -> float | None:
    """The engine's own decode rate, or nothing.

    make_summary falls back to end-to-end throughput when an engine reports no decode rate, which is
    right for a human-readable table and wrong here: end-to-end folds in prefill, and prefill scales
    with total weights rather than active ones, so mixing the two would blur the very distinction
    being tested.
    """
    rates = []
    for part in sorted(runs.glob("throughput-*")):
        metrics = (load(part / "summary.json") or {}).get("metrics", {})
        node = metrics.get("engine_reported_decode_tokens_per_s") or {}
        if node.get("n"):
            rates.append(node["median"])
    return statistics.median(rates) if rates else None


def gather() -> list[dict]:
    cache = json.loads(CACHE.read_text(encoding="utf-8"))
    rows = []
    for man in sorted((ROOT / "results").glob("*/manifest.json")):
        bundle = man.parent
        try:
            mod = (json.loads(man.read_text(encoding="utf-8")).get("model") or {})
        except ValueError:
            continue
        info = cache.get(mod.get("repository") or "")
        if not info or "error" in info or not info.get("total_params"):
            continue
        rows.append({
            "bundle": bundle.name, "engine": bundle.name.split("-")[3] if len(bundle.name.split("-")) > 3 else "-",
            "repo": mod["repository"], **info,
            "decode": decode_only(bundle / "runs"), "listed": single_rate(bundle / "runs"),
        })
    return rows


def fmt_b(v) -> str:
    return "-" if not v else (f"{v / 1e9:.0f}B" if v < 1e12 else f"{v / 1e12:.2f}T")


def build() -> str:
    rows = gather()
    by_repo: dict[str, dict] = {}
    for r in rows:
        keep = by_repo.setdefault(r["repo"], {**r, "rates": []})
        if r["decode"]:
            keep["rates"].append(r["decode"])

    lines = ["# 구조 분류 (자동 생성)", "",
             "`python3 automation/tools/make_architecture.py` 가 만듭니다. 손으로 고치지 마십시오.", "",
             "모델을 크기만으로 줄 세우면 실제 거동이 안 보입니다. 거동을 가르는 축은 셋이고, 서로 독립입니다.", "",
             "| 축 | 무엇을 정하나 |", "|---|---|",
             "| 총 파라미터 | 121.6 GiB 에 들어가는가. **MoE 라고 줄지 않습니다** — 전문가 전부가 상주합니다 |",
             "| 활성 파라미터 | 디코드 속도. 273 GB/s 대역폭이 지배합니다 |",
             "| head / head_kv | 토큰당 KV 비용 → 128k 에서 몇 개를 동시에 무는가 |", "",
             "`출처` 가 `config.json` 인 행은 텐서 색인이 없어 **활성 파라미터를 비워 둡니다** — 추정값을 "
             "측정값 자리에 넣지 않기 위해서입니다.", "",
             "| 모델 | 구조 | 총 | 활성 | 활성비 | 전문가 | head/kv | 디코드 tok/s (중앙값) | 출처 |",
             "|---|---|---|---|---|---|---|---|---|"]

    for repo, r in sorted(by_repo.items(), key=lambda kv: -(kv[1].get("active_params") or 0)):
        act = r.get("active_params")
        frac = f"{act / r['total_params'] * 100:.0f}%" if act and r.get("total_params") else "-"
        exp = f"{r['expert_used']}/{r['expert_count']}" if r.get("expert_count") else "dense"
        kv = r.get("heads_kv")
        if isinstance(kv, str) and kv.startswith("<array"):
            gqa = "레이어별 가변"          # hybrid attention: head_count_kv differs per block
        elif r.get("heads") and kv:
            gqa = f"{r['heads']}/{kv}"
        else:
            gqa = "-"
        rate = f"{statistics.median(r['rates']):.1f}" if r["rates"] else "-"
        lines.append(f"| `{repo}` | {r.get('arch') or '-'} | {fmt_b(r.get('total_params'))} | {fmt_b(act)} "
                     f"| {frac} | {exp} | {gqa} | {rate} | {r.get('source', '-')} |")

    import re
    checks = []
    for repo, r in by_repo.items():
        m = re.search(r"A(\d+(?:\.\d+)?)B", repo)
        if m and r.get("active_params"):
            claim = float(m.group(1)) * 1e9
            checks.append((repo, r["active_params"], claim, (r["active_params"] - claim) / claim * 100))
    if checks:
        lines += ["", "## 계산이 맞는지 — 벤더 표기와 대조", "",
                  "활성 파라미터는 텐서 색인에서 계산한 값이라 검산이 필요합니다. 모델 이름에 활성 "
                  "파라미터를 명시한 제조사가 있어(`A4B`, `A52B` 같은 표기) 독립적인 정답지로 씁니다.", "",
                  "| 모델 | 계산 | 벤더 표기 | 오차 |", "|---|---|---|---|"]
        for repo, got, claim, err in sorted(checks, key=lambda c: -abs(c[3])):
            lines.append(f"| `{repo}` | {got / 1e9:.1f}B | {claim / 1e9:.0f}B | {err:+.1f}% |")
        lines += ["", f"최대 오차 {max(abs(c[3]) for c in checks):.1f}%. 양자화된 GGUF 라 제조사가 센 "
                  "기준과 완전히 같을 수 없고, 이 정도면 계산이 맞다고 봅니다.", "",
                  "> 이 대조가 실제로 오류를 하나 잡았습니다. 처음 계산에서 Qwen4-35B-A3B 가 "
                  "**+713%** 로 어긋났는데, 원인은 `per_layer_token_embd` 였습니다 — 토큰마다 한 행만 "
                  "읽는 조회 테이블(20.5B)을 행렬곱 가중치로 세고 있었습니다. 지금은 gather 버킷으로 "
                  "분리합니다."]

    paired = [r for r in by_repo.values() if r["rates"] and r.get("active_params")]
    xs_t = [r["total_params"] for r in paired]
    xs_a = [r["active_params"] for r in paired]
    ys = [statistics.median(r["rates"]) for r in paired]
    rt, ra = spearman(xs_t, ys), spearman(xs_a, ys)

    lines += ["", "## 이 분류가 실제로 예측하는가", "",
              f"디코드 속도를 **엔진이 직접 보고한 값으로만** 짝지었습니다 (모델 {len(paired)}개). "
              "end-to-end 값은 prefill 을 포함하는데 prefill 은 총 가중치를 따라가므로, 섞으면 지금 "
              "가리려는 구분이 바로 뭉개집니다.", ""]
    if rt is None or ra is None:
        lines.append(f"짝지어진 모델이 {len(paired)}개뿐이라 상관을 내지 않았습니다 — 최소 5개가 필요합니다.")
    else:
        lines += ["| 예측 변수 | Spearman 순위상관 (속도와) |", "|---|---|",
                  f"| 총 파라미터 | {rt:+.2f} |", f"| **활성 파라미터** | **{ra:+.2f}** |", "",
                  f"둘 다 음수여야 정상입니다 — 클수록 느려야 하니까요. "
                  f"{'활성 파라미터가 총 크기보다 속도를 잘 설명합니다.' if abs(ra) > abs(rt) + 0.05 else ''}"
                  f"{'총 크기가 오히려 더 잘 설명합니다 — 분류가 예측하지 못합니다.' if abs(rt) > abs(ra) + 0.05 else ''}"
                  f"{'둘이 비슷합니다(차이 0.05 이하). 지금 표본으로는 두 축을 구분하지 못합니다.' if abs(abs(ra) - abs(rt)) <= 0.05 else ''}"]
        lines += ["", f"**표본은 {len(paired)}개입니다.** 방향은 반복해서 같게 나오지만 이 크기로 "
                  "\"확정\" 이라고 읽으면 안 됩니다. 두 예측 변수가 서로 상관돼 있기도 합니다 — 큰 "
                  "모델이 대체로 활성 파라미터도 큽니다. 그래서 위 차이는 **시사적이지 결정적이지 "
                  "않습니다.** 엔진이 디코드 속도를 보고하지 않는 조합이 많아 짝이 이만큼만 나왔고, "
                  "짝을 늘리는 것이 이 축을 확정하는 가장 싼 방법입니다."]
    lines += ["", "> 이 표는 **어느 모델이 어느 역할에 맞는가** 를 고르는 입력이지, 합격 판정이 아닙니다. "
              "합격 기준은 아직 없습니다 — "
              "벤치마크 구성이 정해지면 그 위에서 다시 잰다.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT}")
