#!/usr/bin/env python3
"""blind-e223 (Q239) step 3: THE READ AND THE SCORE, exactly as decl-e223's DECLARED-blind-e223 says (sections 0, a-i; declared 02:19:31 PST,
FROZEN.txt 02:22:09, posted #16.1.1.1 02:23:46) with its DATED AMENDMENT 1 (DECLARED-blind-e223-amendment-1; FROZEN.txt 02:39:02, posted
#16.1.1.1.1 02:40:33: three REPORTED columns), on the measured-conditions forecasts frozen in forecasts-blind-e223.json (hashed in
logs/step2-sha256.txt) and, beside it (REPORTED, deciding nothing), the NOMINAL footing frozen by both (forecasts-nominal-e223.json,
forecasts-nominal-e223-amend1.json). This script is hashed before its first read of any E223 measurement, with READINGS-blind-e223.md (the
readings it makes where the declaration is silent or its text and code differ).
Reads E223's committed data-e223-<s>.json (GitHub main, `git show` of work/lab-commit.txt's commit; copied to work/step3/data/ and hashed),
each session's queue (session/queue.json: ran, rc 0, check exact or approx; t_first_ms) and README (its stated first card command): the
measurement fields now. Scores per run and per case: T1 wall cycles, T2 counter mean, T3 seconds a pass (64 MB NB KB ops a minion x the
op time), E1 W (J) over idle given t (watts at a watts case), E2 J over idle with t forecast, E3 J at rest given t, E4 J at rest with t
forecast; per card and pooled; twins apart (no-twin cases carry the pass rule and the headline); splits per class (PLACE first, EDGE, L3, WIDE,
GATE, KIND, CELL111, SHAPE, ANCHOR), per held-out set (15), MASKE221 (blind-e221's MASK class by its own definition) and outside it,
GATESET, FULL / SUB, format and kind; THE PASS RULE (part A: MM1-v3.2 on the primary footing by E215's rule form on each card over its no-twin
cases; part S NOT APPLICABLE; every other column's part A REPORTED); the comparisons D0 (MM1-v3.3 vs MM1-v3.2: NO DATA by construction),
D1 (MM1-v3.2 vs MM1-v3.1), D2 (MM1-v3.2 vs MM1-v3), D3 (the mask candidates, REPORTED), D4 (L3S, REPORTED), D5 NOT APPLICABLE, and the
amendment's D3a and D3b (REPORTED); REPORTED beside: the classes, the held-out sets, MASKE221, the mask ladders (each subset case against its
whole-chip twin), the governed clock; the label per session (BLIND / UNREAD / POST-READ by the freeze posts' times and the session's first
card command), for the declaration and for the amendment's columns. Checks first that its run selection and readings equal MM1-v3.1's loader
(data_v31.mms_runs_all, from decl-e223's frozen work copy) on the same bytes. A card with no committed session is NO DATA.
Desk; stdlib (the loader imports numpy). Run: /usr/bin/python3 -I -B s03_score.py <lane dir>
   (a stand-in test: ... <lane dir> --standin <dir>, outputs in work/step3-standin-<name>/; never E223's data)
"""
import collections
import csv
import datetime
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import zoneinfo

L = os.path.abspath(sys.argv[1])
STANDIN = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[2] == '--standin' else None   # a stand-in day, never E223
LAB = '<LAB>'
OUT = os.path.dirname(L)
W = os.path.dirname(OUT)
DECL = os.path.join(OUT, 'decl-e223')
AMD = os.path.join(OUT, 'amend-e223')
COMMIT = open(os.path.join(L, 'work', 'lab-commit.txt')).read().strip()
ENV = dict(os.environ, GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='url.https://github.com/.insteadOf', GIT_CONFIG_VALUE_0='<GITHUB_SSH_PREFIX>')
S3 = os.path.join(L, 'work', 'step3' if STANDIN is None else 'step3-standin-' + os.path.basename(STANDIN))
os.makedirs(os.path.join(S3, 'data'), exist_ok=True)
MM1 = os.path.join(DECL, 'work', 'lab', 'tools', 'matmul', 'mm1')
TZ = zoneinfo.ZoneInfo('America/Los_Angeles')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def ts():
    return datetime.datetime.now(TZ).strftime('%a %d %b %Y %H:%M:%S %Z')


def git(*a, text=False):
    return subprocess.run(['git', '-C', LAB] + list(a), check=True, capture_output=True, text=text, env=ENV).stdout


T_START = ts()
# ------------------------------------------------------------------ the frozen inputs, by their logged sha256
PINS = {os.path.join(DECL, 'DECLARED-blind-e223.json'): 'c74dc54746780a8d9a952e871a81510913b5e33c6934bdf6a23ee5124ee76e02',
        os.path.join(DECL, 'DECLARED-blind-e223.md'): 'f2795ec352ca6244e8af2167b5b9742e1c2dad7fa6e844eb6035957b8398b3c7',
        os.path.join(DECL, 'FROZEN.txt'): '5551c2d7b7b6b5bc40526997a2d8bcbfe62fc8b1468da514781fa59d7543b850',
        os.path.join(DECL, 'forecasts-nominal-e223.json'): 'aeb174a7ea93a73b0baeac3d404fe57013694118dfb39e2963fe1fc388aa424f',
        os.path.join(DECL, 'forecasts-nominal-e223.csv'): 'dc47385df5af5db0bf6ba4dcdc49f453506f8df88eb07ee488e3527d3bd32082',
        os.path.join(DECL, 'work', 'step1', 'runs-listed.json'): 'ed4595b10697daa0d1923d3fcaca2a04b295e6ccdd0dc2e87e5f77448330004d',
        os.path.join(DECL, 'work', 'step1', 'bands.json'): '526e6c8b28a3882ee547dfcd8bcee6679eb1eaf04dfe8791bc71bde11f32c00e',
        os.path.join(AMD, 'DECLARED-blind-e223-amendment-1.json'): '5f5f69bfd6f838ccd380b5cd4e6a5781fffff4a1132e25e2f93c53daadb7151f',
        os.path.join(AMD, 'DECLARED-blind-e223-amendment-1.md'): '2c204ce441405dc7305a1c25421be51b099d2cb01a3f2c030ed9e936123f788f',
        os.path.join(AMD, 'FROZEN.txt'): 'ab32a8d5364ed7a3416162b2e2d23343807c74e24bda79e4c9f2d040035050b2',
        os.path.join(AMD, 'forecasts-nominal-e223-amend1.json'): 'd9a9074eb6558488cf91f15e95dadc2af8b2e411c62a66d8272ec21a8ba6bf80',
        os.path.join(AMD, 'forecasts-nominal-e223-amend1.csv'): '938869054af4efdf50f13c1504351134edfa59089ecda0d514d6eab74119c481',
        os.path.join(L, 'forecasts-blind-e223.json'): '1ac385e460646a4e7e91b419f6a70a55fc5f88c0a0971fa6166050545616c79d',
        os.path.join(L, 'forecasts-blind-e223.csv'): 'ad82de4f699ef794885842d770b847eb768d5c2ee1d45ac3c70af109463bf4e8',
        os.path.join(L, 'work', 'step2', 'conditions-e223.json'): '956a76daaad0e51c6b7113898c81adec07c29d9c90b2872903e5655d7225f85a'}
for p, h in PINS.items():
    assert sha(p) == h, p
DJ = json.load(open(os.path.join(DECL, 'DECLARED-blind-e223.json')))
DD = DJ['declaration']
AJ = json.load(open(os.path.join(AMD, 'DECLARED-blind-e223-amendment-1.json')))
FCJ = json.load(open(os.path.join(L, 'forecasts-blind-e223.json')))
FCN = json.load(open(os.path.join(DECL, 'forecasts-nominal-e223.json')))['cases']
FCNA = json.load(open(os.path.join(AMD, 'forecasts-nominal-e223-amend1.json')))['cases']
RL = json.load(open(os.path.join(DECL, 'work', 'step1', 'runs-listed.json')))
BJ = json.load(open(os.path.join(DECL, 'work', 'step1', 'bands.json')))
CONDJ = json.load(open(os.path.join(L, 'work', 'step2', 'conditions-e223.json')))
MN = FCJ['models']
MODELS = ['v32', 'v33', 'v31', 'v3', 'v2', 'p', 'l', 'pa', 'pl', 'al', 'all3', 'pm', 'apm', 'v2c', 'mesh', 'amesh', 'ceil']   # the order (the file's keys are sorted)
assert sorted(MN) == sorted(MODELS)
assert [MN[m] for m in MODELS[:13]] == DJ['models'] and [MN[m] for m in MODELS[5:13]] == DJ['models_reported']
assert [MN[m] for m in ('mesh', 'amesh', 'ceil')] == list(AJ['models_added'].keys()) or \
    sorted(MN[m] for m in ('mesh', 'amesh', 'ceil')) == sorted(AJ['models_added'].keys())
