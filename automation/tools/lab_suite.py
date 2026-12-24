"""Measurement suite, sanitized export and local git commit for one queue entry (used by lab_runner)."""
import json
import shutil
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

HOME = Path.home()
LLM = HOME / "llm"
LAB = HOME / "gb10-llm-lab"
TOOLS = LLM / "tools"
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(LAB / "benchmarks"))
from export_public import redact
from gpu_telemetry import sampling

PROFILES = {
    "full": {"caps": [1, 16, 64, 256], "sanity": [("sanity", 512), ("sanity", 2048)], "throughput": 3, "conc": True},
    "standard": {"caps": [1, 16, 64, 256], "sanity": [("sanity", 512)], "throughput": 3, "conc": True},
    "slow": {"caps": [1, 16, 64], "sanity": [("sanity", 512)], "throughput": 1, "conc": False},
    "capacity": {"caps": [1, 16, 64], "sanity": [("sanity-mini", 512)], "throughput": 1, "conc": False},
    "quality": {"caps": [], "sanity": [], "throughput": 0, "conc": False},  # answer-quality step only
    # final candidates: 3x larger quality subsets, 5 speed repeats, concurrency (protocol confirmation stage)
    "confirm": {"caps": [], "sanity": [("sanity", 2048)], "throughput": 5, "conc": True},
    # shape-a: 표준 단계를 돌리지 않는다. 긴 입력·짧은 출력 닫힌 루프만 재는 항목용 (entry["shape_a"]).
    "shape-a": {"caps": [], "sanity": [], "throughput": 0, "conc": False},
}
CASE_FILES = {"sanity": LAB / "prompts/sanity.jsonl", "sanity-mini": LLM / "prompts/sanity-mini.jsonl"}
THROUGHPUT = LAB / "prompts/throughput_ko.txt"
ENGINE_REVISIONS = {
    "vllm": "vllm/vllm-openai:v0.32.0",
    "strata": "Strata v0.2.13 (engine 0.1.59)",
    "llamacpp": "llama.cpp v0.9.0 (cd959ba), CUDA sm_121 build",
    "ikllama": "ik_llama.cpp main (2a0832d), CUDA sm_121, -march=armv8.6-a+dotprod+i8mm+bf16+fp16",
    "inferssd": "InferSSD 0.1.4 (261109.216.02ed6a8)",
    "colibri": "colibri main (0a5504a), coli build --gpu auto",
    "prism": "PrismML-Eng/llama.cpp prism branch, CUDA sm_121",
    "magnitude": "magnitudedev/magnitude CLI 0.3.8 (tiered GPU/RAM/SSD expert streaming)",
    "nariq": "nari-labs/nari-llama.cpp b12431-nariv0, CUDA sm_121 (built from source: no arm64 release)",
    "dory": "shan18/llama.cpp nemotron-academia (PR #32766), CUDA sm_121 (built from source: not in a release yet)",
}


class EntryFailed(Exception):
    """A queue entry could not finish; kind is a protocol failure label (oom, start_timeout, ...)."""

    def __init__(self, kind: str, detail: str):
        super().__init__(f"{kind}: {detail}")
        self.kind, self.detail = kind, detail


def log(msg: str) -> None:
    print(f"[{datetime.now():%m-%d %H:%M:%S}] {msg}", flush=True)


def server_up(port: int, base_path: str = "") -> bool:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{base_path}/v1/models", timeout=15) as resp:
            return resp.status == 200
    except OSError:
        return False


ENGINE_SOURCES = {"llamacpp": LLM / "src/llama.cpp", "ikllama": LLM / "src/ik_llama.cpp", "colibri": LLM / "src/colibri",
                  "prism": LLM / "src/prism-llama.cpp", "nariq": LLM / "src/nari-llama.cpp",
                  "dory": LLM / "src/dory-llama.cpp"}


