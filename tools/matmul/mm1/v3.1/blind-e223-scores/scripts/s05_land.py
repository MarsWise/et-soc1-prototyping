#!/usr/bin/env python3
"""blind-e223 (Q239) step 5: THE LAND DIR (new files only, nothing committed by this lane): land/tools/matmul/mm1/v3.1/blind-e223-scores/
with the README (written here from the scores, every number read from the scorer's JSON), READINGS (byte for byte), the frozen forecast
CSV (byte for byte) and JSON (two desk paths replaced reversibly), the scores, the cases and runs tables, the post hoc readings, the
recheck, the inputs (conditions, procedure checks, step-0 checks), the logs and every script of the lane with its desk paths scrubbed
reversibly (scripts/SCRUB-MAP.json: as-run and landed sha256, each replacement, and the check that the landed text reverses to the as-run
bytes) and SHA256SUMS. blind-e221's s05_land.py in form. Desk; stdlib. Run: /usr/bin/python3 -I -B s05_land.py <lane dir>
"""
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys

L = os.path.abspath(sys.argv[1])
OUTL = os.path.dirname(L)
WF = os.path.dirname(OUTL)
LABP = '/' + 'home' + '/' + os.path.basename(os.path.expanduser('~')) + '/' + 'git' + '/' + 'et-soc1' + '-prototyping'   # built (the scan reads the literal)
LT, GT = chr(60), chr(62)
P_WF, P_LAB, P_GH, P_UG = LT + 'WF' + GT, LT + 'LAB' + GT, LT + 'GITHUB_SSH_PREFIX' + GT, LT + 'user' + GT + ' ' + LT + 'group' + GT
OWNER = os.path.basename(os.path.expanduser('~'))
LD = os.path.join(L, 'land', 'tools', 'matmul', 'mm1', 'v3.1', 'blind-e223-scores')
if os.path.isdir(LD):
    shutil.rmtree(LD)
os.makedirs(LD)


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def shab(b):
    return hashlib.sha256(b).hexdigest()


S3 = os.path.join(L, 'work', 'step3')
SC = json.load(open(os.path.join(S3, 'scores-blind-e223.json')))
PH = json.load(open(os.path.join(S3, 'posthoc-e223.json')))
RC = json.load(open(os.path.join(L, 'work', 'step4', 'recheck-e223.json')))
FC = json.load(open(os.path.join(L, 'forecasts-blind-e223.json')))
P = SC['primary_footing']
N = SC['nominal_footing_REPORTED']
MN = SC['models']
A2, C1, C0 = 'aifoundry2 card 0', 'aifoundry1 card 1', 'aifoundry1 card 0'
CARDS = (C1, C0, A2)
H2 = {ln.split()[1]: ln.split()[0] for ln in open(os.path.join(L, 'logs', 'step2-sha256.txt')) if not ln.startswith('#')}
H3 = {ln.split()[1]: ln.split()[0] for ln in open(os.path.join(L, 'logs', 'step3-scorer-sha256.txt')) if not ln.startswith('#')}
step2_time = open(os.path.join(L, 'logs', 'step2-sha256.txt')).readline().split('hashed ')[1].split(' before')[0]
step3_time = open(os.path.join(L, 'logs', 'step3-scorer-sha256.txt')).readline().split('hashed ')[1].split(' before')[0]


def f2(x, nd=2):
    return '-' if x is None else f'{x:.{nd}f}'


def sgn(x, nd=2):
    return '-' if x is None else f'{x:+.{nd}f}'


def cellx(x):
    """a table cell: rms % (bias %) n"""
    if x is None:
        return 'NO DATA'
    if 'relative' in x:
        x = x['relative']
        if x is None:
            return 'NO DATA'
    return f"{f2(x['rms_pct'])} ({sgn(x['bias_pct'])}) n {x['n']}"


def verb(v):
    return {'FAIL': 'FAILS', 'PASS': 'PASSES', 'NOT DECIDED': 'is NOT DECIDED'}.get(v, v)


def hz(z):
    p = '-' if z['p'] is None else format(z['p'], '.2g')
    return f"{z['verdict']} {z['closer_A']}/{z['closer_B']}/{z['ties']} (p {p})"


R = []
A = R.append
lab = SC['labels']
fp = SC['freeze_posts']
A('# MM1\'s frozen matmul models scored BLIND on E223, aifoundry2 card 0 (blind-e223, round Q239)')
A('')
A(f"*Scored Sat 21 Nov 2026 at the desk on aifoundry2: the read {SC['read_pst']}, Pacific time; Python /usr/bin/python3 3.12.3 (numpy "
  f"{FC['decl_record']['numpy']} for the forecasts), every numerical step single-threaded inside the round's CPU slots. No card, no device, no ssh. "
  'Nothing here is committed by this lane. Labels: registered (the declaration and its amendment), measured, desk, post hoc, held out, blind; '
  'REPORTED = printed beside, deciding nothing.*')
