"""Run the experiment queue (~/llm/queue.json) unattended, one model at a time.

Per entry: download -> start server -> measurement suite -> sanitized export ->
local git commit -> stop server -> delete this entry's new model files.
Progress is kept in ~/llm/queue-state.json so a reboot resumes at the next
unfinished entry. Failures are recorded and committed, then the queue moves on.
When every entry is done or failed, the default server is restored and the
runner service disables itself.
"""
import json
import re
import os
import shutil
import subprocess
import time
import traceback
import urllib.request
from datetime import date, datetime
from pathlib import Path

import lab_suite
from lab_suite import EntryFailed

HOME = Path.home()
LLM = HOME / "llm"
LAB = HOME / "gb10-llm-lab"
QUEUE = LLM / "queue.json"
STATE = LLM / "queue-state.json"
HF_HUB = HOME / ".cache/huggingface/hub"
STRATA_MODELS = HOME / ".local/share/strata/Strata-data/models"
INFERSSD_MODELS = HOME / ".local/share/inferssd/models"
COLI_MODELS = HOME / "llm/colibri-models"  # small per-entry model dirs made by `coli import` (point at the GGUF)
DELETE_ROOTS = (HF_HUB, STRATA_MODELS, INFERSSD_MODELS, COLI_MODELS)
HF_ENGINES = ("vllm", "llamacpp", "ikllama", "colibri", "prism", "nariq", "dory", "magnitude")  # engines whose weights the runner downloads into the HF cache
TRANSIENT = {"timeout", "command_failed", "server_down", "server_exited", "start_timeout", "network_down"}
MAX_ATTEMPTS = 2
DOWNLOAD_TIMEOUT_S = 14 * 86400  # ~1 MB/s company network: a 500 GB model needs about 6 days
MAX_DOWNLOAD_ATTEMPTS = 6
KEEP_DIRS = {HF_HUB / "models--nvidia--Qwen3.6-35B-A3B-NVFP4"}
EVICTABLE = {"strata-qwen38fn-iq3s": [STRATA_MODELS / "IQ3_S"]}
RESERVE_BYTES = 64 * 2**30
PORTS = {"vllm": 8001, "strata": 8080, "llamacpp": 8002, "ikllama": 8003, "inferssd": 8080, "colibri": 8005, "prism": 8006,
         "nariq": 8007, "dory": 8008, "magnitude": 10100}
VLLM_IMAGE = "vllm/vllm-openai:v0.32.0"
LLAMA_SERVER = LLM / "src/llama.cpp/build/bin/llama-server"
STRATA = HOME / ".local/bin/strata"
IK_SERVER = LLM / "src/ik_llama.cpp/build/bin/llama-server"
PRISM_SERVER = LLM / "src/prism-llama.cpp/build/bin/llama-server"  # Prism ML fork (ternary PTQ1_0/PQ2_0 kernels)
NARI_SERVER = LLM / "src/nari-llama.cpp/build/bin/llama-server"  # Nari Labs fork (NariQ trellis-coded tensor types)
DORY_SERVER = LLM / "src/dory-llama.cpp/build/bin/llama-server"  # NVIDIA fork: looped Dory2 architecture, loops set per run
INFERSSD = HOME / ".local/bin/inferssd"
COLI = LLM / "src/colibri/c/coli"
MAGNITUDE = HOME / ".magnitude/bin/magnitude"  # Nari-style tiered engine: GPU -> RAM -> SSD expert streaming
# engines whose OpenAI-compatible API does not sit at the server root
ENGINE_BASE_PATH = {"magnitude": "/inference"}
CUDA_ENV = {**os.environ, "PATH": f"/usr/local/cuda/bin:{os.environ.get('PATH', '/usr/bin:/bin')}"}


def uses_hf(entry: dict) -> bool:
    """Weights come from the shared HF cache (downloaded by the runner) rather than an engine's own store."""
    return entry["engine"] in HF_ENGINES or (entry["engine"] == "inferssd" and bool(entry.get("hf_include")))


def log(msg: str) -> None:
    print(f"[{datetime.now():%m-%d %H:%M:%S}] {msg}", flush=True)


def run(cmd: list[str], timeout: float | None = None, check: bool = True, env: dict | None = None) -> subprocess.CompletedProcess:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env, check=False)
    except subprocess.TimeoutExpired as exc:
        raise EntryFailed("timeout", f"{' '.join(cmd[:3])} after {timeout}s") from exc
    if check and proc.returncode != 0:
        tail = (proc.stderr or proc.stdout)[-400:]
        raise EntryFailed("command_failed", f"{' '.join(cmd[:4])} rc={proc.returncode} {tail}")
    return proc