def image_digest(image: str) -> str | None:
    """A tag can move under us -- nightly builds reuse the same one. The digest says which build ran."""
    out = subprocess.run(["docker", "image", "inspect", "--format", "{{index .RepoDigests 0}}", image],
                         capture_output=True, text=True, check=False).stdout.strip()
    return out or None


def engine_revision(engine: str, entry: dict | None = None) -> str:
    """Static engine label plus the checked-out commit, so a rebuilt engine is recorded correctly.

    A container engine carries no source tree, so the image is the revision -- and an entry may pin
    its own image. Recording the default while another image ran makes the manifest say something
    untrue about the measurement.
    """
    if engine == "vllm":
        image = (entry or {}).get("vllm_image") or ENGINE_REVISIONS["vllm"]
        digest = image_digest(image)
        return f"{image} ({digest})" if digest else image
    label = ENGINE_REVISIONS.get(engine, engine)
    src = ENGINE_SOURCES.get(engine)
    if src and (src / ".git").exists():
        head = subprocess.run(["git", "-C", str(src), "log", "-1", "--format=%h %cs"],
                              capture_output=True, text=True, check=False).stdout.strip()
        label = f"{label.split(' (')[0]} @ {head}" if head else label
    return label


def manifest_path(eid: str) -> Path:
    return LLM / "manifests" / f"{eid}.json"


def write_manifest(entry: dict, alias: str | None) -> Path:
    engine_rev = engine_revision(entry["engine"], entry)
    command = (entry.get("launch") or entry.get("vllm_args") or entry.get("llama_args")
               or entry.get("inferssd_args") or entry.get("colibri_args") or [])
    spec = {"experiment_id": f"{datetime.now():%Y-%m-%d}-{entry['id']}",
            "model": {"api_alias": alias, "repository": entry["repository"],
                      "quantization": ", ".join(entry.get("hf_include", [])) or None,
                      "pruned": False},
            "engine": {"name": entry["engine"], "revision": engine_rev,
                       "startup_command_without_secrets": " ".join(command)},
            "workload": {"temperature": 0, "thinking_mode": "model/engine default"},
            "notes": ["Generated by the unattended queue runner (~/llm/tools/lab_runner.py)."] + entry.get("notes", [])}
    spec_path = LLM / "manifests" / f"{entry['id']}.spec.json"
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    out = manifest_path(entry["id"])
    subprocess.run(["python3", str(TOOLS / "make_manifest.py"), "--spec", str(spec_path),
                    "--storage-path", str(HOME), "--out", str(out)], capture_output=True, check=False)
    return out


# ---------- suite ----------

def write_gpu(path: Path, block: dict) -> None:
    """Record the card's state beside the step it belongs to, so the number is never read alone."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(block, ensure_ascii=False, indent=1), encoding="utf-8")


def bench(port: int, alias: str, out: Path, args: list[str], timeout_s: int, base_path: str = "") -> str:
    cmd = ["python3", str(LAB / "benchmarks/bench.py"), "run", "--base-url", f"http://127.0.0.1:{port}{base_path}",
           "--model", alias, "--manifest", str(manifest_path(out.parent.name)), "--timeout", "1800",
           "--output-dir", str(out), *args]
    with sampling() as gpu:
        try:
            subprocess.run(cmd, capture_output=True, timeout=timeout_s, check=False)
            outcome = "ok"
        except subprocess.TimeoutExpired:
            outcome = f"step_timeout_{timeout_s}s"
    write_gpu(out / "gpu.json", gpu)
    return outcome


def plan_steps(entry: dict) -> list[tuple[str, list[str]]]:
    prof = PROFILES[entry["profile"]]
    tput_tokens = "64" if entry["profile"] == "capacity" else "256"
    steps = [(f"capacity-cap{c}", ["--prompt-file", str(THROUGHPUT), "--max-tokens", str(c), "--repeats", "1",
                                   "--telemetry", "--case-label", f"capacity-cap{c}"]) for c in prof["caps"]]
    steps += [(f"{name}-{budget}", ["--cases-file", str(CASE_FILES[name]), "--max-tokens", str(budget),
                                    "--repeats", "1", "--case-label", f"{name}-{budget}"]) for name, budget in prof["sanity"]]
    steps += [(f"context-{c}", ["--cases-file", str(LLM / f"prompts/ctx-{c}.jsonl"), "--max-tokens", "1024",
                                "--repeats", "1", "--telemetry", "--case-label", f"context-retrieval-{c}"])
              for c in entry.get("context", [])]
    steps += [(f"throughput-{i}", ["--prompt-file", str(THROUGHPUT), "--max-tokens", tput_tokens, "--repeats", "1",
                                   "--telemetry", "--case-label", f"throughput-{tput_tokens}"])
              for i in range(1, prof["throughput"] + 1)]
    return steps


def attach_gpu(summary: Path, block: dict) -> None:
    """Merge the card's state into the step summary, beside the throughput it explains."""
    if not summary.exists():
        return
    data = json.loads(summary.read_text(encoding="utf-8"))
    summary.write_text(json.dumps({**data, **block}, ensure_ascii=False, indent=1), encoding="utf-8")


