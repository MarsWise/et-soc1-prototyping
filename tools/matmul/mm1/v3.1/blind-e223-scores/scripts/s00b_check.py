#!/usr/bin/env python3
"""blind-e223 (Q239) step 0b: EVERY FROZEN FILE BY SHA256, before anything is forecast or read (blind-e221's s00b_check.py in form).
No E223 measurement is opened here: the data folders are not read (only GitHub main's tree listing of the frozen model paths).
Checks:
  A. LAB HEAD = GitHub main (work/lab-commit.txt, written by s00_setup.sh) and LAB clean.
  B. decl-e223's FROZEN.txt = the posted line (#16.1.1.1 in W/out/orch/q239-frozen-posts.txt) and every file it lists re-hashes equal.
  C. decl-e223's declared inputs (DECLARED-blind-e223.json inputs_sha256, 64 lines) re-hash equal in OUT/decl-e223.
  D. amend-e223's FROZEN.txt = the posted line (#16.1.1.1.1) and its files; the amendment's declared inputs (inside its lane and outside:
     OUT/decl-e223's step-1 files; W/out/orch/e223-releases.txt, which has grown since: its sha256 at the amendment must be a PREFIX of the
     file now, line for line).
  E. the frozen models' SHA256SUMS in both work copies (OUT/decl-e223/work/lab: MM1-v3.2, v3.1, v3, v2, posimb, gemmlnc-af4, l3s,
     posimb-mask, E224's two sums; OUT/amend-e223/work/lab: mesh, mask-ceiling, MM1-v3.2, v3.1, gemmlnc-af4).
  F. the Q238 candidates' FROZEN.txt: posimb-mask 0cd8e9da (decl-e223's copy, every listed file in its work copy), mesh 487188c7 and the
     ceiling (posted 1649ba5b, on disk bf6e2d96) in amend-e223's work copy, every listed file re-hashed; their lines in q238-frozen-posts.txt.
  G. both land dirs' sums (decl-e223 SHA256SUMS, amend-e223 SHA256SUMS-amend1).
  H. both work copies against GitHub main's blobs (git ls-tree at work/lab-commit.txt): equal / differ / absent on main, per top folder.
  I. the orchestrator's copy of the E223 kit (W/out/orch/e223-src: SRC-SHA256SUMS.txt 627b622e, 53/53) and decl-e223's work copy of it;
     the registered schedules and arms.json on main (tools/claims-v3/e223/proposal/src) equal to both.
Writes logs/step0-checks.json. Desk; stdlib. Run: /usr/bin/python3 -I -B s00b_check.py <lane dir>
"""
import collections
import hashlib
import json
import os
import re
import subprocess
import sys

L = os.path.abspath(sys.argv[1])
OUT = os.path.dirname(L)
W = os.path.dirname(OUT)
DECL = os.path.join(OUT, 'decl-e223')
AMD = os.path.join(OUT, 'amend-e223')
LAB = '<LAB>'
ENV = dict(os.environ, GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='url.https://github.com/.insteadOf', GIT_CONFIG_VALUE_0='<GITHUB_SSH_PREFIX>')
COMMIT = open(os.path.join(L, 'work', 'lab-commit.txt')).read().strip()
DECL_FROZEN = '5551c2d7b7b6b5bc40526997a2d8bcbfe62fc8b1468da514781fa59d7543b850'
AMD_FROZEN = 'ab32a8d5364ed7a3416162b2e2d23343807c74e24bda79e4c9f2d040035050b2'
PM_FROZEN = '0cd8e9da11e1b0f0bedba342e40adf2a18e9ff112f87e5436d712f32fe5eafdc'
MESH_FROZEN = '487188c7f0ddce244f09abb05aeca4427e69d4be9133e87154863cdc4abec425'
CEIL_POSTED = '1649ba5ba69e1061af112e0ce6b98e4d42101080cd9e202f1bacea51edb8b45f'
CEIL_DISK = 'bf6e2d9643bd886984f370b37017a7a915051d1bdeed73fd4eb6f59dce7a112f'
SRC_SUMS = '627b622e47daae5758a3e47932292d49517176fa7084a5e1e898ee7926b4c898'
R = collections.OrderedDict()
FAILS = []


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def blob(p):
    b = open(p, 'rb').read()
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def git(*a):
    return subprocess.run(['git', '-C', LAB] + list(a), check=True, capture_output=True, text=True, env=ENV).stdout