def load_json(path: Path, default: dict) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


RESET_FILE = LLM / "queue-reset.txt"  # entry ids to run again, one per line (consumed by the runner)


def write_state(state: dict) -> None:
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(STATE)


def save_record(eid: str, record: dict) -> None:
    """Merge one entry's record into the file so edits made to other entries meanwhile are kept."""
    state = load_json(STATE, {})
    state[eid] = record
    write_state(state)


def apply_resets() -> None:
    if not RESET_FILE.exists():
        return
    ids = {line.strip() for line in RESET_FILE.read_text().splitlines() if line.strip()}
    state = load_json(STATE, {})
    for eid in ids & state.keys():
        log(f"reset {eid} (was {state.pop(eid).get('status')})")
    write_state(state)
    RESET_FILE.unlink()


# ---------- files and disk ----------

SHARED_DIRS = {HF_HUB / "blobs", HF_HUB / ".locks"}


def snapshot_dirs() -> set[Path]:
    """Per-model directories under the model roots (the shared HF blob store is never one of them)."""
    return {p for root in DELETE_ROOTS if root.exists() for p in root.iterdir()
            if p.is_dir() and p not in SHARED_DIRS}


def free_bytes() -> int:
    return shutil.disk_usage(HOME).free


def link_targets(repo_dir: Path) -> set[Path]:
    """Final files behind an HF repo's symlinks (repo blobs link on to the shared hub/blobs store)."""
    return {f.resolve() for f in repo_dir.rglob("*") if f.is_symlink()} if repo_dir.exists() else set()


def kept_paths() -> set[Path]:
    return set(KEEP_DIRS) | SHARED_DIRS | {t for d in KEEP_DIRS for t in link_targets(d)}


def delete_paths(paths: set[Path]) -> list[str]:
    """Delete files/dirs inside the model roots only; never the kept serving model, its blobs or shared dirs."""
    keep, removed = kept_paths(), []
    for p in sorted(paths):
        if not any(root in p.parents for root in DELETE_ROOTS) or p in keep or not p.exists():
            continue
        try:
            if p.is_dir() and not p.is_symlink():
                shutil.rmtree(p)
            else:
                p.unlink()
        except PermissionError:
            remove_as_container_root(p)
        removed.append(p.name)
    return removed


def remove_as_container_root(path: Path) -> None:
    """vLLM runs as root in docker and leaves root-owned files in the HF cache; remove them the same way."""
    if HF_HUB not in path.parents:
        log(f"cannot delete {path}: permission denied outside HF cache")
        return
    rel = path.relative_to(HF_HUB)
    proc = run(["docker", "run", "--rm", "--entrypoint", "rm", "-v", f"{HF_HUB}:/hub", VLLM_IMAGE,
                "-rf", f"/hub/{rel}"], check=False, timeout=600)
    if proc.returncode != 0 or path.exists():
        log(f"could not delete {path}: {proc.stderr[-200:]}")


def entry_files(entry: dict, new_dirs: set[Path]) -> set[Path]:
    """Everything this entry downloaded: HF repo dir + its shared blobs, explicit paths, new strata dirs."""
    paths = set(new_dirs) | {HOME / p for p in entry.get("delete_paths", [])}
    # the staging dir from staged_shards holds a hard link to each part, so leaving it behind would
    # keep the weights on disk after the blobs are unlinked -- a silent leak of the whole model
    paths |= {COLI_MODELS / (entry["id"] + ".parts")}
    # InferSSD with -hf (and any non-Strata engine) also lands in the HF cache's shared blob store
    if entry["engine"] != "strata":
        for repo in repositories(entry):
            paths |= link_targets(repo_dir(repo)) | {repo_dir(repo)}
    return paths


def ensure_disk(entry: dict) -> list[str]:
    need = entry.get("size_bytes", 0) + RESERVE_BYTES
    evicted = []
    for key in entry.get("may_evict", []):
        if free_bytes() >= need:
            break
        evicted += delete_paths({p for p in EVICTABLE.get(key, []) if p.exists()})
    if free_bytes() < need:
        raise EntryFailed("storage_insufficient", f"free {free_bytes() / 1e9:.0f} GB < need {need / 1e9:.0f} GB")
    return evicted