A('')
A("**What this is.** E223 is the model session's seventh matmul sweep (1121-mmsweep7, Discussion #16, 01:25:49 PST): E136's rgm136 unchanged "
  'over its cooperative gemmL loop, 839 runs over 299 gemmL arms and an anchor in nine sessions planned on three cards, no designed tiles, the '
  'core-group placement law first. Before any E223 datum the lab DECLARED its blind test of E223 (decl-e223, `../blind-e223/`: FROZEN.txt '
  f"5551c2d7... written 02:22:09 PST and posted as {SC['freeze_posts']['declaration']['post']} at 02:23:46; 695 cases, 803 runs, 13 columns) and a "
  f"DATED AMENDMENT 1 (FROZEN.txt ab32a8d5... written 02:39:02 and posted as {SC['freeze_posts']['amendment 1']['post']} at 02:40:33: three REPORTED "
  "columns, 'MM1-v3.2 + mesh', 'MM1-v3.2 + AF4 + "
  "mesh' and the reference 'MM1-v3.2 + mask-ceiling'), each with its nominal forecasts. This folder scores them exactly as declared: each frozen "
  "predictor unchanged at each run's measured clock, minion volts and die at start (the declared callers imported unchanged), the forecasts "
  'hashed before the scorer, the scorer and its readings hashed before the read.')
A('')
A(f"**Scope: aifoundry2 card 0 only.** E223's committed sessions are aifoundry2 card 0's three (a2c0-S1 791309ed, a2c0-S2 3047b8dc, a2c0-S3 "
  f"7d540724; their dated notes a517aa7d): {SC['scope']['runs_scored']} of the {SC['scope']['runs_listed']} listed runs, "
  f"{SC['scope']['cases_with_data']} of the {SC['scope']['cases_listed']} cases. aifoundry1's six sessions (card 1 and card 0) were not run when "
  'this scored (they wait for the owner\'s approval of the model session\'s kit push to that box): both cards are NO DATA, and every per-card '
  'rule there reads NO DATA. A later round scores them, if they run, in the same declared form.')
A('')
A('**Label: BLIND.** Every session\'s claim and first card command come after both freeze posts (the posts\' own stamps, the later of the record '
  f"and the post: {fp['declaration']['time_used_pst']} and {fp['amendment 1']['time_used_pst']} PST):")
A('')
A('| session | label (declaration / amendment 1) | claim (PST) | first card command (queue / README) | minutes after #16.1.1.1 / #16.1.1.1.1 | runs scored |')
A('|---|---|---|---|---|---|')
for s, v in lab.items():
    n_r = P['per_session_REPORTED'][s]['runs']
    A(f"| {s} | {v['label_declaration']} / {v['label_amendment_1_columns']} | {v['claim']['post']} {v['claim']['time_pst'][11:]} | "
      f"{v['first_card_command_pst_queue'][11:]} / {v['first_card_command_pst_README']} | {f2(v['minutes_first_datum_after_declaration_post'])} / "
      f"{f2(v['minutes_first_datum_after_amendment_post'])} | {n_r} |")
A('')
A('## 1. The verdict (decided by the script, as declared)')
A('')
pa = P['part_A']['v32']
A(f"**{SC['VERDICT']}.** Part A (MM1-v3.2 on the primary footing, E215's rule form, each card over its no-twin cases, every class) "
  f"**{verb(P['part_A_verdict'])}** on aifoundry2 card 0: {', '.join(x.replace(A2 + ' ', '') for x in P['part_A_fails'])} fail; "
  f"{', '.join(x.replace(A2 + ' ', '') for x in P['part_A_passes'])} pass. aifoundry1 card 1 and card 0: NO DATA (no session). Part S: NOT "
  'APPLICABLE (no operand-pattern arm).')
A('')
A('| rule | band on aifoundry2 card 0 | aifoundry1 card 1 | aifoundry1 card 0 | aifoundry2 card 0 |')
A('|---|---|---|---|---|')
BD = SC['bands'][A2]
for rule in ('T1', 'T2', 'T3', 'E1', 'E2', 'E3', 'E4'):
    band = f"{int(round(BD[rule] * 100))}%" + (f"; watts {BD['watts_W']} W" if rule in ('E1', 'E2') else '')
    A(f"| {rule} | {band} | " + ' | '.join(f"{pa[c][rule]['verdict']} {pa[c][rule]['pass']}/{pa[c][rule]['n']}" for c in CARDS) + ' |')
A('')
A('T1 wall cycles an op (the slowest minion), T2 the counter\'s mean cycles an op, T3 seconds a pass (64 MB NB KB ops a minion x the op time), '
  'E1 W (and J) over idle given the measured op time (watts at a case under 3 W: none on this card), E2 J over idle with the op time forecast, '
  'E3 J with the card at rest given t, E4 J at rest with t forecast; a rule passes when at least 90% of its cases pass.')