def ok(name, cond, detail=None):
    R[name] = {'ok': bool(cond), 'detail': detail}
    if not cond:
        FAILS.append(name)


def sums_c(d, f):
    r = subprocess.run(['sha256sum', '-c', f], cwd=d, capture_output=True, text=True)
    n_ok = sum(1 for x in r.stdout.splitlines() if x.endswith(': OK'))
    n_bad = sum(1 for x in r.stdout.splitlines() if not x.endswith(': OK'))
    return r.returncode, n_ok, n_bad


def frozen_map(path):
    """'<sha256>  <file>[  [tag]]' lines of a FROZEN.txt -> {file: sha256} (mask-mesh's lines carry a '  [tag]' suffix)"""
    out = collections.OrderedDict()
    for ln in open(path):
        m = re.match(r'^([0-9a-f]{64})  (\S+)(?:  .*)?$', ln.rstrip('\n'))   # a '  [tag]' or '  (as run ...)' suffix dropped
        if m:
            out[m.group(2)] = m.group(1)
    return out


def frozen_lines(path, base):
    """every line of a FROZEN.txt re-hashed under base"""
    fm = frozen_map(path)
    bad = [f for f, h in fm.items() if not os.path.exists(os.path.join(base, f)) or sha(os.path.join(base, f)) != h]
    return len(fm), bad


