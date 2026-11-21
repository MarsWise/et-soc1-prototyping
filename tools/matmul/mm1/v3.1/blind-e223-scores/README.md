# MM1's frozen matmul models scored BLIND on E223, aifoundry2 card 0 (blind-e223, round Q239)

*Scored Sat 21 Nov 2026 at the desk on aifoundry2: the read Sat 21 Nov 2026 07:43:32 PST, Pacific time; Python /usr/bin/python3 3.12.3 (numpy 1.26.4 for the forecasts), every numerical step single-threaded inside the round's CPU slots. No card, no device, no ssh. Nothing here is committed by this lane. Labels: registered (the declaration and its amendment), measured, desk, post hoc, held out, blind; REPORTED = printed beside, deciding nothing.*

**What this is.** E223 is the model session's seventh matmul sweep (1121-mmsweep7, Discussion #16, 01:25:49 PST): E136's rgm136 unchanged over its cooperative gemmL loop, 839 runs over 299 gemmL arms and an anchor in nine sessions planned on three cards, no designed tiles, the core-group placement law first. Before any E223 datum the lab DECLARED its blind test of E223 (decl-e223, `../blind-e223/`: FROZEN.txt 5551c2d7... written 02:22:09 PST and posted as #16.1.1.1 at 02:23:46; 695 cases, 803 runs, 13 columns) and a DATED AMENDMENT 1 (FROZEN.txt ab32a8d5... written 02:39:02 and posted as #16.1.1.1.1 at 02:40:33: three REPORTED columns, 'MM1-v3.2 + mesh', 'MM1-v3.2 + AF4 + mesh' and the reference 'MM1-v3.2 + mask-ceiling'), each with its nominal forecasts. This folder scores them exactly as declared: each frozen predictor unchanged at each run's measured clock, minion volts and die at start (the declared callers imported unchanged), the forecasts hashed before the scorer, the scorer and its readings hashed before the read.

**Scope: aifoundry2 card 0 only.** E223's committed sessions are aifoundry2 card 0's three (a2c0-S1 791309ed, a2c0-S2 3047b8dc, a2c0-S3 7d540724; their dated notes a517aa7d): 268 of the 803 listed runs, 232 of the 695 cases. aifoundry1's six sessions (card 1 and card 0) were not run when this scored (they wait for the owner's approval of the model session's kit push to that box): both cards are NO DATA, and every per-card rule there reads NO DATA. A later round scores them, if they run, in the same declared form.

**Label: BLIND.** Every session's claim and first card command come after both freeze posts (the posts' own stamps, the later of the record and the post: 2026-11-21 02:23:46.349 and 2026-11-21 02:40:33.134 PST):

| session | label (declaration / amendment 1) | claim (PST) | first card command (queue / README) | minutes after #16.1.1.1 / #16.1.1.1.1 | runs scored |
|---|---|---|---|---|---|
| a2c0-S1 | BLIND / BLIND | #16.2 02:50:32 | 02:50:39.312 / 02:50:39.312 | 26.88 / 10.10 | 93 |
| a2c0-S2 | BLIND / BLIND | #16.3 03:30:34 | 03:30:38.649 / 03:30:38.649 | 66.87 / 50.09 | 90 |
| a2c0-S3 | BLIND / BLIND | #16.4 04:08:28 | 04:08:32.022 / 04:08:32.022 | 104.76 / 87.98 | 85 |

## 1. The verdict (decided by the script, as declared)

