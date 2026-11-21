#!/usr/bin/env python3
"""blind-e223 (Q239) step 2c: THE MEASURED-CONDITIONS FORECASTS in one table, before any E223 measurement is read (decl-e223's order: the
conditions read -> these forecasts hashed -> the scorer hashed -> the read). Every declared column, per listed run that has a committed
session: decl-e223's 13 (MM1-v3.2, MM1-v3.3, MM1-v3.1, MM1-v3, MM1-v2; REPORTED posimb, L3S, the four compositions, posimb-mask and
AF4 + posimb-mask), 'MM1-v2 (V_mv None, as coded)' beside (READINGS R9), and amendment 1's three (REPORTED mesh, AF4 + mesh and the
reference mask-ceiling), from fc-measured-decl.json and fc-measured-amend.json (each frozen caller unchanged at the run's measured clock,
minion volts and die at start).
Twins per column (the declaration, section c; the amendment, section c): (card, kernel rgm136, arm, format, mask, the mean of the case's
runs' measured clocks to 25 MHz) in the column's TRAINING time configurations, + the energy kind for energy (decl-e223 twin-keys.json
8e90e2c4: the 13 columns; amend-e223 twin-keys-amend1.json b69ba1fe: its 3); 'MM1-v2 (as coded)' carries MM1-v2's. Checked first: at the
nominal clocks this code gives both frozen previews (decl's models-step1.json; the amendment's 135 / 125). A listed case with no committed
run (aifoundry1's cards) is kept with n_runs_with_data 0: NO DATA. Writes forecasts-blind-e223.json (every field) and forecasts-blind-e223.csv
(one row a run and column) at the lane top folder. Desk; stdlib. blind-e221's s02c_merge.py in form.
Run: /usr/bin/python3 -I -B s02c_merge.py <lane dir>
"""
import collections
import csv
import hashlib
import json
import os
import sys
import time

L = os.path.abspath(sys.argv[1])
OUT = os.path.dirname(L)
DECL = os.path.join(OUT, 'decl-e223')
AMD = os.path.join(OUT, 'amend-e223')
S2 = os.path.join(L, 'work', 'step2')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


PINS = {os.path.join(DECL, 'work', 'step1', 'runs-listed.json'): 'ed4595b10697daa0d1923d3fcaca2a04b295e6ccdd0dc2e87e5f77448330004d',
        os.path.join(DECL, 'work', 'step1', 'twin-keys.json'): '8e90e2c44a8846f5ab13f26b69982d78031db8cba22328ac2c7af951387c1a41',
        os.path.join(DECL, 'work', 'step1', 'models-step1.json'): 'ba9fe87a6c8e101e57c63326068845a792aa827a8e476414697b8c9ad2a105b0',
        os.path.join(AMD, 'work', 'step2', 'twin-keys-amend1.json'): 'b69ba1fe730dfb0c5de7b2cbd4379bf2d043b3aacc0a857feb4a9edaf5e69b27',
        os.path.join(DECL, 'FROZEN.txt'): '5551c2d7b7b6b5bc40526997a2d8bcbfe62fc8b1468da514781fa59d7543b850',
        os.path.join(AMD, 'FROZEN.txt'): 'ab32a8d5364ed7a3416162b2e2d23343807c74e24bda79e4c9f2d040035050b2'}
for p, h in PINS.items():
    assert sha(p) == h, p
RL = json.load(open(os.path.join(DECL, 'work', 'step1', 'runs-listed.json')))
TK = json.load(open(os.path.join(DECL, 'work', 'step1', 'twin-keys.json')))
TKA = json.load(open(os.path.join(AMD, 'work', 'step2', 'twin-keys-amend1.json')))
MS1 = json.load(open(os.path.join(DECL, 'work', 'step1', 'models-step1.json')))
AJ = json.load(open(os.path.join(AMD, 'DECLARED-blind-e223-amendment-1.json')))
COND = json.load(open(os.path.join(S2, 'conditions-e223.json')))
FD = json.load(open(os.path.join(S2, 'fc-measured-decl.json')))
FA = json.load(open(os.path.join(S2, 'fc-measured-amend.json')))
for f in ('nominal-check-decl.json', 'nominal-check-amend.json'):
    assert json.load(open(os.path.join(S2, f)))['nominal_check']['VERDICT'].startswith('SAME PROCEDURE'), f
