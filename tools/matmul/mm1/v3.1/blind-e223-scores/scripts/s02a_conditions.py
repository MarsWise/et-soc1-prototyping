#!/usr/bin/env python3
"""blind-e223 (Q239) step 2a: each listed run's CONDITIONS, the models' inputs, from the committed data-e223-<s>.json (GitHub main, by
`git show` of the commit in work/lab-commit.txt). Reads ONLY (decl-e223's declaration, 'The forecast procedure',
'fields_read_before_scoring'): the top-level card, session and primary_view, and per run: run, i, ran, role, arm, values, type, shires,
minions, die_start_c, arm_token, arm_family, ops_pass, ops_pass_ok, and the primary view's kclock_mhz and rails.minion.mV. No time, cycles,
power, energy or seconds field is read, printed or stored; each file's object is dropped after the extraction. Writes
work/step2/conditions-e223.json (the raw files are not kept). blind-e221's s02a_conditions.py in form.
E223's committed sessions are found by `git ls-tree` (docs/reports/data/2026-11-21-e223-mmsweep7-<session>/); a listed session with no
committed folder is recorded NOT RUN (no data; its runs are NO DATA, never imputed).
Desk; no device. Run: /usr/bin/python3 -I -B s02a_conditions.py <lane dir>
"""
import hashlib
import json
import os
import re
import subprocess
import sys

L = os.path.abspath(sys.argv[1])
OUT = os.path.dirname(L)
LAB = '<LAB>'
COMMIT = open(os.path.join(L, 'work', 'lab-commit.txt')).read().strip()
ENV = dict(os.environ, GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='url.https://github.com/.insteadOf', GIT_CONFIG_VALUE_0='<GITHUB_SSH_PREFIX>')
RLP = os.path.join(OUT, 'decl-e223', 'work', 'step1', 'runs-listed.json')
OUTD = os.path.join(L, 'work', 'step2')
os.makedirs(OUTD, exist_ok=True)


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


assert sha(RLP) == 'ed4595b10697daa0d1923d3fcaca2a04b295e6ccdd0dc2e87e5f77448330004d'
RL = json.load(open(RLP))
TOP = ('card', 'session', 'primary_view')
RUNF = ('run', 'i', 'ran', 'role', 'arm', 'values', 'type', 'shires', 'minions', 'die_start_c', 'arm_token', 'arm_family', 'ops_pass', 'ops_pass_ok')
names = subprocess.run(['git', '-C', LAB, 'ls-tree', '--name-only', COMMIT, 'docs/reports/data/'], check=True, capture_output=True, text=True,
                       env=ENV).stdout.split()
FOLD = {}
for n in names:
    m = re.fullmatch(r'docs/reports/data/2026-11-21-e223-mmsweep7-(a[12]c[01]-S\d)', n)
    if m:
        FOLD[m.group(1)] = n
assert set(FOLD) <= set(RL['sessions']), (sorted(FOLD), sorted(RL['sessions']))
out = {'what': 'blind-e223 step 2a: conditions only (clock, minion volts, die at start) and the identity fields',
       'lab_commit': COMMIT,
       'fields_read': {'top': list(TOP), 'run': list(RUNF), 'primary_view': ['kclock_mhz', 'rails.minion.mV']}, 'sessions': {}, 'runs': {},
       'sessions_not_committed': sorted(set(RL['sessions']) - set(FOLD))}
by_s = {}
for r in RL['runs']:
    by_s.setdefault(r['session'], []).append(r)