**FAIL.** Part A (MM1-v3.2 on the primary footing, E215's rule form, each card over its no-twin cases, every class) **FAILS** on aifoundry2 card 0: T1, T2, T3, E2, E4 fail; E1, E3 pass. aifoundry1 card 1 and card 0: NO DATA (no session). Part S: NOT APPLICABLE (no operand-pattern arm).

| rule | band on aifoundry2 card 0 | aifoundry1 card 1 | aifoundry1 card 0 | aifoundry2 card 0 |
|---|---|---|---|---|
| T1 | 10% | NO DATA 0/0 | NO DATA 0/0 | FAIL 170/218 |
| T2 | 13% | NO DATA 0/0 | NO DATA 0/0 | FAIL 178/218 |
| T3 | 10% | NO DATA 0/0 | NO DATA 0/0 | FAIL 170/218 |
| E1 | 11%; watts 0.72 W | NO DATA 0/0 | NO DATA 0/0 | PASS 213/219 |
| E2 | 13%; watts 0.72 W | NO DATA 0/0 | NO DATA 0/0 | FAIL 185/219 |
| E3 | 5% | NO DATA 0/0 | NO DATA 0/0 | PASS 218/219 |
| E4 | 10% | NO DATA 0/0 | NO DATA 0/0 | FAIL 172/219 |

T1 wall cycles an op (the slowest minion), T2 the counter's mean cycles an op, T3 seconds a pass (64 MB NB KB ops a minion x the op time), E1 W (and J) over idle given the measured op time (watts at a case under 3 W: none on this card), E2 J over idle with the op time forecast, E3 J with the card at rest given t, E4 J at rest with t forecast; a rule passes when at least 90% of its cases pass.

**Where the misses are** (MM1-v3.2, post hoc count, REPORTED; MASKE221 = blind-e221's MASK class by its own definition):

| rule | misses by class |
|---|---|
| T1 | PLACE (MASKE221) 42, PLACE 3, GATE 2, SHAPE 1 |
| T2 | PLACE (MASKE221) 34, EDGE 4, L3 1, SHAPE 1 |
| E2 | PLACE (MASKE221) 27, GATE 3, PLACE 3, SHAPE 1 |
| E4 | PLACE (MASKE221) 41, PLACE 3, GATE 2, SHAPE 1 |

So the misses are the core-group placements again, as on E221: part A on the MASKE221 cases alone **FAILS** (T1 77/119), and on every case outside them it **PASSES** on every rule (T1 93/99, T2 93/99, E2 95/102, E4 96/102; REPORTED). The energy rules given the measured time (E1, E3) pass; E2 and E4 fail where the time forecast fails (43 of the 47 E4 misses are T1 misses too). Every miss, case by case, is in `cases/scores-blind-e223-cases.csv` and `scores/scores-blind-e223.json` (part_A ... misses).

Part A of the other columns, REPORTED beside (deciding nothing), aifoundry2 card 0:

| column | T1 | T2 | T3 | E1 | E2 | E3 | E4 | part A |
|---|---|---|---|---|---|---|---|---|
| MM1-v3.1 | FAIL 170/218 | FAIL 176/218 | FAIL 170/218 | PASS 217/219 | FAIL 179/219 | PASS 218/219 | FAIL 170/219 | FAIL |
| MM1-v3 | FAIL 168/218 | FAIL 176/218 | FAIL 168/218 | PASS 216/219 | FAIL 180/219 | PASS 218/219 | FAIL 167/219 | FAIL |
| MM1-v2 | FAIL 112/226 | FAIL 147/226 | FAIL 112/226 | PASS 213/224 | FAIL 160/224 | PASS 207/224 | FAIL 126/224 | FAIL |
| MM1-v3.2 + posimb | FAIL 170/218 | FAIL 178/218 | FAIL 170/218 | PASS 213/219 | FAIL 186/219 | PASS 218/219 | FAIL 172/219 | FAIL |
| MM1-v3.2 + L3S | FAIL 170/218 | FAIL 177/218 | FAIL 170/218 | PASS 213/219 | FAIL 185/219 | PASS 218/219 | FAIL 172/219 | FAIL |
| MM1-v3.2 + posimb-mask | FAIL 148/193 | FAIL 166/193 | FAIL 148/193 | PASS 190/196 | FAIL 149/196 | PASS 195/196 | FAIL 150/196 | FAIL |
| MM1-v3.2 + mesh | FAIL 169/193 | PASS 184/193 | FAIL 169/193 | PASS 190/196 | FAIL 163/196 | PASS 195/196 | FAIL 170/196 | FAIL |
| MM1-v3.2 + mask-ceiling | FAIL 167/193 | FAIL 158/193 | FAIL 167/193 | PASS 190/196 | FAIL 172/196 | PASS 195/196 | FAIL 170/196 | FAIL |
| MM1-v2 (V_mv None, as coded) | FAIL 112/226 | FAIL 147/226 | FAIL 112/226 | PASS 213/224 | FAIL 160/224 | PASS 207/224 | FAIL 126/224 | FAIL |

MM1-v3.3 (= 'MM1-v3.2 + AF4', E222's registered selection) equals MM1-v3.2 at every E223 case (AF4 acts at gemmLnc only; E223 has none), so its part A is MM1-v3.2's; so are 'MM1-v3.2 + AF4 + mesh' (= mesh) and 'MM1-v3.2 + AF4 + posimb-mask' (= posimb-mask); the compositions '+ posimb + AF4' = posimb, '+ AF4 + L3S' = L3S, '+ all three' = '+ posimb + L3S' (all checked on the scored cases).

## 2. The headline: no-twin cases, the primary footing (each run at its measured conditions)

rms % (bias %), n cases; error = forecast / measured - 1; a case's error is the mean of its runs' errors; every case on this card is 3 W or more, so E1 and E2 are relative. Each column carries its own twins (configurations its fit saw), so the mask columns, fitted on E221 which E223 partly repeats, have fewer no-twin cases; the last column is every case, twins included (the same 232 cases for every column).

| column | T1 wall | T2 counter mean | E1 J over idle given t | E2 t forecast | E3 at rest given t | E4 | T1 wall, every case |
|---|---|---|---|---|---|---|---|
| MM1-v3.2 | 10.51 (+2.41) n 218 | 10.71 (+2.43) n 218 | 5.65 (-3.98) n 219 | 10.36 (-1.37) n 219 | 1.74 (-1.02) n 219 | 10.06 (+1.62) n 219 | 10.20 (+2.36) n 232 |
| MM1-v3.1 | 10.37 (+2.34) n 218 | 10.54 (+2.35) n 218 | 4.03 (-2.14) n 219 | 10.66 (+0.55) n 219 | 1.37 (-0.57) n 219 | 10.17 (+2.05) n 219 | 10.07 (+2.30) n 232 |
| MM1-v3 | 10.44 (+2.28) n 218 | 10.61 (+2.29) n 218 | 4.42 (-2.76) n 219 | 10.61 (-0.17) n 219 | 1.42 (-0.74) n 219 | 10.19 (+1.80) n 219 | 10.14 (+2.24) n 232 |
| MM1-v2 | 12.56 (-4.87) n 226 | 12.68 (-4.87) n 226 | 5.03 (+2.27) n 224 | 12.92 (-1.38) n 224 | 2.29 (+0.86) n 224 | 12.10 (-3.38) n 224 | 12.40 (-4.76) n 232 |
| MM1-v3.2 + posimb (REPORTED) | 10.32 (+2.51) n 218 | 10.46 (+2.28) n 218 | 5.65 (-3.98) n 219 | 10.11 (-1.30) n 219 | 1.74 (-1.02) n 219 | 9.85 (+1.70) n 219 | 10.02 (+2.44) n 232 |
| MM1-v3.2 + L3S (REPORTED) | 10.50 (+2.50) n 218 | 10.73 (+2.51) n 218 | 5.64 (-3.97) n 219 | 10.34 (-1.30) n 219 | 1.73 (-1.01) n 219 | 10.05 (+1.70) n 219 | 10.21 (+2.47) n 232 |
| MM1-v3.2 + posimb + L3S (REPORTED) | 10.31 (+2.59) n 218 | 10.48 (+2.36) n 218 | 5.64 (-3.97) n 219 | 10.09 (-1.23) n 219 | 1.73 (-1.01) n 219 | 9.84 (+1.79) n 219 | 10.03 (+2.56) n 232 |
| MM1-v3.2 + posimb-mask (REPORTED) | 8.00 (-2.49) n 193 | 8.84 (-2.47) n 193 | 5.82 (-4.15) n 196 | 10.22 (-5.71) n 196 | 1.79 (-1.08) n 196 | 8.12 (-3.11) n 196 | 7.79 (-1.90) n 232 |
| MM1-v3.2 + mesh (REPORTED) | 6.15 (-2.28) n 193 | 6.71 (-2.08) n 193 | 5.82 (-4.15) n 196 | 9.01 (-5.67) n 196 | 1.79 (-1.08) n 196 | 6.37 (-2.95) n 196 | 5.90 (-1.83) n 232 |
| MM1-v3.2 + mask-ceiling (REPORTED) | 7.38 (+0.71) n 193 | 10.50 (+2.24) n 193 | 5.82 (-4.15) n 196 | 8.46 (-3.28) n 196 | 1.79 (-1.08) n 196 | 7.04 (-0.19) n 196 | 7.01 (+0.63) n 232 |
| MM1-v2 (V_mv None, as coded) (REPORTED) | 12.56 (-4.87) n 226 | 12.68 (-4.87) n 226 | 4.99 (+2.19) n 224 | 12.92 (-1.46) n 224 | 2.26 (+0.83) n 224 | 12.10 (-3.42) n 224 | 12.40 (-4.76) n 232 |

'MM1-v2 (V_mv None, as coded)' is the declared caller's own MM1-v2 output; 'MM1-v2' above takes the governed card's measured minion volts, as the declaration's text says (READINGS R9); they differ in energy only.

## 3. Classes and sets (REPORTED), T1 wall, no-twin cases, rms % (bias %) n

| set (cases on this card) | MM1-v3.2 | MM1-v3.1 | MM1-v3.2 + posimb | MM1-v3.2 + posimb-mask | MM1-v3.2 + mesh | MM1-v3.2 + mask-ceiling |
|---|---|---|---|---|---|---|
| PLACE (141) | 12.54 (+4.44) n 139 | 12.30 (+4.39) n 139 | 12.30 (+4.57) n 139 | 9.25 (-2.98) n 121 | 6.74 (-2.65) n 121 | 8.51 (+1.83) n 121 |
| EDGE (17) | 3.62 (+0.25) n 17 | 3.89 (+0.37) n 17 | 3.62 (+0.25) n 17 | 3.72 (+0.34) n 16 | 3.72 (+0.34) n 16 | 3.72 (+0.34) n 16 |
| L3 (13) | 3.79 (+0.79) n 11 | 3.59 (-0.45) n 11 | 3.79 (+0.79) n 11 | 3.23 (+1.68) n 8 | 3.23 (+1.68) n 8 | 3.23 (+1.68) n 8 |
| WIDE (17) | 5.17 (-4.87) n 17 | 5.37 (-5.06) n 17 | 5.17 (-4.87) n 17 | 5.14 (-4.80) n 15 | 5.14 (-4.80) n 15 | 5.14 (-4.80) n 15 |
| GATE (10) | 6.37 (-3.99) n 9 | 6.80 (-3.87) n 9 | 6.16 (-3.56) n 9 | 9.47 (-6.55) n 8 | 8.77 (-6.80) n 8 | 5.36 (-1.35) n 8 |
| KIND (20) | 5.04 (-0.95) n 13 | 5.59 (-0.68) n 13 | 5.04 (-0.97) n 13 | 5.05 (-1.03) n 13 | 5.04 (-0.95) n 13 | 4.99 (-0.29) n 13 |
| CELL111 (7) | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 |
| SHAPE (6) | 10.78 (+4.21) n 6 | 10.78 (+4.62) n 6 | 10.40 (+4.05) n 6 | 6.55 (-0.25) n 6 | 4.94 (-0.08) n 6 | 9.10 (-2.84) n 6 |
| MASKE221 (119) | 13.28 (+5.56) n 119 | 13.05 (+5.50) n 119 | 13.03 (+5.72) n 119 | 9.59 (-3.04) n 103 | 6.67 (-2.60) n 103 | 9.10 (+2.18) n 103 |
| outside MASKE221 (113) | 5.58 (-1.37) n 99 | 5.66 (-1.45) n 99 | 5.51 (-1.35) n 99 | 5.65 (-1.85) n 90 | 5.48 (-1.91) n 90 | 4.71 (-0.97) n 90 |
| GATESET (31) | 7.07 (-2.13) n 30 | 7.22 (-1.96) n 30 | 6.96 (-1.81) n 30 | 11.13 (-7.22) n 29 | 7.59 (-4.96) n 29 | 5.60 (-0.36) n 29 |
| FULL (59) | 4.44 (-1.59) n 48 | 4.57 (-1.88) n 48 | 4.44 (-1.59) n 48 | 4.21 (-1.23) n 41 | 4.21 (-1.23) n 41 | 4.21 (-1.23) n 41 |
| SUB (173) | 11.66 (+3.55) n 170 | 11.49 (+3.53) n 170 | 11.44 (+3.66) n 170 | 8.74 (-2.83) n 152 | 6.57 (-2.56) n 152 | 8.03 (+1.24) n 152 |
| HO-P1 (39) | 15.61 (+10.02) n 39 | 15.27 (+9.81) n 39 | 15.31 (+9.90) n 39 | 8.50 (+0.28) n 39 | 4.81 (+0.05) n 39 | 9.64 (+4.33) n 39 |
| HO-P2 (6) | 18.74 (+12.42) n 6 | 18.06 (+12.05) n 6 | 19.02 (+13.36) n 6 | 12.13 (+1.16) n 6 | 6.44 (-2.54) n 6 | 15.66 (+9.89) n 6 |
| HO-P34 (7) | 10.64 (+5.31) n 7 | 10.59 (+5.37) n 7 | 11.04 (+6.40) n 7 | 9.50 (-4.87) n 7 | 6.53 (-4.18) n 7 | 9.50 (+5.68) n 7 |
| HO-G (22) | 6.08 (-1.12) n 22 | 6.26 (-1.06) n 22 | 6.00 (-1.04) n 22 | 10.67 (-8.25) n 22 | 5.87 (-2.93) n 22 | 5.02 (-0.10) n 22 |
| HO-N (8) | 0.50 (-0.11) n 8 | 1.10 (+0.25) n 8 | 0.81 (+0.63) n 8 | 6.94 (-4.42) n 8 | 3.91 (-3.46) n 8 | 1.16 (+1.08) n 8 |
| HO-S (16) | 13.93 (+5.28) n 16 | 13.92 (+5.60) n 16 | 13.65 (+4.99) n 16 | 10.10 (-3.29) n 16 | 7.15 (-0.97) n 16 | 10.14 (-0.17) n 16 |
| HO-GATE (12) | 6.14 (-3.29) n 12 | 6.68 (-3.04) n 12 | 5.86 (-2.80) n 12 | 12.52 (-11.49) n 12 | 8.77 (-6.56) n 12 | 5.99 (-1.13) n 12 |
| HO-TW (4) | 6.28 (-3.68) n 4 | 6.80 (-3.22) n 4 | 6.20 (-3.53) n 4 | 6.06 (-3.22) n 4 | 7.49 (-5.22) n 4 | 5.30 (-0.19) n 4 |
| HO-KIND (17) | 5.06 (-1.91) n 17 | 5.53 (-1.76) n 17 | 5.06 (-1.93) n 17 | 5.07 (-1.97) n 17 | 5.06 (-1.91) n 17 | 5.02 (-1.41) n 17 |
| HO-EDGE (13) | 3.83 (+0.38) n 13 | 4.09 (+0.47) n 13 | 3.83 (+0.38) n 13 | 3.83 (+0.38) n 13 | 3.83 (+0.38) n 13 | 3.83 (+0.38) n 13 |
| HO-L3 (7) | 2.84 (+1.41) n 7 | 1.94 (+0.54) n 7 | 2.84 (+1.41) n 7 | 3.06 (+1.71) n 6 | 3.06 (+1.71) n 6 | 3.06 (+1.71) n 6 |
| HO-WIDE (14) | 5.07 (-4.71) n 14 | 5.26 (-4.89) n 14 | 5.07 (-4.71) n 14 | 5.07 (-4.71) n 14 | 5.07 (-4.71) n 14 | 5.07 (-4.71) n 14 |
| HO-111 (6) | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 | 0.26 (+0.23) n 6 |
| HO-Ccard (3) | 9.59 (-9.56) n 3 | 8.32 (-8.28) n 3 | 9.62 (-9.59) n 3 | 10.15 (-10.11) n 3 | 11.14 (-11.11) n 3 | 2.38 (-1.99) n 3 |
| HO-P1card (2) | 10.04 (+10.01) n 2 | 11.45 (+11.42) n 2 | 10.95 (+10.90) n 2 | 1.83 (+1.25) n 2 | 2.00 (-1.75) n 2 | 5.46 (+4.44) n 2 |

The ANCHOR (one case on this card) is a twin for every column. Per card, every column, every quantity and twins apart: `scores/scores-blind-e223.json` (primary_footing.splits).

## 4. The comparisons (each a verdict of its own, never part of PASS)

The exact two-sided sign test on the untied cases at alpha 0.05, every case (twins included); counts are closer-A / closer-B / tied; ties by the declared floors (aifoundry2 card 0: cycles and seconds 0.005 ln, joules 0.02 ln, 0.4 W). NO DATA when no case is untied (READINGS R4, the declaration's own reading); TOO FEW under 10 untied. Pooled = aifoundry2 card 0 here.

| comparison | H1 wall | H2 counter mean | H3 seconds | H4 J over idle given t | H5 J over idle, t forecast |
|---|---|---|---|---|---|
| D0 MM1-v3.3 vs MM1-v3.2 | NO DATA 0/0/232 (p -) | NO DATA 0/0/232 (p -) | NO DATA 0/0/232 (p -) | NO DATA 0/0/228 (p -) | NO DATA 0/0/228 (p -) |
| D1 MM1-v3.2 vs MM1-v3.1 | NOT DECIDED 78/64/90 (p 0.28) | NOT DECIDED 72/71/89 (p 1) | NOT DECIDED 78/64/90 (p 0.28) | MM1-v3.1 BETTER 2/116/110 (p 4.2e-32) | MM1-v3.1 BETTER 44/77/107 (p 0.0035) |
| D2 MM1-v3.2 vs MM1-v3 | MM1-v3.2 BETTER 71/48/113 (p 0.043) | NOT DECIDED 69/51/112 (p 0.12) | MM1-v3.2 BETTER 71/48/113 (p 0.043) | MM1-v3 BETTER 0/83/145 (p 2.1e-25) | MM1-v3 BETTER 22/48/158 (p 0.0025) |

The mask columns, REPORTED (D3: the declaration's; D3a and D3b: amendment 1's), on the placement class (PLACE), every subset-mask case (SUB) and MASKE221:

| comparison | set | H1 wall | H2 counter mean | H3 seconds | H5 J over idle, t forecast |
|---|---|---|---|---|---|
| D3 MM1-v3.2 + posimb vs MM1-v3.2 | PLACE | NOT DECIDED 29/16/96 (p 0.072) | MM1-v3.2 + posimb BETTER 32/8/101 (p 0.00018) | NOT DECIDED 29/16/96 (p 0.072) | TOO FEW 3/0/136 (p 0.25) |
| D3 MM1-v3.2 + posimb vs MM1-v3.2 | SUB | MM1-v3.2 + posimb BETTER 33/17/123 (p 0.033) | MM1-v3.2 + posimb BETTER 34/8/131 (p 6.9e-05) | MM1-v3.2 + posimb BETTER 33/17/123 (p 0.033) | TOO FEW 3/0/167 (p 0.25) |
| D3 MM1-v3.2 + posimb vs MM1-v3.2 | MASKE221 | NOT DECIDED 29/16/74 (p 0.072) | MM1-v3.2 + posimb BETTER 32/8/79 (p 0.00018) | NOT DECIDED 29/16/74 (p 0.072) | TOO FEW 3/0/114 (p 0.25) |
| D3 MM1-v3.2 + posimb-mask vs MM1-v3.2 | PLACE | NOT DECIDED 60/53/28 (p 0.57) | NOT DECIDED 62/48/31 (p 0.21) | NOT DECIDED 60/53/28 (p 0.57) | NOT DECIDED 40/37/62 (p 0.82) |
| D3 MM1-v3.2 + posimb-mask vs MM1-v3.2 | SUB | NOT DECIDED 64/58/51 (p 0.65) | NOT DECIDED 65/52/56 (p 0.27) | NOT DECIDED 64/58/51 (p 0.65) | NOT DECIDED 41/41/88 (p 1) |
| D3 MM1-v3.2 + posimb-mask vs MM1-v3.2 | MASKE221 | NOT DECIDED 59/50/10 (p 0.44) | NOT DECIDED 60/47/12 (p 0.25) | NOT DECIDED 59/50/10 (p 0.44) | NOT DECIDED 40/37/40 (p 0.82) |
| D3 MM1-v3.2 + posimb-mask vs MM1-v3.2 + posimb | PLACE | NOT DECIDED 55/49/37 (p 0.62) | NOT DECIDED 57/49/35 (p 0.5) | NOT DECIDED 55/49/37 (p 0.62) | NOT DECIDED 35/36/68 (p 1) |
| D3 MM1-v3.2 + posimb-mask vs MM1-v3.2 + posimb | SUB | NOT DECIDED 57/54/62 (p 0.85) | NOT DECIDED 59/53/61 (p 0.64) | NOT DECIDED 57/54/62 (p 0.85) | NOT DECIDED 36/40/94 (p 0.73) |
| D3 MM1-v3.2 + posimb-mask vs MM1-v3.2 + posimb | MASKE221 | NOT DECIDED 55/47/17 (p 0.49) | NOT DECIDED 56/48/15 (p 0.49) | NOT DECIDED 55/47/17 (p 0.49) | NOT DECIDED 35/36/46 (p 1) |
| D3a MM1-v3.2 + mesh vs MM1-v3.2 | PLACE | NOT DECIDED 61/58/22 (p 0.85) | NOT DECIDED 60/60/21 (p 1) | NOT DECIDED 61/58/22 (p 0.85) | NOT DECIDED 38/48/53 (p 0.33) |
| D3a MM1-v3.2 + mesh vs MM1-v3.2 | SUB | NOT DECIDED 63/67/43 (p 0.79) | NOT DECIDED 62/69/42 (p 0.6) | NOT DECIDED 63/67/43 (p 0.79) | NOT DECIDED 39/55/76 (p 0.12) |
| D3a MM1-v3.2 + mesh vs MM1-v3.2 | MASKE221 | NOT DECIDED 59/55/5 (p 0.78) | NOT DECIDED 57/58/4 (p 1) | NOT DECIDED 59/55/5 (p 0.78) | NOT DECIDED 38/47/32 (p 0.39) |
| D3a MM1-v3.2 + mask-ceiling vs MM1-v3.2 | PLACE | MM1-v3.2 + mask-ceiling BETTER 74/41/26 (p 0.0027) | NO DATA 0/0/141 (p -) | MM1-v3.2 + mask-ceiling BETTER 74/41/26 (p 0.0027) | MM1-v3.2 + mask-ceiling BETTER 58/25/56 (p 0.00038) |
| D3a MM1-v3.2 + mask-ceiling vs MM1-v3.2 | SUB | MM1-v3.2 + mask-ceiling BETTER 82/52/39 (p 0.012) | NO DATA 0/0/173 (p -) | MM1-v3.2 + mask-ceiling BETTER 82/52/39 (p 0.012) | MM1-v3.2 + mask-ceiling BETTER 63/28/79 (p 0.00031) |
| D3a MM1-v3.2 + mask-ceiling vs MM1-v3.2 | MASKE221 | MM1-v3.2 + mask-ceiling BETTER 65/41/13 (p 0.025) | NO DATA 0/0/119 (p -) | MM1-v3.2 + mask-ceiling BETTER 65/41/13 (p 0.025) | MM1-v3.2 + mask-ceiling BETTER 50/25/42 (p 0.0052) |
| D3b MM1-v3.2 + mesh vs MM1-v3.2 + posimb-mask | PLACE | NOT DECIDED 58/50/33 (p 0.5) | NOT DECIDED 61/52/28 (p 0.45) | NOT DECIDED 58/50/33 (p 0.5) | NOT DECIDED 42/35/62 (p 0.49) |
| D3b MM1-v3.2 + mesh vs MM1-v3.2 + posimb-mask | SUB | NOT DECIDED 64/56/53 (p 0.52) | NOT DECIDED 67/58/48 (p 0.47) | NOT DECIDED 64/56/53 (p 0.52) | NOT DECIDED 46/38/86 (p 0.45) |
| D3b MM1-v3.2 + mesh vs MM1-v3.2 + posimb-mask | MASKE221 | NOT DECIDED 57/45/17 (p 0.28) | NOT DECIDED 60/48/11 (p 0.29) | NOT DECIDED 57/45/17 (p 0.28) | NOT DECIDED 42/35/40 (p 0.49) |
| D3b MM1-v3.2 + mesh vs MM1-v3.2 + posimb | PLACE | NOT DECIDED 62/57/22 (p 0.71) | NOT DECIDED 58/60/23 (p 0.93) | NOT DECIDED 62/57/22 (p 0.71) | NOT DECIDED 38/47/54 (p 0.39) |
| D3b MM1-v3.2 + mesh vs MM1-v3.2 + posimb | SUB | NOT DECIDED 64/66/43 (p 0.93) | NOT DECIDED 60/69/44 (p 0.48) | NOT DECIDED 64/66/43 (p 0.93) | NOT DECIDED 39/54/77 (p 0.15) |
| D3b MM1-v3.2 + mesh vs MM1-v3.2 + posimb | MASKE221 | NOT DECIDED 60/54/5 (p 0.64) | NOT DECIDED 55/58/6 (p 0.85) | NOT DECIDED 60/54/5 (p 0.64) | NOT DECIDED 38/46/33 (p 0.45) |
| D3b MM1-v3.2 + mask-ceiling vs MM1-v3.2 + mesh | PLACE | NOT DECIDED 61/56/24 (p 0.71) | NOT DECIDED 60/60/21 (p 1) | NOT DECIDED 61/56/24 (p 0.71) | MM1-v3.2 + mask-ceiling BETTER 59/28/52 (p 0.0012) |
| D3b MM1-v3.2 + mask-ceiling vs MM1-v3.2 + mesh | SUB | NOT DECIDED 70/68/35 (p 0.93) | NOT DECIDED 69/62/42 (p 0.6) | NOT DECIDED 70/68/35 (p 0.93) | MM1-v3.2 + mask-ceiling BETTER 67/32/71 (p 0.00056) |
| D3b MM1-v3.2 + mask-ceiling vs MM1-v3.2 + mesh | MASKE221 | NOT DECIDED 53/56/10 (p 0.85) | NOT DECIDED 58/57/4 (p 1) | NOT DECIDED 53/56/10 (p 0.85) | MM1-v3.2 + mask-ceiling BETTER 51/28/38 (p 0.013) |
| D3b MM1-v3.2 + mask-ceiling vs MM1-v3.2 + posimb-mask | PLACE | NOT DECIDED 63/53/25 (p 0.4) | NOT DECIDED 48/62/31 (p 0.21) | NOT DECIDED 63/53/25 (p 0.4) | MM1-v3.2 + mask-ceiling BETTER 63/33/43 (p 0.0029) |
| D3b MM1-v3.2 + mask-ceiling vs MM1-v3.2 + posimb-mask | SUB | NOT DECIDED 72/64/37 (p 0.55) | NOT DECIDED 52/65/56 (p 0.27) | NOT DECIDED 72/64/37 (p 0.55) | MM1-v3.2 + mask-ceiling BETTER 68/35/67 (p 0.0015) |
| D3b MM1-v3.2 + mask-ceiling vs MM1-v3.2 + posimb-mask | MASKE221 | NOT DECIDED 54/53/12 (p 1) | NOT DECIDED 47/60/12 (p 0.25) | NOT DECIDED 54/53/12 (p 1) | MM1-v3.2 + mask-ceiling BETTER 55/33/29 (p 0.025) |

'MM1-v3.2 + AF4 + mesh' repeats mesh's tests (equal at every case). The reference's H2 is MM1-v3.2's counter mean, so it reads NO DATA by construction. Every held-out set, every card and the cases twin for neither: `scores/scores-blind-e223.json` (primary_footing.comparisons).

D4 (REPORTED): MM1-v3.2 + L3S vs MM1-v3.2 (its full-mask cases): H1 NOT DECIDED 6/9/44 (p 0.61), H2 NOT DECIDED 6/11/42 (p 0.33), H5 TOO FEW 2/0/56 (p 0.5); MM1-v3.2 + posimb + L3S vs MM1-v3.2 (every case; a composition beside): H1 NOT DECIDED 39/26/167 (p 0.14), H2 MM1-v3.2 + posimb + L3S BETTER 40/19/173 (p 0.0086), H5 TOO FEW 5/0/223 (p 0.062); MM1-v3.2 + all three vs MM1-v3.2 (every case; a composition beside): H1 NOT DECIDED 39/26/167 (p 0.14), H2 MM1-v3.2 + all three BETTER 40/19/173 (p 0.0086), H5 TOO FEW 5/0/223 (p 0.062). ('+ AF4 + L3S' repeats L3S, '+ posimb + AF4' posimb.) D5: NOT APPLICABLE (no operand-pattern arm).

**Why mesh's lower rms is a tie by the sign test** (post hoc, REPORTED): on the 141 PLACE cases mesh is closer by more than 0.05 (ln) at 40 and MM1-v3.2 at 13, while at small margins (0.005-0.05) MM1-v3.2 is closer at 45 and mesh at 21 (22 tie): mesh removes the large placement misses (wall rms over PLACE, every case, 12.45% -> 6.52%) and is slightly worse on many cases MM1-v3.2 already had right; the declared test counts cases, not sizes.

## 5. The nominal footing (REPORTED, deciding nothing)

The declaration's frozen nominal forecasts (aifoundry2 card 0 at 800 MHz, the model's own volts, 55 C), by the same script and rules: VERDICT FAIL, part A on aifoundry2 card 0 T1 FAIL 170/218, T2 FAIL 177/218, T3 FAIL 170/218, E1 PASS 214/219, E2 FAIL 177/219, E3 PASS 202/219, E4 FAIL 169/219; the watts set differs between the footings in 0 cases. No twin, pooled: MM1-v3.2 wall 10.54 (+2.49) n 218, E1 4.84 (+2.76) n 219; MM1-v3.1 wall 10.40 (+2.42) n 218, E1 5.91 (+4.75) n 219; MM1-v3.2 + posimb-mask wall 7.98 (-2.42) n 193, E1 4.78 (+2.55) n 196; MM1-v3.2 + mesh wall 6.12 (-2.21) n 193, E1 4.78 (+2.55) n 196; MM1-v3.2 + mask-ceiling wall 7.51 (+1.20) n 193, E1 4.78 (+2.55) n 196. MM1-v3.2's E1 bias moves from +2.76% (nominal) to -3.98% (measured conditions); the two footings differ in the minion volts (the run's measured rail, 618-619 mV, against the model's own volts at 800 MHz) and in the die at start (40-45 C against 55 C), and which of the two moves W is not separated here.

## 6. Mask ladders and the governed clock (REPORTED)

Each subset case against its whole-chip twin (same card, arm, format, kind at 0xffffffff) where E223 runs one: the forecast subset/full ratio against the measured one, wall, rms % of (forecast ratio / measured ratio - 1):

| pairs | n | MM1-v3.2 | MM1-v3.1 | MM1-v3 | MM1-v2 | MM1-v3.2 + posimb | MM1-v3.2 + posimb-mask | MM1-v3.2 + mesh | MM1-v3.2 + mask-ceiling |
|---|---|---|---|---|---|---|---|---|---|
| every subset case with a twin | 129 | 8.96 | 8.79 | 8.78 | 8.98 | 8.96 | 7.38 | 5.53 | 7.58 |
| PLACE | 101 | 9.79 | 9.61 | 9.60 | 9.72 | 9.81 | 8.01 | 6.06 | 8.18 |
| MASKE221 | 81 | 10.65 | 10.43 | 10.41 | 10.25 | 10.66 | 8.56 | 6.17 | 8.86 |
| GATE | 8 | 5.26 | 5.12 | 5.13 | 6.92 | 5.57 | 7.21 | 4.34 | 5.79 |
| KIND | 9 | 1.13 | 1.12 | 1.13 | 2.21 | 1.13 | 1.14 | 1.13 | 1.41 |
| CELL111 | 7 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 |
| SHAPE | 4 | 10.35 | 10.16 | 10.11 | 10.40 | 9.83 | 5.42 | 4.26 | 9.75 |

Governed clock, aifoundry2 card 0: 268 runs at 798.28-799.33 MHz (mean 799.11), all within 25 MHz of the nominal 800; MM1-v3.2's per-run wall error 9.98 (+2.51) n 268 at the measured clock and 10.01 (+2.58) n 268 at the nominal one.

## 7. Post hoc readings (REPORTED, deciding nothing; nothing here was declared)

- The worst MM1-v3.2 cases (T1): gemmL3x4x6|fp32|zeros|0x4000 +45.7%; gemmL3x4x6|fp32|zeros|0x4010 +42.0%; gemmL3x4x6|fp32|zeros|0x4002 +40.7%; gemmL3x4x6|fp32|zeros|0x4004 +37.6%; gemmL3x4x6|fp32|zeros|0xa +37.6%; gemmL1x10x10|fp32|zeros|0x4000 +27.2%; gemmL1x10x10|fp32|zeros|0x20000 +25.4%; gemmL1x10x10|fp32|zeros|0x4010 +25.3%: 1- and 2-shire placements, most around shire 14, forecast too slow.
- Subset cases whose mask holds shire 14: MM1-v3.2 wall 13.50% rms (+5.70), n 93; without it 8.78% (+0.90), n 80 (every case, twins included).
- W over idle given t on this card (no twin, relative): MM1-v3.2 5.65% rms (-3.98), MM1-v3.1 4.03% (-2.14), MM1-v3 4.42% (-2.76): MM1-v3.2 under-reads the energy here, which is why D1's and D2's H4 go to the older models (blind-e221 saw the same on this card: MM1-v3.1 BETTER on H4).

## 8. How it was made

1. Every frozen file by sha256 (step 0b, 16/16): decl-e223's FROZEN.txt and its 7 lines, the declaration's 64 inputs, the amendment's FROZEN.txt and its 9 lines and inputs, every model's SHA256SUMS in both frozen work copies, the Q238 candidates' FROZEN.txt lines, both land dirs, and both work copies against GitHub main a517aa7d blob for blob (3,177 and 3,270 files, 0 differ).
2. The conditions (step 2a): only the declared start-of-run fields of the three committed data files (clock 798.28-799.33 MHz, minion 618-619 mV, die at start 40-45 C).
3. The procedure checks: decl-e223's caller, imported unchanged, re-made its frozen nominal forecasts bit for bit (193,210 fields, 0 differ); its frozen script re-run unchanged re-made its maker checks (2,431 and 294 rows, worst 0.0); the amendment's caller re-made its frozen nominal forecasts bit for bit (45,175 fields).
4. The measured-conditions forecasts (268 runs x 17 columns) hashed at Sat 21 Nov 2026 07:35:39 PST: forecasts-blind-e223.csv ad82de4f699ef794885842d770b847eb768d5c2ee1d45ac3c70af109463bf4e8, forecasts-blind-e223.json 1ac385e460646a4e7e91b419f6a70a55fc5f88c0a0971fa6166050545616c79d (the JSON landed here with two desk paths replaced, scripts/SCRUB-MAP.json).
5. The scorer, code-tested on two stand-in days built from the frozen forecasts alone (exact: MM1-v3.2's errors 0, VERDICT PASS; noise), then hashed with its readings at Sat 21 Nov 2026 07:43:24 PST: **s03_score.py eb16138ef13a3db68156b7ca9c32ee45ea52764f823e528b8f2745b860ed7cfe**, READINGS-blind-e223.md 2631c1581a634f30309beb3bdb9f2ff44c357eeacde0b09c7af3d80e0b6415ae.
6. The read and the score (Sat 21 Nov 2026 07:43:32 PST): the data files equal to step 2a's bytes; MM1-v3.1's own loader on the same bytes EQUAL (268/268 runs, 0 field differences); the queue condition removed 0 runs; 4 capped runs not read for energy (264 energy runs).
7. An independent recheck (step 4, its own code from the CSV and a fresh read): 105/105 part A cells, 21/21 rms cells and 11/11 sign-test tallies equal to the scorer; the labels by the posts' own stamps: BLIND.

**Readings where the declaration is silent, or its text and code differ** (READINGS-blind-e223.md, hashed before the read): the run selection (MM1's loader conditions and the queue condition; for energy also not capped); 'at least 90%' in integers; NO DATA when no case is untied (the declaration's own reading at D0); the twin clock; the watts set; the label times (both posts, the later of record and post); the REPORTED tables' forms; **MM1-v2 takes the governed card's measured volts as the declaration's text says, its frozen caller's as-coded output beside** (decl-e223's own note, before any datum); **the amendment's caller's temporary folder** set to this lane (nothing computed changes); the scope (aifoundry2 card 0).

## 9. Files

- `README.md` (this), `READINGS-blind-e223.md` (the readings, hashed before the read).
- `forecasts-blind-e223.csv` (byte for byte as hashed) and `forecasts-blind-e223.json` (two desk paths replaced reversibly): every run, every column, at the run's measured conditions, with the twins.
- `scores/scores-blind-e223.json` and `.txt` (the scorer's outputs), `scores/posthoc-e223.json`, `scores/recheck-e223.json`.
- `cases/scores-blind-e223-cases.csv` (one row a case: measured, every column's errors, twins, scopes, nominal) and `cases/scores-blind-e223-runs.csv`.
- `inputs/` the conditions read, the procedure checks, the step-0 checks; `logs/` the lane's logs and hashes; `scripts/` every script as run, desk paths replaced reversibly (`scripts/SCRUB-MAP.json`).

To re-run (a scratch clone at GitHub main with the frozen work copies at the paths the scripts name): `python3 -I -B scripts/s03_score.py <lane dir>` reads the committed data files by `git show` and writes the scores; `scripts/s04_recheck.py` re-derives the deciding figures independently.

SPDX-License-Identifier: Apache-2.0
