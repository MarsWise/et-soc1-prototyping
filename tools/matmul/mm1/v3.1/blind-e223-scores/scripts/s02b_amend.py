#!/usr/bin/env python3
"""blind-e223 (Q239) step 2b-amend: AMENDMENT 1'S THREE COLUMNS AT EACH RUN'S MEASURED CONDITIONS ('MM1-v3.2 + mesh', 'MM1-v3.2 + AF4 + mesh'
and the reference 'MM1-v3.2 + mask-ceiling'), before any E223 measurement is read. The amendment's declared caller is IMPORTED UNCHANGED:
OUT/amend-e223/scripts/s03_forecast.py (ce311758) with sys.argv = ['s03_forecast.py', '<W>/out/amend-e223'], then
forecast_amend1(cases, cond, outd) with cond[key] = {'f', 'V', 't0_c'} (the declaration's footing_1_measured, as the amendment says).
It loads the frozen work copy OUT/amend-e223/work/lab, which is only read. ONE LOADING DEPARTURE (READINGS R10; how a temporary folder is
placed, not what is computed): forecast_amend1 runs the reference's mask_ceiling.py as a subprocess with TMPDIR = <its module L>/work/tmp,
i.e. inside OUT/amend-e223; this lane sets the module's L to its own lane folder after the import, so the ceiling's stage folder goes to
OUT/blind-e223/work/tmp (L is read nowhere else in forecast_amend1: every path it opens was fixed at import). The points and factors files
it writes go to this lane's outd.
Mode --nominal (a self-check, never scored): the 695 cases at the declaration's NOMINAL conditions with check_decl=True, compared field by
field with the frozen work/step3/fc-amend1.json (a6627d88) and forecasts-nominal-e223-amend1.json (d9a9074e).
Desk; numpy single-threaded. Run: /usr/bin/python3 -I -B s02b_amend.py <lane dir> [--nominal]
"""
import collections
import hashlib
import json
import math
import os
import sys
import time

L = os.path.abspath(sys.argv[1])
NOMINAL = '--nominal' in sys.argv[2:]
OUT = os.path.dirname(L)
AMD = os.path.join(OUT, 'amend-e223')
S2 = os.path.join(L, 'work', 'step2')
OUTD = os.path.join(S2, 'amend-nominal' if NOMINAL else 'amend-measured')
os.makedirs(OUTD, exist_ok=True)
T0 = time.time()


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


PINS = {os.path.join(AMD, 'FROZEN.txt'): 'ab32a8d5364ed7a3416162b2e2d23343807c74e24bda79e4c9f2d040035050b2',
        os.path.join(AMD, 'scripts', 's03_forecast.py'): 'ce31175815d5c53dca8a4473f06684a69d1e423a87dfe9e5cf73fe1482872545',
        os.path.join(AMD, 'work', 'step3', 'fc-amend1.json'): 'a6627d8815f05e15ed94757a3617cf59921e377eda2e5c5a3bd401aceb1f4a2e',
        os.path.join(AMD, 'forecasts-nominal-e223-amend1.json'): 'd9a9074eb6558488cf91f15e95dadc2af8b2e411c62a66d8272ec21a8ba6bf80',
        os.path.join(OUT, 'decl-e223', 'work', 'step1', 'runs-listed.json'): 'ed4595b10697daa0d1923d3fcaca2a04b295e6ccdd0dc2e87e5f77448330004d'}
for p, h in PINS.items():
    assert sha(p) == h, p
if not NOMINAL:
    COND = json.load(open(os.path.join(S2, 'conditions-e223.json')))
_argv = sys.argv
sys.argv = ['s03_forecast.py', AMD]
sys.path.insert(0, os.path.join(AMD, 'scripts'))
import s03_forecast as A  # noqa: E402
sys.argv = _argv
assert os.path.normpath(A.L) == os.path.normpath(AMD) and not A.TEST
assert A.MODELS == ['MM1-v3.2 + mesh', 'MM1-v3.2 + AF4 + mesh', 'MM1-v3.2 + mask-ceiling']
A.L = L          # the ceiling subprocess's TMPDIR -> this lane's work/tmp (READINGS R10)
os.makedirs(os.path.join(L, 'work', 'tmp'), exist_ok=True)
rec = {'what': "blind-e223 step 2b-amend: amendment 1's three columns by its caller, imported unchanged, at the " +
       ('declared NOMINAL conditions (self-check)' if NOMINAL else "runs' MEASURED conditions"),
       'nominal_selfcheck': NOMINAL, 'python': sys.version.split()[0], 'numpy': A.np.__version__, 'caller': 'OUT/amend-e223/scripts/s03_forecast.py ce311758',
       'caller_import_record': {k: A.rec[k] for k in ('frozen_files_checked', 'sha256sum_c', 'candidates', 'amendment_sha256')},
       'tmpdir_for_the_ceiling': os.path.join(L, 'work', 'tmp'), 'started_pst': time.strftime('%a %d %b %Y %H:%M:%S %Z', time.localtime(T0))}