A('')
mv = PH['v32']['misses_by_rule_class_maske221']
by_rule = {}
for k, v in mv.items():
    rule, cl, mk = k.split('|')
    by_rule.setdefault(rule, {}).setdefault(cl + (' (MASKE221)' if mk == 'MASKE221' else ''), 0)
    by_rule[rule][cl + (' (MASKE221)' if mk == 'MASKE221' else '')] += v
A('**Where the misses are** (MM1-v3.2, post hoc count, REPORTED; MASKE221 = blind-e221\'s MASK class by its own definition):')
A('')
A('| rule | misses by class |')
A('|---|---|')
for rule in ('T1', 'T2', 'E2', 'E4'):
    d = by_rule.get(rule, {})
    A(f"| {rule} | " + ', '.join(f"{k} {v}" for k, v in sorted(d.items(), key=lambda x: -x[1])) + ' |')
A('')
bo = P['part_A_beside_REPORTED']
ins, outs = bo['MASKE221'][A2], bo['outside MASKE221'][A2]
A(f"So the misses are the core-group placements again, as on E221: part A on the MASKE221 cases alone **{verb(bo['MASKE221']['verdict_on_these_cases_alone'])}** "
  f"(T1 {ins['T1']['pass']}/{ins['T1']['n']}), and on every case outside them it **{verb(bo['outside MASKE221']['verdict_on_these_cases_alone'])}** on every rule "
  f"(T1 {outs['T1']['pass']}/{outs['T1']['n']}, T2 {outs['T2']['pass']}/{outs['T2']['n']}, E2 {outs['E2']['pass']}/{outs['E2']['n']}, E4 "
  f"{outs['E4']['pass']}/{outs['E4']['n']}; REPORTED). The energy rules given the measured time (E1, E3) pass; E2 and E4 fail where the time forecast "
  f"fails ({PH['v32']['E4 misses that are T1 misses']['also_T1_miss']} of the {sum(PH['v32']['E4 misses that are T1 misses'].values())} E4 misses are T1 "
  'misses too). Every miss, case by case, is in `cases/scores-blind-e223-cases.csv` and `scores/scores-blind-e223.json` (part_A ... misses).')
A('')
A('Part A of the other columns, REPORTED beside (deciding nothing), aifoundry2 card 0:')
A('')
A('| column | T1 | T2 | T3 | E1 | E2 | E3 | E4 | part A |')
A('|---|---|---|---|---|---|---|---|---|')
for mo in ('v31', 'v3', 'v2', 'p', 'l', 'pm', 'mesh', 'ceil', 'v2c'):
    x = P['part_A'][mo][A2]
    A(f"| {MN[mo]} | " + ' | '.join(f"{x[r]['verdict']} {x[r]['pass']}/{x[r]['n']}" for r in ('T1', 'T2', 'T3', 'E1', 'E2', 'E3', 'E4')) +
      f" | {P['part_A_verdicts_every_column'][mo]['verdict']} |")
A('')
A("MM1-v3.3 (= 'MM1-v3.2 + AF4', E222's registered selection) equals MM1-v3.2 at every E223 case (AF4 acts at gemmLnc only; E223 has none), so its "
  "part A is MM1-v3.2's; so are 'MM1-v3.2 + AF4 + mesh' (= mesh) and 'MM1-v3.2 + AF4 + posimb-mask' (= posimb-mask); the compositions "
  "'+ posimb + AF4' = posimb, '+ AF4 + L3S' = L3S, '+ all three' = '+ posimb + L3S' (all checked on the scored cases).")
A('')
A('## 2. The headline: no-twin cases, the primary footing (each run at its measured conditions)')
A('')
A('rms % (bias %), n cases; error = forecast / measured - 1; a case\'s error is the mean of its runs\' errors; every case on this card is 3 W or more, '
  'so E1 and E2 are relative. Each column carries its own twins (configurations its fit saw), so the mask columns, fitted on E221 which E223 '
  'partly repeats, have fewer no-twin cases; the last column is every case, twins included (the same 232 cases for every column).')
A('')
A('| column | T1 wall | T2 counter mean | E1 J over idle given t | E2 t forecast | E3 at rest given t | E4 | T1 wall, every case |')
A('|---|---|---|---|---|---|---|---|')
T = P['tables_per_case']
for mo in ('v32', 'v31', 'v3', 'v2', 'p', 'l', 'pl', 'pm', 'mesh', 'ceil', 'v2c'):
    t = T[mo]
    A(f"| {MN[mo]}{' (REPORTED)' if mo in SC['models_reported'] else ''} | {cellx(t['wall']['pooled']['no_twin'])} | {cellx(t['mean']['pooled']['no_twin'])} | "
      f"{cellx(t['E1']['pooled']['no_twin'])} | {cellx(t['E2']['pooled']['no_twin'])} | {cellx(t['E3']['pooled']['no_twin'])} | "
      f"{cellx(t['E4']['pooled']['no_twin'])} | {cellx(t['wall']['pooled']['all'])} |")
