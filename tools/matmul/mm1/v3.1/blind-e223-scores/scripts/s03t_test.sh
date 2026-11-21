#!/bin/bash
# blind-e223 (Q239) step 3t: the scorer's code test on two stand-in days built from the frozen forecasts alone (no E223 measurement):
# exact (MM1-v3.2's errors 0 by construction) and noise (seeded noise, capped runs, queue failures, a listed run left out of its file).
# Each step one slot job, in turn. blind-e221's s03t_test.sh in form.
set -u
. <WF>/out/blind-e223/scripts/env.sh
for n in exact noise; do
  bash "$L/scripts/run_slot.sh" "step 3s stand-in $n" "$L/scripts/s03s_standin.py" "$L" "$n" > "$L/logs/s03s-standin-$n.log" 2>&1 || { echo "stand-in $n rc $?"; exit 1; }
  bash "$L/scripts/run_slot.sh" "step 3t scorer on the stand-in $n" "$L/scripts/s03_score.py" "$L" --standin "$L/work/standin/$n" > "$L/logs/s03t-score-standin-$n.log" 2>&1
  echo "scorer on stand-in $n rc $?"
done
