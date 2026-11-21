#!/usr/bin/env python3
"""blind-e223 (Q239) step 2r: decl-e223's frozen s02b_nominal.py, re-run UNCHANGED in a process of its own with its own --test switch (output
into this lane's work/step2/decl-rerun/, nothing written in OUT/decl-e223), compared field by field with the frozen work/step2/fc-nominal.json
(ce01e77f): the maker checks A (E224's frozen forecast rows re-made by E224's own Models.forecast) and B (posimb-mask's frozen E222/E224 rows)
and every nominal forecast field. Run: /usr/bin/python3 -I -B s02r_compare.py <lane dir>"""
import hashlib
import json
import os
import sys

L = os.path.abspath(sys.argv[1])
OUT = os.path.dirname(L)
FZ = os.path.join(OUT, 'decl-e223', 'work', 'step2', 'fc-nominal.json')
assert hashlib.sha256(open(FZ, 'rb').read()).hexdigest() == 'ce01e77fec05f13c6bf95464e289bf0bd1ac785e97aa935b8201850b44dd4b50'
A = json.load(open(FZ))
B = json.load(open(os.path.join(L, 'work', 'step2', 'decl-rerun', 'fc-nominal.json')))
n = diff = 0
bad = []
for case, o in A['cases'].items():
    for m, x in o.items():
        y = B['cases'][case][m]
        if set(x) != set(y):
            diff += 1
            bad.append((case, m, 'keys'))
        for k, v in x.items():
            n += 1
            if y.get(k) != v:
                diff += 1
                if len(bad) < 5:
                    bad.append((case, m, k, v, y.get(k)))
out = {'what': "blind-e223: decl-e223's s02b_nominal.py re-run unchanged (--test) against its frozen fc-nominal.json", 'fields_compared': n,
       'differing': diff, 'examples': bad, 'cases': len(A['cases']), 'cases_rerun': len(B['cases']), 'models': A['models'],
       'checks_equal': A['checks'] == B['checks'], 'checks_rerun': B['checks'], 'test_run_flag': B.get('test_run'),
       'frozen_sha256': hashlib.sha256(open(FZ, 'rb').read()).hexdigest()}
fn = os.path.join(L, 'work', 'step2', 'decl-rerun-compare.json')
json.dump(out, open(fn, 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'models'}))
print(hashlib.sha256(open(fn, 'rb').read()).hexdigest(), 'work/step2/decl-rerun-compare.json')
sys.exit(0 if diff == 0 and out['checks_equal'] else 1)
