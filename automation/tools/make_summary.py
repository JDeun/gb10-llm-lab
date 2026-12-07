"""Regenerate results/SUMMARY.md from the exported result bundles.

The table said "자동 생성" for weeks while no generator was ever committed, so it stopped at
2026-11-16 with 28 of 155 bundles in it -- and docs/reference/gb10-llm-model-engine-measurements.md
in the company GitLab points readers straight at it. Every column here was derived by reproducing
the 2026-11-16 numbers from the bundles, not guessed:

  단일 tok/s        median over throughput-1..3 of each step's own median. Engine-reported decode
                    when every throughput step reports it, else end-to-end. (ikllama-qwen36 66.7 is
                    the decode median, not the 65.6 e2e one; vllm-qwen36-nvfp4 114.5 is the e2e one,
                    because that engine reports no decode rate.)
  4동시 합계        concurrency4-summary.json aggregate_completion_tokens_per_s.
  3/3 통과한 최대   largest median prompt_tokens among context-* steps that graded every request
                    correct, in thousands (164204 -> 164K).
  이미지            the vision check runs outside this harness, so it exists only as a line in a
                    bundle's own README.md -- 2 of 155 bundles have one, in two different shapes.
                    "-" means not checked, not failed. The number comes from the README's
                    vision-check.json line, not its prose line: the prose is worded two different
                    ways across bundles and only 2 carry it, while the JSON line is uniform.

Usage: python3 automation/tools/make_summary.py [--check]
  --check exits non-zero when the file on disk differs, for use in CI.
"""
import argparse
import json
import re
import statistics
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[2] / "results"
OUT = RESULTS / "SUMMARY.md"
DATED = re.compile(r"^\d{4}-\d{2}-\d{2}-")
VISION_JSON = re.compile(r"vision-check\.json[^\n]*?\"cases\"\s*:\s*(\d+)[^\n]*?\"passed\"\s*:\s*(\d+)")
# two older bundles report the check only in prose, worded two different ways
VISION_PROSE = re.compile(r"이미지[^\n]*?(\d+)\s*/\s*(\d+)")

HEADER = """# 결과 요약표 (자동 생성)

`python3 automation/tools/make_summary.py` 가 각 결과 폴더의 `runs/` 에서 계산합니다. 손으로 고치지 마십시오 -- 다음 생성에서 지워집니다.

단일 속도는 엔진이 decode 속도를 주면 그 값, 아니면 요청 전체 기준(e2e)입니다. 이미지 검사는 이 하네스 밖에서 돌아 결과 폴더의 README 에만 남으므로 `-` 는 "검사 안 함"이지 "실패"가 아닙니다. 해석과 한계는 각 결과의 README 와 [automation.md](../docs/automation.md) 를 보십시오. 측정 전에 실패해 `runs/` 가 없는 항목은 표에 나오지 않습니다(2026-12-07 기준 155개 중 59개).

첫 열은 날짜까지 붙은 폴더 이름 그대로입니다. 같은 항목을 여러 날 다시 잰 것이 8건 있어 (`nariq-qwen38-27b-*`, `sweep-strata-qwen38fn-iq3s-dflash2`) 날짜를 떼면 구분되지 않습니다.

| 결과 폴더 | 엔진 | sanity 512 (2048) | 단일 tok/s (중앙값) | 4동시 합계 tok/s | 이미지 | 3/3 통과한 최대 입력 |
|---|---|---|---|---|---|---|"""


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def records(part: Path) -> list[dict]:
    f = part / "results.jsonl"
    if not f.exists():
        return []
    return [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]


def graded(summary: dict | None) -> str | None:
    """Passed out of *planned*, not out of graded. A request that was cut off or errored never
    reaches grading, so correctness_evaluated silently shrinks the denominator and a run that
    truncated 2 of 12 would read 10/10 -- the same hiding that made Qwen4's kmmlu unreadable."""
    if not summary or not summary.get("planned_correctness_requests"):
        return None
    return f"{summary['correctness_passed']}/{summary['planned_correctness_requests']}"


def sanity(runs: Path) -> str:
    base = graded(load(runs / "sanity-512" / "summary.json"))
    if not base:
        return "-"
    extra = graded(load(runs / "sanity-2048" / "summary.json"))
    return f"{base} ({extra}@2048)" if extra else base


def single_rate(runs: Path) -> str:
    decode, e2e = [], []
    for part in sorted(runs.glob("throughput-*")):
        metrics = (load(part / "summary.json") or {}).get("metrics", {})
        if metrics.get("engine_reported_decode_tokens_per_s", {}).get("n"):
            decode.append(metrics["engine_reported_decode_tokens_per_s"]["median"])
        if metrics.get("end_to_end_completion_tokens_per_s", {}).get("n"):
            e2e.append(metrics["end_to_end_completion_tokens_per_s"]["median"])
    # the engine's own decode rate excludes prefill, so mixing it with e2e across steps would
    # average two different quantities: take it only when every throughput step reported one
    chosen = decode if decode and len(decode) == len(e2e) else e2e
    return f"{statistics.median(chosen):.1f}" if chosen else "-"


def max_context(runs: Path) -> str:
    best = 0
    for part in sorted(runs.glob("context-*")):
        summary = load(part / "summary.json") or {}
        passed, total = summary.get("correctness_passed"), summary.get("correctness_evaluated")
        if not total or passed != total:
            continue
        tokens = [r["usage"]["prompt_tokens"] for r in records(part)
                  if (r.get("usage") or {}).get("prompt_tokens")]
        if tokens:
            best = max(best, statistics.median(tokens))
    return f"{round(best / 1000)}K" if best else "-"


def image(bundle: Path) -> str:
    readme = bundle / "README.md"
    if not readme.exists():
        return "-"
    text = readme.read_text(encoding="utf-8", errors="ignore")
    hit = VISION_JSON.search(text)
    if hit:
        return f"{hit.group(2)}/{hit.group(1)}"
    hit = VISION_PROSE.search(text)
    return f"{hit.group(1)}/{hit.group(2)}" if hit else "-"


def row(bundle: Path) -> str | None:
    runs = bundle / "runs"
    if not runs.is_dir() or not any(runs.iterdir()):
        return None
    engine = ((load(bundle / "manifest.json") or {}).get("engine") or {}).get("name") or "-"
    conc = (load(bundle / "concurrency4-summary.json") or {}).get("aggregate_completion_tokens_per_s")
    return (f"| `{bundle.name}` | {engine} | {sanity(runs)} | {single_rate(runs)} | "
            f"{round(conc) if conc else '-'} | {image(bundle)} | {max_context(runs)} |")


def build() -> tuple[str, int]:
    rows = [r for r in (row(b) for b in sorted(RESULTS.iterdir()) if b.is_dir() and DATED.match(b.name)) if r]
    return HEADER + "\n" + "\n".join(rows) + "\n", len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="exit 1 if SUMMARY.md is out of date")
    args = parser.parse_args()
    text, count = build()
    if args.check:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            sys.exit(f"{OUT} is out of date: re-run {Path(__file__).name}")
        print(f"{OUT.name} up to date ({count} rows)")
        return
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT} ({count} rows)")


if __name__ == "__main__":
    main()