extra_keys = {}
for s, rs in sorted(by_s.items()):
    if s not in FOLD:
        continue
    path = f"{FOLD[s]}/data-e223-{s}.json"
    raw = subprocess.run(['git', '-C', LAB, 'show', f'{COMMIT}:{path}'], check=True, capture_output=True, env=ENV).stdout
    h = hashlib.sha256(raw).hexdigest()
    Dj = json.loads(raw)
    del raw
    top = {k: Dj.get(k) for k in TOP}
    pv = top['primary_view']
    ext = {}
    for r in Dj['runs']:
        rec = {k: r.get(k) for k in RUNF}
        v = (r.get('views') or {}).get(pv) or {}
        rec['kclock_mhz'] = v.get('kclock_mhz')
        rec['minion_mV'] = ((v.get('rails') or {}).get('minion') or {}).get('mV')
        rec['has_primary_view'] = bool(v)
        assert rec['run'] not in ext, (s, rec['run'])
        ext[rec['run']] = rec
    n_in_file = len(ext)
    roles_in_file = {}
    for x in ext.values():
        roles_in_file[str(x['role'])] = roles_in_file.get(str(x['role']), 0) + 1
    del Dj
    m0 = re.fullmatch(r'(\d{10})-(a[12]c[01]-S\d)', str(top['session']))
    out['sessions'][s] = {'folder': FOLD[s], 'file': path, 'sha256': h, **top, 'expected_primary_view': RL['sessions'][s]['primary_view'],
                          'n_runs_in_file': n_in_file, 'roles_in_file': roles_in_file,
                          'session_id_epoch': (int(m0.group(1)) if m0 else None), 'session_id_key': (m0.group(2) if m0 else None)}
    assert pv == RL['sessions'][s]['primary_view'], (s, pv)
    assert top['card'] == RL['sessions'][s]['card_key'], (s, top['card'])
    assert m0 and m0.group(2) == s, (s, top['session'])
    listed = {r['run'] for r in rs}
    extra_keys[s] = sorted(k for k, x in ext.items() if k not in listed and str(x['role']) not in ('null', 'None'))
    for r in rs:
        c = ext.get(r['run'])
        if c is None:      # a listed run absent from the file: NO DATA (never imputed)
            out['runs'][r['id']] = {'absent': True, 'class': r['class'], 'card': r['card'], 'session': s}
            continue
        assert c['arm'] == r['arm_label'] and c['values'] == r['values'] and c['type'] == r['fmt'] and c['shires'] == r['mask'], (s, r['run'])
        assert c['role'] == r['role'] and c['i'] == r['i'], (s, r['run'])
        assert str(r['values']).startswith('gemmL'), (s, r['run'])
        out['runs'][r['id']] = {'absent': False, 'kclock_mhz': c['kclock_mhz'], 'minion_mV': c['minion_mV'], 'die_start_c': c['die_start_c'],
                                'ran': c['ran'], 'minions': c['minions'], 'has_primary_view': c['has_primary_view'], 'session_label': top['session'],
                                'arm_token': c['arm_token'], 'arm_family': c['arm_family'], 'ops_pass': c['ops_pass'], 'ops_pass_ok': c['ops_pass_ok'],
                                'class': r['class'], 'card': r['card'], 'session': s}
R = out['runs']
P = {k: v for k, v in R.items() if not v['absent']}
fs = [v['kclock_mhz'] for v in P.values() if v['kclock_mhz'] is not None]
mv = [v['minion_mV'] for v in P.values() if v['minion_mV'] is not None]
ds = [v['die_start_c'] for v in P.values() if v['die_start_c'] is not None]
out['summary'] = {'runs_with_a_file': len(P), 'runs_listed_absent_from_their_file': sorted(k for k, v in R.items() if v['absent']),
                  'runs_of_sessions_not_committed': sum(len(by_s[s]) for s in out['sessions_not_committed']),
                  'without_a_clock': [k for k, v in P.items() if v['kclock_mhz'] is None],
                  'without_minion_mV': [k for k, v in P.items() if v['minion_mV'] is None],
                  'without_die_start': [k for k, v in P.items() if v['die_start_c'] is None],
                  'not_ran': [k for k, v in P.items() if not v['ran']],
                  'without_primary_view': [k for k, v in P.items() if not v['has_primary_view']],
                  'arm_token_or_ops_pass_present': [k for k, v in P.items() if v['arm_token'] is not None or v['ops_pass'] is not None],
                  'unlisted_non_null_runs_in_files': extra_keys,
                  'clock_range_mhz': [min(fs), max(fs)] if fs else None, 'minion_mV_range': [min(mv), max(mv)] if mv else None,
                  'die_start_range_c': [min(ds), max(ds)] if ds else None,
                  'by_card': {c: sum(1 for v in P.values() if v['card'] == c) for c in sorted({v['card'] for v in P.values()})},
                  'by_session': {s: sum(1 for v in P.values() if v['session'] == s) for s in sorted(out['sessions'])}}
json.dump(out, open(os.path.join(OUTD, 'conditions-e223.json'), 'w'), indent=1, sort_keys=True)
print(json.dumps({s: {k: v for k, v in d.items() if k not in ('file', 'folder')} for s, d in out['sessions'].items()}))
print('sessions not committed (NO DATA):', out['sessions_not_committed'])
S = out['summary']
print(json.dumps({k: (v if not isinstance(v, list) or len(v) < 12 else f'{len(v)} items') for k, v in S.items()}))
print(sha(os.path.join(OUTD, 'conditions-e223.json')), 'work/step2/conditions-e223.json')
