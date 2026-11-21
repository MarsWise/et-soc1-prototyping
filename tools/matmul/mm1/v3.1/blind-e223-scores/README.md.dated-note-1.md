# blind-e223-scores: dated note 1, the folder as landed and verify-blind-e223's check of it

*Sat 21 Nov 2026, Pacific time. Written by the lab's lane land-blind-e223 (round Q239) at 09:01 PST for this folder's commit, after verify-blind-e223 held the lab's blind test of E223 WITH FIXES (07:55-08:31 PST). Its fixes are to the declaration's folder, `../blind-e223/`, committed just before as 2cb107d0 (the declaration) and 9886121b (dated amendment 1), and to one wording in the scoring lane's own summary, which is not a file here. It found this folder CLEAN and named no fix to it. Desk only: no card, no device, no simulator. Interpreter `/usr/bin/python3` 3.12.3 (-I -B), standard library only, single-threaded. This note changes no file of the folder and no number, forecast, rule or verdict. Labels: **measured** is E223's committed data, **blind** the forecasts frozen before E223's first datum, **desk** the verifier's re-derivation; **REPORTED** and **post hoc** as the README uses them.*

## What is committed here

- **The folder** is blind-e223's land byte for byte: 53 files and `SHA256SUMS` (sha256 `e5e6271af4ca93eb...`, 53 of 53 OK). It was written at 07:53 PST, after the measured-conditions forecasts were hashed (07:35:39), the scorer and the readings were hashed (07:43:24) and the data were read and scored (07:43:32-07:43:33).
- **The scope** is aifoundry2 card 0's three committed sessions (a2c0-S1 791309ed, a2c0-S2 3047b8dc, a2c0-S3 7d540724, with their dated notes a517aa7d): 268 of the 803 listed runs and 232 of the 695 cases. aifoundry1's two cards are NO DATA, because their six sessions had not run.
- **The declaration it scores** is `../blind-e223/` with its dated amendment 1, committed just before, so this README's links to it resolve.
- **An independent verifier has now run** beside the lane's own recheck (README step 7). verify-blind-e223 re-derived this score with its own caller and its own scorer, from the declaration's text, and every number, rule cell and verdict came out the same.
  - **The declared test FAILS on aifoundry2 card 0.** Part A (MM1-v3.2 on the primary footing, the no-twin cases) fails T1 170/218, T2 178/218, T3 170/218, E2 185/219 and E4 172/219. E1 213/219 and E3 218/219 pass. Part S is NOT APPLICABLE.
  - The nearest case to a band edge is 7.1e-5 from it.