def hf_download(entry: dict) -> None:
    # measured before the fetch: afterwards every entry looks complete, so resume and re-fetch
    # are indistinguishable and the second transfer would go uncounted.
    resumed = bool(bytes_on_disk(entry))
    try:
        for repo in repositories(entry):
            cmd = [str(HOME / ".local/bin/uvx"), "--from", "huggingface_hub[hf_xet]", "hf", "download", repo]
            if repo == entry["repository"]:  # 패턴은 본체에만 적용된다. 드래프트는 통째로 작다.
                for pat in entry.get("hf_include", []):
                    cmd += ["--include", pat]
                for pat in entry.get("hf_exclude", []):
                    cmd += ["--exclude", pat]
            log(f"download {repo}")
            run(cmd, timeout=DOWNLOAD_TIMEOUT_S)
    except EntryFailed as exc:  # slow/flaky network: resumable, retried separately from engine failures
        if not internet_up():
            # the whole network is down (2026-11-27: a 3-day outage burned 16 entries and 478 GB of
            # weekly budget on downloads that never arrived). Wait it out instead of spending a retry.
            log("network down; waiting 30 min without counting a download attempt")
            time.sleep(1800)
            raise EntryFailed("network_down", exc.detail) from exc
        raise EntryFailed("download_failed", exc.detail) from exc
    record_download(entry, resumed)  # charge the weekly budget only for bytes that actually arrived


def internet_up() -> bool:
    """True when huggingface.co answers; used to tell an outage apart from a real download failure."""
    return run(["curl", "-sfI", "--max-time", "20", "https://huggingface.co/api/models/gpt2"],
               check=False).returncode == 0


def hf_snapshot(repo: str) -> Path:
    snaps = sorted((HF_HUB / ("models--" + repo.replace("/", "--")) / "snapshots").glob("*"))
    if not snaps:
        raise EntryFailed("download_missing", repo)
    return snaps[-1]


def digests(entry: dict, new_dirs: set[Path]) -> str:
    if uses_hf(entry):
        snap = hf_snapshot(entry["repository"])
        # first link hop is the repo blob named by the LFS sha256; the final hop is a content-store name
        return "".join(f"{Path(os.readlink(f)).name}  {f.relative_to(snap)}\n" for f in sorted(snap.rglob("*"))
                       if f.is_symlink() and f.suffix in {".gguf", ".safetensors"})
    files = sorted(f for d in new_dirs for f in d.rglob("*.gguf"))
    out = run(["sha256sum", *map(str, files)], timeout=6 * 3600).stdout if files else ""
    for root in (STRATA_MODELS, INFERSSD_MODELS):
        out = out.replace(str(root) + "/", "")
    return out


# ---------- servers ----------

def http_ok(port: int, base_path: str = "") -> bool:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{base_path}/v1/models", timeout=10) as resp:
            return resp.status == 200
    except OSError:
        return False


def served_alias(port: int, base_path: str = "") -> str:
    with urllib.request.urlopen(f"http://127.0.0.1:{port}{base_path}/v1/models", timeout=10) as resp:
        return json.load(resp)["data"][0]["id"]


def wait_until_up(port: int, timeout_s: int, alive) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        if http_ok(port):
            return
        if not alive():
            raise EntryFailed("server_exited", "server process ended before answering")
        time.sleep(15)
    raise EntryFailed("start_timeout", f"no answer on port {port} after {timeout_s}s")


def wait_for_manual_strata() -> None:
    while run(["pgrep", "-f", "strata/terminal/.*setup.py"], check=False).returncode == 0:
        log("an earlier strata setup is still running; waiting")
        time.sleep(60)


def start_vllm(entry: dict):
    run(["docker", "rm", "-f", "lab-vllm"], check=False)
    # same ceiling as the runner unit: an oversized model is OOM-killed inside the container, not the host
    run(["docker", "run", "-d", "--name", "lab-vllm", "--gpus", "all", "--ipc=host", "--memory", "108g", "--memory-swap", "112g",
         "-v", f"{HOME}/.cache/huggingface:/root/.cache/huggingface",
         # a model whose support is not in a vLLM release yet can name its own image (see docs/automation.md)
         # the draft model is already on disk; offline keeps the engine from fetching an uncounted copy
         *(["-e", "HF_HUB_OFFLINE=1"] if entry.get("draft_repository") else []),
         "-p", f"127.0.0.1:{PORTS['vllm']}:8000", entry.get("vllm_image", VLLM_IMAGE), entry["repository"],
         "--served-model-name", entry["id"], "--host", "0.0.0.0", "--port", "8000", *entry.get("vllm_args", [])])
    # Keep the whole log like every other engine. vLLM prints the real cause long before the end, so a
    # 400-line tail misses it (measured 2026-12-04: two Korean-model failures kept only traceback frames),
    # and `docker rm -f` on the next entry takes the container's log with it. The follower ends by itself
    # when the container stops.
    subprocess.Popen(["docker", "logs", "-f", "--timestamps", "lab-vllm"],
                     stdout=server_log(entry), stderr=subprocess.STDOUT)
    inspect = ["docker", "inspect", "-f", "{{.State.Running}}", "lab-vllm"]
    return lambda: run(inspect, check=False).stdout.strip() == "true"