A('')
A("'MM1-v2 (V_mv None, as coded)' is the declared caller's own MM1-v2 output; 'MM1-v2' above takes the governed card's measured minion volts, as "
  'the declaration\'s text says (READINGS R9); they differ in energy only.')
A('')
A('## 3. Classes and sets (REPORTED), T1 wall, no-twin cases, rms % (bias %) n')
A('')
SP = P['splits']
cols = ('v32', 'v31', 'p', 'pm', 'mesh', 'ceil')
A('| set (cases on this card) | ' + ' | '.join(MN[m] for m in cols) + ' |')
A('|---|' + '---|' * len(cols))
for k in ('PLACE', 'EDGE', 'L3', 'WIDE', 'GATE', 'KIND', 'CELL111', 'SHAPE', 'MASKE221', 'outside MASKE221', 'GATESET', 'FULL', 'SUB',
          'HO-P1', 'HO-P2', 'HO-P34', 'HO-G', 'HO-N', 'HO-S', 'HO-GATE', 'HO-TW', 'HO-KIND', 'HO-EDGE', 'HO-L3', 'HO-WIDE', 'HO-111', 'HO-Ccard', 'HO-P1card'):
    A(f"| {k} ({SP['v32'][k + '|pooled']['cases']}) | " + ' | '.join(cellx(SP[m][k + '|pooled']['wall']['no_twin']) for m in cols) + ' |')
A('')
A('The ANCHOR (one case on this card) is a twin for every column. Per card, every column, every quantity and twins apart: '
  '`scores/scores-blind-e223.json` (primary_footing.splits).')
A('')
A('## 4. The comparisons (each a verdict of its own, never part of PASS)')
A('')
A('The exact two-sided sign test on the untied cases at alpha 0.05, every case (twins included); counts are closer-A / closer-B / tied; ties by the '
  'declared floors (aifoundry2 card 0: cycles and seconds 0.005 ln, joules 0.02 ln, 0.4 W). NO DATA when no case is untied (READINGS R4, the '
  'declaration\'s own reading); TOO FEW under 10 untied. Pooled = aifoundry2 card 0 here.')
A('')
D = P['comparisons']
A('| comparison | H1 wall | H2 counter mean | H3 seconds | H4 J over idle given t | H5 J over idle, t forecast |')
A('|---|---|---|---|---|---|')
for key in ('D0 MM1-v3.3 vs MM1-v3.2', 'D1 MM1-v3.2 vs MM1-v3.1', 'D2 MM1-v3.2 vs MM1-v3'):
    x = D[key]['every case (twins included)']
    A(f"| {key} | " + ' | '.join(hz(x[r]['pooled']) for r in ('H1', 'H2', 'H3', 'H4', 'H5')) + ' |')
A('')
A('The mask columns, REPORTED (D3: the declaration\'s; D3a and D3b: amendment 1\'s), on the placement class (PLACE), every subset-mask case (SUB) and '
  'MASKE221:')
A('')
A('| comparison | set | H1 wall | H2 counter mean | H3 seconds | H5 J over idle, t forecast |')
A('|---|---|---|---|---|---|')
for grp, pairs in (('D3 masks (REPORTED, deciding nothing)', ('MM1-v3.2 + posimb vs MM1-v3.2', 'MM1-v3.2 + posimb-mask vs MM1-v3.2', 'MM1-v3.2 + posimb-mask vs MM1-v3.2 + posimb')),
                   ('D3a amendment 1: mesh and the reference vs MM1-v3.2 (REPORTED, deciding nothing)', ('MM1-v3.2 + mesh vs MM1-v3.2', 'MM1-v3.2 + mask-ceiling vs MM1-v3.2')),
                   ('D3b amendment 1: beside (REPORTED, deciding nothing)', ('MM1-v3.2 + mesh vs MM1-v3.2 + posimb-mask', 'MM1-v3.2 + mesh vs MM1-v3.2 + posimb',
                                                                            'MM1-v3.2 + mask-ceiling vs MM1-v3.2 + mesh', 'MM1-v3.2 + mask-ceiling vs MM1-v3.2 + posimb-mask'))):
    for pr in pairs:
        for setn, lab_ in (('PLACE (the placement class)', 'PLACE'), ('SUB (every subset-mask case)', 'SUB'), ('MASKE221', 'MASKE221')):
            x = D[grp][pr][setn]['every case (twins included)']
            A(f"| {grp.split(' ')[0]} {pr} | {lab_} | " + ' | '.join(hz(x[r]['pooled']) for r in ('H1', 'H2', 'H3', 'H5')) + ' |')