REPORTED_MODELS = FCJ['models_reported']
AMD3 = ('mesh', 'amesh', 'ceil')
TWIN_OF = FCJ['twin_flags_of']
C1, C0, A2 = 'aifoundry1 card 1', 'aifoundry1 card 0', 'aifoundry2 card 0'
CARDS = (C1, C0, A2)
SHORT = {C1: 'a1c1', C0: 'a1c0', A2: 'a2c0'}
LOW = 3.0
BANDS = DD['pass_rule']['bands']
TIES = {c: BJ['cards'][c]['ties'] for c in CARDS}
assert TIES == {C1: {'cycles_ln': 0.005, 'joules_ln': 0.01, 'seconds_ln': 0.005, 'watts_W': 0.1},
                C0: {'cycles_ln': 0.005, 'joules_ln': 0.01, 'seconds_ln': 0.005, 'watts_W': 0.15},
                A2: {'cycles_ln': 0.005, 'joules_ln': 0.02, 'seconds_ln': 0.005, 'watts_W': 0.4}}, TIES   # the declaration's ties_how, literally
assert all(BANDS[c] == {r: BJ['cards'][c]['bands'][r]['band'] for r in ('E1', 'E2', 'E3', 'E4', 'T1', 'T2', 'T3')} | {'watts_W': BJ['cards'][c]['band_w']['band_W']}
           for c in CARDS)
PASS_NUM, PASS_DEN, TOO_FEW, ALPHA = 9, 10, 10, 0.05     # 'at least 90%': 10 x passed >= 9 x n (integer arithmetic, READINGS R3)
SHAPE = re.compile(r'gemmL(\d+)x(\d+)x(\d+):')
CLASSES = tuple(DJ['classes'])
CLASSES_ORDER = ('PLACE', 'EDGE', 'L3', 'WIDE', 'GATE', 'KIND', 'CELL111', 'SHAPE', 'ANCHOR')   # the placements first (section e)
assert sorted(CLASSES) == sorted(CLASSES_ORDER)
HOSETS = tuple(DJ['held_out_sets'])
OKCHK = ('exact', 'approx')
FULLM = '0xffffffff'

# ------------------------------------------------------------------ the read
DATA, QUEUE, README, srcs = {}, {}, {}, {}
for s, d in sorted(CONDJ['sessions'].items()):
    path = d['file']
    qpath = f"{d['folder']}/session/queue.json"
    if STANDIN is None:
        raw = git('show', f'{COMMIT}:{path}')
        qraw = git('show', f'{COMMIT}:{qpath}')
        try:
            README[s] = git('show', f"{COMMIT}:{d['folder']}/README.md", text=True)
        except subprocess.CalledProcessError:
            README[s] = None
    else:
        path = os.path.join(STANDIN, f'data-e223-{s}.json')
        qpath = os.path.join(STANDIN, f'queue-{s}.json')
        raw = open(path, 'rb').read()
        qraw = open(qpath, 'rb').read()
        README[s] = None
    dst = os.path.join(S3, 'data', f'data-e223-{s}.json')
    open(dst, 'wb').write(raw)
    open(os.path.join(S3, 'data', f'queue-{s}.json'), 'wb').write(qraw)
    h = hashlib.sha256(raw).hexdigest()
    srcs[s] = {'path': path, 'sha256': h, 'equal_to_step2a_conditions_read': h == d['sha256'], 'queue_path': qpath,
               'queue_sha256': hashlib.sha256(qraw).hexdigest()}
    if STANDIN is None:
        assert h == d['sha256'], (s, 'the committed file differs from the one step 2a read')
    DATA[s] = json.loads(raw)
    QUEUE[s] = json.loads(qraw)
T_READ = ts()


def queue_entry(s, run):
    for q in QUEUE[s].get('queue') or []:
        if q.get('run') == run:
            return q
    return None


RUNS = FCJ['runs']          # the listed runs of the committed sessions (the forecast table's rows)
CASES = FCJ['cases']        # every listed case (695); those without a committed run carry n_runs_with_data 0
meas = {}
qsel = collections.Counter()
for s, Dj in DATA.items():
    pv = Dj['primary_view']
    byrun = {r['run']: r for r in Dj['runs']}
    for r in [x for x in RUNS.values() if x['session'] == s]:
        x = byrun.get(r['run'])
        if x is None:      # a listed run absent from its file: no data (never imputed)
            meas[r['id']] = {'time_ok': False, 'energy_ok': False, 'capped': False, 'loader_form_ok': False, 'queue_ok': False, 'base_ok': False,
                             'absent': True}
            continue
        v = (x.get('views') or {}).get(pv) or {}
        vals = str(x.get('values') or '')
        gl = bool(SHAPE.match(vals))
        base = bool(x.get('ran') and x.get('role') not in (None, 'null') and x.get('arm') and x.get('shires') and gl and
                    v.get('T_op_us') and v.get('cyc_op_max') and (v.get('n_launch') or 0) >= 1)
        q = queue_entry(s, r['run'])
        rcs = (q or {}).get('rcs') or [(q or {}).get('rc')]
        chks = (q or {}).get('checks') or [(q or {}).get('check')]
        queue_ok = bool(q and q.get('ran') and q.get('rc') == 0 and all(c == 0 for c in rcs) and q.get('check') in OKCHK and all(c in OKCHK for c in chks))
        qsel['queue ok' if queue_ok else 'queue NOT ok'] += 1
        tv = base and queue_ok
        m = {'time_ok': tv, 'energy_ok': False, 'capped': bool(x.get('capped')), 'loader_form_ok': base, 'queue_ok': queue_ok, 'base_ok': base,
             'checks': chks, 'absent': False}
        if tv:
            m.update({'T': float(v['T_op_us']), 'cw': float(v['cyc_op_max']), 'cm': float(v['cyc_op_mean']), 'tp': float(v['t_pass_s']),
                      'f': float(v['kclock_mhz']), 'n_launch': v.get('n_launch')})
            if v.get('dP_w') is not None and v.get('p_mean_w') and not x.get('capped') and x.get('role') != 'time':
                m.update({'energy_ok': True, 'w': float(v['dP_w']), 'pm': float(v['p_mean_w']), 'rest': float(v['p_mean_w']) - float(v['dP_w'])})
        meas[r['id']] = m
assert set(meas) == set(RUNS), (len(meas), len(RUNS))

# ------------------------------------------------------------------ the loader check: MM1-v3.1's own reader on the same bytes
sys.path.insert(0, os.path.join(MM1, 'v3.1'))
import data_v31 as DV  # noqa: E402
D3 = DV.D
lchk = {'card_diffs': 0, 'runs_loader_listed': 0, 'runs_loader_not_listed': 0, 'runs_mine_loader_form_ok': sum(1 for m in meas.values() if m['loader_form_ok']),
        'field_diffs': 0, 'missing': [], 'energy_flag_diffs': 0, 'not_listed_ids': []}
for s in DATA:
    got = DV.mms_runs_all((os.path.join(S3, 'data', f'data-e223-{s}.json'),), 'E223', D3.e212_kind)
    for g in got:
        rid = f"E223|{s}|{g['run']}"
        m = meas.get(rid)
        if m is None:
            lchk['runs_loader_not_listed'] += 1
            lchk['not_listed_ids'].append(rid)
            continue
        lchk['runs_loader_listed'] += 1
        if not m['loader_form_ok']:
            lchk['missing'].append(rid)
            continue
        if not m['time_ok']:
            continue
        for a, b in (('T', 'T'), ('cyc_wall', 'cw'), ('cyc_mean', 'cm'), ('t_gemm', 'tp'), ('f', 'f')):
            lchk['field_diffs'] += (g[a] != m[b])
        if ('w' in g) != m['energy_ok']:
            lchk['energy_flag_diffs'] += 1
        elif 'w' in g:
            lchk['field_diffs'] += (g['w'] != m['w']) + (g['p_rest'] != m['rest'])
        lchk['card_diffs'] += (g['card'] != RUNS[rid]['card'])
lchk['equal'] = (lchk['field_diffs'] == 0 and lchk['card_diffs'] == 0 and not lchk['missing'] and lchk['energy_flag_diffs'] == 0 and
                 lchk['runs_loader_listed'] == lchk['runs_mine_loader_form_ok'] and lchk['runs_loader_not_listed'] == 0)
