#!/usr/bin/env bash
# Round-robin judging over the finalists in configs/league-finalists.json.
#
# Every unordered pair is judged once; a pair already judged in either direction is skipped,
# so the existing vs-reference results carry over instead of being re-run. Codex enforces a
# usage limit: when it is hit, judge_codex writes a summary with judgments=0, so that empty
# file is removed and the script stops. Re-running picks up where it left off.
set -u
cd "$(dirname "$0")/../.."

FINALISTS=${FINALISTS:-configs/league-finalists.json}
WORKERS=${WORKERS:-3}

# macOS ships bash 3.2, which has no `mapfile` — read the list the portable way.
BUNDLES=()
while IFS= read -r line; do
  [ -n "$line" ] && BUNDLES+=("$line")
done < <(python3 -c "
import json
spec = json.load(open('$FINALISTS'))
for entry in spec['finalists']:
    print(entry['bundle'])
")

total=${#BUNDLES[@]}
echo "finalists: $total  ->  pairs: $((total * (total - 1) / 2))"

judged=0
skipped=0
for ((i = 0; i < total; i++)); do
  for ((j = i + 1; j < total; j++)); do
    a=${BUNDLES[$i]}
    b=${BUNDLES[$j]}
    ab="results/_shared/judgments/${a}__vs__${b}.json"
    ba="results/_shared/judgments/${b}__vs__${a}.json"
    if [ -e "$ab" ] || [ -e "$ba" ]; then
      skipped=$((skipped + 1))
      continue
    fi
    for side in "$a:$b" "$b:$a"; do
      cand=${side%%:*}
      ref=${side##*:}
      [ -d "results/$cand/runs/quality-open-ko" ] || { echo "!! $cand has no open-ko answers"; continue 2; }
      [ -d "results/$ref/runs/quality-open-ko" ] || { echo "!! $ref has no open-ko answers"; continue 2; }
    done

    echo "=== [$((judged + skipped + 1))/$((total * (total - 1) / 2))] $a  vs  $b"
    python3 automation/tools/judge_codex.py \
      --candidate "results/$a" --reference "results/$b" --workers "$WORKERS" 2>&1 | tail -2

    n=$(python3 -c "
import json
try:
    d = json.load(open('$ab'))
except Exception:
    print(0); raise SystemExit
s = d if 'win' in d else d.get('summary', {})
print(s.get('judgments', 0))
" 2>/dev/null || echo 0)

    if [ "$n" = "0" ]; then
      rm -f "$ab"
      echo "   no verdicts — stopping (Codex limit?). $judged pairs judged this run; re-run to continue."
      exit 1
    fi
    judged=$((judged + 1))
  done
done

echo "league complete: $judged judged this run, $skipped already on file"
python3 automation/tools/league.py