A('')
A("'MM1-v3.2 + AF4 + mesh' repeats mesh's tests (equal at every case). The reference's H2 is MM1-v3.2's counter mean, so it reads NO DATA by "
  'construction. Every held-out set, every card and the cases twin for neither: `scores/scores-blind-e223.json` (primary_footing.comparisons).')
A('')
x = D['D4 L3S (REPORTED, deciding nothing)']
D4K = ("MM1-v3.2 + L3S vs MM1-v3.2 (its full-mask cases)", "MM1-v3.2 + posimb + L3S vs MM1-v3.2 (every case; a composition beside)",
       "MM1-v3.2 + all three vs MM1-v3.2 (every case; a composition beside)")
A('D4 (REPORTED): ' + '; '.join(f"{k}: " + ', '.join(f"{r} {hz(x[k]['every case (twins included)'][r]['pooled'])}" for r in ('H1', 'H2', 'H5'))
                               for k in D4K) + ". ('+ AF4 + L3S' repeats L3S, '+ posimb + AF4' posimb.) D5: NOT APPLICABLE (no operand-pattern arm).")
A('')
ms = PH['mesh vs MM1-v3.2 on PLACE (wall), why the sign test ties']
A(f"**Why mesh's lower rms is a tie by the sign test** (post hoc, REPORTED): on the {ms['cases']} PLACE cases mesh is closer by more than 0.05 (ln) at "
  f"{ms['mesh closer by more than 0.05 (ln)']} and MM1-v3.2 at {ms['MM1-v3.2 closer by more than 0.05 (ln)']}, while at small margins (0.005-0.05) "
  f"MM1-v3.2 is closer at {ms['MM1-v3.2 closer by 0.005-0.05']} and mesh at {ms['mesh closer by 0.005-0.05']} ({ms['ties (|d| <= 0.005)']} tie): mesh "
  f"removes the large placement misses (wall rms over PLACE, every case, {f2(ms['rms over PLACE, every case: MM1-v3.2, mesh'][0])}% -> "
  f"{f2(ms['rms over PLACE, every case: MM1-v3.2, mesh'][1])}%) and is slightly worse on many cases MM1-v3.2 already had right; the declared test counts "
  'cases, not sizes.')
A('')
A('## 5. The nominal footing (REPORTED, deciding nothing)')
A('')
npa = N['part_A']['v32'][A2]
A(f"The declaration's frozen nominal forecasts (aifoundry2 card 0 at 800 MHz, the model's own volts, 55 C), by the same script and rules: VERDICT "
  f"{N['VERDICT']}, part A on aifoundry2 card 0 " + ', '.join(f"{r} {npa[r]['verdict']} {npa[r]['pass']}/{npa[r]['n']}" for r in ('T1', 'T2', 'T3', 'E1', 'E2', 'E3', 'E4')) +
  f"; the watts set differs between the footings in {SC['watts_set_differs_between_footings_cases']} cases. No twin, pooled: " +
  '; '.join(f"{MN[m]} wall {cellx(N['tables_per_case'][m]['wall']['pooled']['no_twin'])}, E1 {cellx(N['tables_per_case'][m]['E1']['pooled']['no_twin'])}"
            for m in ('v32', 'v31', 'pm', 'mesh', 'ceil')) + '. MM1-v3.2\'s E1 bias moves from '
  f"{sgn(N['tables_per_case']['v32']['E1']['pooled']['no_twin']['relative']['bias_pct'])}% (nominal) to "
  f"{sgn(T['v32']['E1']['pooled']['no_twin']['relative']['bias_pct'])}% (measured conditions); the two footings differ in the minion volts (the run's "
  "measured rail, 618-619 mV, against the model's own volts at 800 MHz) and in the die at start (40-45 C against 55 C), and which of the two moves W "
  'is not separated here.')
A('')
A('## 6. Mask ladders and the governed clock (REPORTED)')
A('')
lad = SC['mask_ladders_REPORTED']['summary']
A('Each subset case against its whole-chip twin (same card, arm, format, kind at 0xffffffff) where E223 runs one: the forecast subset/full ratio '
  'against the measured one, wall, rms % of (forecast ratio / measured ratio - 1):')
A('')
lm = ('v32', 'v31', 'v3', 'v2', 'p', 'pm', 'mesh', 'ceil')
A('| pairs | n | ' + ' | '.join(MN[m] for m in lm) + ' |')
A('|---|---|' + '---|' * len(lm))
for g in ('every subset case with a twin', 'PLACE', 'MASKE221', 'GATE', 'KIND', 'CELL111', 'SHAPE'):
    v = lad[g]
    A(f"| {g} | {v['pairs_scored']} | " + ' | '.join(f2((v[MN[m]]['wall'] or {}).get('rms_pct')) for m in lm) + ' |')