def run_clients(port: int, alias: str, base: Path, timeout_s: int, clients: int, extra: list | None,
                base_path: str, tag: str) -> str:
    procs = []
    for c in range(1, clients + 1):
        cmd = ["python3", str(LAB / "benchmarks/bench.py"), "run", "--base-url", f"http://127.0.0.1:{port}{base_path}",
               "--model", alias, "--manifest", str(manifest_path(base.name)), "--prompt-file", str(THROUGHPUT),
               "--max-tokens", "256", "--repeats", "2", "--case-label", f"{tag}-client{c}",
               "--output-dir", str(base / f"{tag}-client{c}"), *(extra or [])]
        procs.append(subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    deadline = time.time() + timeout_s
    for p in procs:
        try:
            p.wait(timeout=max(1, deadline - time.time()))
        except subprocess.TimeoutExpired:
            p.kill()
            return f"step_timeout_{timeout_s}s"
    return "ok"


def run_concurrency(port: int, alias: str, base: Path, timeout_s: int, clients: int = 4, extra: list | None = None, base_path: str = "") -> str:
    tag = f"concurrency{clients}"
    with sampling() as gpu:
        outcome = run_clients(port, alias, base, timeout_s, clients, extra, base_path, tag)
    if outcome != "ok":
        return outcome
    dirs = [str(base / f"{tag}-client{c}") for c in range(1, clients + 1)]
    summary = base / f"{tag}-summary.json"
    subprocess.run(["python3", str(TOOLS / "concurrency.py"), "--out", str(summary), *dirs],
                   capture_output=True, check=False)
    attach_gpu(summary, gpu)
    return "ok"


def shape_a_command(entry: dict, alias: str, port: int, base: Path, base_path: str, extra: list) -> list[str]:
    """Build the shape-A command. Separate from running it so the arguments can be tested."""
    cfg = entry["shape_a"]
    sessions = ",".join(str(n) for n in cfg.get("sessions", [8, 16, 32, 64]))
    return ["python3", str(LAB / "benchmarks/shape_a.py"),
            "--base-url", f"http://127.0.0.1:{port}{base_path}", "--model", alias,
            "--output-dir", str(base / "shape-a"), "--sessions", sessions,
            "--window-s", str(cfg.get("window_s", 120)),
            "--input-tokens", str(cfg.get("input_tokens", 6479)),
            "--output-tokens", str(cfg.get("output_tokens", 256)),
            "--warmup", str(cfg.get("warmup", 1)),
            "--manifest", str(manifest_path(entry["id"])), *extra]


def flatten_shape_a(out: Path, base: Path) -> None:
    """Lift the harness's own tree up one level.

    The public export walks only the top level of a result directory: sibling folders become runs
    and top-level `*.json` files are copied as they are. Nested output would be published as an
    empty folder, so the per-session runs and the summary are moved up before the export sees them.
    """
    if not out.exists():
        return
    summary = out / "shape-a-summary.json"
    if summary.exists():
        summary.rename(base / "shape-a-summary.json")
    for run_dir in sorted(out.glob("sessions-*")):
        run_dir.rename(base / f"shape-a-{run_dir.name}")
    if not any(out.iterdir()):
        out.rmdir()


# vLLM 기동 로그에서 실행마다 갈릴 수 있는 것만 추린다: 컴파일 경로 · CUDA 그래프 · 투기 디코딩
# 수용률 · 주기적 처리량 보고(Running/Waiting/KV 사용률). 같은 설정의 두 실행이 2.4 배 갈린 뒤
# 추가했다 -- 그 차이가 클라이언트 밖에 있었고, 기록이 없어서 어느 쪽인지 고를 수 없었다.
ENGINE_LOG_KEYS = ("torch.compile", "Compiling", "compilation", "CUDA graph", "Capturing",
                   "Speculative", "spec_decode", "acceptance", "draft", "Avg prompt throughput",
                   "KV cache", "attention backend", "max_num_seqs", "gpu_memory_utilization")
ENGINE_LOG_LINES = 400


def engine_log_excerpt(entry: dict, base: Path, keys=ENGINE_LOG_KEYS, limit=ENGINE_LOG_LINES) -> int:
    """Copy the telling lines of the engine's own log next to the measurement.

    Written as JSON, not text, because the export copies top-level `*.json` through its redactor;
    a `.txt` would stay on the box, which is where it is least useful.
    """
    path = LLM / "logs" / f"{entry['id']}.server.log"
    if not path.exists():
        return 0
    lines = [ln.rstrip() for ln in path.read_text(errors="ignore").splitlines()
             if any(k in ln for k in keys)]
    kept = lines[:limit // 2] + lines[-(limit // 2):] if len(lines) > limit else lines
    (base / "shape-a-engine.json").write_text(
        json.dumps({"source": f"{entry['engine']} server log", "matched_lines": len(lines),
                    "kept": len(kept), "lines": kept}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    return len(kept)


def run_shape_a(entry: dict, alias: str, port: int, base: Path, timeout_s: int, base_path: str, extra: list) -> str:
    cmd = shape_a_command(entry, alias, port, base, base_path, extra)
    try:
        subprocess.run(cmd, capture_output=True, timeout=timeout_s, check=False)
        return "ok"
    except subprocess.TimeoutExpired:
        return f"step_timeout_{timeout_s}s"
    finally:
        flatten_shape_a(base / "shape-a", base)
        engine_log_excerpt(entry, base)


QUALITY_DIR = LLM / "quality"
QUALITY_SETS = ["gsm8k", "hrm8k-gsm8k", "mmlu-pro", "kmmlu", "humaneval", "tools-ko", "open-ko"]
CONFIRM_SETS = ["gsm8k-l", "hrm8k-gsm8k-l", "mmlu-pro-l", "kmmlu-l", "humaneval", "tools-ko", "open-ko"]


def tools_supported(entry: dict) -> bool:
    """vLLM only returns tool_calls when a tool parser is enabled; other engines handle tools via their templates."""
    return entry["engine"] != "vllm" or "--enable-auto-tool-choice" in entry.get("vllm_args", [])


def quality_wanted(entry: dict) -> bool:
    return entry.get("quality", entry["profile"] in ("full", "standard", "quality", "confirm")) and (QUALITY_DIR / "gsm8k.jsonl").exists()


def run_quality(entry: dict, alias: str, port: int, base: Path, step_timeout_s: int, base_path: str = "") -> str:
    """Answer-quality subsets (zero-shot) + open Korean prompts; see quality_eval.py and docs/quality.md."""
    default = CONFIRM_SETS if entry["profile"] == "confirm" else QUALITY_SETS
    sets = [s for s in entry.get("quality_sets", default) if (QUALITY_DIR / f"{s}.jsonl").exists()
            and (s != "tools-ko" or tools_supported(entry))]
    cmd = ["python3", str(TOOLS / "quality_eval.py"), "run", "--base-url", f"http://127.0.0.1:{port}{base_path}", "--model", alias,
           "--sets", *sets, "--out-dir", str(base), "--workers", str(entry.get("quality_workers", 4))]
    if entry.get("extra_body"):
        cmd += ["--extra-body", str(base / "extra_body.json")]
    if entry.get("omit_params"):
        cmd += ["--omit-params", ",".join(entry["omit_params"])]
    if entry.get("quality_limit"):
        cmd += ["--limit", str(entry["quality_limit"])]
    if entry.get("quality_max_tokens"):  # reasoning models: a larger answer budget (default 4096)
        cmd += ["--max-tokens", str(entry["quality_max_tokens"])]
    limit_s = step_timeout_s * entry.get("quality_timeout_factor", 4)
    try:
        subprocess.run(cmd, capture_output=True, timeout=limit_s, check=False)
        return "ok"
    except subprocess.TimeoutExpired:
        return f"step_timeout_{limit_s}s"


def run_suite(entry: dict, alias: str, port: int, step_timeout_s: int, base_path: str = "") -> None:
    base = LAB / "local" / entry["id"]
    if base.exists():
        base.rename(base.with_name(f"{base.name}-partial-{datetime.now():%m%d%H%M}"))
    base.mkdir(parents=True)
    write_manifest(entry, alias)
    extra = []
    if entry.get("omit_params"):
        extra += ["--omit-params", ",".join(entry["omit_params"])]
    if entry.get("extra_body"):
        (base / "extra_body.json").write_text(json.dumps(entry["extra_body"]), encoding="utf-8")
        extra = ["--extra-body", str(base / "extra_body.json")]
    outcomes = {}
    try:
        for name, args in plan_steps(entry):
            if not server_up(port, base_path):
                outcomes[name] = "server_down_before_step"
                raise EntryFailed("server_down", f"server stopped answering before step {name}")
            log(f"{entry['id']} step {name}")
            outcomes[name] = bench(port, alias, base / name, args + extra, step_timeout_s, base_path)
        levels = entry.get("concurrency_levels", [4] if PROFILES[entry["profile"]]["conc"] else [])
        for n in levels:
            if server_up(port, base_path):
                outcomes[f"concurrency{n}"] = run_concurrency(port, alias, base, step_timeout_s, n, extra, base_path)
        if entry.get("shape_a") and server_up(port, base_path):
            log(f"{entry['id']} step shape-a")
            outcomes["shape-a"] = run_shape_a(entry, alias, port, base, step_timeout_s, base_path, extra)
        if quality_wanted(entry) and server_up(port, base_path):
            log(f"{entry['id']} step quality")
            outcomes["quality"] = run_quality(entry, alias, port, base, step_timeout_s, base_path)
        if entry.get("vision") and server_up(port, base_path):
            subprocess.run(["python3", str(TOOLS / "vision_check.py"), "--base-url", f"http://127.0.0.1:{port}{base_path}",
                            "--model", alias, "--out", str(base / "vision-check.json"),
                            "--max-tokens", str(entry.get("vision_max_tokens", 1024))],
                           capture_output=True, timeout=step_timeout_s, check=False)
            outcomes["vision-check"] = "ok"
    finally:
        (base / "steps.json").write_text(json.dumps(outcomes, indent=1), encoding="utf-8")


# ---------- export and commit ----------

def render_readme(entry: dict, alias: str | None, dst: Path, failure: dict | None, evicted: list[str]) -> str:
    status = f"실패 (`{failure['kind']}`)" if failure else "완료"
    table = (dst / "TABLE.md").read_text(encoding="utf-8") if (dst / "TABLE.md").exists() else "(측정 결과 없음)\n"
    steps = (LAB / "local" / entry["id"] / "steps.json")
    extras = []
    names = sorted(p.name for p in dst.glob("concurrency*-summary.json")) + ["vision-check.json"]
    for q in sorted((dst / "runs").glob("quality-*/summary.json")) if (dst / "runs").exists() else []:
        d = json.loads(q.read_text(encoding="utf-8"))
        extras.append(f"- 품질 `{d['label']}`: 정답 {d['correctness_passed']}/{d['planned_correctness_requests']}, "
                      f"잘림 {d['truncated_outputs']}, 평균 출력 {d['completion_tokens_mean']} 토큰")
    for name in names:
        if (dst / name).exists():
            data = json.loads((dst / name).read_text(encoding="utf-8"))
            data.pop("rows", None)
            extras.append(f"- `{name}`: `{json.dumps(data, ensure_ascii=False)}`")
    lines = [f"# {datetime.now():%Y-%m-%d} · {entry['engine']} · {entry['id']} (자동 실행)", "",
             f"**상태:** {status}  ", "**작성:** 무인 실행기(`lab_runner.py`)가 생성했습니다. 해석은 아직 붙이지 않았습니다.", "",
             "| 항목 | 값 |", "|---|---|", f"| 저장소 | {entry['repository']} |",
             f"| 받은 파일 | {', '.join(entry.get('hf_include', [])) or '전체/엔진 기본'} (예상 {entry.get('size_bytes', 0) / 1e9:.0f} GB) |",
             f"| 엔진 옵션 | `{' '.join(entry.get('launch') or entry.get('vllm_args') or entry.get('llama_args') or [])}` |",
             f"| API 별칭 | {alias} |", f"| 측정 프로필 | {entry['profile']} |",
             f"| 공간 확보로 지운 모델 | {', '.join(evicted) or '-'} |", ""]
    if steps.exists():
        lines += [f"단계 결과: `{steps.read_text(encoding='utf-8').strip()}`", ""]
    lines += ["## 결과", "", table] + extras
    if failure:
        lines += ["", "## 실패 정보", "", f"- 종류: `{failure['kind']}`", f"- 내용: {failure['detail']}", "",
                  "엔진 로그 끝부분:", "", "```", failure.get("engine_log_tail", "")[-1500:], "```"]
    lines += ["", "측정이 끝난 모델 파일은 결과 커밋 후 디스크 확보를 위해 삭제합니다."]
    return redact("\n".join(lines) + "\n")


def export_and_commit(entry: dict, alias: str | None, result_dir: Path, failure: dict | None,
                      digest_text: str, evicted: list[str]) -> None:
    eid = entry["id"]
    man = manifest_path(eid) if manifest_path(eid).exists() else write_manifest(entry, alias)
    dig = LLM / "digests" / f"{eid}.sha256"
    dig.write_text(digest_text, encoding="utf-8")
    dst = LLM / "export" / result_dir.name
    shutil.rmtree(dst, ignore_errors=True)
    src = LAB / "local" / eid
    if src.exists():
        subprocess.run(["python3", str(TOOLS / "export_public.py"), "--src", str(src), "--dst", str(dst),
                        "--manifest", str(man), "--digests", str(dig)], capture_output=True, check=False)
    dst.mkdir(parents=True, exist_ok=True)
    if not (dst / "manifest.json").exists():
        (dst / "manifest.json").write_text(redact(man.read_text(encoding="utf-8")), encoding="utf-8")
    shutil.rmtree(result_dir, ignore_errors=True)
    shutil.copytree(dst, result_dir)
    (result_dir / "README.md").write_text(render_readme(entry, alias, dst, failure, evicted), encoding="utf-8")
    status = f"실패({failure['kind']})" if failure else "완료"
    msg = f"[docs] {eid} 자동 실험 결과 ({status})\n\n무인 실행기 생성\n\nCo-Authored-By: Claude <noreply@anthropic.com>"
    subprocess.run(["git", "-C", str(LAB), "add", str(result_dir)], check=False)
    subprocess.run(["git", "-C", str(LAB), "commit", "-q", "-m", msg], check=False)
    log(f"{eid} committed locally ({status})")