lchk['queue_condition'] = dict(qsel)
lchk['runs_time_ok_all'] = sum(1 for m in meas.values() if m['time_ok'])
lchk['runs_energy_ok_all'] = sum(1 for m in meas.values() if m['energy_ok'])
lchk['runs_capped'] = sum(1 for m in meas.values() if m['capped'])
lchk['runs_absent'] = sum(1 for m in meas.values() if m.get('absent'))
lchk['runs_loader_form_but_queue_not_ok'] = sum(1 for m in meas.values() if m['loader_form_ok'] and not m['queue_ok'])


# ------------------------------------------------------------------ the two footings: each run's forecast per column
def primary_fc(rid, m):
    return RUNS[rid][m]


def nominal_fc(rid, m):
    """the frozen nominal forecast of the run's case (every run of a case at the same nominal conditions): decl-e223's 13 columns from
    forecasts-nominal-e223.json, the amendment's 3 from forecasts-nominal-e223-amend1.json; 'MM1-v2 (as coded)' = the frozen MM1-v2 column
    (at the nominal footing the declaration's text and code agree: V None, the model's own volts)"""
    cid = RUNS[rid]['case']
    if m in AMD3:
        base = FCNA[cid][MN[m]]
    else:
        base = FCN[cid]['MM1-v2' if m == 'v2c' else MN[m]]
    o = {k: base[k] for k in ('T_op_us', 'cyc_wall', 'cyc_mean', 'sec_pass')}
    if base.get('energy') == 'FORECAST':
        o.update({'energy': 'FORECAST', 'W_A': base['W_A'], 'W_B': base['W_B'], 'W_fc': base['W_fc']})
    else:
        o['energy'] = base.get('energy') or 'NOT FORECAST'
    return o


def lnabs(e):
    return abs(math.log(1.0 + e))