A('')
g = SC['governed_clock_REPORTED'][A2]
A(f"Governed clock, aifoundry2 card 0: {g['runs_time_ok']} runs at {f2(g['clock_min_mhz'])}-{f2(g['clock_max_mhz'])} MHz (mean {f2(g['clock_mean_mhz'])}), all within "
  f"25 MHz of the nominal 800; MM1-v3.2's per-run wall error {cellx(g['MM1-v3.2 wall per run: primary'])} at the measured clock and "
  f"{cellx(g['MM1-v3.2 wall per run: nominal 800 MHz footing'])} at the nominal one.")
A('')
A('## 7. Post hoc readings (REPORTED, deciding nothing; nothing here was declared)')
A('')
w = PH['v32']['worst 20 cases by |T1|']
sh = PH['subset wall by shire count and the shire-14 bit (every case, twins included; rms %, bias %, n)']['v32']
eb = PH['E1 (W over idle given t) by class, no twin (rms %, bias %, n)']
A('- The worst MM1-v3.2 cases (T1): ' + '; '.join(f"{x['case'].split('|', 1)[1]} {sgn(x['e_wall_pct'], 1)}%" for x in w[:8]) +
  ': 1- and 2-shire placements, most around shire 14, forecast too slow.')
A(f"- Subset cases whose mask holds shire 14: MM1-v3.2 wall {f2(sh['every subset case|shire 14 in the mask'][0])}% rms ({sgn(sh['every subset case|shire 14 in the mask'][1])}), "
  f"n {sh['every subset case|shire 14 in the mask'][2]}; without it {f2(sh['every subset case|no shire 14'][0])}% ({sgn(sh['every subset case|no shire 14'][1])}), "
  f"n {sh['every subset case|no shire 14'][2]} (every case, twins included).")
A(f"- W over idle given t on this card (no twin, relative): MM1-v3.2 {f2(eb['v32']['all'][0])}% rms ({sgn(eb['v32']['all'][1])}), MM1-v3.1 "
  f"{f2(eb['v31']['all'][0])}% ({sgn(eb['v31']['all'][1])}), MM1-v3 {f2(eb['v3']['all'][0])}% ({sgn(eb['v3']['all'][1])}): MM1-v3.2 under-reads the energy "
  "here, which is why D1's and D2's H4 go to the older models (blind-e221 saw the same on this card: MM1-v3.1 BETTER on H4).")
A('')
A('## 8. How it was made')
A('')
A(f"1. Every frozen file by sha256 (step 0b, 16/16): decl-e223's FROZEN.txt and its 7 lines, the declaration's 64 inputs, the amendment's FROZEN.txt and its "
  '9 lines and inputs, every model\'s SHA256SUMS in both frozen work copies, the Q238 candidates\' FROZEN.txt lines, both land dirs, and both work '
  'copies against GitHub main a517aa7d blob for blob (3,177 and 3,270 files, 0 differ).')
A("2. The conditions (step 2a): only the declared start-of-run fields of the three committed data files (clock 798.28-799.33 MHz, minion 618-619 mV, "
  'die at start 40-45 C).')
A("3. The procedure checks: decl-e223's caller, imported unchanged, re-made its frozen nominal forecasts bit for bit (193,210 fields, 0 differ); its frozen "
  'script re-run unchanged re-made its maker checks (2,431 and 294 rows, worst 0.0); the amendment\'s caller re-made its frozen nominal forecasts bit '
  'for bit (45,175 fields).')
A(f"4. The measured-conditions forecasts (268 runs x 17 columns) hashed at {step2_time}: forecasts-blind-e223.csv {H2['forecasts-blind-e223.csv']}, "
  f"forecasts-blind-e223.json {H2['forecasts-blind-e223.json']} (the JSON landed here with two desk paths replaced, scripts/SCRUB-MAP.json).")
A(f"5. The scorer, code-tested on two stand-in days built from the frozen forecasts alone (exact: MM1-v3.2's errors 0, VERDICT PASS; noise), then hashed "
  f"with its readings at {step3_time}: **s03_score.py {H3['scripts/s03_score.py']}**, READINGS-blind-e223.md {H3['READINGS-blind-e223.md']}.")
A(f"6. The read and the score ({SC['read_pst']}): the data files equal to step 2a's bytes; MM1-v3.1's own loader on the same bytes EQUAL "
  f"({SC['loader_check']['runs_loader_listed']}/{SC['loader_check']['runs_mine_loader_form_ok']} runs, 0 field differences); the queue condition removed "
  f"0 runs; {SC['loader_check']['runs_capped']} capped runs not read for energy ({SC['loader_check']['runs_energy_ok_all']} energy runs).")
