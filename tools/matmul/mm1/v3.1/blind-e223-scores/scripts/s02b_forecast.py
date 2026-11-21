#!/usr/bin/env python3
"""blind-e223 (Q239) step 2b: THE DECLARATION'S 13 COLUMNS AT EACH RUN'S MEASURED CONDITIONS (decl-e223's DECLARED-blind-e223, 'The forecast
procedure', footing_1_measured), before any E223 measurement is read. The declared caller is IMPORTED UNCHANGED, as decl-e223's
result says: sys.argv = ['s02b_nominal.py', '<W>/out/decl-e223']; sys.path.insert(0, '<W>/out/decl-e223/scripts'); import s02b_nominal as N;
N.forecast_cases(cases, cond), cond[key] = {'f', 'V', 't0_c'}. The module checks the declaration's 'work/' input hashes at import and
loads the frozen work copy OUT/decl-e223/work/lab, which is only read (python -B: no bytecode written; the posimb stage folder that E224's
caller makes goes to this lane's work/tmp through TMPDIR).
THE CONDITIONS (work/step2/conditions-e223.json, step 2a): f = the primary view's kclock_mhz; V = the governed cards' rails.minion.mV / 1000
(card 1 0.517 V; the model's own volts at f when absent); t0_c = the run's die_start_c (50 C when absent). One spec a RUN (key = run id),
each run at its own conditions (a case's error is the mean of its runs').
MM1-v2's VOLTS (READINGS R9, decl-e223's own note msg/to-orchestrator-note-v2-volts.txt): the declaration's text says MM1-v2 takes the
governed cards' measured volts (V_mv) through unread_v2_e212.call, as blind-e221's caller did; the frozen caller passes V_mv None at every
condition. The column 'MM1-v2' here follows the text (U2.call with V_mv = the run's minion mV; the call itself drops card 1's), made with the
caller's own N.U2, N.M2 and N.fields_raw; the caller's as-coded output is kept beside as 'MM1-v2 (V_mv None, as coded)', REPORTED. MM1-v2
is in no registered comparison or pass rule.
Mode --nominal (a self-check, never scored): N.forecast_cases on the declaration's 695 cases at its NOMINAL conditions (N.NOM), compared
field by field with the frozen work/step2/fc-nominal.json (ce01e77f, a FROZEN.txt line) and forecasts-nominal-e223.json (aeb174a7).
Desk; numpy single-threaded. Run: /usr/bin/python3 -I -B s02b_forecast.py <lane dir> [--nominal]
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
DECL = os.path.join(OUT, 'decl-e223')
S2 = os.path.join(L, 'work', 'step2')
T0 = time.time()


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


PINS = {os.path.join(DECL, 'FROZEN.txt'): '5551c2d7b7b6b5bc40526997a2d8bcbfe62fc8b1468da514781fa59d7543b850',
        os.path.join(DECL, 'scripts', 's02b_nominal.py'): '266eb6db5608e4dcc276238ef8d857d747d9a3ca0a0773569cf352881bed74c4',
        os.path.join(DECL, 'work', 'step2', 'fc-nominal.json'): 'ce01e77fec05f13c6bf95464e289bf0bd1ac785e97aa935b8201850b44dd4b50',
        os.path.join(DECL, 'forecasts-nominal-e223.json'): 'aeb174a7ea93a73b0baeac3d404fe57013694118dfb39e2963fe1fc388aa424f',
        os.path.join(DECL, 'work', 'step1', 'runs-listed.json'): 'ed4595b10697daa0d1923d3fcaca2a04b295e6ccdd0dc2e87e5f77448330004d'}
for p, h in PINS.items():
    assert sha(p) == h, p
if not NOMINAL:
    COND = json.load(open(os.path.join(S2, 'conditions-e223.json')))
# ---------------------------------------------------------------- the declared caller, imported unchanged
_argv = sys.argv
sys.argv = ['s02b_nominal.py', DECL]
sys.path.insert(0, os.path.join(DECL, 'scripts'))
import s02b_nominal as N  # noqa: E402
sys.argv = _argv
assert os.path.normpath(N.L) == os.path.normpath(DECL) and not N.TEST
assert N.MODELS == ['MM1-v3.2', 'MM1-v3.3', 'MM1-v3.1', 'MM1-v3', 'MM1-v2', 'MM1-v3.2 + posimb', 'MM1-v3.2 + L3S', 'MM1-v3.2 + posimb + AF4',
                    'MM1-v3.2 + posimb + L3S', 'MM1-v3.2 + AF4 + L3S', 'MM1-v3.2 + all three', 'MM1-v3.2 + posimb-mask', 'MM1-v3.2 + AF4 + posimb-mask']
RL = json.load(open(os.path.join(DECL, 'work', 'step1', 'runs-listed.json')))
rec = {'what': 'blind-e223 step 2b: the declaration\'s 13 columns by its caller, imported unchanged, at the ' +
       ('declared NOMINAL conditions (self-check)' if NOMINAL else "runs' MEASURED conditions"),
       'nominal_selfcheck': NOMINAL, 'python': sys.version.split()[0], 'numpy': N.np.__version__, 'caller': 'OUT/decl-e223/scripts/s02b_nominal.py 266eb6db',
       'caller_import_record': {k: N.rec[k] for k in ('sha256sum_c', 'lab_commit', 'candidates')}, 'tmpdir': os.environ.get('TMPDIR'),
       'started_pst': time.strftime('%a %d %b %Y %H:%M:%S %Z', time.localtime(T0))}


def cmp_records(got, want):
    """field-by-field equality of two {key: {model: record}} maps; returns (fields compared, differing list)"""
    n, diff = 0, []
    assert set(got) == set(want), (len(got), len(want))
    for k in want:
        assert set(got[k]) == set(want[k]), k
        for m in want[k]:
            a, b = got[k][m], want[k][m]
            ka, kb = set(a), set(b)
            if ka != kb:
                diff.append((k, m, 'keys', sorted(ka ^ kb)))
                continue
            for f in kb:
                n += 1
                if a[f] != b[f] and not (isinstance(a[f], float) and isinstance(b[f], float) and math.isnan(a[f]) and math.isnan(b[f])):
                    diff.append((k, m, f, a[f], b[f]))
    return n, diff


if NOMINAL:
    CASES = [dict(c, key=c['case']) for c in RL['cases']]
    out, made = N.forecast_cases(CASES, {c['key']: N.NOM[c['card']] for c in CASES})
    out = json.loads(json.dumps(out))      # the frozen file's JSON round trip (floats repr-exact)
    FCN = json.load(open(os.path.join(DECL, 'work', 'step2', 'fc-nominal.json')))
    n1, d1 = cmp_records(out, FCN['cases'])
    FJ = json.load(open(os.path.join(DECL, 'forecasts-nominal-e223.json')))
    n2, d2 = cmp_records(out, FJ['cases'])
    mk = json.loads(json.dumps(made))
    rec['nominal_check'] = {'cases': len(out), 'vs_fc-nominal.json': {'fields': n1, 'differ': len(d1), 'first': d1[:5]},
                            'vs_forecasts-nominal-e223.json': {'fields': n2, 'differ': len(d2), 'first': d2[:5]},
                            'made_keys_equal_frozen (REPORTED: the frozen run made its maker checks first, in the same process)':
                                {k: (sorted(mk.get(k, [])) == sorted(FCN['made_keys'].get(k, [])), len(mk.get(k, [])), len(FCN['made_keys'].get(k, [])))
                                 for k in sorted(set(mk) | set(FCN['made_keys']))},
                            'VERDICT': ('SAME PROCEDURE: the imported caller re-makes the frozen nominal forecasts bit for bit' if not d1 and not d2
                                        else 'DIFFERENT')}
    fn = os.path.join(S2, 'nominal-check-decl.json')
    json.dump(rec, open(fn, 'w'), indent=1, sort_keys=True)
    print('nominal self-check', json.dumps(rec['nominal_check'])[:1500])
    print(sha(fn), 'work/step2/nominal-check-decl.json')
    print('seconds', round(time.time() - T0, 1))
    sys.exit(0 if rec['nominal_check']['VERDICT'].startswith('SAME') else 1)

# ---------------------------------------------------------------- the measured conditions, one spec a run
runs = [r for r in RL['runs'] if r['id'] in COND['runs'] and not COND['runs'][r['id']]['absent']]
PINNED = 'aifoundry1 card 1'
cases, cond, vmv = [], {}, {}
for r in runs:
    c = COND['runs'][r['id']]
    assert c['kclock_mhz'] is not None
    f = float(c['kclock_mhz'])
    if r['card'] == PINNED:
        V = 0.517
    else:
        V = (float(c['minion_mV']) / 1000.0) if c.get('minion_mV') else None
    t0 = float(c['die_start_c']) if c.get('die_start_c') is not None else 50.0
    cases.append({'key': r['id'], 'card': r['card'], 'arm': r['arm'], 'fmt': r['fmt'], 'kind_energy': r['kind_energy'], 'mask': r['mask'],
                  'ops_per_minion_pass': r['ops_per_minion_pass']})
    cond[r['id']] = {'f': f, 'V': V, 't0_c': t0}
    vmv[r['id']] = c.get('minion_mV')
out, made = N.forecast_cases(cases, cond)
V2 = 'MM1-v2'
V2C = 'MM1-v2 (V_mv None, as coded)'
rows = collections.OrderedDict()
for c in cases:
    o = out[c['key']]
    s = cond[c['key']]
    p2 = N.U2.call(N.M2, {'card': c['card'], 'arm': c['arm'], 'fmt': c['fmt'], 'kind': c['kind_energy'], 'mask': c['mask'], 'f': s['f'],
                          'V_mv': vmv[c['key']]})
    x = N.fields_raw(p2, c['ops_per_minion_pass'])
    assert x['energy'] == 'FORECAST' and abs((x['W_A'] + x['W_B'] / x['T_op_us']) / x['W_fc'] - 1) < 1e-9
    r2 = collections.OrderedDict()
    for m in N.MODELS:
        r2[m] = o[m] if m != V2 else x
    r2[V2C] = o[V2]
    r2['_inputs'] = {'f': s['f'], 'V': s['V'], 't0_c': s['t0_c'], 'V_mv_v2': vmv[c['key']], 'kernel_arg': 'rgm136',
                     'ops_per_minion_pass': c['ops_per_minion_pass']}
    rows[c['key']] = r2
# the checks the caller's own form implies, at the measured conditions
chk = collections.Counter()
for k, o in rows.items():
    b = o['MM1-v3.2']
    chk['MM1-v3.3 = MM1-v3.2 (wall, W)'] += (o['MM1-v3.3']['cyc_wall'] == b['cyc_wall'] or abs(o['MM1-v3.3']['cyc_wall'] / b['cyc_wall'] - 1) < 1e-12) and \
        abs(o['MM1-v3.3']['W_fc'] / b['W_fc'] - 1) < 1e-12
    chk['posimb in scope'] += bool(o['MM1-v3.2 + posimb']['in_scope_posimb'])
    chk['posimb-mask in scope'] += bool(o['MM1-v3.2 + posimb-mask']['in_scope_posimb_mask'])
    chk['L3S in domain'] += bool(o['MM1-v3.2 + L3S']['in_domain_l3s'])
    chk['energy FORECAST, every column'] += all(o[m]['energy'] == 'FORECAST' for m in list(N.MODELS) + [V2C])
    chk['MM1-v2 V_mv given'] += o['_inputs']['V_mv_v2'] is not None
    chk['MM1-v2 differs from as-coded (wall)'] += o[V2]['cyc_wall'] != o[V2C]['cyc_wall']
    chk['MM1-v2 differs from as-coded (W)'] += o[V2]['W_fc'] != o[V2C]['W_fc']
rec['runs'] = len(rows)
rec['checks'] = {k: int(v) for k, v in chk.items()}   # numpy bools in two of the sums made them int64: the same counts as ints
rec['made_keys'] = json.loads(json.dumps(made))
rec['models'] = list(N.MODELS) + [V2C]
rec['conditions_sha256'] = sha(os.path.join(S2, 'conditions-e223.json'))
rec['rows'] = rows
NPCONV = collections.Counter()


def npdefault(o):
    """a numpy scalar in a record (e.g. MM1-v2's 'minions' when called with volts) -> the same Python number, exactly (counted)"""
    if hasattr(o, 'item') and not hasattr(o, '__len__'):
        NPCONV[type(o).__name__] += 1
        return o.item()
    raise TypeError(type(o).__name__)


def where_np(x, path=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from where_np(v, path + '/' + str(k))
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            yield from where_np(v, path + f'[{i}]')
    elif hasattr(x, 'item') and not hasattr(x, '__len__'):
        yield path, type(x).__name__


npw = collections.Counter('/'.join(p.split('/')[-2:]) + ' ' + t for p, t in where_np(rows))
rec['numpy_scalars_in_records'] = dict(npw)
fn = os.path.join(S2, 'fc-measured-decl.json')
json.dump(rec, open(fn, 'w'), indent=1, sort_keys=True, default=npdefault)
print('numpy scalars converted to Python numbers for the JSON file (exact):', dict(NPCONV), 'where:', json.dumps(dict(npw))[:600])
print('measured conditions: runs', len(rows), 'checks', json.dumps(rec['checks']))
print('made', json.dumps({k: len(v) for k, v in rec['made_keys'].items()}))
print(sha(fn), 'work/step2/fc-measured-decl.json')
print('seconds', round(time.time() - T0, 1))