- **The verifier's check in detail:**
  - **the label:** all three sessions are BLIND for the declaration and for the amendment. Their first card commands came at 02:50:39.312, 03:30:38.649 and 04:08:32.022 PST. That is 26.883, 66.872 and 104.761 minutes after the declaration's post (#16.1.1.1, 02:23:46.349 by its own stamp), and 10.103, 50.092 and 87.981 minutes after the amendment's (#16.1.1.1.1, 02:40:33.134). Each claim (02:50:32.172, 03:30:34.615, 04:08:28.080) also came after both posts;
  - **the order:** the conditions were written at 07:21:17 and the forecasts hashed at 07:35:39. The scorer was last edited at 07:41:41.4, and its stand-in tests ran on that final scorer (07:41:41-44). The readings were written at 07:43:15.9, both were hashed at 07:43:24.2, the committed data were first copied in at 07:43:32.168, and the scores were written at 07:43:33. All 12 hash-log lines re-hash now, the 6 data copies equal the committed files, and none of the 27 stand-in files equals a committed file;
  - **the runs and conditions:** its own run list holds 803 runs and 695 cases, equal to the declaration's in 17,666 and 3,475 fields. Its own reading of the 268 committed runs' conditions equals `inputs/conditions-e223.json` in 1,608 of 1,608 fields;
  - **the forecasts:** its own caller, at each run's measured conditions, equals `forecasts-blind-e223.json` as hashed (`1ac385e4...`) and `forecasts-blind-e223.csv` bit for bit: 31,892 fields (268 runs, 17 columns, 7 fields). At the nominal footing it equals the declaration's and the amendment's frozen forecasts in 82,705 of 82,705 fields;
  - **the twins:** the twin keys re-derived from the models' landed point records equal the frozen ones, and the case flags equal this folder's in 4,288 of 4,288, plus 268 of 268 for the as-coded MM1-v2 column;
  - **the scores:** its own scorer against `scores/` and `cases/`, on both footings. Part-A cells 1,428 of 1,428, column verdicts 17 of 17, comparison cells 49,560 of 49,560, rms table cells 4,284 of 4,284, per-case values 47,560 of 47,560 and per-run values 38,592 of 38,592, bit for bit. The queue condition removes 0 runs, 4 capped runs are not read for energy, and there are 0 watts cases;
  - **the README:** 127 of 127 of its figures (and of the lane's summary) are as printed, including the mask ladders, which the verifier re-paired and re-computed;
  - **the land:** `SHA256SUMS` lists the other 53 files, 53 of 53 OK, new files only. All 38 entries of `scripts/SCRUB-MAP.json` reverse exactly to the bytes as run or as written, and the strict public-text scan finds 0 hits here.
- **This note adds one new file**, itself, and `SHA256SUMS-note1` with its sha256. It edits no file.

## The scorer and the readings, as hashed before the read

- `scripts/s03_score.py` as run: `eb16138ef13a3db68156b7ca9c32ee45ea52764f823e528b8f2745b860ed7cfe`. It is landed as `9de480bd18361b91...`, with the lab clone's desk path and the HTTPS rewrite value replaced by placeholders, and `scripts/SCRUB-MAP.json` maps the two and reverses exactly.
- `READINGS-blind-e223.md`: `2631c1581a634f30309beb3bdb9f2ff44c357eeacde0b09c7af3d80e0b6415ae`, byte-equal here.
- Both were hashed at 07:43:24 PST (`logs/step3-scorer-sha256.txt`), before the first read of any E223 measurement at 07:43:32, and the verifier found both equal to those hashes. The declaration asks for the scorer's hash to be posted with the result; this is that hash.
- `forecasts-blind-e223.json` is landed as `999f2e4043621cdf...`, with the round folder's desk path replaced by a placeholder at its two places. Reversed, it is the file as hashed at 07:35:39, `1ac385e460646a4e...`. The CSV is byte for byte.

## verify-blind-e223's findings that touch this folder

1. **MM1-v2's volts (low; it confirms this folder's reading R9).** The declaration's text gives MM1-v2 the governed card's measured minion volts, while its frozen caller passes `V_mv` None. The verifier made both columns, and both are bit-equal to this folder's: the main column by the text, and the REPORTED as-coded one beside. They differ in energy only (E1 5.03% by the text, 4.99% as coded), and MM1-v2 decides nothing. Nothing changes here.
2. **The NO DATA reading (info; this folder's R4).** This folder reads NO DATA as "no untied case", the declaration's own reading at D0. blind-e221 read it as "no case compared". The two readings label 1,232 REPORTED cells differently, and in every one of them every case ties: D0 by construction, the reference's H2, and small per-set blocks. No D1 or D2 verdict changes, per card or pooled.
3. **The summary's mask figures (info).** The scoring lane's own summary (not a file here) gives MASKE221 (119 cases) wall rms for posimb-mask 9.59%, mesh 6.67% and the ceiling 9.10%, and 5.58% outside it. Those are no-twin figures, over n 103 for the mask columns and n 99 outside. Over every case they read 9.57%, 6.53%, 8.75% and 5.28%. This README gives each figure with its n, so nothing here changes; the fix is to the posted summary.
4. **The conditions (info).** The primary footing's conditions include two window values of each run's primary view (`kclock_mhz`, `rails.minion.mV`), as the declaration names them. So T3 equals T1 by construction (170/218 for both), as the README says.

## What the verifier did not check

- The Discussion posts' own text. It read the round's records and the watcher's stamps.
- The band bases: the declaration's bands file equals decl-e221's, whose bases verify-blind-e221 re-derived for T1, E1, E3 and watts.
- MM1-v3.1's own loader on E223's bytes (its own run selection equals this folder's, run by run: 268 for time, 264 for energy), and the scoring lane's short inline read-only inspections, which are not files.
- **NOT RUN:** the maker checks A and B, which the scoring lane ran (README step 3); aifoundry1's six sessions (no data); any reading of the model session's sealed forecast; switch counts (E223 designs no tile); E223's reduction from raw, which verify-e223d re-derived bit for bit before this score.

SPDX-License-Identifier: Apache-2.0
