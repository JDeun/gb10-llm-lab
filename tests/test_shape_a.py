"""형상 A 하네스를 가짜 서버에 걸어 검증한다.

실제 엔진 없이 확인할 수 있는 것이 이 하네스의 핵심이다. 측정값 자체가 아니라 **측정이
약속한 형상대로 요청을 보내는가**가 쟁점이기 때문이다.

- 입력 길이를 글자 수로 짐작하지 않고 서버가 돌려준 `usage.prompt_tokens` 로 맞추는가
- 요청마다 prefix 가 실제로 다른가 (같으면 캐시를 재는 것이 된다)
- `ignore_eos` 가 실제 요청 본문에 실리는가
- 세션 N 개가 각각 하나씩만 물고 있는가 (버스트로 던지면 다른 측정이 된다)
- 워밍업이 집계에서 빠지는가
"""
import importlib.util
import json
import math
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("shape_a", ROOT / "benchmarks" / "shape_a.py")
shape_a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shape_a)

CHARS_PER_TOKEN = 3.7  # 가짜 토크나이저: 실제 토크나이저처럼 글자 수에 정비례하지만 비율은 다르다


class Fake:
    """요청 본문·동시성·prefix 를 기록하는 최소 OpenAI 호환 SSE 서버."""

    def __init__(self):
        self.bodies, self.prefixes = [], []
        self.lock = threading.Lock()
        self.in_flight, self.peak_in_flight = 0, 0
        harness = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *_args):
                pass

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                prompt = body["messages"][0]["content"]
                with harness.lock:
                    harness.bodies.append(body)
                    harness.prefixes.append(prompt[:34])
                    harness.in_flight += 1
                    harness.peak_in_flight = max(harness.peak_in_flight, harness.in_flight)
                try:
                    produced = body["max_tokens"]
                    usage = {"prompt_tokens": math.ceil(len(prompt) / CHARS_PER_TOKEN),
                             "completion_tokens": produced, "total_tokens": 0}
                    self.send_response(200)
                    self.send_header("Content-Type", "text/event-stream")
                    self.send_header("Transfer-Encoding", "chunked")
                    self.end_headers()
                    for _ in range(min(produced, 3)):
                        self.write_event({"choices": [{"delta": {"content": "x"}, "finish_reason": None}]})
                    self.write_event({"choices": [{"delta": {}, "finish_reason": "length"}], "usage": usage})
                    self.write_chunk(b"data: [DONE]\n\n")
                    self.write_chunk(b"")
                finally:
                    with harness.lock:
                        harness.in_flight -= 1

            def write_event(self, payload):
                self.write_chunk(("data: " + json.dumps(payload) + "\n\n").encode())

            def write_chunk(self, data):
                self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
                self.wfile.flush()

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    @property
    def base_url(self):
        return f"http://127.0.0.1:{self.server.server_address[1]}/v1"

    def close(self):
        self.server.shutdown()
        self.server.server_close()

    def measured(self):
        """보정 탐침을 뺀 실제 측정 요청."""
        return [b for b in self.bodies if b["max_tokens"] > 1]


