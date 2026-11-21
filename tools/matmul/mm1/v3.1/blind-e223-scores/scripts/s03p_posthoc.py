#!/usr/bin/env python3
"""blind-e223 (Q239) step 3p: POST HOC readings of the scored cases (REPORTED; deciding nothing; nothing here was declared). From the
scorer's case table (work/step3/scores-blind-e223-cases.csv) and record: where MM1-v3.2's part A misses fall (class, MASKE221, held-out
set, shire count, the shire-14 bit), part A recounted on MASKE221 and outside it, how many E2 and E4 misses are also T1 misses, the
placement class by shire count for MM1-v3.2 and the mask columns, the worst cases, why mesh's lower rms is a tie by the sign test (the
spread of its per-case d on PLACE), and the W over idle bias by class (MM1-v3.2, v3.1, v3). blind-e221's s03p_posthoc.py in form.
Desk; stdlib. Run: /usr/bin/python3 -I -B s03p_posthoc.py <lane dir>      Writes work/step3/posthoc-e223.json.
"""
import collections
import csv
import hashlib
import json
import math
import os
import sys

L = os.path.abspath(sys.argv[1])
S3 = os.path.join(L, 'work', 'step3')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


SC = json.load(open(os.path.join(S3, 'scores-blind-e223.json')))
BANDS = SC['bands']
rows = list(csv.DictReader(open(os.path.join(S3, 'scores-blind-e223-cases.csv'))))
A2 = 'aifoundry2 card 0'
RQ = {'T1': 'wall', 'T2': 'mean', 'T3': 'sec', 'E1': 'E1', 'E2': 'E2', 'E3': 'E3', 'E4': 'E4'}


def fv(x):
    return None if x in ('', None) else float(x)


def passes(c, mo, rule):
    q = RQ[rule]
    card = c['card']
    if q in ('wall', 'mean', 'sec'):
        if c[f'twin_time_{mo}'] == '1' or not int(c['n_time']):
            return None
        return abs(fv(c[f'{mo}_e_{q}'])) <= BANDS[card][rule]
    if c[f'twin_energy_{mo}'] == '1' or not int(c['n_energy']):
        return None
    if q in ('E1', 'E2') and c['watts_case'] == '1':
        return abs(fv(c[f'{mo}_d_{q}'])) <= BANDS[card]['watts_W']
    return abs(fv(c[f'{mo}_e_{q}'])) <= BANDS[card][rule]


def verdict(ok, n):
    return 'NO DATA' if n == 0 else ('TOO FEW' if n < 10 else ('PASS' if 10 * ok >= 9 * n else 'FAIL'))


def stt(v):
    v = [x for x in v if x is not None]
    return [100 * math.sqrt(sum(x * x for x in v) / len(v)), 100 * sum(v) / len(v), len(v)] if v else None


def nsh_bucket(n):
    n = int(n)
    return '1' if n == 1 else ('2-3' if n <= 3 else ('4-7' if n <= 7 else ('8-15' if n <= 15 else ('16-31' if n <= 31 else '32'))))


def has14(c):
    return bool(int(c['mask'], 16) & (1 << 14))


out = {'what': 'blind-e223 step 3p: post hoc readings (REPORTED, deciding nothing)', 'scores_json_sha256': sha(os.path.join(S3, 'scores-blind-e223.json')),
       'scope': 'aifoundry2 card 0 (the only card with committed E223 sessions)'}
for mo in ('v32', 'v31', 'mesh'):
    O = {}
    miss = collections.Counter()
    for c in rows:
        for rule in ('T1', 'T2', 'E2', 'E4'):
            if passes(c, mo, rule) is False:
                miss[(rule, c['class'], 'MASKE221' if c['maske221'] == '1' else 'not MASKE221')] += 1
    O['misses_by_rule_class_maske221'] = {f'{a}|{b}|{d}': v for (a, b, d), v in sorted(miss.items())}
    ho = collections.Counter()
    for c in rows:
        if passes(c, mo, 'T1') is False:
            for h in (c['ho_sets'] or '').split(';'):
                if h:
                    ho[h] += 1
    O['T1 misses by held-out set'] = dict(sorted(ho.items()))
    for nm, sel in (('MASKE221 only', lambda c: c['maske221'] == '1'), ('outside MASKE221', lambda c: c['maske221'] != '1'),
                    ('PLACE only', lambda c: c['class'] == 'PLACE'), ('outside PLACE', lambda c: c['class'] != 'PLACE'),
                    ('FULL mask only', lambda c: c['group_mask'] == 'FULL'), ('SUB masks only', lambda c: c['group_mask'] != 'FULL'),
                    ('subset masks with shire 14', lambda c: c['group_mask'] != 'FULL' and has14(c)),
                    ('subset masks without shire 14', lambda c: c['group_mask'] != 'FULL' and not has14(c))):
        T = {}
        for rule in RQ:
            ps = [passes(c, mo, rule) for c in rows if sel(c)]
            ps = [p for p in ps if p is not None]
            T[rule] = [verdict(sum(ps), len(ps)), sum(ps), len(ps)]
        O[f'part A post hoc on aifoundry2 card 0, {nm}'] = T
    for rule in ('E2', 'E4'):
        both = only = 0
        for c in rows:
            pe, pt = passes(c, mo, rule), passes(c, mo, 'T1')
            if pe is False:
                if pt is False:
                    both += 1
                else:
                    only += 1
        O[f'{rule} misses that are T1 misses'] = {'also_T1_miss': both, 'not_a_T1_miss': only}
    allw = [(abs(fv(c[f'{mo}_e_wall'])), c['case'], fv(c[f'{mo}_e_wall']), c['class'], c['n_shires'], c['ho_sets']) for c in rows
            if int(c['n_time']) and c[f'twin_time_{mo}'] != '1']
    O['worst 20 cases by |T1|'] = [{'case': k, 'e_wall_pct': 100 * e, 'class': cl, 'n_shires': ns, 'ho_sets': h} for _, k, e, cl, ns, h in sorted(allw, reverse=True)[:20]]
    out[mo] = O
