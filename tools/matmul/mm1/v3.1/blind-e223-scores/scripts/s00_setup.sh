#!/bin/bash
# blind-e223 (Q239) step 0a: the lane's record of GitHub main, before anything else. Desk; no device; no ssh; no E223 measurement read
# (this step opens no E223 data file). The frozen models run IN PLACE from the two frozen work copies (OUT/decl-e223/work/lab, by
# decl-e223's declared caller scripts/s02b_nominal.py; OUT/amend-e223/work/lab, by the amendment's caller scripts/s03_forecast.py), which
# are only read; so no archive of the models is made here (step 0b compares both copies with GitHub main's blobs instead).
# LAB is only read (ls-remote, rev-parse, status, log).
set -u
. <WF>/out/blind-e223/scripts/env.sh
echo "start $(ts)"
mkdir -p "$L/work/tmp" "$L/work/step2" "$L/work/step3"
REMOTE=$(timeout 60 git -C "$LAB" ls-remote origin refs/heads/main | cut -f1)
HEAD=$(git -C "$LAB" rev-parse HEAD)
echo "GitHub main $REMOTE ; LAB HEAD $HEAD"
if [ "$REMOTE" != "$HEAD" ]; then echo "LAB HEAD differs from GitHub main: stop"; exit 3; fi
echo "LAB status lines: $(git -C "$LAB" status --porcelain | wc -l)"
if [ -e "$L/work/lab-commit.txt" ]; then echo "work/lab-commit.txt exists already: $(cat "$L/work/lab-commit.txt") (kept, not overwritten)"; else echo "$HEAD" > "$L/work/lab-commit.txt"; fi
echo "--- the last commits on main"
git -C "$LAB" log --format='%h %ci %s' -8 "$HEAD" | cut -c1-160
echo "--- E223's data folders on main (names only)"
git -C "$LAB" ls-tree --name-only "$HEAD" docs/reports/data/ | grep -- '-e223-' || true
echo "--- what changed on main since decl-e223's work copy (c661275c) in the paths it holds (name-status, first 60)"
git -C "$LAB" diff --name-status "$(cat "$D/work/lab-commit.txt")" "$HEAD" -- tools/matmul/mm1 tools/claims-v3/e136 tools/claims-v3/e213 \
  tools/claims-v3/e214 tools/claims-v3/e215 tools/claims-v3/e221 tools/claims-v3/e222 tools/claims-v3/e224 tools/claims-v3/kinds \
  workloads/nocbench/analyze.py | awk '{print $1}' | sort | uniq -c
git -C "$LAB" diff --name-status "$(cat "$D/work/lab-commit.txt")" "$HEAD" -- tools/matmul/mm1 tools/claims-v3/e136 tools/claims-v3/e213 \
  tools/claims-v3/e214 tools/claims-v3/e215 tools/claims-v3/e221 tools/claims-v3/e222 tools/claims-v3/e224 tools/claims-v3/kinds \
  workloads/nocbench/analyze.py | grep -v '^A' | sed -n '1,60p'
echo "(end of the non-addition list)"
echo "end $(ts)"