class ShapeA(unittest.TestCase):
    def setUp(self):
        self.fake = Fake()
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "run"

    def tearDown(self):
        self.fake.close()
        self.tmp.cleanup()

    def run_harness(self, *extra):
        argv = ["--base-url", self.fake.base_url, "--model", "fake", "--output-dir", str(self.out),
                "--sessions", "2", "--window-s", "0.6", "--warmup", "1", "--input-tokens", "500",
                "--output-tokens", "8", *extra]
        self.assertEqual(shape_a.main(argv), 0)
        return json.loads((self.out / "shape-a-summary.json").read_text(encoding="utf-8"))

    def test_input_length_is_calibrated_against_the_server(self):
        """글자 수로 짐작하지 않는다 — 서버가 센 prompt_tokens 가 목표에 들어와야 한다."""
        report = self.run_harness()
        calibration = report["calibration"]
        self.assertTrue(calibration["within_tolerance"], calibration)
        self.assertLessEqual(abs(calibration["achieved_prompt_tokens"] - 500), calibration["tolerance_tokens"])
        self.assertGreaterEqual(len(calibration["probes"]), 1)

    def test_every_request_carries_a_different_prefix(self):
        self.run_harness()
        prefixes = self.fake.prefixes
        self.assertGreater(len(prefixes), 2)
        self.assertEqual(len(set(prefixes)), len(prefixes))

    def test_ignore_eos_rides_on_every_request_by_default(self):
        self.run_harness()
        self.assertTrue(all(b.get("ignore_eos") is True for b in self.fake.bodies))

    def test_keep_eos_removes_it(self):
        self.run_harness("--keep-eos")
        self.assertTrue(all("ignore_eos" not in b for b in self.fake.bodies))

    def test_sessions_hold_one_request_each(self):
        """닫힌 루프다 — 2 세션이면 동시에 2 개를 넘지 않는다."""
        self.run_harness()
        self.assertLessEqual(self.fake.peak_in_flight, 2)
        self.assertGreaterEqual(self.fake.peak_in_flight, 1)

    def test_warmup_is_not_counted(self):
        report = self.run_harness()
        run = report["runs"][0]
        self.assertEqual(run["calls_completed"] + run["calls_failed"] + 2, len(self.fake.measured()))

    def test_both_token_accountings_are_reported_and_differ(self):
        report = self.run_harness()
        run = report["runs"][0]
        self.assertGreater(run["total_tokens_per_s"], run["output_tokens_per_s"])
        expected = run["prompt_tokens_total"] + run["completion_tokens_total"]
        self.assertAlmostEqual(run["total_tokens_per_s"], round(expected / run["wall_s"], 2), places=1)
        self.assertAlmostEqual(run["calls_per_hour"], round(run["calls_completed"] / run["wall_s"] * 3600, 1),
                               places=1)

    def test_the_summary_carries_a_gpu_block_even_without_nvidia_smi(self):
        """계측이 안 되는 기계에서도 자리는 남는다 — 없었다는 사실이 기록이다."""
        report = self.run_harness("--gpu-sample-s", "0.2")
        run = report["runs"][0]
        self.assertIn("gpu", run)
        if run["gpu"] is None:
            self.assertIn("gpu_note", run)

    def test_records_land_next_to_the_summary(self):
        self.run_harness()
        lines = (self.out / "sessions-2" / "results.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertTrue(lines)
        record = json.loads(lines[0])
        self.assertIn("session_slot", record)
        self.assertIn("prompt_sha256", record["request"])
        self.assertNotIn("messages", record["request"])  # 6,479 토큰짜리 프롬프트를 통째로 남기지 않는다

    def test_an_existing_output_directory_is_refused(self):
        self.out.mkdir(parents=True)
        with self.assertRaises(FileExistsError):
            self.run_harness()



class SteadyState(unittest.TestCase):
    """닫힌 루프는 올라가고 빠진다 — 그 구간을 포함한 평균은 박스를 실제보다 느리게 적는다."""

    @staticmethod
    def record(slot, start, end, prompt=6479, completion=256):
        return {"session_slot": slot, "start_mono_s": start, "end_mono_s": end,
                "elapsed_s": end - start, "ttft_semantic_s": 1.0, "finish_reason": "length",
                "usage": {"prompt_tokens": prompt}, "completion_tokens": completion}

    def test_window_is_where_every_session_was_busy(self):
        # 2 세션: 1 번은 0 부터, 2 번은 5 부터 시작해 각각 10 초짜리 호출을 3 번
        ok = [self.record(1, 0, 10), self.record(1, 10, 20), self.record(1, 20, 30),
              self.record(2, 5, 15), self.record(2, 15, 25), self.record(2, 25, 35)]
        steady = shape_a.steady_state(ok, 2)["steady_state"]
        self.assertEqual(steady["window_s"], 25.0)  # max(첫 시작)=5 → min(마지막 종료)=30
        self.assertEqual(steady["calls"], 5)        # 5 초에 끝난 것은 없고, 35 초 종료는 밖
        self.assertAlmostEqual(steady["calls_per_hour"], round(5 / 25 * 3600, 1), places=1)

    def test_drag_from_the_drain_is_excluded(self):
        """마지막 호출만 길게 끄는 경우, 전체 평균은 내려가지만 정상 상태는 버틴다."""
        ok = [self.record(1, 0, 10), self.record(1, 10, 20),
              self.record(2, 0, 10), self.record(2, 10, 120)]
        summary = shape_a.summarize(ok, 2, {})
        self.assertLess(summary["calls_per_hour"], summary["steady_state"]["calls_per_hour"])

    def test_too_few_rounds_reports_nothing_rather_than_a_number(self):
        ok = [self.record(1, 0, 10), self.record(2, 0, 10)]
        result = shape_a.steady_state(ok, 2)
        self.assertIsNone(result["steady_state"])
        self.assertIn("window-s", result["steady_state_note"])
        self.assertEqual(result["rounds_per_session_min"], 1)

    def test_a_silent_session_is_reported_not_averaged_away(self):
        ok = [self.record(1, 0, 10), self.record(1, 10, 20)]
        self.assertIsNone(shape_a.steady_state(ok, 2)["steady_state"])


class GpuTelemetry(unittest.TestCase):
    """숫자 옆에 기계 상태가 없으면, 반복 측정은 설명 없는 숫자를 하나 더 만들 뿐이다."""

    @staticmethod
    def rows(*triples):
        return [{"t": t, "clocks.sm": c, "clocks.mem": "3200", "utilization.gpu": "99",
                 "temperature.gpu": temp, "power.draw": "80.5", "memory.used": "100000",
                 "clocks_event_reasons.active": word}
                for t, c, temp, word in triples]

    def sampler(self, rows=(), error=None):
        s = shape_a.GpuSampler()
        s.rows, s.error = list(rows), error
        return s

    def test_stats_come_from_the_samples_inside_the_window(self):
        s = self.sampler(self.rows((0, "2400", "50", "0x0"), (5, "1800", "70", "0x0"), (99, "900", "88", "0x0")))
        gpu = s.between(0, 10)["gpu"]
        self.assertEqual(gpu["samples"], 2)            # t=99 는 창 밖
        self.assertEqual(gpu["sm_clock_mhz_min"], 1800)
        self.assertEqual(gpu["sm_clock_mhz_mean"], 2100.0)
        self.assertEqual(gpu["temp_c_max"], 70)

    def test_throttle_words_are_kept_verbatim(self):
        """스로틀 사유는 드라이버가 준 비트 그대로 남긴다 — 해석은 읽는 사람 몫이다."""
        s = self.sampler(self.rows((0, "2400", "50", "0x0000000000000000"),
                                   (5, "1200", "85", "0x0000000000000004")))
        self.assertEqual(s.between(0, 10)["gpu"]["throttle_words"], ["0x0000000000000004"])

    def test_a_missing_nvidia_smi_is_reported_not_hidden(self):
        s = self.sampler(error="FileNotFoundError: nvidia-smi")
        result = s.between(0, 10)
        self.assertIsNone(result["gpu"])
        self.assertIn("nvidia-smi", result["gpu_note"])

    def test_other_jobs_on_the_card_are_named(self):
        """옆에서 돌던 작업을 적지 않은 처리량은 두 작업에 대한 숫자다."""
        rows = self.rows((0, "2400", "50", "0x0"), (5, "1800", "70", "0x0"))
        rows[0]["compute_apps"] = [{"pid": 10, "memory_mib": "18000", "name": "python3"}]
        rows[1]["compute_apps"] = [{"pid": 10, "memory_mib": "18000", "name": "python3"},
                                   {"pid": 20, "memory_mib": "40000", "name": "vllm"}]
        gpu = self.sampler(rows).between(0, 10)["gpu"]
        self.assertEqual([a["pid"] for a in gpu["gpu_processes"]], [10, 20])
        self.assertEqual(gpu["gpu_processes_max_concurrent"], 2)

    def test_an_empty_window_says_so(self):
        self.assertIsNone(self.sampler().between(0, 10)["gpu"])


if __name__ == "__main__":
    unittest.main()
