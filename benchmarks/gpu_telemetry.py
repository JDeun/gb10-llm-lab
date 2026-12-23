"""GPU telemetry shared by every shape measured here.

A number measured while another job held the card is a number about two jobs, and the same run
twice is not the same run: at one session count, same box, same engine arguments, this lab saw
257 to 791 calls/hour (2026-12-17) and, in the short-prompt shape, two runs with identical
arguments two hours apart differed by 2x. Neither spread is readable without clocks, power,
temperature, the driver's own throttle word and the list of who else was on the card recorded
beside the throughput.

Lives in its own module so the long-input shape, the standard concurrency steps and anything
added later all record the same fields rather than three near-copies drifting apart.
"""
from __future__ import annotations

import contextlib
import statistics
import subprocess
import threading
import time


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


@contextlib.contextmanager
def sampling(interval: float = 5.0):
    """Sample the card for as long as the block runs; the dict is filled in on the way out.

    Sampling must never fail a measurement, so a missing or broken `nvidia-smi` leaves a note in
    place of the numbers instead of raising.
    """
    sampler = GpuSampler(interval)
    sampler.start()
    started = time.monotonic()
    seen: dict = {}
    try:
        yield seen
    finally:
        sampler.stopped.set()
        seen.update(sampler.between(started, time.monotonic()))