def start_strata(entry: dict):
    wait_for_manual_strata()
    if not http_ok(PORTS["strata"]):
        run([str(STRATA), "launch", *entry["launch"], "--access", "local", "--port", str(PORTS["strata"]),
             "--restart", "--no-tui", "--yes"], timeout=48 * 3600)
    return lambda: run(["pgrep", "-f", "strata --serve"], check=False).returncode == 0


def first_shard(entry: dict) -> Path:
    snap = hf_snapshot(entry["repository"])
    draft = entry.get("draft_file")
    def servable(f: Path) -> bool:
        # mmproj is a vision projector, draft_file is the speculative-decoding draft: neither is the model
        return "mmproj" not in f.name and f.name != draft
    shards = sorted(f for f in snap.rglob("*-00001-of-*.gguf") if servable(f)) \
        or sorted(f for f in snap.rglob("*.gguf") if servable(f))
    if not shards:
        raise EntryFailed("download_missing", "no gguf file")
    return shards[0]


def draft_shard(entry: dict) -> Path | None:
    """The draft model for speculative decoding, when the entry names one in its own repo."""
    name = entry.get("draft_file")
    if not name:
        return None
    found = [f for f in hf_snapshot(entry["repository"]).rglob("*.gguf") if f.name == name]
    if not found:
        raise EntryFailed("download_missing", f"draft {name}")
    return found[0]


def server_log(entry: dict):
    return open(LLM / "logs" / f"{entry['id']}.server.log", "w")


def require(binary: Path) -> None:
    if not binary.exists():
        raise EntryFailed("engine_not_installed", str(binary.relative_to(HOME)))


def start_gguf_server(entry: dict, binary: Path, port: int):
    """llama.cpp-compatible server (mainline or ik_llama.cpp) on the entry's first GGUF shard."""
    require(binary)
    shard = first_shard(entry)
    draft = draft_shard(entry)
    proc = subprocess.Popen([str(binary), "-m", str(shard), "--host", "127.0.0.1", "--port", str(port),
                             "-ngl", "999", "-fa", "on", "--jinja", "--alias", entry["id"],
                             *(["-md", str(draft)] if draft else []), *entry.get("llama_args", [])],
                            stdout=server_log(entry), stderr=subprocess.STDOUT)
    return lambda: proc.poll() is None


def start_magnitude(entry: dict):
    """Magnitude keeps one long-lived service and swaps the loaded model, so only the model changes per entry.

    Model ids are "hf:<repo>/<file>" for a GGUF found in the shared Hugging Face cache, which is where the
    runner already downloads them, so nothing is fetched twice.
    """
    require(MAGNITUDE)
    base = ENGINE_BASE_PATH["magnitude"]
    # the API answers only once a model is loaded, so ask the process table whether the service is up
    if run(["pgrep", "-f", "[m]agnitude serve"], check=False).returncode != 0:
        # `magnitude serve` runs in the foreground and dies on SIGHUP, so detach it into its own session
        subprocess.Popen([str(MAGNITUDE), "serve"], stdout=server_log(entry), stderr=subprocess.STDOUT,
                         stdin=subprocess.DEVNULL, start_new_session=True)
        for _ in range(120):
            if run(["pgrep", "-f", "[m]agnitude serve"], check=False).returncode == 0:
                break
            time.sleep(5)
    # The id is the path *relative to the snapshot dir*, not the bare filename: sharded
    # repos keep their shards in a subdirectory (UD-Q4_K_XL/, ...-IQ4_XS/), and dropping it
    # made every sharded entry fail with "model not found".
    shard = first_shard(entry)
    rel = shard.relative_to(hf_snapshot(entry["repository"])).as_posix()
    model_id = f"hf:{entry['repository']}/{rel}"
    run([str(MAGNITUDE), "models", "load", model_id], timeout=4 * 3600)
    return lambda: http_ok(PORTS["magnitude"], base)


