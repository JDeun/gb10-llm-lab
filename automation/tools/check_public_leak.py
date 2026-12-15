"""Fail if anything internal is about to go into this public repository.

Written after internal material reached the public history on 2026-12-15: a tracker host name,
issue and review numbers, a colleague's name, and verbatim quotes from internal documents. The
check being run at the time looked only for the measurement box's address and API-key shapes, so
none of it was caught.

Two decisions shape this file.

**The site list is not in the repository.** Everything organisation-specific -- host names, domains,
group paths, colleague identifiers, document titles, quoted sentences -- is loaded from a file
outside the working tree. A detector committed alongside the strings it hunts for would publish
them itself, which is precisely the failure it exists to prevent. What stays here describes shapes,
not organisations, so publishing it tells nobody anything.

**results/ is read under stricter rules than our own files.** Those files record what a model
actually produced, so they are evidence and are never edited to satisfy a linter. They are scanned
only for things that cannot be innocent. The distinction is not academic: an earlier draft of this
check matched short identifier fragments inside ordinary English words such as "channel" and
"claiming", a version number 10.5.3, and a gateway address 172.25.0.1 -- all written by the models
under test, none of them ours.

Usage:
    check_public_leak.py              추적 중인 파일 전체 검사
    check_public_leak.py selftest     패턴 자체를 검증
    check_public_leak.py install-hook pre-commit 훅으로 건다
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE_PATTERNS = Path(os.environ.get(
    "LAB_LEAK_PATTERNS", Path.home() / ".config" / "gb10-lab" / "leak-patterns.txt"))

# Generic shapes, safe to publish.
STRICT = [
    (r"\b(?:hf_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}|ghp_[A-Za-z0-9]{20,})", "API 키 형태"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "개인 키"),
    (r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b", "Tailscale 주소"),
    (r"\b[\w-]+\.ts\.net\b", "Tailscale MagicDNS 호스트"),
]
PROSE = [
    (r"\b(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", "사설 IP"),
]

SKIP_DIRS = {".git", "__pycache__", "node_modules"}
BINARY = {".gguf", ".png", ".jpg", ".pdf", ".bundle", ".sqlite"}


def load_site() -> tuple[list, list]:
    """Read the site list: one rule per line, `strict|prose<TAB>regex<TAB>label`.

    A missing file is reported loudly rather than passed over. A check that quietly succeeds because
    its rules were not found is worse than no check, because it is trusted.
    """
    if not SITE_PATTERNS.exists():
        print(f"경고: 사이트 패턴 파일 없음 ({SITE_PATTERNS}) — 일반 패턴만 검사합니다.", file=sys.stderr)
        return [], []
    strict, prose = [], []
    for raw in SITE_PATTERNS.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split("\t")
        scope, pattern = parts[0].strip(), parts[1] if len(parts) > 1 else ""
        label = parts[2].strip() if len(parts) > 2 else "사이트 패턴"
        if not pattern:
            continue
        (strict if scope == "strict" else prose).append((pattern, label))
    return strict, prose


def tracked_files() -> list[Path]:
    """Tracked files plus anything new that is not ignored.

    Plain `ls-files` lists only what git already tracks, so a brand-new file is invisible on the
    very commit that introduces it -- which is the one commit where it matters most. This check
    passed itself that way once, while carrying a real address in its own test fixtures.
    """
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--cached", "--others",
                          "--exclude-standard"], capture_output=True, text=True, check=True)
    seen, paths = set(), []
    for line in out.stdout.splitlines():
        if line and line not in seen:
            seen.add(line)
            paths.append(ROOT / line)
    return paths


def scan(paths: list[Path], strict: list, prose: list) -> list[tuple[str, int, str, str]]:
    hits = []
    for path in paths:
        if path.suffix in BINARY or any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        rel = path.relative_to(ROOT).as_posix()
        rules = strict if rel.startswith("results/") else strict + prose
        for pattern, label in rules:
            for m in re.finditer(pattern, text):
                hits.append((rel, text.count("\n", 0, m.start()) + 1, label, m.group(0)[:60]))
    return hits


def selftest() -> int:
    """Assert that the false positives which actually happened stay silent."""
    s_site, p_site = load_site()
    everywhere = STRICT + s_site
    anywhere = everywhere + PROSE + p_site
    for sample in ["<|channel|>", "B channel 64 kbps", "part 1 claiming 2 parts",
                   "https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF", "CUDA 13.0.88"]:
        for pattern, label in anywhere:
            assert not re.search(pattern, sample), f"오탐: {label} 이 {sample!r} 에 걸림"
    for sample in ["버전 10.5.3 에서", "게이트웨이는 172.25.0.1 입니다"]:
        for pattern, label in everywhere:
            assert not re.search(pattern, sample), f"results/ 오탐: {label} 이 {sample!r} 에 걸림"
    # Positive samples are assembled at run time, never written out whole.
    #
    # Two earlier attempts were both wrong. The first used the real address and host name, so the
    # check shipped a secret inside its own test. The second used invented ones, and then the
    # check flagged its own source -- correctly, since it cannot tell a fixture from a leak.
    # Exempting this file would have been the obvious fix and the wrong one: it would leave a hole
    # exactly where someone might paste a real value. Splitting the literal keeps the check honest
    # about every file, this one included.
    positives = ["hf_" + "a" * 24, "100." + "100.100.100", "example" + ".ts.net",
                 "-----BEGIN RSA PRIVATE " + "KEY-----"]
    for sample in positives:
        assert any(re.search(p, sample) for p, _ in STRICT), f"미탐: {sample!r}"
    print(f"자가 검사 통과 — 일반 {len(STRICT + PROSE)}개, 사이트 {len(s_site + p_site)}개")
    return 0


def install_hook() -> int:
    """Put the check in front of every commit, in this clone.

    Hooks are not version controlled, so each clone installs its own. This repo is written to from
    two machines, and the one that commits most often is an unattended runner.
    """
    hook = ROOT / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(f"#!/bin/sh\nexec python3 {Path(__file__).resolve()}\n", encoding="utf-8")
    hook.chmod(0o755)
    print(f"설치: {hook}")
    return 0


def main() -> int:
    if "selftest" in sys.argv:
        return selftest()
    if "install-hook" in sys.argv:
        return install_hook()
    s_site, p_site = load_site()
    hits = scan(tracked_files(), STRICT + s_site, PROSE + p_site)
    for rel, line, label, text in hits:
        print(f"{rel}:{line}  [{label}]  {text}")
    if hits:
        print(f"\n{len(hits)}건 발견 — 공개 저장소에 올리면 안 됩니다.")
        return 1
    print("사내 참조 없음.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