# ---------------------------------------------------------------- A. LAB
remote = subprocess.run(['timeout', '60', 'git', '-C', LAB, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True,
                        env=ENV).stdout.split()
head = git('rev-parse', 'HEAD').strip()
st = git('status', '--porcelain')
ok('A LAB HEAD = GitHub main = lab-commit.txt', bool(remote) and remote[0] == head == COMMIT, {'remote': remote[:1], 'head': head, 'commit': COMMIT})
ok('A LAB clean', st.strip() == '', {'status_lines': len(st.splitlines())})

# ---------------------------------------------------------------- B. decl-e223's FROZEN.txt and the posted line
posts = open(os.path.join(W, 'out', 'orch', 'q239-frozen-posts.txt')).read()
pd = re.search(r'^#16\.1\.1\.1 (\S+ \S+) PST: decl-e223 .*FROZEN\.txt ([0-9a-f]{64})', posts, re.M)
pa = re.search(r'^#16\.1\.1\.1\.1 (\S+ \S+) PST: amend-e223 .*FROZEN\.txt ([0-9a-f]{64})', posts, re.M)
ok('B decl-e223 FROZEN.txt = posted #16.1.1.1', bool(pd) and pd.group(2) == DECL_FROZEN == sha(os.path.join(DECL, 'FROZEN.txt')),
   {'posted_at': pd.group(1) if pd else None, 'posted_sha': pd.group(2) if pd else None, 'on_disk': sha(os.path.join(DECL, 'FROZEN.txt'))})
n, bad = frozen_lines(os.path.join(DECL, 'FROZEN.txt'), DECL)
ok('B decl-e223 FROZEN.txt lines re-hash', n == 7 and not bad, {'lines': n, 'bad': bad})

# ---------------------------------------------------------------- C. the declaration's inputs
DJ = json.load(open(os.path.join(DECL, 'DECLARED-blind-e223.json')))
bad = [k for k, v in DJ['inputs_sha256'].items() if not os.path.exists(os.path.join(DECL, k)) or sha(os.path.join(DECL, k)) != v]
ok('C decl-e223 declared inputs re-hash', len(DJ['inputs_sha256']) == 64 and not bad, {'n': len(DJ['inputs_sha256']), 'bad': bad})

# ---------------------------------------------------------------- D. the amendment
ok('D amend-e223 FROZEN.txt = posted #16.1.1.1.1', bool(pa) and pa.group(2) == AMD_FROZEN == sha(os.path.join(AMD, 'FROZEN.txt')),
   {'posted_at': pa.group(1) if pa else None, 'posted_sha': pa.group(2) if pa else None, 'on_disk': sha(os.path.join(AMD, 'FROZEN.txt'))})
n, bad = frozen_lines(os.path.join(AMD, 'FROZEN.txt'), AMD)
ok('D amend-e223 FROZEN.txt lines re-hash', n == 9 and not bad, {'lines': n, 'bad': bad})
AJ = json.load(open(os.path.join(AMD, 'DECLARED-blind-e223-amendment-1.json')))
bad = [k for k, v in AJ['inputs_sha256'].items() if not os.path.exists(os.path.join(AMD, k)) or sha(os.path.join(AMD, k)) != v]
ok('D amendment inputs (its lane) re-hash', not bad, {'n': len(AJ['inputs_sha256']), 'bad': bad})
outside = {}
for k, v in AJ['inputs_sha256_outside_lane'].items():
    if k.startswith('OUT/'):
        p = os.path.join(OUT, k[4:])
        outside[k] = (sha(p) == v)
    elif k == 'W/out/orch/e223-releases.txt':
        raw = open(os.path.join(W, 'out', 'orch', 'e223-releases.txt'), 'rb').read()
        lines = raw.split(b'\n')
        pref = None
        for i in range(1, len(lines) + 1):
            cand = b'\n'.join(lines[:i]) + b'\n'
            if hashlib.sha256(cand).hexdigest() == v:
                pref = i
                break
        outside[k] = {'now_sha256': hashlib.sha256(raw).hexdigest(), 'prefix_lines_matching_the_amendment_hash': pref,
                      'lines_now': raw.count(b'\n')}
ok('D amendment inputs outside its lane', all(x is True for k, x in outside.items() if k.startswith('OUT/')) and
   outside['W/out/orch/e223-releases.txt']['prefix_lines_matching_the_amendment_hash'] is not None, outside)

# ---------------------------------------------------------------- E. the models' sums in both work copies
DLW = os.path.join(DECL, 'work', 'lab')
ALW = os.path.join(AMD, 'work', 'lab')
MM1D = os.path.join(DLW, 'tools', 'matmul', 'mm1')
MM1A = os.path.join(ALW, 'tools', 'matmul', 'mm1')
E = {}
for nm, d in (('decl MM1-v3.2', 'v3.2'), ('decl MM1-v3.1', 'v3.1'), ('decl MM1-v3', 'v3'), ('decl MM1-v2', 'v2'), ('decl posimb', 'v3.3-cands/posimb'),
              ('decl gemmlnc-af4', 'v3.3-cands/gemmlnc-af4'), ('decl l3s', 'v3.3-cands/l3s'), ('decl posimb-mask', 'v3.4-cands/posimb-mask')):
    E[nm] = sums_c(os.path.join(MM1D, d), 'SHA256SUMS')
for s in ('SHA256SUMS-e224-registration', 'SHA256SUMS-e224-kit'):
    E['decl ' + s] = sums_c(DLW, os.path.join('tools', 'claims-v3', 'e224', s))
for nm, d in (('amend mesh', 'v3.4-cands/mesh'), ('amend mask-ceiling', 'v3.4-cands/mask-ceiling'), ('amend MM1-v3.2', 'v3.2'),
              ('amend MM1-v3.1', 'v3.1'), ('amend gemmlnc-af4', 'v3.3-cands/gemmlnc-af4')):
    E[nm] = sums_c(os.path.join(MM1A, d), 'SHA256SUMS')
ok('E model sums (both work copies)', all(v[0] == 0 and v[2] == 0 and v[1] > 0 for v in E.values()), {k: {'rc': v[0], 'ok': v[1], 'bad': v[2]} for k, v in E.items()})
WANT_OK = {'decl MM1-v3.2': 58, 'decl MM1-v3.1': 64, 'decl MM1-v3': 170, 'decl MM1-v2': 114}
ok('E model sums counts (MM1-v3.2 58, v3.1 64, v3 170, v2 114)', all(E[k][1] == v for k, v in WANT_OK.items()), {k: E[k][1] for k in WANT_OK})

# ---------------------------------------------------------------- F. the Q238 candidates
F = {}
F['posimb-mask FROZEN.txt (decl work copy)'] = sha(os.path.join(DECL, 'work', 'mask-posimb-FROZEN.txt')) == PM_FROZEN
r = subprocess.run(['sha256sum', '-c', os.path.join(DECL, 'work', 'mask-posimb-frozen-lines.txt')], cwd=os.path.join(MM1D, 'v3.4-cands', 'posimb-mask'),
                   capture_output=True, text=True)
F['posimb-mask listed files'] = {'rc': r.returncode, 'ok': sum(1 for x in r.stdout.splitlines() if x.endswith(': OK'))}
F['mesh FROZEN.txt (amend work copy)'] = sha(os.path.join(MM1A, 'v3.4-cands', 'mesh', 'FROZEN.txt')) == MESH_FROZEN
n, bad = frozen_lines(os.path.join(MM1A, 'v3.4-cands', 'mesh', 'FROZEN.txt'), os.path.join(OUT, 'mask-mesh'))
F['mesh FROZEN.txt lines vs its lane folder (lane-relative, as run; read only)'] = {'lines': n, 'bad': bad}
mfm = frozen_map(os.path.join(MM1A, 'v3.4-cands', 'mesh', 'FROZEN.txt'))
MESH_CALLED = {'scripts/mesh_term.py': 'scripts/mesh_term.py', 'scripts/mesh_l3.py': 'scripts/mesh_l3.py', 'scripts/compose_af4.py': 'scripts/compose_af4.py',
               'out/params-mesh.json': 'work/fit/params-mesh.json', 'out/features-mesh.json': 'work/features-mesh.json'}
F['mesh called files (amend work copy) = FROZEN.txt as run'] = {a: mfm.get(b) == sha(os.path.join(MM1A, 'v3.4-cands', 'mesh', a)) for a, b in MESH_CALLED.items()}
F['ceiling FROZEN.txt on disk (amend work copy)'] = sha(os.path.join(MM1A, 'v3.4-cands', 'mask-ceiling', 'FROZEN.txt')) == CEIL_DISK
F['ceiling posted copy (amend work/step1)'] = sha(os.path.join(AMD, 'work', 'step1', 'mask-ceiling-FROZEN-posted-1649ba5b.txt')) == CEIL_POSTED
# the five files the amendment's forecasts call, under the POSTED ceiling FROZEN.txt (the amendment names it)
called = ('mask_ceiling.py', 'params-mask-ceiling.json', 'scripts/r_common.py', 'scripts/rf_core.py', 'scripts/f01_features.py')
pl = frozen_map(os.path.join(AMD, 'work', 'step1', 'mask-ceiling-FROZEN-posted-1649ba5b.txt'))
F['ceiling called files equal to the POSTED FROZEN.txt lines'] = {c: (pl.get(c) == sha(os.path.join(MM1A, 'v3.4-cands', 'mask-ceiling', c))) for c in called}
q238 = open(os.path.join(W, 'out', 'orch', 'q238-frozen-posts.txt')).read()
F['q238 posts'] = {h[:8]: (re.search(r'^#(\S+) (\S+ \S+) PST: .*' + h, q238, re.M).group(1, 2) if re.search(h, q238) else None)
                   for h in (PM_FROZEN, MESH_FROZEN, CEIL_POSTED, CEIL_DISK)}
ok('F Q238 candidates frozen files', F['posimb-mask FROZEN.txt (decl work copy)'] and F['posimb-mask listed files']['rc'] == 0 and
   F['mesh FROZEN.txt (amend work copy)'] and not F['mesh FROZEN.txt lines vs its lane folder (lane-relative, as run; read only)']['bad'] and
   all(F['mesh called files (amend work copy) = FROZEN.txt as run'].values()) and
   F['ceiling FROZEN.txt on disk (amend work copy)'] and F['ceiling posted copy (amend work/step1)'] and
   all(F['ceiling called files equal to the POSTED FROZEN.txt lines'].values()) and all(F['q238 posts'].values()), F)

# ---------------------------------------------------------------- G. the land dirs
G = {'decl-e223 land SHA256SUMS': sums_c(os.path.join(DECL, 'land', 'tools', 'matmul', 'mm1', 'v3.1', 'blind-e223'), 'SHA256SUMS'),
     'amend-e223 land SHA256SUMS-amend1': sums_c(os.path.join(AMD, 'land', 'tools', 'matmul', 'mm1', 'v3.1', 'blind-e223'), 'SHA256SUMS-amend1')}
ok('G land dirs sums', all(v[0] == 0 and v[2] == 0 for v in G.values()), {k: {'rc': v[0], 'ok': v[1], 'bad': v[2]} for k, v in G.items()})
ok('G land paths absent on main', git('ls-tree', '--name-only', COMMIT, 'tools/matmul/mm1/v3.1/').count('blind-e223') == 0,
   {'listing_has_blind_e223': 'blind-e223' in git('ls-tree', '--name-only', COMMIT, 'tools/matmul/mm1/v3.1/')})

# ---------------------------------------------------------------- H. the work copies against GitHub main's blobs
MAIN = {}
for ln in git('ls-tree', '-r', COMMIT, '--', 'tools/matmul/mm1', 'tools/claims-v3', 'workloads/nocbench/analyze.py').splitlines():
    meta, path = ln.split('\t', 1)
    MAIN[path] = meta.split()[2]
H = {}
for nm, base in (('decl-e223 work/lab', DLW), ('amend-e223 work/lab', ALW)):
    cnt = collections.Counter()
    differ = []
    for dp, dn, fn in os.walk(base):
        for f in fn:
            p = os.path.join(dp, f)
            if os.path.islink(p):
                continue
            rel = os.path.relpath(p, base)
            top = '/'.join(rel.split('/')[:4])
            if rel not in MAIN:
                cnt[(top, 'absent on main')] += 1
            elif MAIN[rel] == blob(p):
                cnt[(top, 'equal')] += 1
            else:
                cnt[(top, 'DIFFER')] += 1
                differ.append(rel)
    H[nm] = {'counts': {f'{a} | {b}': v for (a, b), v in sorted(cnt.items())}, 'differ': differ[:40], 'n_differ': len(differ),
             'n_equal': sum(v for (a, b), v in cnt.items() if b == 'equal'), 'n_absent': sum(v for (a, b), v in cnt.items() if b == 'absent on main')}
ok('H work copies: no file differs from GitHub main', all(v['n_differ'] == 0 for v in H.values()), H)

# ---------------------------------------------------------------- I. the kit copy and the registration's schedules
OC = os.path.join(W, 'out', 'orch', 'e223-src')
I = {'orchestrator copy SRC-SHA256SUMS.txt': sha(os.path.join(OC, 'SRC-SHA256SUMS.txt')) == SRC_SUMS,
     'orchestrator copy -c': sums_c(OC, 'SRC-SHA256SUMS.txt'),
     'decl work copy SRC-SHA256SUMS.txt': sha(os.path.join(DECL, 'work', 'e223-src', 'SRC-SHA256SUMS.txt')) == SRC_SUMS}
reg = {}
for f in ['arms.json'] + [f'sched/{c}-S{i}.json' for c in ('a1c0', 'a1c1', 'a2c0') for i in (1, 2, 3)]:
    p1 = os.path.join(OC, 'src', f)
    p2 = os.path.join(DECL, 'work', 'e223-src', 'src', f)
    mp = f'tools/claims-v3/e223/proposal/src/{f}'
    reg[f] = {'orch_eq_decl': sha(p1) == sha(p2), 'main_eq_orch': MAIN.get(mp) == blob(p1)}
I['registered schedules and arms.json'] = reg
ok('I kit copy and registration', I['orchestrator copy SRC-SHA256SUMS.txt'] and I['orchestrator copy -c'][0] == 0 and I['orchestrator copy -c'][1] == 53
   and I['decl work copy SRC-SHA256SUMS.txt'] and all(v['orch_eq_decl'] and v['main_eq_orch'] for v in reg.values()), I)

out = {'what': 'blind-e223 step 0b: every frozen file by sha256', 'lab_commit': COMMIT, 'python': sys.version.split()[0], 'checks': R,
       'n_checks': len(R), 'n_pass': sum(1 for v in R.values() if v['ok']), 'fails': FAILS}
json.dump(out, open(os.path.join(L, 'logs', 'step0-checks.json'), 'w'), indent=1, sort_keys=True)
for k, v in R.items():
    print(('PASS ' if v['ok'] else 'FAIL ') + k + ' ' + json.dumps(v['detail'])[:600])
print(f"{out['n_pass']} of {out['n_checks']} checks PASS; fails {FAILS}")
sys.exit(0 if not FAILS else 1)