def mean(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def st(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    n = len(v)
    return {'n': n, 'rms_pct': 100 * math.sqrt(sum(x * x for x in v) / n), 'bias_pct': 100 * sum(v) / n}


def sta(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    n = len(v)
    return {'n': n, 'rms_W': math.sqrt(sum(x * x for x in v) / n), 'bias_W': sum(v) / n}


def sign_p(k, n):
    if n == 0:
        return None
    lo = min(k, n - k)
    tail = sum(math.comb(n, i) for i in range(lo + 1)) / 2.0 ** n
    return min(1.0, 2.0 * tail)


def decide(npos, nneg, na, nb, n_cases, too_few=TOO_FEW):
    """the declared test (section d): NO DATA with no UNTIED case (the declaration's own reading at D0 and the amendment's H2: 'reads NO DATA
    (no untied case)'); TOO FEW under 10 untied cases; else the exact two-sided sign test (READINGS R4)"""
    n = npos + nneg
    if n == 0:
        return 'NO DATA', None
    p = sign_p(npos, n)
    if n < too_few:
        return 'TOO FEW', p
    if p < ALPHA and npos > nneg:
        return f'{na} BETTER', p
    if p < ALPHA and nneg > npos:
        return f'{nb} BETTER', p
    return 'NOT DECIDED', p


QT = ('wall', 'mean', 'sec')
QE = ('E1', 'E2', 'E3', 'E4')
RULEQ = {'T1': 'wall', 'T2': 'mean', 'T3': 'sec', 'E1': 'E1', 'E2': 'E2', 'E3': 'E3', 'E4': 'E4'}
HQ = {'H1': 'wall', 'H2': 'mean', 'H3': 'sec', 'H4': 'E1', 'H5': 'E2'}
SCOPES = (('pooled', lambda c: True), (C1, lambda c: c['card'] == C1), (C0, lambda c: c['card'] == C0), (A2, lambda c: c['card'] == A2))
SC4 = ('pooled', C1, C0, A2)
SUBM = lambda c: c['group_mask'] != 'FULL'  # noqa: E731
L3D = lambda c: bool((c.get('in_scope') or {}).get('L3S'))  # noqa: E731
PLACE = lambda c: c['class'] == 'PLACE'  # noqa: E731
MSK = lambda c: bool(c['maske221'])  # noqa: E731
SETS = collections.OrderedDict([('PLACE (the placement class)', PLACE), ('SUB (every subset-mask case)', SUBM), ('MASKE221', MSK)] +
                               [(h, (lambda c, h=h: h in c['ho_sets'])) for h in HOSETS])


def score_footing(FC):
    """every declared figure on one footing (every committed listed run and case); FC(rid, model) gives the run's forecast"""
    rrows = {}
    for rid, fr in RUNS.items():
        m = meas[rid]
        o = {'id': rid, 'session': fr['session'], 'card': fr['card'], 'fmt': fr['fmt'], 'kind': fr['kind'], 'case': fr['case'], 'class': fr['class'],
             'subfamily': fr.get('subfamily'), 'group_mask': fr['group_mask'], 'arm': fr['arm'], 'mask': fr['mask'], 'role': fr['role'],
             'time_ok': m['time_ok'], 'energy_ok': m['energy_ok'], 'capped': m['capped'], 'absent': m.get('absent', False)}
        if m['time_ok']:
            o.update({'meas_T_op_us': m['T'], 'meas_cyc_wall': m['cw'], 'meas_cyc_mean': m['cm'], 'meas_t_pass_s': m['tp'], 'meas_f': m['f'],
                      'f_cond_equal': (fr['f_mhz'] is not None and m['f'] == float(fr['f_mhz']))})
            for mo in MODELS:
                F = FC(rid, mo)
                o[f'{mo}_e_wall'] = F['cyc_wall'] / m['cw'] - 1
                o[f'{mo}_e_mean'] = F['cyc_mean'] / m['cm'] - 1
                o[f'{mo}_e_sec'] = F['sec_pass'] / m['tp'] - 1
        if m['energy_ok']:
            o.update({'meas_w': m['w'], 'meas_rest': m['rest']})
            for mo in MODELS:
                F = FC(rid, mo)
                if F.get('energy') != 'FORECAST':
                    continue
                Wg = F['W_A'] + F['W_B'] / m['T']
                Wf, Tf = F['W_fc'], F['T_op_us']
                o[f'{mo}_Wg'] = Wg
                o[f'{mo}_e_E1'] = Wg / m['w'] - 1
                o[f'{mo}_d_E1'] = Wg - m['w']
                o[f'{mo}_e_E2'] = (Wf * Tf) / (m['w'] * m['T']) - 1
                o[f'{mo}_d_E2'] = Wf - m['w']
                o[f'{mo}_e_E3'] = (m['rest'] + Wg) / (m['rest'] + m['w']) - 1
                o[f'{mo}_e_E4'] = (m['rest'] + Wf) * Tf / ((m['rest'] + m['w']) * m['T']) - 1
        rrows[rid] = o

    crow = {}
    for cid, c in CASES.items():
        if not c['n_runs_with_data']:
            continue
        rs = [rrows[r] for r in c['runs_with_data']]
        tr = [r for r in rs if r['time_ok']]
        er = [r for r in rs if r['energy_ok']]
        o = {'case': cid, 'card': c['card'], 'arm': c['arm'], 'fmt': c['fmt'], 'kind': c['kind'], 'kind_energy': c['kind_energy'], 'mask': c['mask'],
             'class': c['class'], 'subfamily': c.get('subfamily'), 'group_mask': c['group_mask'], 'kernel': c['kernel'], 'n_shires': c['n_shires'],
             'ho_sets': c['ho_sets'], 'maske221': c['maske221'], 'gateset': c['gateset'], 'families': c['families'],
             'n_runs': c['n_runs'], 'n_runs_with_data': c['n_runs_with_data'], 'n_time': len(tr), 'n_energy': len(er), 'f_mean_mhz': c['f_mean_mhz'],
             'f25': c['f25'], 'twin_time': {mo: c['twin_time'][mo] for mo in MODELS}, 'twin_energy': {mo: c['twin_energy'][mo] for mo in MODELS},
             'in_scope': c['in_scope'], 'sessions': c['sessions']}
        if tr:
            o['meas_cyc_wall'] = mean([r['meas_cyc_wall'] for r in tr])
            o['meas_cyc_mean'] = mean([r['meas_cyc_mean'] for r in tr])
            o['meas_T_op_us'] = mean([r['meas_T_op_us'] for r in tr])
            o['meas_t_pass_s'] = mean([r['meas_t_pass_s'] for r in tr])
            o['meas_f_mhz'] = mean([r['meas_f'] for r in tr])
            for mo in MODELS:
                for q in QT:
                    o[f'{mo}_e_{q}'] = mean([r[f'{mo}_e_{q}'] for r in tr])
        if er:
            o['meas_w'] = mean([r['meas_w'] for r in er])
            o['meas_rest'] = mean([r['meas_rest'] for r in er])
            v32g = mean([r.get('v32_Wg') for r in er]) if all('v32_Wg' in r for r in er) else None
            o['v32_Wg_mean'] = v32g
            o['watts_case'] = (v32g is None) or v32g < LOW or o['meas_w'] < LOW
            for mo in MODELS:
                if any(f'{mo}_Wg' not in r for r in er):
                    continue
                o[f'{mo}_Wg_mean'] = mean([r[f'{mo}_Wg'] for r in er])
                for q in ('E1', 'E2'):
                    o[f'{mo}_e_{q}'] = mean([r[f'{mo}_e_{q}'] for r in er])
                    o[f'{mo}_d_{q}'] = mean([r[f'{mo}_d_{q}'] for r in er])
                for q in ('E3', 'E4'):
                    o[f'{mo}_e_{q}'] = mean([r[f'{mo}_e_{q}'] for r in er])
        crow[cid] = o
    CL = list(crow.values())

    def twin_of(c, q, mo):
        return c['twin_time'][mo] if q in QT else c['twin_energy'][mo]

    def cell(cs, mo, q, twin_sel, twin_mo=None):
        tm = twin_mo or mo
        sel = [c for c in cs if (twin_sel is None or twin_of(c, q, tm) == twin_sel)]
        if q in ('E1', 'E2'):
            rel = [c.get(f'{mo}_e_{q}') for c in sel if c.get('n_energy') and not c.get('watts_case')]
            wat = [c.get(f'{mo}_d_{q}') for c in sel if c.get('n_energy') and c.get('watts_case')]
            return {'relative': st(rel), 'watts': sta(wat)}
        if q in QE:
            return st([c.get(f'{mo}_e_{q}') for c in sel if c.get('n_energy')])
        return st([c.get(f'{mo}_e_{q}') for c in sel if c.get('n_time')])

    tables = {}
    for mo in MODELS:
        T = {}
        for q in QT + QE:
            T[q] = {}
            for scope, fn in SCOPES:
                cs = [c for c in CL if fn(c)]
                T[q][scope] = {'all': cell(cs, mo, q, None), 'no_twin': cell(cs, mo, q, False), 'twin': cell(cs, mo, q, True)}
        tables[mo] = T
    # the declared splits (each column, no twin and all): per class (placements first), per held-out set, MASKE221 and outside it,
    # GATESET, FULL / SUB, per format, per kind
    SPL = collections.OrderedDict([(k, (lambda c, k=k: c['class'] == k)) for k in CLASSES_ORDER] +
                                  [(h, (lambda c, h=h: h in c['ho_sets'])) for h in HOSETS] +
                                  [('MASKE221', MSK), ('outside MASKE221', lambda c: not c['maske221']), ('GATESET', lambda c: bool(c['gateset'])),
                                   ('FULL', lambda c: c['group_mask'] == 'FULL'), ('SUB', SUBM),
                                   ('fp32', lambda c: c['fmt'] == 'fp32'), ('fp16', lambda c: c['fmt'] == 'fp16'), ('int8', lambda c: c['fmt'] == 'int8'),
                                   ('zeros', lambda c: c['kind'] == 'zeros'), ('ones', lambda c: c['kind'] == 'ones'),
                                   ('random', lambda c: c['kind'] == 'random')])
    splits = {}
    for mo in MODELS:
        Sx = {}
        for nm, fn in SPL.items():
            for scope, sfn in SCOPES:
                cs = [c for c in CL if fn(c) and sfn(c)]
                Sx[f'{nm}|{scope}'] = {'cases': len(cs), **{q: {'all': cell(cs, mo, q, None), 'no_twin': cell(cs, mo, q, False)} for q in QT + QE}}
        splits[mo] = Sx
    RR = list(rrows.values())
    perrun = {}
    for mo in MODELS:
        P = {}
        for scope, fn in SCOPES:
            rs = [r for r in RR if fn(r)]
            P[scope] = {q: st([r.get(f'{mo}_e_{q}') for r in rs if r['time_ok']]) for q in QT}
            P[scope].update({q: st([r.get(f'{mo}_e_{q}') for r in rs if r['energy_ok'] and r.get('meas_w', 0) >= LOW]) for q in ('E1', 'E2')})
            P[scope].update({q: st([r.get(f'{mo}_e_{q}') for r in rs if r['energy_ok']]) for q in ('E3', 'E4')})
            P[scope]['E1_watts_under_3W'] = sta([r.get(f'{mo}_d_E1') for r in rs if r['energy_ok'] and r.get('meas_w', 99) < LOW])
        perrun[mo] = P
    persession = {}
    for s in sorted({r['session'] for r in RR}):
        rs = [r for r in RR if r['session'] == s]
        persession[s] = {MN[mo]: {'wall': st([r.get(f'{mo}_e_wall') for r in rs if r['time_ok']]),
                                  'E1': st([r.get(f'{mo}_e_E1') for r in rs if r['energy_ok'] and r.get('meas_w', 0) >= LOW]),
                                  'E3': st([r.get(f'{mo}_e_E3') for r in rs if r['energy_ok']])} for mo in ('v32', 'v31', 'v3', 'v2', 'pm', 'mesh')}
        persession[s]['runs'] = len(rs)
        persession[s]['time_ok'] = sum(1 for r in rs if r['time_ok'])
        persession[s]['energy_ok'] = sum(1 for r in rs if r['energy_ok'])

    # -------------------------------------------------------------- the pass rule, part A (MM1-v3.2, its no-twin cases, every class)
    def rule_cells(mo, card, rule, cs_all, twin_mo=None, twin_sel=False):
        q = RULEQ[rule]
        band = BANDS[card][rule]
        bw = BANDS[card]['watts_W']
        tm = twin_mo or mo
        cs = [c for c in cs_all if c['card'] == card and (twin_sel is None or twin_of(c, q, tm) == twin_sel)]
        passed, n, miss = 0, 0, []
        for c in cs:
            if q in QT:
                if not c.get('n_time') or c.get(f'{mo}_e_{q}') is None:
                    continue
                ok = abs(c[f'{mo}_e_{q}']) <= band
            else:
                if not c.get('n_energy') or c.get(f'{mo}_e_{q}') is None:
                    continue
                if q in ('E1', 'E2') and c['watts_case']:
                    ok = abs(c[f'{mo}_d_{q}']) <= bw
                else:
                    ok = abs(c[f'{mo}_e_{q}']) <= band
            n += 1
            passed += ok
            if not ok:
                miss.append(c['case'])
        if n == 0:
            v = 'NO DATA'
        elif n < TOO_FEW:
            v = 'TOO FEW'
        else:
            v = 'PASS' if PASS_DEN * passed >= PASS_NUM * n else 'FAIL'
        return {'verdict': v, 'pass': passed, 'n': n, 'band': band, 'band_W': bw if q in ('E1', 'E2') else None, 'misses': sorted(miss)}

    def part_a(mo, cs_all, twin_sel=False):
        cells = {card: {rule: rule_cells(mo, card, rule, cs_all, twin_sel=twin_sel) for rule in RULEQ} for card in CARDS}
        f = [f'{card} {rule}' for card in CARDS for rule, x in cells[card].items() if x['verdict'] == 'FAIL']
        p = [f'{card} {rule}' for card in CARDS for rule, x in cells[card].items() if x['verdict'] == 'PASS']
        return cells, ('FAIL' if f else ('PASS' if p else 'NOT DECIDED')), f, p

    partA, partA_v = {}, {}
    for mo in MODELS:
        cells, v, f, p = part_a(mo, CL)
        partA[mo] = cells
        partA_v[mo] = {'verdict': v, 'fails': f, 'passes': p}
    A_verdict, fails, passes = partA_v['v32']['verdict'], partA_v['v32']['fails'], partA_v['v32']['passes']
    beside = {}
    for nm, fn in SPL.items():
        cs = [c for c in CL if fn(c)]
        cells, v, f, p = part_a('v32', cs)
        beside[nm] = {'verdict_on_these_cases_alone': v, 'fails': f,
                      **{card: {rule: {k: x for k, x in cells[card][rule].items() if k != 'misses'} for rule in RULEQ} for card in CARDS}}
    for nm, sel in (('twins (the twin cases only)', True), ('all cases (twins included)', None)):
        cells, v, f, p = part_a('v32', CL, twin_sel=sel)
        beside[nm] = {'verdict_on_these_cases_alone': v, 'fails': f,
                      **{card: {rule: {k: x for k, x in cells[card][rule].items() if k != 'misses'} for rule in RULEQ} for card in CARDS}}
    VERDICT = A_verdict   # part S NOT APPLICABLE: the verdict is part A's (PASS / FAIL / NOT DECIDED)

    # -------------------------------------------------------------- the comparisons (sign tests; each its own verdict)
    def hh(a, b, rule, scope, sel=lambda c: True, neither_twin=False):
        q = HQ[rule]
        cs = [c for c in CL if (scope == 'pooled' or c['card'] == scope) and sel(c)]
        npos = nneg = nt = 0
        dl = []
        for c in cs:
            if neither_twin and (twin_of(c, q, a) or twin_of(c, q, b)):
                continue
            tie = TIES[c['card']]
            if q in QT:
                if not c.get('n_time'):
                    continue
                ea, eb = c.get(f'{a}_e_{q}'), c.get(f'{b}_e_{q}')
                if ea is None or eb is None:
                    continue
                d = lnabs(eb) - lnabs(ea)
                t = tie['seconds_ln'] if q == 'sec' else tie['cycles_ln']
            else:
                if not c.get('n_energy') or c.get(f'{a}_e_{q}') is None or c.get(f'{b}_e_{q}') is None:
                    continue
                if c['watts_case']:
                    d = abs(c[f'{b}_d_{q}']) - abs(c[f'{a}_d_{q}'])
                    t = tie['watts_W']
                else:
                    d = lnabs(c[f'{b}_e_{q}']) - lnabs(c[f'{a}_e_{q}'])
                    t = tie['joules_ln']
            dl.append(d)
            if d > t:
                npos += 1
            elif d < -t:
                nneg += 1
            else:
                nt += 1
        v, p = decide(npos, nneg, MN[a], MN[b], len(dl))
        return {'verdict': v, 'p': p, 'closer_A': npos, 'closer_B': nneg, 'ties': nt, 'n': len(dl), 'mean_d': (sum(dl) / len(dl) if dl else None)}

    def block(a, b, rules, sel=lambda c: True):
        return {'every case (twins included)': {rule: {scope: hh(a, b, rule, scope, sel) for scope in SC4} for rule in rules},
                'cases twin for neither (REPORTED)': {rule: {scope: hh(a, b, rule, scope, sel, True) for scope in SC4} for rule in rules}}

    D = collections.OrderedDict()
    D['D0 MM1-v3.3 vs MM1-v3.2'] = block('v33', 'v32', tuple(HQ))
    for key, (a, b) in (('D1 MM1-v3.2 vs MM1-v3.1', ('v32', 'v31')), ('D2 MM1-v3.2 vs MM1-v3', ('v32', 'v3'))):
        D[key] = block(a, b, tuple(HQ))
        D[key + ' per class (REPORTED)'] = {k: {rule: {scope: hh(a, b, rule, scope, lambda c, k=k: c['class'] == k) for scope in SC4} for rule in HQ}
                                            for k in CLASSES_ORDER}
        D[key + ' per held-out set (REPORTED)'] = {h: {rule: {scope: hh(a, b, rule, scope, lambda c, h=h: h in c['ho_sets']) for scope in SC4}
                                                      for rule in HQ} for h in HOSETS}
    H1235 = ('H1', 'H2', 'H3', 'H5')
    D3 = collections.OrderedDict()
    for a, b in (('p', 'v32'), ('pm', 'v32'), ('pm', 'p')):
        D3[f'{MN[a]} vs {MN[b]}'] = {nm: block(a, b, H1235, fn) for nm, fn in SETS.items()}
    D['D3 masks (REPORTED, deciding nothing)'] = D3
    D4 = collections.OrderedDict()
    D4[f"{MN['l']} vs {MN['v32']} (its full-mask cases)"] = block('l', 'v32', tuple(HQ), L3D)
    for a in ('pa', 'pl', 'al', 'all3', 'apm'):
        D4[f"{MN[a]} vs {MN['v32']} (every case; a composition beside)"] = block(a, 'v32', tuple(HQ))
    D['D4 L3S (REPORTED, deciding nothing)'] = D4
    D['D5 switch'] = 'NOT APPLICABLE: E223 has no operand-pattern arm (no designed tile; its kinds are zeros, ones and random)'
    D3a = collections.OrderedDict()
    for a in AMD3:
        D3a[f"{MN[a]} vs {MN['v32']}"] = {nm: block(a, 'v32', H1235, fn) for nm, fn in SETS.items()}
    D['D3a amendment 1: mesh and the reference vs MM1-v3.2 (REPORTED, deciding nothing)'] = D3a
    D3b = collections.OrderedDict()
    for a, b in (('mesh', 'pm'), ('mesh', 'p'), ('ceil', 'mesh'), ('ceil', 'pm')):
        D3b[f'{MN[a]} vs {MN[b]}'] = {nm: block(a, b, H1235, fn) for nm, fn in SETS.items()}
    D['D3b amendment 1: beside (REPORTED, deciding nothing)'] = D3b

    def equal_off(a, scope_key):
        return all(c.get(f'{a}_e_{q}') == c.get(f'v32_e_{q}') for c in CL if not (c.get('in_scope') or {}).get(scope_key) for q in QT + QE)

    construction = {'MM1-v3.3 = MM1-v3.2 at every case and quantity': all(c.get(f'v33_e_{q}') == c.get(f'v32_e_{q}') for c in CL for q in QT + QE),
                    'posimb = MM1-v3.2 off its scope': equal_off('p', 'posimb'),
                    'posimb-mask = MM1-v3.2 off its scope': equal_off('pm', 'posimb-mask'),
                    'L3S = MM1-v3.2 off its domain': equal_off('l', 'L3S'),
                    'mesh = MM1-v3.2 off its scope (time)': all(c.get(f'mesh_e_{q}') == c.get(f'v32_e_{q}') for c in CL
                                                                if not (c.get('in_scope') or {}).get('mesh') for q in QT),
                    'AF4 + mesh = mesh at every case': all(c.get(f'amesh_e_{q}') == c.get(f'mesh_e_{q}') for c in CL for q in QT + QE),
                    'AF4 + posimb-mask = posimb-mask at every case': all(c.get(f'apm_e_{q}') == c.get(f'pm_e_{q}') for c in CL for q in QT + QE),
                    'posimb + AF4 = posimb': all(c.get(f'pa_e_{q}') == c.get(f'p_e_{q}') for c in CL for q in QT + QE),
                    'AF4 + L3S = L3S': all(c.get(f'al_e_{q}') == c.get(f'l_e_{q}') for c in CL for q in QT + QE),
                    'all three = posimb + L3S': all(c.get(f'all3_e_{q}') == c.get(f'pl_e_{q}') for c in CL for q in QT + QE),
                    'the reference H2 = MM1-v3.2 H2': all(c.get('ceil_e_mean') == c.get('v32_e_mean') for c in CL),
                    'E1 of mesh, AF4 + mesh, reference = MM1-v3.2 E1': all(c.get(f'{a}_e_E1') == c.get('v32_e_E1') for c in CL for a in AMD3)}
    return {'VERDICT': VERDICT, 'part_A_verdict': A_verdict, 'part_A_fails': fails, 'part_A_passes': passes,
            'part_S_verdict': 'NOT APPLICABLE (no operand-pattern arm)', 'part_A': partA, 'part_A_verdicts_every_column': partA_v,
            'part_A_beside_REPORTED': beside, 'comparisons': D, 'tables_per_case': tables, 'splits': splits, 'per_run_REPORTED': perrun,
            'per_session_REPORTED': persession, 'by_construction': construction,
            'counts': {'runs': len(rrows), 'time_ok': sum(1 for r in RR if r['time_ok']), 'energy_ok': sum(1 for r in RR if r['energy_ok']),
                       'capped': sum(1 for r in RR if r['capped']), 'absent': sum(1 for r in RR if r['absent']), 'cases': len(CL),
                       'cases_listed': len(CASES), 'cases_without_committed_data': sum(1 for c in CASES.values() if not c['n_runs_with_data']),
                       'cases_with_time': sum(1 for c in CL if c['n_time']), 'cases_with_energy': sum(1 for c in CL if c['n_energy']),
                       'watts_cases': sum(1 for c in CL if c.get('watts_case')), 'f_cond_equal_all': all(r.get('f_cond_equal', True) for r in RR),
                       'no_twin_time_cases_v32': sum(1 for c in CL if c['n_time'] and not c['twin_time']['v32']),
                       'no_twin_energy_cases_v32': sum(1 for c in CL if c['n_energy'] and not c['twin_energy']['v32']),
                       'subset_cases': sum(1 for c in CL if SUBM(c)), 'place_cases': sum(1 for c in CL if PLACE(c)),
                       'maske221_cases': sum(1 for c in CL if MSK(c)), 'l3s_cases': sum(1 for c in CL if L3D(c)),
                       'cases_by_card': dict(collections.Counter(c['card'] for c in CL))},
            '_rrows': rrows, '_crow': crow}


PRIM = score_footing(primary_fc)
NOMI = score_footing(nominal_fc)
watts_diff = sum(1 for k in PRIM['_crow'] if PRIM['_crow'][k].get('watts_case') != NOMI['_crow'][k].get('watts_case'))

# ------------------------------------------------------------------ REPORTED beside (deciding nothing)
CR = PRIM['_crow']
LADM = ('v32', 'v31', 'v3', 'v2', 'p', 'pm', 'mesh', 'ceil')
ladder = []
for cid, c in CR.items():
    if c['group_mask'] == 'FULL':
        continue
    tw = f"{c['card']}|{c['arm']}|{c['fmt']}|{c['kind']}|{FULLM}"
    t = CR.get(tw)
    row = {'case': cid, 'class': c['class'], 'card': c['card'], 'arm': c['arm'], 'fmt': c['fmt'], 'kind': c['kind'], 'mask': c['mask'],
           'n_shires': c['n_shires'], 'maske221': c['maske221'], 'twin_case': tw if t else None}
    if t and c.get('n_time') and t.get('n_time'):
        row['meas_ratio_wall'] = c['meas_cyc_wall'] / t['meas_cyc_wall']
        row['meas_ratio_mean'] = c['meas_cyc_mean'] / t['meas_cyc_mean']
        sr = [r for r in CASES[cid]['runs_with_data'] if meas[r]['time_ok']]
        trr = [r for r in CASES[tw]['runs_with_data'] if meas[r]['time_ok']]
        for mo in LADM:
            fs = mean([RUNS[r][mo]['cyc_wall'] for r in sr])
            ft = mean([RUNS[r][mo]['cyc_wall'] for r in trr])
            fsm = mean([RUNS[r][mo]['cyc_mean'] for r in sr])
            ftm = mean([RUNS[r][mo]['cyc_mean'] for r in trr])
            row[f'{mo}_fc_ratio_wall'] = fs / ft
            row[f'{mo}_ratio_err_wall'] = (fs / ft) / row['meas_ratio_wall'] - 1
            row[f'{mo}_fc_ratio_mean'] = fsm / ftm
            row[f'{mo}_ratio_err_mean'] = (fsm / ftm) / row['meas_ratio_mean'] - 1
    ladder.append(row)
lad_sum = {}
for grp, fn in (('every subset case with a twin', lambda r: True), ('PLACE', lambda r: r['class'] == 'PLACE'), ('MASKE221', lambda r: r['maske221'])) + \
        tuple((k, (lambda r, k=k: r['class'] == k)) for k in CLASSES_ORDER if k != 'PLACE'):
    rows = [r for r in ladder if fn(r) and 'meas_ratio_wall' in r]
    lad_sum[grp] = {'pairs_scored': len(rows), 'meas_ratio_wall_range': ([min(r['meas_ratio_wall'] for r in rows), max(r['meas_ratio_wall'] for r in rows)]
                                                                         if rows else None),
                    **{MN[mo]: {'wall': st([r.get(f'{mo}_ratio_err_wall') for r in rows]), 'mean': st([r.get(f'{mo}_ratio_err_mean') for r in rows])}
                       for mo in LADM}}
gov = {}
NR = NOMI['_rrows']
PRR = PRIM['_rrows']
for card in (C0, A2):
    rs = [r for r in PRR.values() if r['card'] == card and r['time_ok']]
    fs = [r['meas_f'] for r in rs]
    gov[card] = {'runs_time_ok': len(rs), 'clock_min_mhz': min(fs) if fs else None, 'clock_mean_mhz': mean(fs), 'clock_max_mhz': max(fs) if fs else None,
                 'runs_within_25_MHz_of_800': sum(1 for f in fs if abs(f - 800.0) <= 25.0), 'nominal_mhz': 800.0,
                 'MM1-v3.2 wall per run: primary': st([r['v32_e_wall'] for r in rs]),
                 'MM1-v3.2 wall per run: nominal 800 MHz footing': st([NR[r['id']]['v32_e_wall'] for r in rs]),
                 'MM1-v3.2 E1 per run (dP >= 3 W): primary': st([r.get('v32_e_E1') for r in rs if r['energy_ok'] and r['meas_w'] >= LOW]),
                 'MM1-v3.2 E1 per run (dP >= 3 W): nominal footing': st([NR[r['id']].get('v32_e_E1') for r in rs if r['energy_ok'] and r['meas_w'] >= LOW]),
                 'runs': [{'id': r['id'], 'clock_mhz': r['meas_f'], 'nominal_mhz': 800.0, 'v32_e_wall_primary': r['v32_e_wall'],
                           'v32_e_wall_nominal': NR[r['id']]['v32_e_wall']} for r in rs]}

# ------------------------------------------------------------------ the label per session (the declaration, section g; the amendment's g)
POSTS = open(os.path.join(W, 'out', 'orch', 'q239-frozen-posts.txt')).read()
SEEN = os.path.join(W, 'out', 'orch', 'discussion-seen-q188.json')
try:
    SEENJ = [x for x in json.load(open(SEEN)) if isinstance(x, str)]
except (OSError, ValueError):
    SEENJ = []


def fpost(pid, frozen_sha, lane):
    mm = re.search(r'^#' + re.escape(pid) + r' (\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d) PST: ' + lane + r' .*FROZEN\.txt ([0-9a-f]{64})', POSTS, re.M)
    assert mm and mm.group(3) == frozen_sha, (pid, lane)
    o = {'post': '#' + pid, 'record_time_pst': f'{mm.group(1)} {mm.group(2)}', 'names_FROZEN_txt': mm.group(3) == frozen_sha,
         'epoch_record': datetime.datetime.strptime(f'{mm.group(1)} {mm.group(2)}', '%Y-%m-%d %H:%M:%S').replace(tzinfo=TZ).timestamp(),
         'own_time_pst': None}
    for x in SEENJ:
        if x.startswith(f'#16|#{pid}|'):
            t = datetime.datetime.strptime(x.split('|')[2], '%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=datetime.timezone.utc)
            o['own_epoch'] = t.timestamp()
            o['own_time_pst'] = t.astimezone(TZ).strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
    o['epoch_used'] = max(o['epoch_record'], o.get('own_epoch') or 0)   # the later of the two: a session is BLIND only after both
    o['time_used_pst'] = datetime.datetime.fromtimestamp(o['epoch_used'], TZ).strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
    return o


FPOST = {'declaration': fpost('16.1.1.1', '5551c2d7b7b6b5bc40526997a2d8bcbfe62fc8b1468da514781fa59d7543b850', 'decl-e223'),
         'amendment 1': fpost('16.1.1.1.1', 'ab32a8d5364ed7a3416162b2e2d23343807c74e24bda79e4c9f2d040035050b2', 'amend-e223')}
FROZEN_TXT_PST = {'declaration': '2026-11-21 02:22:09', 'amendment 1': '2026-11-21 02:39:02'}
REL = os.path.join(W, 'out', 'orch', 'e223-releases.txt')
claims, releases = collections.defaultdict(list), {}
for ln in open(REL).read().splitlines():
    mm = re.match(r'#([\d.]+) (\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d) PST: (CLAIM|RELEASE)', ln)
    if not mm:
        continue
    t = f'{mm.group(2)} {mm.group(3)}'
    ep = datetime.datetime.strptime(t, '%Y-%m-%d %H:%M:%S').replace(tzinfo=TZ).timestamp()
    if mm.group(4) == 'CLAIM':
        k = re.search(r'\((a[12]c[01]-S\d)', ln)
        if k:
            claims[k.group(1)].append({'post': '#' + mm.group(1), 'time_pst': t, 'epoch': ep})
    else:
        k = re.search(r'sessions/(\d{10})-(a[12]c[01]-S\d)/', ln)
        if k:
            releases[k.group(2)] = {'post': '#' + mm.group(1), 'time_pst': t, 'session_id': f'{k.group(1)}-{k.group(2)}', 'epoch': ep}
labels = {}
for s, d in sorted(CONDJ['sessions'].items()):
    t0 = d['session_id_epoch']
    t0s = datetime.datetime.fromtimestamp(t0, TZ).strftime('%Y-%m-%d %H:%M:%S') if t0 else None
    tf = QUEUE[s].get('t_first_ms')
    tfs = datetime.datetime.fromtimestamp(tf / 1000.0, TZ).strftime('%Y-%m-%d %H:%M:%S.%f')[:-3] if tf else None
    fcc = 'STAND-IN (no README)'
    if STANDIN is None:
        if README[s] is None:
            fcc = 'README NOT READ'
        else:
            mm = re.search(r'first card command[^0-9]{0,60}(\d{1,2}:\d{2}:\d{2}(?:\.\d+)?)', README[s])
            fcc = mm.group(1) if mm else 'NOT FOUND in the README'
    first = (tf / 1000.0) if tf else t0   # the first card command (the queue's t_first_ms), else the session's T0 (its id)
    cls = [c for c in claims.get(s, []) if t0 is None or c['epoch'] <= t0 + 1]   # the claim this session ran under: the last one before its T0
    cl = cls[-1] if cls else None
    lab = {}
    for which, fp in FPOST.items():
        if first is not None and first > fp['epoch_used'] and (cl is None or cl['epoch'] > fp['epoch_used']):
            lab[which] = 'BLIND'
        elif first is not None:
            lab[which] = 'UNREAD (provided no lab lane read its data before the post; else POST-READ)'
        else:
            lab[which] = 'NOT DECIDED (no first datum time)'
    labels[s] = {'label_declaration': lab['declaration'], 'label_amendment_1_columns': lab['amendment 1'], 'session_id': d['session'],
                 'session_T0_pst': t0s, 'first_card_command_pst_queue': tfs, 'first_card_command_pst_README': fcc, 'claim': cl,
                 'claims_for_this_key': claims.get(s, []), 'release': releases.get(s),
                 'minutes_first_datum_after_declaration_post': (round((first - FPOST['declaration']['epoch_used']) / 60.0, 2) if first else None),
                 'minutes_first_datum_after_amendment_post': (round((first - FPOST['amendment 1']['epoch_used']) / 60.0, 2) if first else None),
                 'release_session_id_equals_data': (releases.get(s, {}).get('session_id') == d['session'])}
ALL_BLIND = all(v['label_declaration'] == 'BLIND' and v['label_amendment_1_columns'] == 'BLIND' for v in labels.values())
NOT_COMMITTED = CONDJ['sessions_not_committed']

# ------------------------------------------------------------------ write
out = {'label': ('BLIND (every committed session: its first datum after both freeze posts)' if ALL_BLIND else 'MIXED: see labels'), 'labels': labels,
       'scope': {'committed_sessions': sorted(CONDJ['sessions']), 'sessions_not_committed_NO_DATA': NOT_COMMITTED,
                 'cards_with_data': sorted({r['card'] for r in RUNS.values()}), 'cards_NO_DATA': [c for c in CARDS if c not in {r['card'] for r in RUNS.values()}],
                 'runs_scored': len(RUNS), 'runs_listed': len(RL['runs']), 'cases_with_data': PRIM['counts']['cases'], 'cases_listed': len(CASES)},
       'freeze_posts': FPOST, 'frozen_txt_time_pst': FROZEN_TXT_PST, 'e223_releases_sha256_at_read': sha(REL), 'lane': 'blind-e223', 'round': 'Q239',
       'started_pst': T_START, 'read_pst': T_READ, 'python': sys.version.split()[0], 'sources': srcs, 'loader_check': lchk, 'standin': STANDIN,
       'VERDICT': PRIM['VERDICT'], 'part_A_verdict': PRIM['part_A_verdict'], 'part_A_fails': PRIM['part_A_fails'], 'part_A_passes': PRIM['part_A_passes'],
       'part_S_verdict': PRIM['part_S_verdict'],
       'primary_footing': {k: v for k, v in PRIM.items() if not k.startswith('_')},
       'nominal_footing_REPORTED': {k: v for k, v in NOMI.items() if not k.startswith('_')},
       'watts_set_differs_between_footings_cases': watts_diff,
       'mask_ladders_REPORTED': {'summary': lad_sum, 'pairs': ladder,
                                 'form': 'each subset case / its whole-chip twin (same card, arm, format, kind at 0xffffffff) where E223 runs one: measured '
                                         'ratio of the case-mean cycles an op (wall; counter mean) and each column\'s forecast ratio of its case-mean '
                                         'forecasts (over the runs read for time); error = forecast ratio / measured ratio - 1'},
       'governed_clock_REPORTED': gov,
       'models': MN, 'models_reported': list(REPORTED_MODELS), 'twin_flags_of': TWIN_OF, 'bands': BANDS, 'ties': TIES,
       'not_applicable': {'part S and D5': 'NOT APPLICABLE: no operand-pattern arm', 'AF4': 'acts at no E223 case (no gemmLnc arm)'}}
json.dump(out, open(os.path.join(S3, 'scores-blind-e223.json'), 'w'), indent=1, sort_keys=True)


def fmtv(v):
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, float):
        return repr(v)
    if isinstance(v, (list, tuple)):
        return ';'.join(str(x) for x in v)
    return '' if v is None else v


ccols = ['case', 'card', 'arm', 'fmt', 'kind', 'kind_energy', 'mask', 'class', 'subfamily', 'group_mask', 'n_shires', 'ho_sets', 'maske221', 'gateset',
         'n_runs', 'n_runs_with_data', 'n_time', 'n_energy', 'f_mean_mhz', 'f25', 'meas_f_mhz', 'meas_cyc_wall', 'meas_cyc_mean', 'meas_T_op_us',
         'meas_t_pass_s', 'meas_w', 'meas_rest', 'watts_case']
for mo in MODELS:
    ccols += [f'{mo}_e_wall', f'{mo}_e_mean', f'{mo}_e_sec', f'{mo}_Wg_mean', f'{mo}_e_E1', f'{mo}_d_E1', f'{mo}_e_E2', f'{mo}_d_E2', f'{mo}_e_E3', f'{mo}_e_E4']
tcols = [f'twin_{q}_{mo}' for mo in MODELS for q in ('time', 'energy')]
scols = ['in_scope_posimb', 'in_scope_posimb_mask', 'in_domain_L3S', 'in_scope_mesh', 'in_scope_ceiling']
ncols = [f'nominal_{mo}_e_{q}' for mo in ('v32', 'v31', 'v3', 'v2', 'pm', 'mesh', 'ceil') for q in ('wall', 'sec', 'E1', 'E3')] + ['nominal_watts_case']
with open(os.path.join(S3, 'scores-blind-e223-cases.csv'), 'w', newline='') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(ccols + tcols + scols + ncols)
    for cid, c in PRIM['_crow'].items():
        nc = NOMI['_crow'][cid]
        row = [fmtv(c.get(k)) for k in ccols]
        row += [int(c['twin_' + x.split('_')[1]][x.split('_', 2)[2]]) for x in tcols]
        isc = c.get('in_scope') or {}
        row += [int(bool(isc.get(k))) for k in ('posimb', 'posimb-mask', 'L3S', 'mesh', 'ceiling')]
        row += [fmtv(nc.get(k.replace('nominal_', ''))) for k in ncols]
        w.writerow(row)
rcols = ['id', 'session', 'card', 'fmt', 'kind', 'class', 'subfamily', 'group_mask', 'arm', 'mask', 'role', 'time_ok', 'energy_ok', 'capped', 'absent',
         'meas_f', 'meas_T_op_us', 'meas_cyc_wall', 'meas_cyc_mean', 'meas_t_pass_s', 'meas_w', 'meas_rest']
for mo in MODELS:
    rcols += [f'{mo}_e_wall', f'{mo}_e_mean', f'{mo}_e_sec', f'{mo}_Wg', f'{mo}_e_E1', f'{mo}_e_E2', f'{mo}_e_E3', f'{mo}_e_E4']
with open(os.path.join(S3, 'scores-blind-e223-runs.csv'), 'w', newline='') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(rcols)
    for r in PRIM['_rrows'].values():
        w.writerow([fmtv(r.get(k)) for k in rcols])


def f2(x, nd=2):
    return 'None' if x is None else f'{x:.{nd}f}'


def stx(x):
    if x is None:
        return 'NO DATA'
    if 'relative' in x:
        a, b = x['relative'], x['watts']
        return (f"{f2(a['rms_pct'])}% ({f2(a['bias_pct'], 2)}) n{a['n']}" if a else 'rel NO DATA') + (f"; watts {f2(b['rms_W'], 3)} W ({f2(b['bias_W'], 3)}) n{b['n']}" if b else '')
    return f"{f2(x['rms_pct'])}% ({f2(x['bias_pct'], 2)}) n{x['n']}"


def hz(z):
    return f"{z['verdict']} {z['closer_A']}/{z['closer_B']}/{z['ties']} p={'None' if z['p'] is None else format(z['p'], '.3g')}"


P = PRIM
TX = []
A = TX.append
A(f"blind-e223 (Q239): MM1's frozen models scored on E223 as decl-e223 declared, with dated amendment 1. Read {T_READ}; label {out['label']}.")
A(f"SCOPE: committed sessions {out['scope']['committed_sessions']} ({len(RUNS)} of {len(RL['runs'])} listed runs; {P['counts']['cases']} of {len(CASES)} cases); "
  f"NO DATA (not committed): {NOT_COMMITTED}; cards with no session: {out['scope']['cards_NO_DATA']}.")
for which, fp in FPOST.items():
    A(f"Freeze post ({which}) {fp['post']}: record {fp['record_time_pst']} PST, the post's own time {fp['own_time_pst']} PST; the later used: {fp['time_used_pst']} "
      f"(FROZEN.txt {FROZEN_TXT_PST[which]}).")
for s, v in labels.items():
    A(f"  {s} ({v['session_id']}): declaration {v['label_declaration']}, amendment columns {v['label_amendment_1_columns']}; claim {(v['claim'] or {}).get('post')} "
      f"{(v['claim'] or {}).get('time_pst')}, T0 {v['session_T0_pst']}, first card command {v['first_card_command_pst_queue']} (README "
      f"{v['first_card_command_pst_README']}), {v['minutes_first_datum_after_declaration_post']} min after the declaration's post and "
      f"{v['minutes_first_datum_after_amendment_post']} after the amendment's; release {(v['release'] or {}).get('post')} {(v['release'] or {}).get('time_pst')}")
A(f"Loader check (MM1-v3.1's data_v31.mms_runs_all on the same bytes): {json.dumps({k: v for k, v in lchk.items() if k not in ('missing', 'not_listed_ids')})}")
A(f"VERDICT {P['VERDICT']} | part A (MM1-v3.2) {P['part_A_verdict']} fails {P['part_A_fails']} passes {len(P['part_A_passes'])} | part S {P['part_S_verdict']}")
A('counts ' + json.dumps(P['counts']))
for mo in MODELS:
    pv = P['part_A_verdicts_every_column'][mo]
    A(f"part A {MN[mo]}{' (REPORTED)' if mo != 'v32' else ''}: {pv['verdict']} fails {pv['fails']}")
for mo in ('v32', 'v31', 'pm', 'mesh', 'ceil'):
    for card in CARDS:
        A(f"  part A cells {MN[mo]} {card}: " + ', '.join(f"{r} {x['verdict']} {x['pass']}/{x['n']}" for r, x in P['part_A'][mo][card].items()))
        if mo == 'v32':
            for r, x in P['part_A'][mo][card].items():
                if x['misses']:
                    A(f"    {r} misses ({len(x['misses'])}): " + '; '.join(m.split('|', 1)[1] for m in x['misses']))
for mo in MODELS:
    t = P['tables_per_case'][mo]
    A(f"{MN[mo]} no twin, pooled: wall {stx(t['wall']['pooled']['no_twin'])} | mean {stx(t['mean']['pooled']['no_twin'])} | sec {stx(t['sec']['pooled']['no_twin'])} | "
      f"E1 {stx(t['E1']['pooled']['no_twin'])} | E2 {stx(t['E2']['pooled']['no_twin'])} | E3 {stx(t['E3']['pooled']['no_twin'])} | E4 {stx(t['E4']['pooled']['no_twin'])}")
for mo in ('v32', 'pm', 'mesh', 'ceil'):
    t = P['tables_per_case'][mo]
    A(f"{MN[mo]} all cases (twins included), pooled: wall {stx(t['wall']['pooled']['all'])} | E1 {stx(t['E1']['pooled']['all'])} | E3 {stx(t['E3']['pooled']['all'])}")
for k in list(CLASSES_ORDER) + list(HOSETS) + ['MASKE221', 'outside MASKE221', 'GATESET', 'FULL', 'SUB']:
    A(f"  split {k} (pooled, no twin; cases {P['splits']['v32'][k + '|pooled']['cases']}): " + ' | '.join(
        f"{MN[mo]} wall {stx(P['splits'][mo][k + '|pooled']['wall']['no_twin'])} E1 {stx(P['splits'][mo][k + '|pooled']['E1']['no_twin'])}"
        for mo in ('v32', 'v31', 'v3', 'p', 'pm', 'mesh', 'ceil')))
for key, x in P['comparisons'].items():
    if isinstance(x, str):
        A(f"{key}: {x}")
        continue
    if key.startswith('D0') or key in ('D1 MM1-v3.2 vs MM1-v3.1', 'D2 MM1-v3.2 vs MM1-v3'):
        for sub, y in x.items():
            A(f"{key} [{sub}]: " + '; '.join(f"{r} " + ', '.join(f"{sc.replace('aifoundry', 'a')} {hz(z)}" for sc, z in y[r].items()) for r in y))
    elif 'per class' in key or 'per held-out set' in key:
        for k2, y in x.items():
            A(f"{key} {k2}: " + '; '.join(f"{r} pooled {hz(y[r]['pooled'])}" for r in y))
    else:
        for k2, y in x.items():
            if 'every case (twins included)' in y:
                A(f"{key} {k2}: " + '; '.join(f"{r} pooled {hz(y['every case (twins included)'][r]['pooled'])}" for r in y['every case (twins included)']))
            else:
                for setn, z in y.items():
                    A(f"{key} {k2} [{setn}]: " + '; '.join(f"{r} pooled {hz(z['every case (twins included)'][r]['pooled'])}"
                                                          for r in z['every case (twins included)']))
A('by construction: ' + json.dumps(P['by_construction']))
N = NOMI
A(f"NOMINAL footing (REPORTED): VERDICT {N['VERDICT']} | part A {N['part_A_verdict']} {N['part_A_fails']}; watts set differs in {watts_diff} cases")
for card in CARDS:
    A(f"  nominal part A {card}: " + ', '.join(f"{r} {x['verdict']} {x['pass']}/{x['n']}" for r, x in N['part_A']['v32'][card].items()))
for mo in ('v32', 'v31', 'v3', 'v2', 'p', 'pm', 'mesh', 'ceil'):
    t = N['tables_per_case'][mo]
    A(f"  nominal {MN[mo]} no twin, pooled: wall {stx(t['wall']['pooled']['no_twin'])} | sec {stx(t['sec']['pooled']['no_twin'])} | E1 {stx(t['E1']['pooled']['no_twin'])} | "
      f"E3 {stx(t['E3']['pooled']['no_twin'])}")
for grp, v in lad_sum.items():
    A(f"mask ladders (REPORTED) {grp}: pairs {v['pairs_scored']}; ratio error rms % wall " + ', '.join(
        f"{MN[mo]} {f2((v[MN[mo]]['wall'] or {}).get('rms_pct'))}" for mo in LADM))
for card, g in gov.items():
    A(f"governed clock (REPORTED) {card}: runs {g['runs_time_ok']}, clock {f2(g['clock_min_mhz'], 2)}-{f2(g['clock_max_mhz'], 2)} MHz (mean {f2(g['clock_mean_mhz'], 2)}), "
      f"MM1-v3.2 wall per run primary {stx(g['MM1-v3.2 wall per run: primary'])}, nominal {stx(g['MM1-v3.2 wall per run: nominal 800 MHz footing'])}")
for k in list(CLASSES_ORDER) + list(HOSETS) + ['MASKE221', 'outside MASKE221']:
    b = P['part_A_beside_REPORTED'][k]
    A(f"part A beside, {k} alone (REPORTED): {b['verdict_on_these_cases_alone']}; a2c0 " + ', '.join(
        f"{r} {x['verdict']} {x['pass']}/{x['n']}" for r, x in b[A2].items()))
open(os.path.join(S3, 'scores-blind-e223.txt'), 'w').write('\n'.join(TX) + '\n')
for n in ('scores-blind-e223.json', 'scores-blind-e223.txt', 'scores-blind-e223-cases.csv', 'scores-blind-e223-runs.csv'):
    print(sha(os.path.join(S3, n)), os.path.relpath(os.path.join(S3, n), L))
print('\n'.join(TX[:60]))