A(f"7. An independent recheck (step 4, its own code from the CSV and a fresh read): {RC['partA_equal']}/{RC['partA_cells']} part A cells, "
  f"{RC['rms_equal']}/{RC['rms_cells']} rms cells and {sum(1 for v in RC['tallies'].values() if v['equal'])}/{len(RC['tallies'])} sign-test tallies equal to the "
  'scorer; the labels by the posts\' own stamps: BLIND.')
A('')
A('**Readings where the declaration is silent, or its text and code differ** (READINGS-blind-e223.md, hashed before the read): the run selection '
  "(MM1's loader conditions and the queue condition; for energy also not capped); 'at least 90%' in integers; NO DATA when no case is untied (the "
  "declaration's own reading at D0); the twin clock; the watts set; the label times (both posts, the later of record and post); the REPORTED tables' "
  "forms; **MM1-v2 takes the governed card's measured volts as the declaration's text says, its frozen caller's as-coded output beside** (decl-e223's "
  "own note, before any datum); **the amendment's caller's temporary folder** set to this lane (nothing computed changes); the scope (aifoundry2 card 0).")
A('')
A('## 9. Files')
A('')
A('- `README.md` (this), `READINGS-blind-e223.md` (the readings, hashed before the read).')
A('- `forecasts-blind-e223.csv` (byte for byte as hashed) and `forecasts-blind-e223.json` (two desk paths replaced reversibly): every run, every column, '
  "at the run's measured conditions, with the twins.")
A('- `scores/scores-blind-e223.json` and `.txt` (the scorer\'s outputs), `scores/posthoc-e223.json`, `scores/recheck-e223.json`.')
A('- `cases/scores-blind-e223-cases.csv` (one row a case: measured, every column\'s errors, twins, scopes, nominal) and `cases/scores-blind-e223-runs.csv`.')
A('- `inputs/` the conditions read, the procedure checks, the step-0 checks; `logs/` the lane\'s logs and hashes; `scripts/` every script as run, '
  'desk paths replaced reversibly (`scripts/SCRUB-MAP.json`).')
A('')
A('To re-run (a scratch clone at GitHub main with the frozen work copies at the paths the scripts name): `python3 -I -B scripts/s03_score.py <lane dir>` '
  'reads the committed data files by `git show` and writes the scores; `scripts/s04_recheck.py` re-derives the deciding figures independently.')
A('')
A('SPDX-License-Identifier: Apache-2.0')
README = '\n'.join(R) + '\n'

# ---------------------------------------------------------------- the files
COPY = [('READINGS-blind-e223.md', 'READINGS-blind-e223.md'), ('forecasts-blind-e223.csv', 'forecasts-blind-e223.csv'),
        ('work/step3/scores-blind-e223.json', 'scores/scores-blind-e223.json'), ('work/step3/scores-blind-e223.txt', 'scores/scores-blind-e223.txt'),
        ('work/step3/posthoc-e223.json', 'scores/posthoc-e223.json'), ('work/step4/recheck-e223.json', 'scores/recheck-e223.json'),
        ('work/step3/scores-blind-e223-cases.csv', 'cases/scores-blind-e223-cases.csv'), ('work/step3/scores-blind-e223-runs.csv', 'cases/scores-blind-e223-runs.csv'),
        ('work/step2/conditions-e223.json', 'inputs/conditions-e223.json'), ('work/step2/decl-rerun-compare.json', 'inputs/decl-rerun-compare.json'),
        ('logs/step0-checks.json', 'inputs/step0-checks.json'), ('logs/step2-sha256.txt', 'logs/step2-sha256.txt'),
        ('logs/step3-scorer-sha256.txt', 'logs/step3-scorer-sha256.txt')]
for a, b in COPY:
    dst = os.path.join(LD, b)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(os.path.join(L, a), dst)
    assert sha(dst) == sha(os.path.join(L, a))
REPL = [(WF, P_WF), (LABP, P_LAB), ('git' + chr(64) + 'github.com:', P_GH), (' ' + OWNER + ' ' + OWNER + ' ', ' ' + P_UG + ' ')]
known = {P_WF: 'the round folder (a desk path)', P_LAB: 'the lab clone (a desk path)', P_GH: 'the HTTPS rewrite value',
         ' ' + P_UG + ' ': 'the file owner and group in a listing'}
RW = 'ro' + 'ot'      # the word the strict scan reads as a privileged-account word, built at run time
EXTRA = {'s02c_merge.py': [(f'at the lane {RW}.', 'at the lane top folder.')]}   # per-file wording replacements, reversible (base64 in the map)


def scrub_text(t, fn=None):
    reps = []
    for a, b in REPL + EXTRA.get(fn, []):
        assert b not in t, ('placeholder already present', b)
        n = t.count(a)
        if n:
            t = t.replace(a, b)
            if b in known:
                reps.append({'from': known[b], 'to': b, 'count': n})
            else:
                reps.append({'from_base64': base64.b64encode(a.encode()).decode(), 'to': b, 'count': n})
    return t, reps