def start_inferssd(entry: dict):
    """With hf_include InferSSD reads the shared HF-cache GGUF (-m); otherwise it downloads its own copy (-hf)."""
    require(INFERSSD)
    # Same trap colibri hit on 12-04: an HF snapshot entry resolves to a content-hash blob, so a
    # split GGUF handed over by path loses its sibling parts. Measured 12-08 -- Qwen4 (2 parts) died
    # on "inconsistent split.tensors.count" pointing at hub/blobs/a0/a019..., because InferSSD saw
    # part 1 claiming 2 parts and could not find part 2 by name. staged_shards hard-links the parts
    # under their real names first, at no extra disk cost.
    source = ["-m", str(staged_shards(entry, first_shard(entry)))] if uses_hf(entry) else ["-hf", entry["repository"]]
    proc = subprocess.Popen([str(INFERSSD), "serve", *source, *entry.get("inferssd_args", [])],
                            stdout=server_log(entry), stderr=subprocess.STDOUT)
    return lambda: proc.poll() is None


def staged_shards(entry: dict, shard: Path) -> Path:
    """coli import records the *resolved* path of the file it is handed, and an HF snapshot entry resolves to
    a content-hash blob, so the sibling parts of a split GGUF can never be found by name: every multi-part
    model imports as part 1 alone. Measured 2026-12-04 -- Qwen3.8-FN IQ4_XS imported 1 of 3 parts (39.7 of
    97.7 GB) and the engine then died on a missing tensor. Hard-link the parts under their real names (same
    filesystem, no extra space) and import from there; with the names intact coli found all 3."""
    if "-00001-of-" not in shard.name:
        return shard
    parts = sorted(shard.parent.glob(shard.name.replace("-00001-of-", "-*-of-")))
    if len(parts) < 2:
        return shard
    stage = COLI_MODELS / (entry["id"] + ".parts")
    stage.mkdir(parents=True, exist_ok=True)
    for part in parts:
        link = stage / part.name
        if not link.exists():
            os.link(part.resolve(), link)
    return stage / parts[0].name


def colibri_import_done(model_dir: Path, shard: Path) -> bool:
    """False when no manifest exists, or when it covers fewer parts than the model really has: a dir left by
    the shard bug above would otherwise be reused forever, since the old guard only asked whether it exists."""
    manifest = model_dir / "gguf.json"
    if not manifest.exists():
        return False
    want = int(shard.name.split("-of-")[1].split(".")[0]) if "-of-" in shard.name else 1
    try:
        return int(json.loads(manifest.read_text(encoding="utf-8")).get("parts", 0)) >= want
    except (ValueError, OSError, TypeError):
        return False


def start_colibri(entry: dict):
    """colibri: import the GGUF in place (a small model dir), build the engine for this machine, then serve."""
    require(COLI)
    shard = first_shard(entry)
    model_dir = COLI_MODELS / entry["id"]
    COLI_MODELS.mkdir(parents=True, exist_ok=True)
    if not colibri_import_done(model_dir, shard):
        shutil.rmtree(model_dir, ignore_errors=True)
        run(["python3", str(COLI), "import", str(staged_shards(entry, shard)), "--out", str(model_dir)],
            timeout=4 * 3600, env=CUDA_ENV)
    # coli build runs make with the Makefile default CUDA=0; force a CUDA rebuild (-B) for this family
    run(["python3", str(COLI), "build", "--model", str(model_dir)], timeout=4 * 3600,
        env={**CUDA_ENV, "CUDA": "1", "MAKEFLAGS": "-B"})
    proc = subprocess.Popen(["python3", str(COLI), "serve", "--model", str(model_dir), "--host", "127.0.0.1",
                             "--port", str(PORTS["colibri"]), "--model-id", entry["id"], "--gpu", "auto",
                             "--auto-tier", *entry.get("colibri_args", [])],
                            stdout=server_log(entry), stderr=subprocess.STDOUT, env=CUDA_ENV)
    return lambda: proc.poll() is None


STARTERS = {
    "vllm": start_vllm,
    "strata": start_strata,
    "llamacpp": lambda e: start_gguf_server(e, LLAMA_SERVER, PORTS["llamacpp"]),
    "ikllama": lambda e: start_gguf_server(e, IK_SERVER, PORTS["ikllama"]),
    "prism": lambda e: start_gguf_server(e, PRISM_SERVER, PORTS["prism"]),
    "nariq": lambda e: start_gguf_server(e, NARI_SERVER, PORTS["nariq"]),
    "dory": lambda e: start_gguf_server(e, DORY_SERVER, PORTS["dory"]),
    "magnitude": lambda e: start_magnitude(e),
    "inferssd": start_inferssd,
    "colibri": start_colibri,
}


