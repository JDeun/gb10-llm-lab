#!/usr/bin/env bash
# Judge every result bundle that has open-ko answers but no verdict yet, against the shared reference.
# Codex has a daily usage limit; when it is hit the tool writes a summary with judgments=0, so those
# empty files are removed and the bundle is simply picked up again on the next run.
set -u
cd "$(dirname "$0")/../.."
REF=${REF:-results/2026-11-16-sweep-vllm-qwen36-mtp-conc16}
for answers in results/*/runs/quality-open-ko/results.jsonl; do
  bundle=$(basename "$(dirname "$(dirname "$(dirname "$answers")")")")
  [ -e "results/$bundle/EXCLUDED" ] && continue
  out="results/_shared/judgments/${bundle}__vs__$(basename "$REF").json"
  [ -e "$out" ] && continue
  [ "results/$bundle" = "$REF" ] && continue
  echo "=== $bundle"
  python3 automation/tools/judge_codex.py --candidate "results/$bundle" --reference "$REF" --workers 3 2>&1 | tail -2
  n=$(python3 -c "import json,sys;d=json.load(open('$out'));s=d if 'win' in d else d.get('summary',{});print(s.get('judgments',0))" 2>/dev/null || echo 0)
  if [ "$n" = "0" ]; then
    rm -f "$out"
    echo "   no verdicts (Codex limit?) — stopping; rerun later"
    exit 1
  fi
done
echo "all pending judgments done"