assert json.load(open(os.path.join(S2, 'decl-rerun-compare.json')))['differing'] == 0
assert FD['nominal_selfcheck'] is False and FA['nominal_selfcheck'] is False
MN = collections.OrderedDict([('v32', 'MM1-v3.2'), ('v33', 'MM1-v3.3'), ('v31', 'MM1-v3.1'), ('v3', 'MM1-v3'), ('v2', 'MM1-v2'),
                              ('p', 'MM1-v3.2 + posimb'), ('l', 'MM1-v3.2 + L3S'), ('pa', 'MM1-v3.2 + posimb + AF4'), ('pl', 'MM1-v3.2 + posimb + L3S'),
                              ('al', 'MM1-v3.2 + AF4 + L3S'), ('all3', 'MM1-v3.2 + all three'), ('pm', 'MM1-v3.2 + posimb-mask'),
                              ('apm', 'MM1-v3.2 + AF4 + posimb-mask'), ('v2c', 'MM1-v2 (V_mv None, as coded)'),
                              ('mesh', 'MM1-v3.2 + mesh'), ('amesh', 'MM1-v3.2 + AF4 + mesh'), ('ceil', 'MM1-v3.2 + mask-ceiling')])
MODELS = list(MN)
DECL13 = MODELS[:13]
AMD3 = ['mesh', 'amesh', 'ceil']
REPORTED = [m for m in MODELS if m not in ('v32', 'v33', 'v31', 'v3', 'v2')]
assert [MN[m] for m in DECL13] == FD['models'][:13] and FD['models'][13] == MN['v2c'] and [MN[m] for m in AMD3] == FA['models']
TWIN_OF = {m: MN[m] for m in MODELS}
TWIN_OF['v2c'] = 'MM1-v2'
KEYS = {}
for m in MODELS:
    src = TKA if m in AMD3 else TK
    KEYS[m] = ({tuple(k) for k in src[TWIN_OF[m]]['time_keys']}, {tuple(k) for k in src[TWIN_OF[m]]['energy_keys']})


def f25(f):
    return int(round(float(f) / 25.0) * 25)


# the check: at the nominal clocks (card 1 600, the governed cards 800) this twin code gives both frozen previews
NOMF = {'aifoundry1 card 1': 600, 'aifoundry1 card 0': 800, 'aifoundry2 card 0': 800}
APREV = AJ['metric']['twin_preview_at_nominal_clocks_time_energy']
prev_check = {}
for m in MODELS:
    nt = ne = 0
    for c in RL['cases']:
        kt = (c['card'], c['kernel'], c['arm'], c['fmt'], c['mask'].lower(), NOMF[c['card']])
        nt += kt in KEYS[m][0]
        ne += (kt + (c['kind_energy'],)) in KEYS[m][1]
    if m in AMD3:
        want = APREV[MN[m]]
    else:
        pv = MS1['twin_preview_nominal'][TWIN_OF[m]]
        want = [pv['time_twin_cases_at_nominal_clock'], pv['energy_twin_cases_at_nominal_clock']]
    prev_check[m] = {'time': nt, 'energy': ne, 'frozen_preview': want}
    assert [nt, ne] == list(want), (m, prev_check[m])

ROWS = {}
for k, v in FD['rows'].items():
    ROWS[k] = {MN[m]: v[MN[m]] for m in DECL13 + ['v2c']}
    ROWS[k]['_inputs'] = v['_inputs']
for k, v in FA['rows'].items():
    for m in AMD3:
        ROWS[k][MN[m]] = v[MN[m]]
    for q in ('f', 'V', 't0_c'):
        assert v['_inputs'][q] == ROWS[k]['_inputs'][q], (k, q)
