#!/usr/bin/env python3
"""blind-e223 probe p01 (before the scorer is written; disclosed in READINGS R11): the KEY NAMES ONLY of one committed E223 data file's run
records and primary view, and of its session/queue.json (with the counts of its rc and check values, which are process statuses, not
measurements), so the scorer's field reads can be written against the real form. No time, cycles, power, energy or seconds VALUE is printed
or kept. Run: /usr/bin/python3 -I -B p01_keys.py <lane dir>"""
import collections
import json
import os
import subprocess
import sys

L = os.path.abspath(sys.argv[1])
LAB = '<LAB>'
ENV = dict(os.environ, GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='url.https://github.com/.insteadOf', GIT_CONFIG_VALUE_0='<GITHUB_SSH_PREFIX>')
COMMIT = open(os.path.join(L, 'work', 'lab-commit.txt')).read().strip()
C = json.load(open(os.path.join(L, 'work', 'step2', 'conditions-e223.json')))
s = 'a2c0-S1'
d = C['sessions'][s]
raw = subprocess.run(['git', '-C', LAB, 'show', f"{COMMIT}:{d['file']}"], check=True, capture_output=True, env=ENV).stdout
Dj = json.loads(raw)
del raw
top = sorted(Dj.keys())
rk = collections.Counter()
vk = collections.Counter()
for r in Dj['runs']:
    rk.update(r.keys())
    v = (r.get('views') or {}).get(Dj['primary_view']) or {}
    vk.update(v.keys())
views = collections.Counter(k for r in Dj['runs'] for k in (r.get('views') or {}))
del Dj
q = json.loads(subprocess.run(['git', '-C', LAB, 'show', f"{COMMIT}:{d['folder']}/session/queue.json"], check=True, capture_output=True,
                              env=ENV).stdout)
qtop = sorted(q.keys())
qk = collections.Counter()
rc = collections.Counter()
chk = collections.Counter()
for e in q.get('queue') or []:
    qk.update(e.keys())
    rc[str(e.get('rc'))] += 1
    chk[str(e.get('check'))] += 1
print('data file top keys:', top)
print('run record keys (count of runs having each):', dict(sorted(rk.items())))
print('view names over the runs:', dict(views))
print('primary view keys (count):', dict(sorted(vk.items())))
print('queue.json top keys:', qtop, '; entry keys:', dict(sorted(qk.items())))
print('queue rc counts:', dict(rc), '; check counts:', dict(chk), '; t_first_ms present:', 't_first_ms' in q)