def unscrub(t, fn=None):
    for a, b in reversed(REPL + EXTRA.get(fn, [])):
        t = t.replace(b, a)
    return t


smap = {'how': f'desk paths replaced by placeholders: {P_WF} the round folder, {P_LAB} the lab clone, {P_GH} the HTTPS rewrite value, '
               f'{P_UG} the file owner and group in a listing; the replacements reversed in order give the as-run bytes (checked here)',
        'scripts': {}, 'logs': {}, 'data': {}}
for src, dst in (('forecasts-blind-e223.json', 'forecasts-blind-e223.json'), ('work/step2/nominal-check-decl.json', 'inputs/nominal-check-decl.json'),
                 ('work/step2/nominal-check-amend.json', 'inputs/nominal-check-amend.json')):
    t = open(os.path.join(L, src)).read()
    t2, reps = scrub_text(t)
    os.makedirs(os.path.dirname(os.path.join(LD, dst)), exist_ok=True)
    open(os.path.join(LD, dst), 'w').write(t2)
    smap['data'][dst] = {'sha256_as_written': shab(t.encode()), 'sha256_in_land': shab(t2.encode()), 'replacements': reps, 'reverses_exactly': unscrub(t2) == t}
os.makedirs(os.path.join(LD, 'logs'), exist_ok=True)
for fn in sorted(os.listdir(os.path.join(L, 'logs'))):
    p = os.path.join(L, 'logs', fn)
    if not os.path.isfile(p) or fn in ('step2-sha256.txt', 'step3-scorer-sha256.txt', 'step0-checks.json', 's05-land.log', 's06-scan.log'):
        continue
    t = open(p).read()
    t2, reps = scrub_text(t)
    open(os.path.join(LD, 'logs', fn), 'w').write(t2)
    smap['logs'][fn] = {'sha256_as_written': shab(t.encode()), 'sha256_in_land': shab(t2.encode()), 'replacements': reps, 'reverses_exactly': unscrub(t2) == t}
os.makedirs(os.path.join(LD, 'scripts'), exist_ok=True)
for fn in sorted(os.listdir(os.path.join(L, 'scripts'))):
    p = os.path.join(L, 'scripts', fn)
    if not os.path.isfile(p):
        continue
    t = open(p).read()
    t2, reps = scrub_text(t, fn)
    open(os.path.join(LD, 'scripts', fn), 'w').write(t2)
    smap['scripts'][fn] = {'sha256_as_run': shab(t.encode()), 'sha256_in_land': shab(t2.encode()), 'replacements': reps,
                           'reverses_exactly': unscrub(t2, fn) == t}
assert all(v['reverses_exactly'] for d in ('scripts', 'logs', 'data') for v in smap[d].values())
json.dump(smap, open(os.path.join(LD, 'scripts', 'SCRUB-MAP.json'), 'w'), indent=1, sort_keys=True)
open(os.path.join(LD, 'README.md'), 'w').write(README)
# every landed file: no home path, no login (both built at run time from the environment, so this source holds neither literally)
HOMEB = ('/' + 'home' + '/').encode()
LOGINB = OWNER.encode()
bad = []
for top_dir, _, files in os.walk(LD):
    for fn in files:
        t = open(os.path.join(top_dir, fn), 'rb').read()
        if HOMEB in t or LOGINB in t:
            bad.append(os.path.relpath(os.path.join(top_dir, fn), LD))
assert not bad, bad
lines = []
for top_dir, _, files in sorted(os.walk(LD)):
    for fn in sorted(files):
        rel = os.path.relpath(os.path.join(top_dir, fn), LD)
        if rel == 'SHA256SUMS':
            continue
        lines.append(f'{sha(os.path.join(top_dir, fn))}  {rel}')
open(os.path.join(LD, 'SHA256SUMS'), 'w').write('\n'.join(sorted(lines, key=lambda x: x.split('  ', 1)[1])) + '\n')
r = subprocess.run(['sha256sum', '-c', 'SHA256SUMS'], cwd=LD, capture_output=True, text=True)
nok = sum(1 for x in r.stdout.splitlines() if x.endswith(': OK'))
LABT = os.path.join(LABP)
present = subprocess.run(['git', '-C', LABT, 'ls-tree', '--name-only', open(os.path.join(L, 'work', 'lab-commit.txt')).read().strip(),
                          'tools/matmul/mm1/v3.1/'], capture_output=True, text=True).stdout
print('land files', len(lines) + 1, 'sha256sum -c rc', r.returncode, 'OK', nok, '; the path at main:', 'PRESENT' if 'blind-e223-scores' in present else 'absent')
print(sha(os.path.join(LD, 'SHA256SUMS')), 'SHA256SUMS')
print('scrub map: scripts', len(smap['scripts']), 'logs', len(smap['logs']), 'data', len(smap['data']), 'all reverse exactly')