R = RL['runs']
cases = collections.OrderedDict()
for c in RL['cases']:
    rs = [x for x in R if x['case'] == c['case']]
    assert [x['id'] for x in rs] == c['runs'], c['case']
    rd = [x for x in rs if x['id'] in ROWS]
    fs = [COND['runs'][x['id']]['kclock_mhz'] for x in rd]
    f = sum(fs) / len(fs) if fs else None
    o = {'card': c['card'], 'arm': c['arm'], 'arm_label': c['arm_label'], 'fmt': c['fmt'], 'kind': c['kind'], 'kind_energy': c['kind_energy'],
         'mask': c['mask'], 'class': c['class'], 'subfamily': c.get('subfamily'), 'families': c['families'], 'group_mask': c['group_mask'],
         'kernel': c['kernel'], 'n_shires': c['n_shires'], 'MB': c['MB'], 'NB': c['NB'], 'KB': c['KB'], 'ho_sets': c['ho_sets'],
         'maske221': c['maske221'], 'gateset': c['gateset'], 'ops_per_minion_pass': c['ops_per_minion_pass'],
         'n_runs': len(rs), 'runs': c['runs'], 'runs_with_data': [x['id'] for x in rd], 'n_runs_with_data': len(rd),
         'f_mean_mhz': f, 'f25': (f25(f) if f is not None else None), 'sessions': sorted({x['session'] for x in rs})}
    if f is not None:
        kt = (c['card'], c['kernel'], c['arm'], c['fmt'], c['mask'].lower(), o['f25'])
        ke = kt + (c['kind_energy'],)
        o['twin_time'] = {m: kt in KEYS[m][0] for m in MODELS}
        o['twin_energy'] = {m: ke in KEYS[m][1] for m in MODELS}
        r0 = ROWS[rd[0]['id']]
        o['in_scope'] = {'posimb': bool(r0[MN['p']]['in_scope_posimb']), 'posimb-mask': bool(r0[MN['pm']]['in_scope_posimb_mask']),
                         'L3S': bool(r0[MN['l']]['in_domain_l3s']), 'mesh': bool(r0[MN['mesh']]['in_scope_mesh']),
                         'ceiling': bool(r0[MN['ceil']]['in_scope_ceiling'])}
        for x in rd:
            rr = ROWS[x['id']]
            assert (bool(rr[MN['p']]['in_scope_posimb']), bool(rr[MN['pm']]['in_scope_posimb_mask']), bool(rr[MN['l']]['in_domain_l3s']),
                    bool(rr[MN['mesh']]['in_scope_mesh']), bool(rr[MN['ceil']]['in_scope_ceiling'])) == tuple(o['in_scope'].values()), x['id']
    else:
        o['twin_time'] = o['twin_energy'] = None
        o['in_scope'] = None
    cases[c['case']] = o
runs = collections.OrderedDict()
for r in R:
    if r['id'] not in ROWS:
        continue
    cnd = COND['runs'][r['id']]
    o = {'id': r['id'], 'session': r['session'], 'card': r['card'], 'run': r['run'], 'i': r['i'], 'role': r['role'], 'arm_label': r['arm_label'],
         'arm': r['arm'], 'fmt': r['fmt'], 'kind': r['kind'], 'kind_energy': r['kind_energy'], 'mask': r['mask'], 'case': r['case'],
         'class': r['class'], 'subfamily': r.get('subfamily'), 'group_mask': r['group_mask'], 'kernel': r['kernel'],
         'ops_per_minion_pass': r['ops_per_minion_pass'], 'f_mhz': cnd['kclock_mhz'], 'minion_mV': cnd['minion_mV'], 'die_start_c': cnd['die_start_c']}
    for m in MODELS:
        o[m] = ROWS[r['id']][MN[m]]
    o['inputs'] = ROWS[r['id']]['_inputs']
    assert o['inputs']['f'] == float(cnd['kclock_mhz'])
    runs[r['id']] = o