def cmp_records(got, want):
    n, diff = 0, []
    assert set(got) == set(want), (len(got), len(want))
    for k in want:
        assert set(got[k]) == set(want[k]), k
        for m in want[k]:
            a, b = got[k][m], want[k][m]
            if set(a) != set(b):
                diff.append((k, m, 'keys', sorted(set(a) ^ set(b))))
                continue
            for f in b:
                n += 1
                if a[f] != b[f] and not (isinstance(a[f], float) and isinstance(b[f], float) and math.isnan(a[f]) and math.isnan(b[f])):
                    diff.append((k, m, f, a[f], b[f]))
    return n, diff


if NOMINAL:
    CASES = [dict(c, key=c['case']) for c in A.RL['cases']]
    out, chk = A.forecast_amend1(CASES, {c['key']: A.NOM[c['card']] for c in CASES}, OUTD, check_decl=True)
    out = json.loads(json.dumps(out))
    FZ = json.load(open(os.path.join(AMD, 'work', 'step3', 'fc-amend1.json')))
    n1, d1 = cmp_records(out, FZ['cases'])
    FJ = json.load(open(os.path.join(AMD, 'forecasts-nominal-e223-amend1.json')))
    n2, d2 = cmp_records(out, FJ['cases'])
    rec['nominal_check'] = {'cases': len(out), 'vs_fc-amend1.json': {'fields': n1, 'differ': len(d1), 'first': d1[:5]},
                            'vs_forecasts-nominal-e223-amend1.json': {'fields': n2, 'differ': len(d2), 'first': d2[:5]},
                            'checks': {k: v for k, v in chk.items() if k != 'mesh_configs_made'},
                            'checks_frozen': FZ['checks'],
                            'mesh_configs_made_equal_frozen': sorted(chk['mesh_configs_made']) == sorted(FZ['made_keys']['mesh_configs_made']),
                            'factors_ceiling_sha256_equal_frozen': chk['factors_ceiling_sha256'] == FZ['checks']['factors_ceiling_sha256'],
                            'VERDICT': ('SAME PROCEDURE: the imported caller re-makes the frozen amendment nominal forecasts bit for bit'
                                        if not d1 and not d2 else 'DIFFERENT')}
    fn = os.path.join(S2, 'nominal-check-amend.json')
    json.dump(rec, open(fn, 'w'), indent=1, sort_keys=True)
    print('nominal self-check', json.dumps({k: v for k, v in rec['nominal_check'].items() if k not in ('checks', 'checks_frozen')})[:1500])
    print('checks', json.dumps(rec['nominal_check']['checks'])[:800])
    print(sha(fn), 'work/step2/nominal-check-amend.json')
    print('seconds', round(time.time() - T0, 1))
    sys.exit(0 if rec['nominal_check']['VERDICT'].startswith('SAME') else 1)

RL = A.RL
runs = [r for r in RL['runs'] if r['id'] in COND['runs'] and not COND['runs'][r['id']]['absent']]
cases, cond = [], {}
for r in runs:
    c = COND['runs'][r['id']]
    f = float(c['kclock_mhz'])
    V = 0.517 if r['card'] == 'aifoundry1 card 1' else ((float(c['minion_mV']) / 1000.0) if c.get('minion_mV') else None)
    t0 = float(c['die_start_c']) if c.get('die_start_c') is not None else 50.0
    cases.append({'key': r['id'], 'card': r['card'], 'arm': r['arm'], 'fmt': r['fmt'], 'kind_energy': r['kind_energy'], 'mask': r['mask'],
                  'ops_per_minion_pass': r['ops_per_minion_pass']})
    cond[r['id']] = {'f': f, 'V': V, 't0_c': t0}
out, chk = A.forecast_amend1(cases, cond, OUTD, check_decl=False)
rows = collections.OrderedDict()
for c in cases:
    o = collections.OrderedDict((m, out[c['key']][m]) for m in A.MODELS)
    o['_inputs'] = dict(cond[c['key']], kernel_arg='rgm136', ops_per_minion_pass=c['ops_per_minion_pass'])
    rows[c['key']] = o
cnt = collections.Counter()
for k, o in rows.items():
    cnt['mesh in scope'] += int(bool(o['MM1-v3.2 + mesh']['in_scope_mesh']))
    cnt['ceiling in scope'] += int(bool(o['MM1-v3.2 + mask-ceiling']['in_scope_ceiling']))
    cnt['AF4 + mesh = mesh (wall, W)'] += int(o['MM1-v3.2 + AF4 + mesh']['cyc_wall'] == o['MM1-v3.2 + mesh']['cyc_wall'] and
                                              abs(o['MM1-v3.2 + AF4 + mesh']['W_fc'] / o['MM1-v3.2 + mesh']['W_fc'] - 1) < 1e-12)
rec['runs'] = len(rows)
rec['counts'] = dict(cnt)
rec['checks'] = {k: v for k, v in chk.items() if k != 'mesh_configs_made'}
rec['made_keys'] = {'mesh_configs_made': chk['mesh_configs_made']}
rec['models'] = list(A.MODELS)
rec['conditions_sha256'] = sha(os.path.join(S2, 'conditions-e223.json'))
rec['rows'] = rows
fn = os.path.join(S2, 'fc-measured-amend.json')
json.dump(rec, open(fn, 'w'), indent=1, sort_keys=True)
print('measured conditions: runs', len(rows), 'counts', json.dumps(rec['counts']))
print('checks', json.dumps(rec['checks'])[:900])
print(sha(fn), 'work/step2/fc-measured-amend.json')
print('seconds', round(time.time() - T0, 1))