def stop_servers() -> None:
    run(["docker", "rm", "-f", "lab-vllm"], check=False)
    run(["docker", "stop", "vllm-qwen36"], check=False)
    run([str(STRATA), "launch", "--stop"], check=False, timeout=300)
    if COLI.exists():
        run(["python3", str(COLI), "stop"], check=False, timeout=120)
    if MAGNITUDE.exists():  # unload the model but leave the service up: loading is the expensive part
        run([str(MAGNITUDE), "models", "stop"], check=False, timeout=300)
    for binary in (LLAMA_SERVER, IK_SERVER, PRISM_SERVER, NARI_SERVER, INFERSSD, COLI.parent):
        run(["pkill", "-f", str(binary)], check=False)
    time.sleep(10)
    free_engine_ports()


def free_engine_ports() -> None:
    """Kill anything still listening on an engine port.

    A leftover server answers the health check of the next entry, which then measures the previous
    model under the new entry's name (2026-11-26: the NariQ binary was missing from the list above,
    so 2.5bpw and 3.0bpw were both measured against the 2.0bpw server). Killing by port does not
    depend on remembering to add each new engine's binary here.
    """
    listening = run(["ss", "-ltnpH"], check=False).stdout
    for port in set(PORTS.values()):
        for line in listening.splitlines():
            if f"127.0.0.1:{port} " in line or f"0.0.0.0:{port} " in line:
                for pid in re.findall(r"pid=(\d+)", line):
                    log(f"stale server on port {port} (pid {pid}); killing")
                    run(["kill", "-9", pid], check=False)
    time.sleep(2)


def engine_log_tail(entry: dict) -> str:
    if entry["engine"] == "vllm":
        # the followed file holds the whole log; ask docker only when the follower never got to write
        path = LLM / "logs" / f"{entry['id']}.server.log"
        text = path.read_text(errors="ignore") if path.exists() and path.stat().st_size else ""
        if not text:
            logs = run(["docker", "logs", "--tail", "400", "lab-vllm"], check=False)
            text = logs.stdout + logs.stderr
        lines = text.splitlines()
        # keep the root-cause lines (vLLM prints the real error long before the final RuntimeError)
        errors = [ln for ln in lines if any(k in ln for k in ("Error", "error", "not supported", "Exception"))]
        return "\n".join(errors[-25:] + ["--- last lines ---"] + lines[-15:])[-4000:]
    if entry["engine"] != "strata":
        path = LLM / "logs" / f"{entry['id']}.server.log"
        return path.read_text(errors="ignore")[-3000:] if path.exists() else ""
    logs = sorted((HOME / ".local/state/strata/launch").glob("*.engine.log"), key=lambda p: p.stat().st_mtime)
    return logs[-1].read_text(errors="ignore")[-3000:] if logs else ""


# ---------- one entry ----------

def run_entry(entry: dict, defaults: dict, state: dict) -> None:
    eid = entry["id"]
    record = state.setdefault(eid, {})
    record.update(status="running", started=datetime.now().isoformat(timespec="seconds"))
    save_record(eid, record)
    before = snapshot_dirs()
    result_dir = LAB / "results" / f"{date.today():%Y-%m-%d}-{eid}"
    failure, alias, evicted = None, None, []
    try:
        wait_for_manual_strata()
        stop_servers()
        evicted = ensure_disk(entry)
        if uses_hf(entry):
            hf_download(entry)
        alive = STARTERS[entry["engine"]](entry)
        wait_until_up(PORTS[entry["engine"]], entry.get("start_timeout_s", defaults["start_timeout_s"]), alive)
        base_path = ENGINE_BASE_PATH.get(entry["engine"], "")
        alias = served_alias(PORTS[entry["engine"]], base_path)
        lab_suite.run_suite(entry, alias, PORTS[entry["engine"]], defaults["step_timeout_s"], base_path)
    except EntryFailed as exc:
        failure = {"kind": exc.kind, "detail": exc.detail[:600], "engine_log_tail": engine_log_tail(entry)}
        log(f"{eid} FAILED {exc}")
    except Exception as exc:  # noqa: BLE001 - a runner bug must fail this entry, not crash-loop the whole queue
        failure = {"kind": "runner_error", "detail": f"{type(exc).__name__}: {exc}"[:600],
                   "engine_log_tail": traceback.format_exc()[-3000:]}
        log(f"{eid} RUNNER ERROR {failure['detail']}")
    new_dirs = snapshot_dirs() - before
    try:
        digest_text = digests(entry, new_dirs)
    except EntryFailed:
        digest_text = ""
    stop_servers()
    lab_suite.export_and_commit(entry, alias, result_dir, failure, digest_text, evicted)
    download_failure = bool(failure) and failure["kind"] == "download_failed"
    attempts = record.get("attempts", 0) + (0 if download_failure else 1)
    dl_attempts = record.get("download_attempts", 0) + (1 if download_failure else 0)
    record["download_attempts"] = dl_attempts
    if failure and failure["kind"] == "network_down":
        # not the entry's fault: leave the counters alone so it is picked again when the link returns
        record.update(status="retry", failure=failure, finished=datetime.now().isoformat(timespec="seconds"))
        save_record(eid, record)
        return
    retry = bool(failure) and ((failure["kind"] in TRANSIENT and attempts < MAX_ATTEMPTS)
                               or (download_failure and dl_attempts < MAX_DOWNLOAD_ATTEMPTS))
    # keep files for a retry, or for a following entry that reuses them on another engine (if installed)
    keep_for = entry.get("keep_for") or []
    keep_for = [keep_for] if isinstance(keep_for, str) else keep_for
    # an engine with no binary path (vLLM runs in docker) is always available, so its files are always reused
    reuse = any(name not in ENGINE_BINARIES or ENGINE_BINARIES[name].exists() for name in keep_for)
    needed = repo_still_queued(entry)
    if needed and not reuse:
        log(f"{eid} keeping weights: another queued entry uses {entry.get('repository')}")
    removed = [] if entry.get("keep") or retry or reuse or needed else delete_paths(entry_files(entry, new_dirs))
    status = "retry" if retry else ("failed" if failure else "done")
    record.update(status=status, attempts=attempts, failure=failure, removed=removed, evicted=evicted,
                  finished=datetime.now().isoformat(timespec="seconds"), result_dir=result_dir.name)
    save_record(eid, record)


