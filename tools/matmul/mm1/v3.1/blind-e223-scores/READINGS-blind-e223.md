# blind-e223: the scorer's readings where decl-e223's declaration is silent, or where its text and frozen code differ, stated BEFORE the read

*Lane blind-e223 (round Q239), aifoundry2's desk; written Sat 21 Nov 2026, Pacific time, after the measured-conditions forecasts were
hashed (07:35:39 PST, logs/step2-sha256.txt) and before any E223 measurement field is read. It is hashed with the scorer
(`scripts/s03_score.py`) in logs/step3-scorer-sha256.txt before the scorer's first read. Labels: registered (decl-e223's declaration and
its dated amendment 1), desk, REPORTED (printed beside, deciding nothing). Nothing here changes a band, a tie, a model, a forecast, a case
or the pass rule.*

The declaration (DECLARED-blind-e223.md f2795ec3, .json c74dc547; FROZEN.txt 5551c2d7, posted #16.1.1.1) and its dated amendment 1
(DECLARED-blind-e223-amendment-1.md 2c204ce4, .json 5f5f69bf; FROZEN.txt ab32a8d5, posted #16.1.1.1.1) name their scorer's form:
"blind-e223's scorer (the scripts of the lane that scores E223, in blind-e221's form)". Where they do not spell a step out, the scorer
takes blind-e221's reading (verified by verify-blind-e221), as follows; R4 and R9 differ from it, because decl-e223 says otherwise.

## R1. Which runs are read for time (not stated in decl-e223; blind-e221's R1, the form)

MM1's own loader conditions (data_v31.mms_runs_all = data_v3.mms_runs, line for line), applied to the listed runs of the committed
sessions: the run ran, its role is not null, it has an arm, its values are `gemmL<MB>x<NB>x<KB>:...` and its shires are present, and the
primary view (win on the governed cards) has T_op_us, cyc_op_max and n_launch >= 1; and the session's queue entry says ran, rc 0 (every
rc 0) and check exact or approx (decl-e219's queue condition). The scorer checks its selection and its readings against MM1-v3.1's
loader (decl-e223's frozen work copy) on the same bytes, and prints how many runs the queue condition removes beyond the loader's.

## R2. Which runs are read for energy (not stated in decl-e223; data_v31.mms_runs_all's energy condition, the kit's capped rule)

The same, and the primary view's dP_w is not None, its p_mean_w is truthy, the run is not capped and its role is not 'time'.

## R3. "At least 90% of its cases pass"

Integer arithmetic: a rule PASSES when 10 x passed >= 9 x n.

## R4. The test's NO DATA line (decl-e223's own reading; it differs from blind-e221's)

decl-e223 section d says "TOO FEW under 10 untied cases; NO DATA with none", and reads it itself at D0 ("it reads NO DATA by construction
(AF4 acts at no E223 case)"; "the MM1-v3.3 vs MM1-v3.2 sign test reads NO DATA (no untied case) by construction"), as amendment 1 does at
the reference's H2 ("reads NO DATA (no untied case)"). So: NO DATA when no case is untied (none compared, or all tied); TOO FEW with 1-9
untied cases; else the exact two-sided sign test. The counts closer-A / closer-B / tied are printed with every verdict. (blind-e221's R4
read NO DATA only when no case was compared; decl-e223's own words decide here.) A part A rule: NO DATA with no case, TOO FEW under 10
cases (section f, unchanged).

## R5. The twin key's clock

The mean of the case's committed runs' start-of-run clocks (the primary view's kclock_mhz, step 2a), rounded to the nearest 25 MHz as
int(round(f / 25) x 25). At E223's measured clocks (aifoundry2 card 0, 798.28-799.33 MHz) every case reads 800, the nominal step, and the
code re-makes both frozen twin previews at the nominal clocks (decl-e223's models-step1.json for its 13 columns; the amendment's 135 / 125
for its 3: checked, step 2c). Each column carries its own twin flags (work/step1/twin-keys.json 8e90e2c4; twin-keys-amend1.json b69ba1fe);
'MM1-v2 (V_mv None, as coded)' carries MM1-v2's. At the measured clock, of the 232 aifoundry2 card 0 cases: MM1-v3.2 14 time / 10 energy
twins; MM1-v3.3, v3.1, v3, posimb, L3S and the compositions the same; MM1-v2 6 / 5; posimb-mask, mesh and the reference 39 / 34.

## R6. The watts set on each footing

A case is a WATTS case when its mean MM1-v3.2 W given t (over the case's energy runs) or its mean measured dP_w is under 3 W; the set
is the same for every column on a footing. On the nominal footing the set is fixed by that footing's MM1-v3.2 W given t; the number of
cases whose set differs between the footings is printed.

## R7. The label's times

For the declaration's columns the freeze post is #16.1.1.1 (out/orch/q239-frozen-posts.txt record 02:23:46 PST; the post's own time in
out/orch/discussion-seen-q188.json 02:23:46.349); for amendment 1's three columns #16.1.1.1.1 (02:40:33; own 02:40:33.134); in each case
the later of the two is used. A session's first datum is its first card command, read as the queue's t_first_ms (the session's own
record), the README's stated time printed beside. A session is BLIND for a post when its first datum and the claim it ran under (the last
CLAIM line for its key at or before its T0 + 1 s, out/orch/e223-releases.txt, whole seconds) both come after that post. Both labels are
printed for each session.

## R8. The REPORTED tables' forms

- **Classes:** each class's rms and bias per card (and pooled) for every column, no twin and all, THE PLACEMENTS FIRST (PLACE, EDGE, L3,
  WIDE, GATE, KIND, CELL111, SHAPE, ANCHOR); the same per held-out set (15), MASKE221 and every case outside it, GATESET, FULL, SUB,
  format and kind; MM1-v3.2's part A cells on each of these sets alone (REPORTED).
- **The mask sets of D3, D3a and D3b:** PLACE (the placement class), SUB (every subset-mask case), MASKE221 and each held-out set; on each,
  H1 (wall), H2 (counter mean), H3 (seconds) and H5 (J over idle with t forecast), per card and pooled, over every case and over the cases
  twin for neither.
- **D4:** 'MM1-v3.2 + L3S' vs MM1-v3.2 on its full-mask cases (H1-H5); each composition ('+ posimb + AF4', '+ posimb + L3S', '+ AF4 + L3S',
  '+ all three', '+ AF4 + posimb-mask') vs MM1-v3.2 over every case (H1-H5), beside.
- **D1 and D2:** per card and pooled; per class and per held-out set REPORTED.
- **Mask ladders:** each subset case against its whole-chip twin (same card, arm, format, kind at 0xffffffff) where E223 runs one: the
  measured ratio of the case-mean cycles an op (wall; counter mean) and each column's forecast ratio of its case-mean forecasts (over the
  runs read for time); error = forecast ratio / measured ratio - 1; rms and bias over every pair, PLACE, MASKE221 and each other class.
- **Governed clock:** on aifoundry2 card 0 (aifoundry1 card 0 has no session), every run's measured clock beside the nominal 800 MHz,
  with MM1-v3.2's per-run wall error on both footings (and E1 at 3 W and above).
- **By construction** (declared before any datum): MM1-v3.3 = MM1-v3.2, AF4 + mesh = mesh, AF4 + posimb-mask = posimb-mask, posimb + AF4 =
  posimb, AF4 + L3S = L3S, all three = posimb + L3S at every case; each term = MM1-v3.2 off its scope; the reference's H2 and the three
  amended columns' E1 are MM1-v3.2's: each checked on the scored cases and printed.

## R9. MM1-v2's volts: the declaration's text against its frozen caller (decl-e223's own note, before any datum)

The declaration's text ('The models': MM1-v2 "through MM1-v3's unread_v2_e212.call (blind-e221's caller): card 1 V None (the 0.517 V
footing), the governed cards the measured volts (V_mv)"; footing_1_measured: "minion volts: ... the governed cards the primary view's
rails.minion.mV / 1000") and the frozen caller s02b_nominal.forecast_cases (which passes V_mv None at every condition) differ for MM1-v2
only. decl-e223's lane found it after its freeze and wrote, before any E223 datum (msg/to-orchestrator-note-v2-volts.txt, 02:27 PST): "at
the measured footing, MM1-v2's V_mv = the primary view's rails.minion.mV on the governed cards (the text and blind-e221's caller), every
other model through forecast_cases unchanged". This scorer takes that reading: the column 'MM1-v2' is made with the caller's own U2.call,
M2 and fields_raw at V_mv = the run's minion mV (step 2b); the caller's as-coded output is kept beside as 'MM1-v2 (V_mv None, as coded)',
REPORTED. The two agree at the nominal footing (V None there by the declaration). MM1-v2 enters no registered comparison and no pass rule.

## R10. One departure in how amendment 1's frozen caller is loaded (where a temporary folder goes, not what is computed)

forecast_amend1 runs the reference's mask_ceiling.py as a subprocess with TMPDIR = <its module L>/work/tmp, which is inside OUT/amend-e223
(another lane's folder). After importing the caller unchanged, this lane sets the module's L to its own folder, so the ceiling's stage
folder goes to OUT/blind-e223/work/tmp; L is read nowhere else in forecast_amend1 (every path it opens was fixed at import). With this
setting the caller re-made the amendment's frozen nominal forecasts bit for bit (45,175 fields, 0 differ; the ceiling's factors file equal
to the frozen one, step 2b-amend --nominal). E224's caller inside decl-e223's caller makes its posimb stage folder by tempfile; TMPDIR is
this lane's work/tmp for every step.

## R11. Scope (out/orch/e223-answers.txt item 2)

E223's committed sessions are aifoundry2 card 0's three (a2c0-S1 791309ed, a2c0-S2 3047b8dc, a2c0-S3 7d540724; dated notes a517aa7d):
268 of the 803 listed runs, 232 of the 695 cases. aifoundry1's six sessions were not committed (they wait for the owner's network
approval of the model session's push): their cards are NO DATA, every per-card rule there reads NO DATA, and the verdict is part A's by
the declaration's rule (PASS when no rule FAILS on any card and at least one rule PASSES; FAILS when any rule fails) on the card that ran.
A later round scores aifoundry1's sessions, if they run, in the same declared form.

## R12. Earlier reads, disclosed

Before this file: (1) the conditions (step 2a: only the declared start-of-run fields; their ranges printed: clocks 798.28-799.33 MHz,
minion 618-619 mV, die at start 40-45 C; no run without them); (2) probe p01 (07:36): the KEY NAMES of a2c0-S1's data file's run records
and primary view and of its session/queue.json, with the counts of its rc values (0: 93, None: 4) and check values (exact 78, approx 15,
None 4), no measurement value; (3) the file names of one session's data folder (07:1x); (4) the results of data-e223, verify-e223d and
fix-e223d, as given in this lane's task text: they name, among other things, the four capped runs (a2c0-S1 091, S2 019 and 055, S3 038),
the sessions' peak board power and die, 323 launches between clock bands, S3's anchor die slope and the sessions' first card command
times; they hold no model error; (5) the subjects of GitHub main's last eight commits (git log, 07:1x and step 0a), which name the three
data commits ("RAN FULL", run counts). No time, cycles, power, energy or seconds field of any run has been read by this lane.

SPDX-License-Identifier: Apache-2.0
