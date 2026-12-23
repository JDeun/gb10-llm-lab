"""형상 A 실행들을 한 표로 모으고, 동거 작업 점유와 처리량의 관계를 계산한다.

이 박스에는 측정과 무관한 학습 작업이 상주하고, 그 작업은 건드리지 않는다. 단독 조건을 만들 수
없으므로 실험이 아니라 통계로 다룬다: 같은 설정을 여러 번 돌려 분포를 내고, 실행마다 기록된
동거 프로세스의 메모리 점유와 처리량이 함께 움직이는지 본다.

상관은 원인을 증명하지 않는다. 다만 관계가 없다면 동거 작업은 용의선상에서 내려가고, 범인을
컴파일 경로나 전력 상태 쪽에서 다시 찾아야 한다 -- 그 구분이 이 도구의 목적이다.
"""
import json
import re
import statistics
import sys
from pathlib import Path

# 우리가 띄운 서버들. 이 이름으로 시작하지 않으면 남의 작업으로 센다.
OURS = ("VLLM", "llama-server", "ik_llama", "colibri", "magnitude", "inferssd", "strata", "nariq", "prism")


def is_foreign(name: str) -> bool:
    return not name.startswith(OURS)


def foreign_memory_mib(gpu: dict | None) -> int | None:
    """측정 중 남의 작업이 쥐고 있던 GPU 메모리 합. 계측이 없으면 None.

    프로세스 목록을 적기 전 판으로 돈 실행이 있다. 그 실행의 `gpu` 에는 클럭은 있고 목록만
    없는데, 이것을 0 으로 세면 "혼자 썼다"는 없는 사실이 만들어진다. 키가 없으면 None 이다.
    """
    if not gpu or "gpu_processes" not in gpu:
        return None
    total = 0
    for app in gpu.get("gpu_processes", []):
        if is_foreign(app.get("name", "")):
            try:
                total += int(float(app.get("memory_mib", 0)))
            except (TypeError, ValueError):
                pass
    return total


KV_TOKENS = re.compile(r"KV cache size: ([\d,]+) tokens")


def kv_cache_tokens(bundle: Path) -> int | None:
    """엔진이 기동 때 잡은 KV 캐시 크기.

    vLLM 은 이 값을 기동 시점의 여유 메모리에서 한 번 정하고, 그 뒤로 바꾸지 않는다. 그래서
    기동하는 그 순간 카드에 누가 있었느냐가 그 실행의 수명 내내 처리량을 결정한다 -- 측정 중의
    동거 여부보다 이 값이 먼저다.
    """
    path = bundle.parent / "shape-a-engine.json"
    if not path.exists():
        return None
    found = KV_TOKENS.findall(path.read_text(encoding="utf-8"))
    return int(found[-1].replace(",", "")) if found else None


def rows(bundles: list[Path]) -> list[dict]:
    out = []
    for path in sorted(bundles):
        summary = json.loads(path.read_text(encoding="utf-8"))
        for run in summary.get("runs", []):
            gpu = run.get("gpu")
            out.append({
                "run": path.parent.name,
                "sessions": run.get("sessions"),
                "calls_per_hour": (run.get("steady_state") or {}).get("calls_per_hour"),
                "output_tokens_per_s": run.get("output_tokens_per_s"),
                "latency_s_p50": run.get("latency_s_p50"),
                "sm_clock_mhz_mean": (gpu or {}).get("sm_clock_mhz_mean"),
                "power_w_mean": (gpu or {}).get("power_w_mean"),
                "temp_c_max": (gpu or {}).get("temp_c_max"),
                "throttle_words": (gpu or {}).get("throttle_words") or [],
                "foreign_mib": foreign_memory_mib(gpu),
                "kv_tokens": kv_cache_tokens(path),
            })
    return out


def correlation(xs: list[float], ys: list[float]) -> float | None:
    """피어슨 상관. 표본이 3개 미만이거나 한쪽이 상수면 계산하지 않는다."""
    if len(xs) < 3 or len(set(xs)) < 2 or len(set(ys)) < 2:
        return None
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sx = sum((x - mx) ** 2 for x in xs) ** 0.5
    sy = sum((y - my) ** 2 for y in ys) ** 0.5
    return round(cov / (sx * sy), 3) if sx and sy else None


def spread(values: list[float]) -> dict:
    ok = [v for v in values if v is not None]
    if not ok:
        return {}
    return {"n": len(ok), "median": round(statistics.median(ok), 1),
            "min": round(min(ok), 1), "max": round(max(ok), 1),
            "ratio": round(max(ok) / min(ok), 2) if min(ok) else None}


def report(data: list[dict]) -> str:
    lines = ["%-32s %4s %9s %9s %11s %9s %9s" %
             ("실행", "세션", "호출/시간", "출력tok/s", "KV토큰", "전력W", "동거MiB")]
    for r in data:
        lines.append("%-32s %4s %9s %9s %11s %9s %9s" % (
            r["run"][-32:], r["sessions"] or "-",
            r["calls_per_hour"] or "-", r["output_tokens_per_s"] or "-",
            f'{r["kv_tokens"]:,}' if r["kv_tokens"] else "-", r["power_w_mean"] or "-",
            "계측없음" if r["foreign_mib"] is None else r["foreign_mib"]))

    calls = spread([r["calls_per_hour"] for r in data])
    if calls:
        lines.append("")
        lines.append("호출/시간 분포: 표본 %(n)d · 중앙값 %(median)s · 범위 %(min)s~%(max)s · 최대/최소 %(ratio)s배" % calls)

    pairs = [(r["foreign_mib"], r["calls_per_hour"]) for r in data
             if r["foreign_mib"] is not None and r["calls_per_hour"] is not None]
    if len(pairs) < 3:
        lines.append("동거 점유 대 처리량: 계측된 표본 %d개 — 상관을 내기엔 부족하다." % len(pairs))
    else:
        rho = correlation([p[0] for p in pairs], [p[1] for p in pairs])
        lines.append("동거 점유 대 처리량: 표본 %d개, 상관 %s (상관은 원인이 아니다)" % (len(pairs), rho))

    kv_pairs = [(float(r["kv_tokens"]), float(r["calls_per_hour"])) for r in data
                if r["kv_tokens"] and r["calls_per_hour"]]
    if len(kv_pairs) >= 3:
        lines.append("KV 캐시 크기 대 처리량: 표본 %d개, 상관 %s" % (
            len(kv_pairs), correlation([p[0] for p in kv_pairs], [p[1] for p in kv_pairs])))

    throttled = [r["run"] for r in data if r["throttle_words"]]
    lines.append("드라이버 스로틀 보고: %s" % (", ".join(throttled) if throttled else "없음"))
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[2] / "results"
    bundles = list(root.glob("*/shape-a-summary.json"))
    if not bundles:
        raise SystemExit(f"형상 A 요약이 없습니다 ({root}).")
    print(report(rows(bundles)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