def finish_queue() -> None:
    log("queue complete: restoring default server and disabling runner")
    (LLM / "serve-mode").write_text("vllm\n")
    run(["systemctl", "--user", "start", "llm-serve.service"], check=False)
    run(["systemctl", "--user", "restart", "llm-serve.service"], check=False)
    run(["systemctl", "--user", "disable", "lab-runner.service"], check=False)


ENGINE_BINARIES = {"strata": STRATA, "llamacpp": LLAMA_SERVER, "ikllama": IK_SERVER, "prism": PRISM_SERVER, "inferssd": INFERSSD,
                   "colibri": COLI, "nariq": NARI_SERVER, "dory": DORY_SERVER, "magnitude": MAGNITUDE}


def engine_ready(entry: dict) -> bool:
    """False while the entry is on "hold" (e.g. waiting for an engine update that adds the architecture)."""
    if entry.get("hold"):
        return False
    binary = ENGINE_BINARIES.get(entry["engine"])
    return binary is None or binary.exists()


# free = Apache-2.0/MIT, conditional = commercial use with conditions, non_commercial = cannot ship.
# automation/tools/tag_licenses.py writes license_class; docs/licenses.md holds the detail and source URLs.
LICENSE_RANK = {"free": 0, "conditional": 1, "unknown": 1, "non_commercial": 2}


def order_key(entry: dict):
    """Entries whose weights are already on disk run first so an engine chain is not split, then the
    explicit priority, then the licence class (deliverable models before restricted ones), then the
    smallest download.

    "priority" (default 50, lower first) exists because the engine-coverage backfill of 2026-12-08
    queues combinations whose cost and worth pull in opposite directions, and size alone cannot
    order them: a giant SSD-tiered file costs a whole week of download budget and is the least
    likely to serve several agents at once on 121.6 GiB, while a 19 GB file that is already a
    delivery candidate answers a question we actually have to answer. Leave it unset for anything
    that should keep the historical ordering -- every existing entry ties at 50 and falls through
    to the licence and size terms exactly as before."""
    need = download_bytes(entry)
    return (need > 0, entry.get("priority", 50), LICENSE_RANK.get(entry.get("license_class", "unknown"), 1), need)


def repo_still_queued(entry: dict) -> bool:
    """True when an entry that can still run needs the same weights.

    `keep_for` says this by hand, and by hand it gets missed: on 2026-12-17 an entry failed, deleted
    its weights on the way out, and the next entry on the same repository fetched the same 66.6 GB
    again -- 11% of the weekly budget, for a file that had been on the disk minutes earlier. The
    queue already knows the answer, so ask it instead of relying on every entry being annotated.

    Held entries do not count. They may never run, and keeping a 286 GB file for one of them fills
    the disk for everything else. Entries that *can* run are cheap to keep for: weights already on
    disk make an entry's download zero, which sorts it to the front of the queue -- so it is usually
    the very next thing to run.
    """
    queue, state = load_json(QUEUE, {"entries": []}), load_json(STATE, {})
    mine = set(repositories(entry))
    if not mine:
        return False
    return any(other["id"] != entry["id"] and mine & set(repositories(other)) and engine_ready(other)
               for other in pending_entries(queue, state))