now = time.strftime('%a %d %b %Y %H:%M:%S %Z', time.localtime())
withdata = [c for c in cases.values() if c['n_runs_with_data']]
J = {'what': ("blind-e223 step 2: the frozen forecasts of every declared column (decl-e223's 13, MM1-v2 as coded beside, amendment 1's 3) for "
              "E223's committed listed runs (aifoundry2 card 0: 268 runs, 232 cases, all IN DOMAIN) at their MEASURED conditions (the primary "
              "view's clock, minion volts, die at start), made before any E223 measurement is read; W over idle at a measured op time t = W_A + W_B / t"),
     'made_pst': now, 'python': sys.version.split()[0],
     'declaration_sha256': {'decl-e223 FROZEN.txt': sha(os.path.join(DECL, 'FROZEN.txt')), 'amend-e223 FROZEN.txt': sha(os.path.join(AMD, 'FROZEN.txt'))},
     'inputs_sha256': {f'work/step2/{f}': sha(os.path.join(S2, f)) for f in ('conditions-e223.json', 'fc-measured-decl.json', 'fc-measured-amend.json',
                                                                             'nominal-check-decl.json', 'nominal-check-amend.json', 'decl-rerun-compare.json')},
     'models': MN, 'models_declared': DECL13, 'models_amendment_1': AMD3, 'models_reported': REPORTED, 'twin_flags_of': TWIN_OF,
     'procedure_check': {'decl': json.load(open(os.path.join(S2, 'nominal-check-decl.json')))['nominal_check']['VERDICT'],
                         'amend': json.load(open(os.path.join(S2, 'nominal-check-amend.json')))['nominal_check']['VERDICT']},
     'twin_preview_check_at_nominal_clocks': prev_check,
     'decl_record': {k: v for k, v in FD.items() if k != 'rows'}, 'amend_record': {k: v for k, v in FA.items() if k != 'rows'},
     'twins_summary': {m: {'time_twin_cases': sum(1 for c in withdata if c['twin_time'][m]), 'energy_twin_cases': sum(1 for c in withdata if c['twin_energy'][m]),
                           'cases_with_data': len(withdata)} for m in MODELS},
     'f25_by_card': {f'{k[0]}|{k[1]}': v for k, v in sorted(collections.Counter((c['card'], c['f25']) for c in withdata).items())},
     'cases_by_card': dict(collections.Counter(c['card'] for c in withdata)), 'cases_listed': len(cases), 'cases': cases, 'runs': runs}
JP = os.path.join(L, 'forecasts-blind-e223.json')
json.dump(J, open(JP, 'w'), indent=1, sort_keys=True)
cols = ['id', 'session', 'card', 'run', 'role', 'arm_label', 'arm', 'fmt', 'kind', 'kind_energy', 'mask', 'class', 'subfamily', 'group_mask', 'kernel',
        'ops_per_minion_pass', 'f_mhz', 'minion_mV', 'die_start_c', 'model', 'reported', 'T_op_us', 'cycles_per_op_wall', 'cycles_per_op_mean',
        'seconds_per_pass', 'energy', 'W_A', 'W_B_us', 'W_over_idle_own_t', 'J_over_idle_per_pass', 'factor', 'twin_time', 'twin_energy']
CP = os.path.join(L, 'forecasts-blind-e223.csv')
with open(CP, 'w', newline='') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(cols)
    for rid, o in runs.items():
        c = cases[o['case']]
        head = [o[k] if o[k] is not None else '' for k in cols[:19]]
        for m in MODELS:
            x = o[m]
            w.writerow(head + [MN[m], 'REPORTED' if m in REPORTED else '', repr(x['T_op_us']), repr(x['cyc_wall']), repr(x['cyc_mean']),
                               repr(x['sec_pass']), x['energy'], repr(x['W_A']) if 'W_A' in x else '', repr(x['W_B']) if 'W_B' in x else '',
                               repr(x['W_fc']) if 'W_fc' in x else '', repr(x['J_over_idle_pass']) if 'J_over_idle_pass' in x else '',
                               repr(x['factor']) if 'factor' in x else '', int(c['twin_time'][m]), int(c['twin_energy'][m])])
print('twin preview check at the nominal clocks', json.dumps(prev_check))
print('twins at the measured clocks', json.dumps(J['twins_summary']))
print('f25 by card', json.dumps(J['f25_by_card']))
print('cases with data', len(withdata), 'by class', dict(collections.Counter(c['class'] for c in withdata)), 'runs', len(runs))
for n in ('forecasts-blind-e223.csv', 'forecasts-blind-e223.json'):
    print(sha(os.path.join(L, n)), n)
