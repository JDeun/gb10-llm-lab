#!/usr/bin/env python3
"""Closed-loop serving benchmark for a long-input / short-output shape.

Why this exists next to `bench.py`: the measurements in this repository so far send a short
prompt, cap the answer at 256 tokens and count **completion tokens only**. That shape watches
decoding. A serving box in production usually spends most of its time somewhere else -- on
prefill, because the prompt is long and the answer is short -- and capacity there is quoted in
**calls per hour**, not tokens per second. Numbers from the two shapes are not comparable, and
converting between them with a single ratio is wrong: the token count per call differs.

So this tool measures the other shape, on purpose, with the units that shape is quoted in:

* **Fixed request shape.** `--input-tokens` (default 6,479) and `--output-tokens` (default 256),
  with `ignore_eos` so every answer is exactly the requested length. The input length is not
  assumed -- it is **calibrated against the server's own `usage.prompt_tokens`** before the run
  and the achieved value is recorded, because a token count guessed from characters is a
  different measurement wearing the same name.
* **A unique prefix on every request.** Prefix caching is defeated deliberately: a run where some
  requests hit the cache and others miss it measures the cache, not the engine. `prompt_tokens`
  is reported per request so a run can be checked for this.
* **Closed loop at a fixed session count.** N sessions each keep exactly one request in flight,
  the way a fixed client pool behaves, rather than firing a burst and waiting for it to drain.
  Sessions above the server's admission limit are not an error -- queuing is the thing being
  measured.
* **Both token accountings, side by side.** Total (input+output) tokens/s and output-only
  tokens/s, plus calls/hour. A throughput number is meaningless without saying which it is.
* **Steady state separated from the whole run.** A closed loop ramps up and drains; both stretches
  run below saturation. The summary reports the whole-run average *and* the rate over the stretch
  where every session was busy, because the ramp's weight grows with latency -- which is precisely
  where session counts are compared.

The request path itself -- SSE handling, TTFT, usage extraction, redaction -- is `bench.py`'s,
imported rather than rewritten, so both shapes are measured by the same client code.

Usage:
    shape_a.py --base-url http://127.0.0.1:8000/v1 --model <alias> --output-dir runs/shape-a
               [--sessions 8,16,32,64] [--window-s 600] [--input-tokens 6479]
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import os
import random
import statistics
import subprocess
import sys
import threading
import time
import urllib.parse
import uuid
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
VOCAB = ("데이터 모델 서버 요청 응답 처리 지연 토큰 메모리 대역폭 저장 측정 기록 분석 구성 운영 "
         "pipeline latency throughput capacity session request response token prefill decode "
         "schedule memory bandwidth context window batch queue admission").split()


def load_bench():
    """Import bench.py as a module so the request path is shared, not reimplemented."""
    spec = importlib.util.spec_from_file_location("bench", HERE / "bench.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Discard:
    """bench.request_once streams every SSE chunk to an event file; a long run does not need them."""

    def write(self, _data):
        return None

    def flush(self):
        return None


def tenants(rows: list[dict]) -> dict:
    """Summarise who held GPU memory during the window.

    A number measured while another job held the card is a number about two jobs. The box this was
    written for turned out to be running an unrelated training loop around the clock, which is the
    first thing that has to be on the page next to any capacity figure.
    """
    seen, most = {}, 0
    for row in rows:
        apps = row.get("compute_apps") or []
        most = max(most, len(apps))
        for app in apps:
            seen.setdefault(app["pid"], {"pid": app["pid"], "name": app["name"], "memory_mib": app["memory_mib"]})
    return {"gpu_processes": sorted(seen.values(), key=lambda a: a["pid"]),
            "gpu_processes_max_concurrent": most}


GPU_FIELDS = ("clocks.sm", "clocks.mem", "utilization.gpu", "temperature.gpu", "power.draw",
              "memory.used", "clocks_event_reasons.active")


class GpuSampler(threading.Thread):
    """Sample the GPU while the benchmark runs, because the same run twice is not the same run.

    Four runs of this shape at one session count, same box, same engine arguments, came out between
    322 and 791 calls/hour (2026-12-17). The difference sat in decode, and the fast run also loaded
    its weights in two thirds of the time, which points at the machine's state rather than at the
    client. Without clocks, power, temperature and the driver's own throttle word recorded beside
    the measurement, the next repeat produces one more number and no explanation.

    Sampling costs one subprocess every few seconds and is never allowed to interrupt a run: a
    missing or failing `nvidia-smi` disables the sampler and is reported as such.
    """

    def __init__(self, interval: float = 5.0):
        super().__init__(daemon=True)
        self.interval, self.rows, self.stopped, self.error = interval, [], threading.Event(), None

    def sample(self) -> list[str] | None:
        out = subprocess.run(["nvidia-smi", f"--query-gpu={','.join(GPU_FIELDS)}",
                              "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=20)
        line = out.stdout.strip().splitlines()
        return [v.strip() for v in line[0].split(",")] if line else None

    def compute_apps(self) -> list[dict]:
        """Who else is on the GPU. A benchmark that does not record this reports the neighbours too."""
        out = subprocess.run(["nvidia-smi", "--query-compute-apps=pid,used_memory,process_name",
                              "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=20)
        apps = []
        for row in out.stdout.strip().splitlines():
            parts = [v.strip() for v in row.split(",", 2)]
            if len(parts) == 3 and parts[0].isdigit():
                apps.append({"pid": int(parts[0]), "memory_mib": parts[1], "name": parts[2]})
        return apps

    def run(self):
        while not self.stopped.is_set():
            try:
                values = self.sample()
            except (OSError, subprocess.SubprocessError, ValueError) as exc:
                self.error = f"{type(exc).__name__}: {exc}"
                return
            if values:
                self.rows.append({"t": time.monotonic(), **dict(zip(GPU_FIELDS, values)),
                                  "compute_apps": self.compute_apps()})
            self.stopped.wait(self.interval)

    def between(self, start: float, end: float) -> dict:
        """What the GPU was doing while one session count was measured."""
        if self.error:
            return {"gpu": None, "gpu_note": f"nvidia-smi 실패 — {self.error}"}
        rows = [r for r in self.rows if start <= r["t"] <= end]
        if not rows:
            return {"gpu": None, "gpu_note": "표본 없음"}

        def nums(field):
            out = []
            for r in rows:
                try:
                    out.append(float(r[field]))
                except (TypeError, ValueError):
                    pass
            return out

        clocks, power, temps, util = nums("clocks.sm"), nums("power.draw"), nums("temperature.gpu"), nums("utilization.gpu")
        throttles = sorted({r["clocks_event_reasons.active"] for r in rows
                            if r.get("clocks_event_reasons.active") not in (None, "", "0x0000000000000000")})
        return {"gpu": {
            "samples": len(rows),
            "sm_clock_mhz_mean": round(statistics.fmean(clocks), 1) if clocks else None,
            "sm_clock_mhz_min": min(clocks) if clocks else None,
            "sm_clock_mhz_max": max(clocks) if clocks else None,
            "power_w_mean": round(statistics.fmean(power), 1) if power else None,
            "temp_c_max": max(temps) if temps else None,
            "util_pct_mean": round(statistics.fmean(util), 1) if util else None,
            "throttle_words": throttles,  # 드라이버가 보고한 사유 비트. 비어 있으면 스로틀 없음
            **tenants(rows),
        }}


def filler(words: int, seed: int = 0) -> str:
    rng = random.Random(seed)
    return " ".join(rng.choice(VOCAB) for _ in range(max(1, words)))


def build_prompt(body: str) -> str:
    """A unique marker first, so a prefix cache cannot match anything that follows it."""
    return f"[{uuid.uuid4().hex}]\n{body}\n위 자료를 한 문단으로 요약하라."


def shim(args, label: str) -> SimpleNamespace:
    return SimpleNamespace(max_tokens=args.output_tokens, temperature=args.temperature,
                           omit_params=args.omit_params, timeout=args.timeout, case_label=label)


def ask(bench, args, extra, body_words: int, label: str, request_id: str, max_tokens: int | None = None):
    prompt = build_prompt(filler(body_words))
    opts = shim(args, label)
    if max_tokens is not None:
        opts.max_tokens = max_tokens
    record = bench.request_once(args.url, args.model, {"id": label, "prompt": prompt}, opts, extra,
                                args.secret, Discard(), request_id)
    record["request"] = {"prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest()[:16],
                         "prompt_chars": len(prompt), "max_tokens": opts.max_tokens}
    return record


def prompt_tokens(record) -> int | None:
    value = (record.get("usage") or {}).get("prompt_tokens")
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def calibrate(bench, args, extra) -> dict:
    """Find the word count whose prompt measures `--input-tokens` on this server's tokenizer.

    A ratio step converges fast while far away; near the target one word is worth about one token,
    so it switches to stepping by the difference. Every probe is recorded: a calibration that did
    not reach the target is a fact about the run, not something to round away.
    """
    target, tol = args.input_tokens, max(1, round(args.input_tokens * args.tolerance))
    words, probes, best = target, [], None
    for _ in range(args.calibration_probes):
        record = ask(bench, args, extra, words, "calibrate", f"calibrate-{len(probes) + 1}", max_tokens=1)
        measured = prompt_tokens(record)
        probes.append({"words": words, "prompt_tokens": measured, "error": record.get("error")})
        if measured is None:
            break
        if best is None or abs(measured - target) < abs(best[1] - target):
            best = (words, measured)
        if abs(measured - target) <= tol:
            break
        step = round(words * target / measured) - words if abs(measured - target) > 20 else target - measured
        words = max(1, words + (step or (1 if measured < target else -1)))
    if best is None:
        raise SystemExit("보정 실패: 서버가 usage.prompt_tokens 를 돌려주지 않습니다. "
                         "입력 길이를 확인할 수 없으면 이 측정은 의미가 없습니다.")
    return {"body_words": best[0], "achieved_prompt_tokens": best[1], "target_prompt_tokens": target,
            "within_tolerance": abs(best[1] - target) <= tol, "tolerance_tokens": tol, "probes": probes}


def run_sessions(bench, args, extra, body_words: int, sessions: int) -> tuple[list[dict], dict]:
    """N workers, one request in flight each, until the window closes. Warm-up is not recorded."""
    records, lock, counter, deadline = [], threading.Lock(), itertools.count(1), 0.0

    def start_window():
        """창은 모든 세션이 워밍업을 마친 순간부터 센다."""
        nonlocal deadline
        deadline = time.monotonic() + args.window_s

    def worker(slot: int):
        for _ in range(args.warmup):
            ask(bench, args, extra, body_words, f"warmup-s{sessions}", f"warmup-{sessions}-{slot}")
        barrier.wait()
        while time.monotonic() < deadline:
            started = time.monotonic()
            record = ask(bench, args, extra, body_words, f"shape-a-s{sessions}",
                         f"s{sessions}-{next(counter)}")
            record["session_slot"] = slot
            record["start_mono_s"] = started
            record["end_mono_s"] = time.monotonic()
            with lock:
                records.append(record)

    barrier = threading.Barrier(sessions, action=start_window)
    threads = [threading.Thread(target=worker, args=(slot,), daemon=True) for slot in range(1, sessions + 1)]
    window_start = datetime.now(timezone.utc).isoformat()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    measured = [r["start_mono_s"] for r in records] + [r["end_mono_s"] for r in records]
    return records, {"window_started_utc": window_start, "window_s": args.window_s,
                     "warmup_per_session": args.warmup,
                     "_from": min(measured, default=0.0), "_to": max(measured, default=0.0)}


def percentile(values, q):
    if not values:
        return None
    ordered = sorted(values)
    pos = (len(ordered) - 1) * q
    low = int(pos)
    return round(ordered[low] + (ordered[min(low + 1, len(ordered) - 1)] - ordered[low]) * (pos - low), 4)


def steady_state(ok: list[dict], sessions: int) -> dict:
    """Throughput over the stretch where **every** session was busy.

    A closed loop ramps up and drains: at the start the sessions are still issuing their first
    request, and after the window closes the last requests finish one by one with fewer and fewer
    in flight. Both stretches run below saturation, and a whole-run average that includes them
    reports the box as slower than it is -- the more so the longer each call takes, which is
    exactly where the comparison between session counts happens. Counting the ramp as if it were
    steady state is how a benchmark quietly measures its own window length.

    A worker is busy from its first start to its last end without gaps, so the interval where all
    of them overlap is `[max(first start), min(last end)]`. Calls that *finish* inside it are
    counted against its duration.
    """
    by_slot: dict[int, list[dict]] = {}
    for record in ok:
        by_slot.setdefault(record["session_slot"], []).append(record)
    if len(by_slot) < sessions:
        return {"steady_state": None, "steady_state_note": "a session completed no call"}
    start = max(min(r["start_mono_s"] for r in rs) for rs in by_slot.values())
    end = min(max(r["end_mono_s"] for r in rs) for rs in by_slot.values())
    inside = [r for r in ok if start < r["end_mono_s"] <= end]
    rounds = min(len(rs) for rs in by_slot.values())
    # 세션당 1 회전이면 그 한 번이 곧 ramp-up 이자 drain 이다 — 안쪽이 없다.
    if end <= start or rounds < 2:
        return {"steady_state": None, "rounds_per_session_min": rounds,
                "steady_state_note": "세션당 회전이 모자라 정상 상태 구간이 없다 — --window-s 를 늘릴 것"}
    span = round(end - start, 3)
    produced = sum(r["completion_tokens"] for r in inside if r.get("completion_tokens"))
    prompted = sum(p for p in (prompt_tokens(r) for r in inside) if p)
    return {
        "steady_state": {
            "window_s": span,
            "calls": len(inside),
            "calls_per_hour": round(len(inside) / span * 3600, 1),
            "total_tokens_per_s": round((prompted + produced) / span, 2),
            "output_tokens_per_s": round(produced / span, 2),
        },
        "rounds_per_session_min": rounds,
        "steady_state_note": "모든 세션이 쉬지 않고 물고 있던 구간만 집계 (ramp-up·drain 제외)",
    }


def summarize(records: list[dict], sessions: int, window: dict) -> dict:
    ok = [r for r in records if not r.get("error")]
    errors = [r for r in records if r.get("error")]
    # 보고하는 wall 로 나눈다 — 읽는 사람이 표의 숫자끼리 나눠 보면 표의 비율이 나와야 한다.
    wall = round(max((r["end_mono_s"] for r in ok), default=0)
                 - min((r["start_mono_s"] for r in ok), default=0), 3)
    prompt = [prompt_tokens(r) for r in ok]
    completion = [r.get("completion_tokens") for r in ok]
    counted = [p for p in prompt if p is not None]
    produced = [c for c in completion if c is not None]
    total_tokens = sum(counted) + sum(produced)
    ttft = [r["ttft_semantic_s"] for r in ok if r.get("ttft_semantic_s") is not None]
    latency = [r["elapsed_s"] for r in ok]
    truncated = sum(1 for r in ok if r.get("finish_reason") == "length")
    return {
        "sessions": sessions,
        **window,
        "calls_completed": len(ok),
        "calls_failed": len(errors),
        "error_kinds": sorted({(r["error"] or {}).get("kind", "unknown") for r in errors}),
        "wall_s": wall,
        "calls_per_hour": round(len(ok) / wall * 3600, 1) if wall else None,
        "prompt_tokens_total": sum(counted),
        "completion_tokens_total": sum(produced),
        "total_tokens_per_s": round(total_tokens / wall, 2) if wall else None,
        "output_tokens_per_s": round(sum(produced) / wall, 2) if wall else None,
        "prompt_tokens_mean": round(statistics.fmean(counted), 1) if counted else None,
        "completion_tokens_mean": round(statistics.fmean(produced), 1) if produced else None,
        "ttft_s_p50": percentile(ttft, 0.5), "ttft_s_p95": percentile(ttft, 0.95),
        "latency_s_p50": percentile(latency, 0.5), "latency_s_p95": percentile(latency, 0.95),
        "answers_cut_at_max_tokens": truncated,
        "token_accounting": "total = prompt + completion, as reported by the server's usage field",
        **steady_state(ok, sessions),
    }


def write_run(out: Path, sessions: int, records: list[dict], summary: dict) -> None:
    run_dir = out / f"sessions-{sessions}"
    run_dir.mkdir(parents=True)
    with (run_dir / "results.jsonl").open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--base-url", default="http://127.0.0.1:8000/v1")
    p.add_argument("--model", required=True, help="Exact alias already served; this tool loads nothing")
    p.add_argument("--output-dir", required=True, help="New directory; an existing one is refused")
    p.add_argument("--sessions", default="8,16,32,64", help="Comma-separated session counts, run in order")
    p.add_argument("--window-s", type=float, default=600.0,
               help="Measured seconds per session count; short windows under-report at high concurrency")
    p.add_argument("--warmup", type=int, default=1, help="Unrecorded requests per session before the window")
    p.add_argument("--input-tokens", type=int, default=6479)
    p.add_argument("--output-tokens", type=int, default=256)
    p.add_argument("--tolerance", type=float, default=0.01, help="Accepted relative error on input length")
    p.add_argument("--calibration-probes", type=int, default=8)
    p.add_argument("--temperature", type=float, default=0.0)
    p.add_argument("--timeout", type=float, default=600.0, help="Socket inactivity timeout, not a run deadline")
    p.add_argument("--omit-params", default="", help="Comma-separated request fields to drop")
    p.add_argument("--extra-body", help="JSON object merged into every request body")
    p.add_argument("--gpu-sample-s", type=float, default=5.0,
                   help="nvidia-smi 표본 간격(초). 0 이면 계측하지 않는다")
    p.add_argument("--keep-eos", action="store_true", help="Do not send ignore_eos (answers may end early)")
    p.add_argument("--api-key-env", help="Read the API key from this environment variable; never logged")
    p.add_argument("--manifest", help="JSON file of model/engine/settings provenance, copied into the summary")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    out = Path(args.output_dir)
    out.mkdir(parents=True)  # 기존 디렉터리는 거부한다 — 섞인 결과는 둘 다 못 쓴다
    # bench.py 와 같은 규칙: /v1 로 끝나면 그대로, 아니면 /v1 을 붙인다 (호출자가 둘 다 쓴다)
    path = urllib.parse.urlsplit(args.base_url).path.rstrip("/")
    args.url = args.base_url.rstrip("/") + ("/chat/completions" if path.endswith("/v1") else "/v1/chat/completions")
    args.secret = os.environ.get(args.api_key_env, "") if args.api_key_env else ""
    extra = json.loads(Path(args.extra_body).read_text(encoding="utf-8")) if args.extra_body else {}
    if not args.keep_eos:
        extra.setdefault("ignore_eos", True)
    bench = load_bench()
    gpu = GpuSampler(args.gpu_sample_s)
    if args.gpu_sample_s > 0:
        gpu.start()

    calibration = calibrate(bench, args, extra)
    if not calibration["within_tolerance"]:
        print(f"주의: 입력 길이 {calibration['achieved_prompt_tokens']} 토큰 "
              f"(목표 {calibration['target_prompt_tokens']}) — 기록에 그대로 남깁니다.", file=sys.stderr)

    runs = []
    for sessions in [int(s) for s in args.sessions.split(",") if s.strip()]:
        records, window = run_sessions(bench, args, extra, calibration["body_words"], sessions)
        span = (window.pop("_from"), window.pop("_to"))
        summary = {**summarize(records, sessions, window), **gpu.between(*span)}
        write_run(out, sessions, records, summary)
        runs.append(summary)
        steady = summary.get("steady_state") or {}
        print(json.dumps({"sessions": sessions, "calls": summary["calls_completed"],
                          "calls_per_hour": summary["calls_per_hour"],
                          "calls_per_hour_steady": steady.get("calls_per_hour"),
                          "total_tokens_per_s_steady": steady.get("total_tokens_per_s"),
                          "ttft_s_p50": summary["ttft_s_p50"]}, ensure_ascii=False))

    report = {
        "shape": "long input, short output, closed loop, unique prefix per request",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "model": args.model, "base_url": args.base_url,
        "request": {"input_tokens_target": args.input_tokens, "output_tokens": args.output_tokens,
                    "ignore_eos": not args.keep_eos, "temperature": args.temperature, "extra_body": extra},
        "calibration": calibration,
        "manifest": json.loads(Path(args.manifest).read_text(encoding="utf-8")) if args.manifest else None,
        "runs": runs,
    }
    gpu.stopped.set()
    if gpu.rows:
        (out / "gpu-samples.json").write_text(json.dumps(gpu.rows, indent=1) + "\n", encoding="utf-8")
    (out / "shape-a-summary.json").write_text(
        json.dumps(bench.redact(report, args.secret), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