def pending_entries(queue: dict, state: dict) -> list[dict]:
    return [e for e in queue["entries"] if state.get(e["id"], {}).get("status") not in ("done", "failed", "skipped")]


LEDGER = LLM / "download-ledger.json"  # [{"id", "bytes", "at"}] of downloads the runner started
WEEK_S = 7 * 86400


def repositories(entry: dict) -> list[str]:
    """Every HF repo this entry needs: its weights, and a speculative-decoding draft model if it has one.

    A draft model is a second set of weights that has to be on disk before the server starts. Left to
    itself the engine would fetch it over the network at startup, which spends weekly budget nobody
    counted and leaves a directory nobody deletes. The runner fetches it, charges it and cleans it up
    with the rest of the entry.
    """
    return [r for r in (entry.get("repository"), entry.get("draft_repository")) if r]


def repo_dir(repo: str) -> Path:
    return HF_HUB / ("models--" + repo.replace("/", "--"))


def bytes_on_disk(entry: dict) -> int:
    """Bytes of this entry's HF repos already fetched. 0 means a fetch transfers the whole file again."""
    return sum(t.stat().st_size for repo in repositories(entry)
               for t in link_targets(repo_dir(repo)) if t.exists())


def needs_download(entry: dict) -> bool:
    """True when the entry's weights are not already on disk (a kept/shared HF repo or Strata/InferSSD store)."""
    if entry["engine"] == "strata" or (entry["engine"] == "inferssd" and not entry.get("hf_include")):
        return not entry.get("cached", False)
    return bytes_on_disk(entry) < 0.95 * entry.get("size_bytes", 0)  # a partial still needs (most of) its budget


def download_bytes(entry: dict) -> int:
    return entry.get("size_bytes", 0) if needs_download(entry) else 0


def download_allowed(entry: dict, budget: dict) -> bool:
    """One weekly byte pool (about one extreme model): anything fits while the pool has room; an item larger
    than the whole pool may start only in a week with no other download."""
    need = download_bytes(entry)
    now = time.time()
    recent = [d for d in load_json(LEDGER, {"downloads": []})["downloads"] if now - d["at"] < WEEK_S]
    if not need:
        return True
    # A repository charged this week is free to *resume*: the part already on disk does not cross the
    # network a second time. Once the weights are evicted, though, the whole file does, so that fetch
    # is charged again -- exempting it hides real traffic and overruns the cap without a warning.
    if any(d.get("repo") == entry["repository"] for d in recent) and bytes_on_disk(entry):
        return True
    used = sum(d["bytes"] for d in recent)
    weekly = budget.get("weekly_bytes", 500e9)
    return used + need <= weekly or (used == 0 and need > weekly)


def record_download(entry: dict, resumed: bool) -> None:
    """Charge one weekly entry per transfer: a resumed download is already charged, but a re-fetch of
    evicted weights crosses the network again and is charged again."""
    ledger = load_json(LEDGER, {"downloads": []})
    now = time.time()
    if resumed and any(d.get("repo") == entry["repository"] and now - d["at"] < WEEK_S for d in ledger["downloads"]):
        return
    ledger["downloads"].append({"id": entry["id"], "repo": entry["repository"], "bytes": entry.get("size_bytes", 0), "at": now})
    tmp = LEDGER.with_suffix(".tmp")
    tmp.write_text(json.dumps(ledger, indent=1), encoding="utf-8")
    tmp.replace(LEDGER)


def main() -> None:
    (LLM / "serve-mode").write_text("none\n")
    while True:
        # re-read both files every entry so queue edits take effect without restarting the runner
        apply_resets()
        queue, state = load_json(QUEUE, {"entries": []}), load_json(STATE, {})
        pending = pending_entries(queue, state)
        if not pending:
            break
        budget = queue["defaults"].get("download_budget", {})
        ready = [e for e in pending if engine_ready(e) and download_allowed(e, budget)]
        # "deferred" follow-ups run only when no regular entry can run now (e.g. all wait for the weekly budget)
        regular = [e for e in ready if not e.get("deferred")]
        pool = regular or ready
        # order: finish what is on disk (engine chains), then unrestricted licences, then the smallest download
        entry = min(pool, key=order_key) if pool else None
        if entry is None:
            # remaining entries wait for an engine or for the weekly download budget: sleep instead of finishing
            log(f"waiting: engines/budget for {len(pending)} entries")
            time.sleep(6 * 3600)
            continue
        log(f"=== {entry['id']} ({entry['engine']}) ===")
        run_entry(entry, queue["defaults"], state)
    finish_queue()


if __name__ == "__main__":
    main()