# the placement class (and every subset case) by shire count and by the shire-14 bit, every case (twins included) so the columns share a set
SH = {}
for mo in ('v32', 'v31', 'p', 'pm', 'mesh', 'ceil'):
    by = collections.defaultdict(list)
    for c in rows:
        if c['group_mask'] == 'FULL' or not int(c['n_time']):
            continue
        e = fv(c[f'{mo}_e_wall'])
        by[('PLACE' if c['class'] == 'PLACE' else 'other subset', nsh_bucket(c['n_shires']))].append(e)
        by[('every subset case', 'shire 14 in the mask' if has14(c) else 'no shire 14')].append(e)
    SH[mo] = {f'{a}|{b}': stt(v) for (a, b), v in sorted(by.items())}
out['subset wall by shire count and the shire-14 bit (every case, twins included; rms %, bias %, n)'] = SH
# mesh vs MM1-v3.2 on PLACE: the sign test against the rms (per-case d = |ln(1+e_v32)| - |ln(1+e_mesh)|, every case)
ds = []
for c in rows:
    if c['class'] != 'PLACE' or not int(c['n_time']):
        continue
    a, b = fv(c['mesh_e_wall']), fv(c['v32_e_wall'])
    ds.append((abs(math.log(1 + b)) - abs(math.log(1 + a)), c['case'], a, b))
ds.sort()
n = len(ds)
big_w = [x for x in ds if x[0] > 0.05]
big_l = [x for x in ds if x[0] < -0.05]
out['mesh vs MM1-v3.2 on PLACE (wall), why the sign test ties'] = {
    'cases': n, 'median_d': ds[n // 2][0] if n else None, 'mesh closer by more than 0.05 (ln)': len(big_w), 'MM1-v3.2 closer by more than 0.05 (ln)': len(big_l),
    'mesh closer by 0.005-0.05': sum(1 for x in ds if 0.005 < x[0] <= 0.05), 'MM1-v3.2 closer by 0.005-0.05': sum(1 for x in ds if -0.05 <= x[0] < -0.005),
    'ties (|d| <= 0.005)': sum(1 for x in ds if abs(x[0]) <= 0.005),
    'rms over PLACE, every case: MM1-v3.2, mesh': [stt([x[3] for x in ds])[0], stt([x[2] for x in ds])[0]],
    'the 10 largest mesh wins': [{'case': k, 'mesh_e_pct': 100 * a, 'v32_e_pct': 100 * b} for _, k, a, b in ds[-10:][::-1]],
    'the 10 largest mesh losses': [{'case': k, 'mesh_e_pct': 100 * a, 'v32_e_pct': 100 * b} for _, k, a, b in ds[:10]]}
# W over idle bias by class (E1 relative, no twin) for MM1-v3.2, v3.1, v3
EB = {}
for mo in ('v32', 'v31', 'v3', 'v2'):
    by = collections.defaultdict(list)
    for c in rows:
        if not int(c['n_energy']) or c[f'twin_energy_{mo}'] == '1' or c['watts_case'] == '1':
            continue
        by[c['class']].append(fv(c[f'{mo}_e_E1']))
        by['all'].append(fv(c[f'{mo}_e_E1']))
    EB[mo] = {k: stt(v) for k, v in sorted(by.items())}
out['E1 (W over idle given t) by class, no twin (rms %, bias %, n)'] = EB
json.dump(out, open(os.path.join(S3, 'posthoc-e223.json'), 'w'), indent=1, sort_keys=True)
for mo in ('v32', 'v31', 'mesh'):
    O = out[mo]
    print('==', mo)
    print(' misses by rule|class|MASKE221:', json.dumps(O['misses_by_rule_class_maske221']))
    print(' T1 misses by held-out set:', json.dumps(O['T1 misses by held-out set']))
    for k in [k for k in O if k.startswith('part A post hoc')]:
        print(f' {k}:', ' '.join(f"{r} {v[0]} {v[1]}/{v[2]}" for r, v in O[k].items()))
    print(' E2/E4 vs T1:', json.dumps({k: v for k, v in O.items() if 'T1 misses' in k and 'held-out' not in k}))
    print(' worst:', json.dumps([(w['case'].replace('aifoundry2 card 0|', ''), round(w['e_wall_pct'], 1), w['n_shires']) for w in O['worst 20 cases by |T1|'][:12]]))
print('subset wall by shire count / shire 14:', json.dumps({mo: {k: [round(v[0], 2), round(v[1], 2), v[2]] for k, v in d.items()} for mo, d in SH.items()}))
print('mesh vs v32 on PLACE:', json.dumps({k: v for k, v in out['mesh vs MM1-v3.2 on PLACE (wall), why the sign test ties'].items() if 'largest' not in k}))
print('E1 by class:', json.dumps({mo: {k: [round(v[0], 2), round(v[1], 2), v[2]] for k, v in d.items()} for mo, d in EB.items()}))
print(sha(os.path.join(S3, 'posthoc-e223.json')), 'work/step3/posthoc-e223.json')
