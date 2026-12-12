# REVIEW R50 (Fable, independent, read-only) - 2026-12-11 ~21:55 PST (12-12 05:55 UTC)

Source: only the files in `codex_race/R50/r50b/`. No ssh, no host read, no job run, nothing written.

Labels: EXTRACTED = read by me in the named file (l.N = line N, or the entry time). ESTIMATE = my arithmetic or projection. RE-MEASURED = the lane's own word for a number it re-ran. UNVERIFIED = I could not trace it in the bundle.

Not in the bundle, so anything resting on them is UNVERIFIED:
- **Tables:** STAGE1-TALLY.tsv, COUNT-CHANGES.tsv, DIE-BOUND.tsv, DIE-OBLIGATION.tsv, EXPORT-HOLD.tsv, LIVE-LANES.tsv, M10-M11-EXCEPTIONS.tsv, MARKS-TO-CLEAR.tsv, R48-TRIAGE, BLOCKERS-REMEASURE.
- **Lane posts:** QC-CLOCK-GAPS2, QC-KITLESS-DRC, QC-KEEPOUT, QC-GLUE, DIE-S81-KV, S81-WIDEN-BIND, S81-GRT-OVERFLOW, S81-DEAD-RESUME, S81-NOSTACK-CENSUS, KV-AREA / KV-AREA-HUB, PLACE-KV, HUB-GIT-STORE.

Time left: 20.1 days to the end of Dec 31 PST (ESTIMATE).

## 0. Verdict

- **Count:** published 21:41: signed 401 / routed 725, net stage 1 718 (EXTRACTED PUBLISHED-COUNT.txt l.3-5, STAGE1-SUMMARY.txt l.1). Against R49 (18:41): routed +3, signed +0. Signed has not moved for 21 h.
- **Strict signed fell again:** 385 to 372 (HEAD 22, QC 144). 29 signed HEAD/QC units carry real DRC markers (PUBLISHED-COUNT.txt l.8-9). The sweep lane has no reachable agent and has not posted since 18:22.
- **No die has a routed database.** The fifth HEAD die route ended with a router error: 40 die pins with no access point. No S81 column has merged. The KV size is undecided. QC tile repair is moving.
- **New sign-off blocker on QC:** all six su parents (17 of 17 instances) fail FF hold into the lane cores by 98-195 ps on the real die clock tree (DIE-PORT-HOLD.md l.50, l.59-64).
- **Real progress since R49:**
  - The owner answered two questions (stop out-of-scope stage 2; post-route SDC may sign under rules a-d).
  - 25 stage-2 drivers frozen; about 15 paused containers stopped.
  - Six repaired QC units have SIGNED RE-MEASURED records, held from export.
  - 22 of 26 QC PG-sliver tiles repaired.
  - Five lanes created: DIE-PORT-HOLD, S81-DSDV-REBUILD, QC-CLOCK-CD, ABSTRACT-PINRULE, QC-LANE-HOLD-ECO.
  - The audit now covers all 153 open units.
  - The record pick is evidence-then-newest, with 113 units frozen.
- **Problems this round:** 74, of which 16 are first-class (**P1**).

## 1. Numbers (EXTRACTED unless marked)

| Measure | R49 (18:41) | R50 (21:41) | Source |
|---|---|---|---|
| Signed headline | 401 | 401 (S81 117, HEAD 29, QC 166, KV 89) | PUBLISHED-COUNT.txt l.3-4 |
| Routed stage 1 / net of old stack | 722 / 710 | 725 / 718 | l.5; STAGE1-SUMMARY.txt l.1 |
| Signed with real DRC | 16 | 29 (HEAD 7, QC 22) | PUBLISHED-COUNT.txt l.8 |
| Strict-DRC signed | 385 | 372 | l.9 |
| Unmarked signed / clean routed | 272 / 324 | 262 / 309 | l.6 |
| Viewable / awaiting pack | 508 / 214 | 508 / 217 (snapshot of 12-10 19:25) | STAGE1-SUMMARY.txt l.3 |
| Block-pin scans pending | 28 | 24 | l.2 |
| Old-stack counted | 12 | 7 (HEAD 1, KV 6) | "OLD-STACK" line |
| Units left S81 / HEAD / QC / KV | 97 / 0 / 2 / 57 | 94 / 0 / 2 / 57 | tally table |
| Open units by state | n/a | RUNNING 31, DEAD 78, NEVER-STARTED 31, PAUSED 12, QUEUED 1 | GAP-UNITS.tsv, my count of 153 rows |
| Running threads / cap | 1,108 / 1,600 | 908 / 1,600 (ESTIMATE, sum) | FAIRSHARE-STATUS.txt l.2-9 |
| Paused by others | 76 jobs / 1,427 GB | 95 jobs / 1,492 GB (ESTIMATE, sum) | same |

Derivation check (my arithmetic):
- Units: 474+32+195+177 = 878.
- Stage 1: 380+32+193+120 = 725.
- Remaining: 94+0+2+57 = 153, equal to the GAP-UNITS rows.
- Net: 725 - 7 = 718.
- Strict: 22+89+144+117 = 372.
- Signed: 725 - 324 unsigned = 401.
- The hourly writers' "495 current" = 401 + 94 HBM. Their "639 any plan" = 495 + 144 historical (the 144 is UNVERIFIED in this bundle).

Stage-1 quality, from STAGE1-SUMMARY.txt:
- 309 of 725 carry no mark.
- 181 counted columns have no valid deck; 65 of them have open pins.
- 28 have router DRC above 0.
- 154 are "layout to be replaced".
- 62 are same-database aliases.
- 36 have an unread outline (EXPORT-GATE.md l.86).

## 2. Problems

Format: id | evidence | why it matters | owner | next action.

### A. Die level

- **R50-01 P1 HEAD die route.**
  - Evidence: EXTRACTED PLACE-HEAD.md last entry (05:06Z). Unit oth-ubuntu-1123044-1797042116 on epyc7 ended rc 1 at 03:01Z, about 40 min after start, with 40 x DRT-0073 on die-level pins (cland_dn_fault_*, rst_start_raw_0/1, cland_tstart_in). No iteration, no output database; peak about 340 GiB. "The M2-M9 arm is NOT started: it would hit the same pin-access errors".
  - Why: fifth launch without one router iteration. The cause is now a pin-access defect in the checkpoint. Nobody has taken the per-pin read, which costs 25 min and 200 GB.
  - Owner: DIE-ASSEMBLY for the checkpoint; ABSTRACT-PINRULE for the same defect class as S81.
  - Next: PLACE-HEAD runs the per-pin layer and blocker extraction now on epyc7 (590 GB available). ABSTRACT-PINRULE applies `--via-landing` to the HEAD abstracts of those 40 pins. Relaunch only after a pin-access-only pass.

- **R50-02 P1 HEAD has two die tracks.**
  - Evidence: EXTRACTED DIE-ASSEMBLY.md l.245. T3 is re-cut: 396 of 851 tiles cut, 151 routed (145 clean), on a "stand-in roster, 6 swapped types". Lane ESTIMATE: all tiles routed 12-13 07:30 PST, T4 route 12-13 15:00 PST. BLOCKERS.tsv l.18: the earlier cut (778 routed, 761 clean) had "nothing exported".
  - Why: a third cut starts while no cut has been merged, scanned or exported. The merge and export steps are still untested. T4 depends on signed candidates, and there are none (l.235).
  - Owner: DIE-ASSEMBLY.
  - Next: merge and export the 145 clean T3 tiles of one band today to exercise merge + all-layer scan + PG + export. State in one line why the 761 clean tiles of the old cut were dropped.

- **R50-03 P1 HEAD die sign-off has no timing inputs.**
  - Evidence: EXTRACTED DIE-PORT-HOLD.md l.9, l.26-27. DIE-ASSEMBLY views are "LEF abstracts only (no 6_final.v/spef)". HEAD needs a die top, a propagated die clock tree, and routed netlist/SPEF/SDC per type for senders and receivers. HEAD-FIX.md l.337, l.357: no SDC exists for he_epc, hd_turn_b, hd_host_e, hd_tile.
  - Why: HEAD sign-off is in scope and there is no input set from which a die STA could run.
  - Owner: DIE-PORT-HOLD with EXPORT-GATE (archive manifest) and SIGN-HQ.
  - Next: a table of 32 HEAD types x {6_final.v, spef, sdc, lib} from the archive. Name a lane for each missing SDC.

- **R50-04 P1 QC su parents fail hold at die level.**
  - Evidence: EXTRACTED DIE-PORT-HOLD.md l.59-73 (RE-MEASURED, FF, DIE-QC arrivals). All 17 instances of the six parents fail FF hold into lane-core c_i by 98-184 ps. Union failing ends: 2,347 / 2,092 / 2,041 / 1,839 / 1,340 / 1,022. A tree-only fix is feasible for one parent. A pad fix needs 2.1k-4.7k cells per parent. DIE-QC.md l.409-414: the tree does not deliver the SDC clock offsets.
  - Why: five of the six are counted signed (cl7a55c676 is routed only, RECORDS-HYGIENE.md l.320). Each fix is a new database that must be re-signed and re-swapped into tiles. Only one of six has started.
  - Owner: DIE-PORT-HOLD (plan), QC-LANE-HOLD-ECO (execution), COORD to the owner.
  - Next: put the owner question today (pad ECO for all six; tree delay as the option for clc6d66f5b). Start the other five parents in parallel instead of waiting 6-10 h for the first.

- **R50-05 The first pad run is sized on a superseded plan.**
  - Evidence: EXTRACTED QC-LANE-HOLD-ECO.md 21:16-21:22: full run started on the 2,043-end plan, max need 142.48 ps, `--skip-setup-room`, ETA 6-10 h, on epyc13. DIE-PORT-HOLD.md l.76-80: under the FF model ends need up to 183.82 ps (5 stages); "Hold the decision to restart until that file exists". COORD.md l.3433: epyc13 drains writes at 9 MB/s and this lane's runs are among the top writers.
  - Why: a 6-10 h run that will probably be discarded, on the slowest disk in the fleet.
  - Owner: QC-LANE-HOLD-ECO.
  - Next: restart on the merged plan on epyc7 when plan_hb4_merged_7a55c676.tsv exists. Apply STACK-TOOLS' region split (STACK-TOOLS.md l.260, item 3).

- **R50-06 P1 QC tiles: most are unchecked.**
  - Evidence: EXTRACTED DIE-QC.md l.380: tile_check covered 58 + 191 "need" tiles; 97 of the 191 fail (51 %). l.429: 2,004 tiles exported. l.408: 1,809 net-tile cases of a clock-port net with a bterm and no wire, in 1,154 tiles; "real opens vs boundary-terminal-only is NOT measured".
  - Why: about 1,755 exported tiles have never had a standalone check (ESTIMATE). The 1,809 cases may be opens.
  - Owner: DIE-QC.
  - Next: run tile_check on all 2,004 (2.5 min each, read-only). Classify the 1,809 cases from a 50-tile sample first.

- **R50-07 QC class C and D tiles.**
  - Evidence: EXTRACTED DIE-QC.md l.387: class C 67 tiles / 4 swapped, class D 22 / 3. QC-CLOCK-CD.md 21:31-21:35: obs_clip clears 6 of 8 by clipping cover obstructions. Two clips (58 and 49 nm) exceed the 40-45 nm cover inflation. On t49_0 one marker was a real 70 nm gap to a VSS strap. The 61-tile driver "clips+checks 4 parallel ... deletes the tile".
  - Why: the fix edits the checker's input. It is safe only with DIE-QC's real-metal distance per clip, and the bulk driver runs ahead of that table.
  - Owner: QC-CLOCK-CD, DIE-QC.
  - Next: the driver keeps every clipped file and writes clip depth per tile. No swap for a clip deeper than 40 nm without the distance row. Fix the cover bloat at the source (bay_box_open) as QC-CLOCK-CD proposed at 20:43.

- **R50-08 QC seam and band state not posted.**
  - Evidence: EXTRACTED QC-CL622B.md 18:37: uncapped reruns of three bands, ETA 02:45-03:20 UTC. No result in the file since; its only later entry (19:50) is about cbf_q00_s2. DIE-QC.md l.423-427: the seam fix on t28_17 / t29_17 was accepted on a capacitance-only model (-8 ps / +4 ps).
  - Why: the true open count per band (R49-02) is still not published 2.5 h after its ETA.
  - Owner: QC-CL622B.
  - Next: post connectivity.json totals for r18_19, r20_21, r22_23 and launch r24-27 and the edge bands.

- **R50-09 P1 S81 column merge.**
  - Evidence: EXTRACTED S81-COLMERGE.md l.86-93 and S81-COLMERGE2.md: armE and armF2 both died at DRT-0073 on one pin, u_spine/o_cc_out[11] (M4 stub walled in by M3/M5 obstruction). armG is paused; armH08 / armH12 are running on epyc8. clip3 (via-landing) is ready (ABSTRACT-PINRULE.md 20:55) but not yet used. armA has run 12 h at GRT overflow about 1.02M.
  - Why: 181 counted columns (48 % of S81 stage 1) still rest on no merged column. Six arms have failed.
  - Owner: S81-COLMERGE.
  - Next: launch the clip3 arm now. Cancel armA by unit id oth-ubuntu-230641-1797005771. Stop the three intel3 cm_*_merge containers (26 h paused, about 36 GB, superseded by the lane's own word).

- **R50-10 P1 S81 die size and plan.**
  - Evidence: EXTRACTED COORD.md l.3314: O8 (q6 at 34.24 mm, PVG_F) "put to the owner"; no answer in the bundle. PLACE-S81-SVC.md 04:58Z: PVG_F2 feeds a plan in which "41 types change", 15-20 h to its answer. OWNER-RULES-1206.md: accepted 33.90 x 26.53, limit 34 x 28.
  - Why: no bound S81 die plan, no die GRT on a grown plan, and the width is over the limit pending an answer.
  - Owner: DIE-S81-KV; COORD.
  - Next: compose q6 + PVG_F and post the size. Chase O8.

- **R50-11 P1 KV die undecided.**
  - Evidence: EXTRACTED COORD.md l.3314: O3 put with the recommendation "narrow primary, arm G hedge, date 12-14". KV-REFLOW.md tail: varF4/F5 results "do not carry to the wide dies". KV-PVPC.md l.243: every PV unit waits for the varF7 bind (ETA 07:15-07:45Z); "No unit launched on any host now".
  - Why: 30 PV units have no live job. KV stage 1 added 0 units in 3 h. No KV die kit is newer than 12-07.
  - Owner: COORD (owner answer); KV-PVPC + KV-AREA-HUB.
  - Next: when varF7 binds, launch the example pair the same hour. Take the O3 answer by 12-12.

### B. Sign-off and count integrity

- **R50-12 P1 The sweep has no lane.**
  - Evidence: EXTRACTED RECORDS-HYGIENE.md l.303: "SIGNED-DRC-SWEEP2 is NOT reachable ... no agent id"; results.tsv 90 rows at 19:08 with repeated FAILED-rc1. SIGNED-DRC-SWEEP2.md: last entry 18:22.
  - Why: a driver runs without a reader, and about half of the 187 units are unswept (ESTIMATE). hd_ctl's counted database 2504eecda99a is unswept: the row is for the replaced f0936b698c2c (l.302, item 13).
  - Owner: COORD creates SIGNED-DRC-SWEEP3.
  - Next: adopt the driver; sweep 2504eecda99a first; post done / real>0 / failed per die.

- **R50-13 P1 Headline 401 against strict 372.**
  - Evidence: EXTRACTED PUBLISHED-COUNT.txt l.3 "HEADLINE (use this one): signed 401", l.9 strict 372. COORD.md l.3314: O5 and O6 put, unanswered.
  - Why: the owner's sign-off definition includes DRC 0. 29 counted units fail it on a fresh check. hd_host_e's record claimed DRC 0 from the router count alone (RECORDS-HYGIENE.md l.300).
  - Owner: COORD to the owner; RECORDS-HYGIENE.
  - Next: until answered, print both numbers on the headline line.

- **R50-14 P1 Repaired units cannot be booked.**
  - Evidence: EXTRACTED QC-SWEEP-FIX.md 04:18Z-04:28Z: six QC units SIGNED (RE-MEASURED; DRC basis = route-binding receipt + fresh drc_truth real 0; face_guard NOT RUN, "inherited"; sdc_lint FAIL). EXPORT-GATE.md l.96-97: held "until the owner rules". RECORDS-HYGIENE.md l.315: binds none.
  - Why: the count cannot recover what the sweep removes. The open rule is whether receipt + drc_truth is a valid DRC basis for SIGNED.
  - Owner: COORD to the owner; then EXPORT-GATE and RECORDS-HYGIENE.
  - Next: one question with the six-unit table (SIGN-HQ reresign_meets_1212.tsv).

- **R50-15 P1 Held records keep leaking.**
  - Evidence: EXTRACTED AUTO-EXPORT.md l.1883-1885 (21:21 PST), after the hold went live at 20:53 (EXPORT-GATE.md l.97): three more records of held databases reached the INDEX in the "__ax_<db>__r<record>" form (the form the two 20:27 leaks took): w259_s_s6 92ad8a856149, w517_n_s10_2 704045263959, w457_e_s9 917d5846cee5. These are the wv/so0 records. QC-SWEEP-FIX's DO_NOT_COUNT list (05:19Z) names sta, sta2..., g2, wv_failed1 and does not name wv of these three. Earlier leaks: 4a07d37b1c94, b817c2b5d642 (COORD.md l.3384); two more caught in the spool by SIGN-HQ (05:19Z).
  - Why: five records of held databases are in the INDEX. Only two units are pinned (RECORDS-HYGIENE.md l.318). Their verdict field in the INDEX is UNVERIFIED.
  - Owner: EXPORT-GATE; RECORDS-HYGIENE.
  - Next: EXPORT-GATE posts verdict and tier of the three. RECORDS-HYGIENE adds DIE-BOUND pins for all six units now. Holds go by database sha for every tier, not by record id.

- **R50-16 The pin does not separate a held record on the same database.**
  - Evidence: EXTRACTED RECORDS-HYGIENE.md l.320: "the DIE-BOUND pin (by database) does not separate them: the EXPORT-HOLD entry is what keeps it out" (trial record 4eb6275de7d8 on 5e4d3826ac1c).
  - Why: one list on one host is the only guard. The pad ECO will produce more records of this parent.
  - Owner: RECORDS-HYGIENE.
  - Next: pin by record id where two records share a database.

- **R50-17 The outline gate passes unread databases.**
  - Evidence: EXTRACTED EXPORT-GATE.md l.86, l.89: "an unread outline passes with an empty blocker"; 36 stage-1 rows (28 match by the record's own scan size, 1 mismatch, 7 with no size anywhere, including hd_tile). Patch not pushed.
  - Why: a check that passes without looking. hd_tile is the largest HEAD type.
  - Owner: EXPORT-GATE; COORD decision.
  - Next: push policy A; list kv3_pv_v12e in OUTLINE-AGREED.tsv or let it leave the count; read the seven sizes.

- **R50-18 Pick rule and frozen units.**
  - Evidence: EXTRACTED EXPORT-GATE.md l.85: pick = evidence, then newest generated, then lowest id. DIE-BOUND overrides. RECORD-PICK-LEGACY.tsv freezes the old pick for 113 units. RECORDS-HYGIENE.md l.304: 38+40+6 signed units keep the old pick; 412 counted units have more than one record.
  - Why: for 113 units the count still cites "lowest id". Hand-written rows are the mechanism (R49-21, partly done).
  - Owner: RECORDS-HYGIENE.
  - Next: release the frozen rows in batches with a per-unit evidence line; post the remaining number each run.

- **R50-19 Old stack dropped 12 to 7 by re-cite only.**
  - Evidence: EXTRACTED RECORDS-HYGIENE.md l.304-307: five KV hgi units re-cited to existing records (kv3_hgi_v5 "router DRC 22 vs 18, both fail"). hd_lep0N was re-cited, then reverted after its new database showed 1,575 markers / 77 real candidates.
  - Why: no re-route job exists for the seven left. HEAD stage 1 is 31 real units.
  - Owner: KV-HG-REBUILD; HEAD-FIX.
  - Next: name a unit id per old-stack unit (the kv3_hgi_v5 kit is ready).

- **R50-20 The strict total is not tied to an input hash.**
  - Evidence: EXTRACTED PUBLISHED-COUNT.txt l.14: the inputs list has 11 files with hashes. DIE-OBLIGATION.tsv (source of the 29 marks, l.8) and EXPORT-HOLD.tsv are absent.
  - Why: the 372 cannot be reproduced from the published inputs.
  - Owner: RECORDS-HYGIENE.
  - Next: add both files to PUBLISH_INPUTS.

- **R50-21 The scan count flaps.**
  - Evidence: EXTRACTED "block-pin scan done" 699 of 722 (RH l.302), 690 / 700 (EXPORT-GATE l.84-85), 702 and 698 (RH l.318-319), 701 (STAGE1-SUMMARY l.2). The tally still prints "EVIDENCE = hash-bound, short scan 0, powered" for 725 of 725.
  - Why: the evidence column claims a scan that 24 units lack; the done count moves both ways.
  - Owner: RECORDS-HYGIENE.
  - Next: one line explaining the 698-702 swings; an "unscanned" column per die.

- **R50-22 The viewable number is 50 h old.**
  - Evidence: EXTRACTED STAGE1-SUMMARY.txt l.3: "explorer searched 12-10 19:25", 508 unchanged. COORD.md l.3315: one pack worker, 15-20 min per pack, 49 queued.
  - Why: the owner's counting rule asks for viewable. R49-88 is partly done.
  - Owner: FLEET (second worker); RECORDS-HYGIENE (refresh per run).
  - Next: refresh the snapshot each tally run.

- **R50-23 Marks grew.**
  - Evidence: EXTRACTED STAGE1-SUMMARY.txt: keepout 91, layout to be replaced 154, slot fit 18, router DRC 28, no read-back 15. RECORDS-HYGIENE.md l.314: 155 S81 pad-hit marks added.
  - Why: owner 12-09 23:50: every mark except equivalence pending is fixed and re-routed. Net marks cleared since R46: none.
  - Owner: RECORDS-HYGIENE; COORD.
  - Next: one job id per mark class.

- **R50-24 S81 columns: "real" DRC is mostly macro-obstruction markers.**
  - Evidence: EXTRACTED S81-SLIVER-SHORTS.md 20:51: cl8b686b3e has 7,113 real drc_truth markers, 7,036 inside a macro bbox with a pin/OBS source. Its short scan after repair still shows 22 shorts (15 M5 PG-pin against signal, 7 M4 signal pairs). STACK-TOOLS.md l.255: the classifier does not waive them. hd_lep0N v8h shows the same class.
  - Why: an owner question (are these real?) decides whether any S81 column or hd_lep0N can pass a DRC gate. The 7 signal-pair shorts are real either way.
  - Owner: COORD to the owner; STACK-TOOLS.
  - Next: a sample of 20 markers with geometry against the macro's real GDS before asking. Fix the 7 M4 shorts on the example.

- **R50-25 Three hd_lep0N_w records exported at 21:46-21:50.**
  - Evidence: EXTRACTED AUTO-EXPORT.md l.1890-1893: databases 3ed838e212dc, e9e0bb1d8cf1, e39fa2369f5d, TT -38.4, internal hold >= 0. HD-LEP0N-REAL10.md: e9e0bb1d8cf1 has 528 check_drc markers and 10 known real ones; its run1 was "REFUSED STUCK", run2 is running.
  - Why: if these are SIGNED minimal records, the next tally can count a HEAD unit with 10 known real markers. Verdict and tier are UNVERIFIED.
  - Owner: EXPORT-GATE; RECORDS-HYGIENE.
  - Next: post the three verdicts; put a DRC FAIL mark or a hold on e9e0bb1d8cf1 before the next run.

- **R50-26 Units counted against the record's own verdict.**
  - Evidence: EXTRACTED RECORDS-HYGIENE.md l.296-298, l.302: the three negative-hold units were answered by reading the record, "not re-timed". 12 hold-FAIL units stay "unverified against a per-corner reference". 83 signed units have a file verdict that is not SIGNED (the table exists).
  - Why: R49-16 is half done. HEAD and QC units among the 12 need the per-corner re-time.
  - Owner: SIGN-HQ.
  - Next: re-time sle_fw_v2__cl6740750e and any other HEAD/QC unit of the 12.

- **R50-27 Three hourly headlines.**
  - Evidence: EXTRACTED HOURLY-WRITEUP.md l.426 and OPS-WRITEUP.md l.439: "639 any / 495 current (+0 / +0)" every hour. PUBLISHED-COUNT.txt l.1: "One writer".
  - Why: 495 includes parked HBM. Neither writer shows the strict number.
  - Owner: COORD.
  - Next: stop both writers or make them quote PUBLISHED-COUNT l.3 verbatim.

- **R50-28 Alias, die-bay and NOT-EQUIVALENT items unchanged.**
  - Evidence: EXTRACTED STAGE1-SUMMARY.txt: 62 same-database aliases; NOT-EQUIVALENT 1 (dsdv_svc_sx_hrow), whose GAP-UNITS live_owner S81-SVC-PLANROWS has no agent id. No post on the die_bays vacuous FAIL (R49-20). No post on the archiver comparing to the INDEX sha (R49-23).
  - Owner: RECORDS-HYGIENE; EXPORT-GATE.
  - Next: as R49-20, R49-23, R49-27, R49-29.

### C. Checks that pass without looking; wrong tracks

- **R50-29 Push gate ran no test.**
  - Evidence: EXTRACTED DIE-PORT-HOLD.md l.74: "main d9b709fd15b ... ot-push-main selected no test (non-test files)". STACK-TOOLS.md l.258-261: replay set run after each head, "Not the whole suite".
  - Why: a push of seven scripts with zero tests. No full-suite verdict exists (R49-33, third review).
  - Owner: STACK-TOOLS.
  - Next: the minimum gate is the replay set. Run the whole suite once on the current head and post the number.

- **R50-30 The epyc14 tier-2 guard fires with nothing to pause.**
  - Evidence: EXTRACTED COORD.md l.3399, l.3404: "PAUSED by exact id (never killed): ;" at 116 and 112 GB free.
  - Why: the guard reports an action it did not take while the disk falls.
  - Owner: FLEET.
  - Next: print "NONE: no container of the listed lanes"; widen the lane list or drop the guard.

- **R50-31 Memory guard has no candidate at the low point.**
  - Evidence: EXTRACTED COORD.md l.3446: "memguard has NO candidate ... pausing frees nothing".
  - Why: the control cannot act when it is needed (see R50-48).
  - Owner: FLEET.
  - Next: the guard's action at under 70 GB must be a stop of launch loops, not a pause.

- **R50-32 Swap gate is a grep.**
  - Evidence: EXTRACTED DIE-QC.md l.383, l.386, l.423: "counted-record grep 0 rows" before each swap; 24+ swaps, many under signed units. RECORDS-HYGIENE.md l.310: "die-level timing NOT re-measured".
  - Why: a zero-row grep passes if the pattern or file is wrong. The ledger is not joined to the tally (R49-54).
  - Owner: DIE-QC; RECORDS-HYGIENE.
  - Next: a positive control per swap (grep a known counted tile); join swap_ledger.tsv to the tally.

- **R50-33 Repair tool verdict is still wrong in the safe direction.**
  - Evidence: EXTRACTED HEAD-FIX.md l.366: "REFUSED STUCK (original left 143 of seed-check_drc)" with 0 added. HD-LEP0N-REAL10.md: run1 "REFUSED STUCK".
  - Why: R49-32 is not done. Lanes re-read results by hand.
  - Owner: STACK-TOOLS.
  - Next: classify residual markers with drc_truth classes before the verdict.

- **R50-34 Signal layers above M11 in tile and die routes.**
  - Evidence: EXTRACTED QC-TILE-PG.md 19:10: "detailed_route with set_routing_layers -signal M2-M13 -clock M2-M13 (not M2-M9: DRT-0155)". PLACE-HEAD.md: "M2-M13 arm". OWNER-RULES-1206.md (12-08 01:30): M12, M13 thick: die power, clock, reset; "No block signal on M12 or above".
  - Why: 22 swapped QC tiles may carry signal wire on M12/M13. No post measures it (UNVERIFIED).
  - Owner: QC-TILE-PG; DIE-QC.
  - Next: per swapped tile, count signal-net shapes on M12/M13. If non-zero, re-route with signal up to M11 and clock up to M13.

- **R50-35 Two column example arms died on a known cause.**
  - Evidence: EXTRACTED COL-CREDIT.md 21:12: armD_pvcc166a6d and armD_pvd7af8531 "PRL-FAIL hook file or config line missing; route not started". The 20:50 entry raised the retry from 4 to 16 tries for the same cause.
  - Why: two families (5 held siblings) lost their example again to a hook race.
  - Owner: COL-CREDIT; STACK-TOOLS (hook patrol).
  - Next: write the PRL hook synchronously in the driver before launch.

- **R50-36 Receipt rule pushed while listed as undecided.**
  - Evidence: EXTRACTED COORD.md l.3312 (19:05): "EXPORT-GATE receipt rule ... put to the owner, not decided". EXPORT-GATE.md l.94 (20:17): "Receipt rule, restricted form PUSHED main @d1a211fb4ac7". The scan found 176 candidate databases, not 52.
  - Why: no entry records who approved it.
  - Owner: COORD.
  - Next: one dated decision line.

- **R50-37 hd_host_e closer allowed 330 overflow blocks.**
  - Evidence: EXTRACTED AUTO-CLOSE.md l.621, l.623: 324 blocks on the same 148 nets "passing the blocked die-spot rectangles"; rerun with `--hei-allow-congestion 330` "(COORD reversal)". The candidate is at TT -54.93 ps / 70 ends, hold -14.15 / 1,830 ends.
  - Why: the congestion is structural (spot keepouts). Another route attempt does not address the cause. hd_host_e has 117 of 127 spot hits and 10 real markers on the counted database (HEAD-FIX.md l.332, l.348).
  - Owner: HEAD-FIX; AUTO-CLOSE2.
  - Next: if the N=330 run shows any new real marker, stop this arm. Decide spot re-site (Option B) with DIE-ASSEMBLY.

- **R50-38 Stamps.**
  - Evidence: EXTRACTED KV-HG-REBUILD.md l.40 is stamped "22:10 PST" in a file last written 21:46. DIE-PORT-HOLD.md l.11, l.29, l.59, l.74 retract five "estimated stamps".
  - Why: R49-83 is not done.
  - Owner: COORD.
  - Next: `date` output at the head of each entry.

### D. HEAD units

- **R50-39 P1 HEAD strict signed 22 of 32; repairs end unsigned.**
  - Evidence: EXTRACTED PUBLISHED-COUNT.txt l.9 (7 withheld). HEAD-FIX.md l.353-360: he_epc real 6 to 0, "timing NOT MEASURED (no SDC exists for he_epc) ... NOT SIGNED". l.345: hd_host_e spot-clean arm starts at TT -125 / hold -116.
  - Why: no HEAD repair has produced a signable record.
  - Owner: HEAD-FIX; SIGN-HQ.
  - Next: build he_epc's SDC from its plan row under the owner's SDC rule and re-sign. List the same for hd_turn_b, hd_tile, elemA_cv, lep_pair.

- **R50-40 HEAD-FIX not split.**
  - Evidence: EXTRACTED COORD.md l.3313: "HEAD-FIX split of seven repairs: proposed, pending". HEAD-FIX.md l.329: "hd_tile reroute starts after hd_host_e gate".
  - Why: hd_tile (609 tiles, 4 real markers) still has no repair running, against owner rule 12-11.
  - Owner: COORD.
  - Next: create HD-TILE-FIX and HD-SERDES-FIX now, with the staged database shas.

- **R50-41 HEAD repairs are paused by the new memory guard.**
  - Evidence: EXTRACTED COORD.md l.3437-3442: memguard paused HEAD-LEP0N 47.8 GB and HEAD-FIX 24.4 and 13.3 GB on epyc9. HEAD-FIX.md l.370: hd_host_n arm "PAUSED again by the memory guard ... the earlier never_pause entries evidently do not hold it".
  - Why: in-scope sign-off work is paused while a pause frees no memory.
  - Owner: FLEET.
  - Next: memguard reads the fairshare never_pause list. Move the paused HEAD arms to epyc7 or the hub.

- **R50-42 hd_serdes.**
  - Evidence: EXTRACTED HEAD-FIX.md l.370: Track B running, 3 h, 46 GB. COORD.md l.3436: "hd_serdes: noted settled".
  - Why: no edited database and no hit count yet. "Settled" is UNVERIFIED.
  - Owner: HEAD-FIX.
  - Next: post the Track B result line when it ends.

- **R50-43 The BLOCKERS HEAD row is six days stale.**
  - Evidence: EXTRACTED BLOCKERS.tsv l.4: "v8g routing oth-ubuntu-2499544-1796967802", "CODEX3-HEADCLK r_large_native (epyc9) 20 % after 14.9 h".
  - Why: R49-44 is not done. hd_lep0N has no live candidate.
  - Owner: HEAD-FIX rewrites the row.

### E. QC units

- **R50-44 QC unit stage 1 still 2 left.**
  - Evidence: EXTRACTED RECORDS-HYGIENE.md l.312, l.314: cbf_q00_s2 left the count (database 1952.64 x 3352.32 against plan 1235.52 x 2531.52); slw_su_c__cl19bb38ef entered. QC-CL622B.md 19:50: rebuild with OT_FF_ROW_STRIDE 4 launched. BLOCKERS.tsv: cbf_q00_s2 in GRT, sle_ctl in CTS.
  - Why: the count correction is right. Tally owners still read "QC-PLACE 1; ATTEND 1" (dead lanes).
  - Owner: QC-CL622B; RECORDS-HYGIENE (owner alias).
  - Next: post the first GRT overflow line of placed5.

- **R50-45 QC closers end FAILED and are re-posted hourly.**
  - Evidence: EXTRACTED QC-REPIN.md 20:09 and 21:09: sle_sc_v1__cl7479a5ec and slw_stm_v1__cle34a73c3 "ENDED rc 0 FAILED: clock: pair dump failed", 19 and 27 internal hold ends open.
  - Why: rc 0 with FAILED; no owner action in two hours.
  - Owner: AUTO-CLOSE2.
  - Next: fix the pair dump path (the kit-wave path named in the log) and rerun the pads step.

- **R50-46 Duplicate jobs on a closed unit still run.**
  - Evidence: EXTRACTED AUTO-CLOSE.md l.606: three redundant units for sle_st_a_v2__pv4242de79 (oth-ubuntu-939555-1796893876, oth-ubuntu-4039318-1796923037 on intel3; oth-ubuntu-3684512-1797018396 on the hub), "None is mine". NOPROG-FIX-1115.md 20:52: the intel3 route is at 39.9 h, stagnant 19.7 h.
  - Why: R49-51 is not done. intel3 is the fullest host.
  - Owner: COORD orders; FLEET executes by id.

- **R50-47 Keepout and kitless.**
  - Evidence: EXTRACTED STAGE1-SUMMARY.txt: keepout QC 37, HEAD 26, unchanged. AUTO-CLOSE.md l.614: slw_su_l1__clcc9d0155 "repaired sha not yet available".
  - Why: 63 marks without a path. Four kitless units are still unrepaired after two days (state UNVERIFIED, lane post absent).
  - Owner: COORD; QC-KITLESS-DRC.
  - Next: a status line per unit.

### F. Fleet, memory, disk, safety

- **R50-48 P1 Die-class admission bypass.**
  - Evidence: EXTRACTED STACK-TOOLS.md l.263: 16 workers declared `--mem 14 --priority die` were "admitted at once (no memory / load / CPU check)" (bypass at <= 16 GB), and each ran a 40 GB container. COORD.md l.3446: epyc9 MemAvailable 25-35 GB at 05:46Z. l.3451-3459: FLEET SIGSTOPped the 16 loops and thawed 6. l.3456: DIE-ASSEMBLY adds epyc8 x6 and epyc10 x4.
  - Why: memory-only admission is the owner's one throttle, and this path skips it. The same launcher is going to the 94 %-full host and to epyc10 (load 183).
  - Owner: STACK-TOOLS; DIE-ASSEMBLY.
  - Next: push the burst warning. Decide option B (gate the first container when its cap exceeds the declared memory). Put the new workers on the hub and epyc7, not epyc8 or epyc10.

- **R50-49 P1 Placement imbalance.**
  - Evidence: EXTRACTED FAIRSHARE-STATUS.txt l.2-9:
    - epyc9: 185/192 threads, load 225 on 96 cores, 135 GB available.
    - epyc13: load 248, status 97 s old.
    - intel3: 210/224 threads, load 195, 97 GB.
    - epyc10: load 183.
    - hub: 23/224 threads, load 45, 735 GB.
    - epyc7: 84/192 threads, load 75, 590 GB.
    - HOST-WATCH.md: epyc13 HOST-DOWN 05:31Z to about 05:49Z.
    - COORD.md l.3433: epyc13 disk drains at 9 MB/s.
  - Why: three hosts are oversubscribed 2x while two hold 1.3 TB of free memory.
  - Owner: FLEET; every lane that pins hosts.
  - Next: no new pins to epyc9, epyc13 or intel3. Move QC-LANE-HOLD-ECO, the F060 controls and QC-GLUE class E off epyc13.

- **R50-50 Thread cap, memory guard and never_pause conflict.**
  - Evidence: EXTRACTED COORD.md l.3396: fairshare paused the KV hg example on intel3 on the thread cap, at 195 GB available. l.3400: priority rows added by hand on 8 hosts. l.3436: a third controller (memguard) with its own prefix set. FAIRSHARE-STATUS.txt l.10: intel3 holds new jobs until 150 GB; COORD.md l.3446 quotes 100 GB for epyc9.
  - Why: three controllers with different lists and thresholds. In-scope examples are paused by one and exempted by another.
  - Owner: FLEET.
  - Next: one priority and never_pause file read by all three; one threshold table posted.

- **R50-51 P1 epyc14 disk.**
  - Evidence: EXTRACTED COORD.md l.3429: "epyc14 98% 157G" (alarm line 600, floor 400). l.3411: 108 GB at 21:00. l.3315: two pinned kw43 roots hold 1,726 GB, "needs your yes, I have not touched them". The alarm text still says "T3 + the 851-tile cut live there".
  - Why: the host with the QC tiles and HEAD views has no room for new work. The decision on the pinned roots has waited since 19:08.
  - Owner: COORD.
  - Next: archive or delete the two kw43 roots (owner rule 6: only a running process protects a path).

- **R50-52 epyc8 disk.**
  - Evidence: EXTRACTED COORD.md l.3391 to l.3454: 543 GB free at 20:40, 498 GB at 21:50, 94 % used; about 39 GB/h (ESTIMATE). New work placed there since 20:50: COL-CREDIT arms, S81-COLMERGE armG/H08/H12, DIE-ASSEMBLY x6 tile workers, QC-CLOCK-CD driver, S81-SLIVER-SHORTS, kv3_pv_v12e re-place.
  - Why: about 7.5 h to the 200 GB guard line at this rate (ESTIMATE), sooner with the new writers. Lanes choose epyc8 for its free memory.
  - Owner: FLEET.
  - Next: the load table marks epyc8 "no new writers"; a delete pass of dead kit dirs on epyc8.

- **R50-53 epyc9 memory floor.**
  - Evidence: EXTRACTED COORD.md l.3443-3447: 5.0 % (56 GB) with four die-class units; "earlyoom fires at 3%; die units run at oom_score_adj -999". "prd-s2eco t37 38 GB (+0.7)" still growing after the freeze. 269 GB held by paused jobs.
  - Why: earlyoom kills (not pauses) the non-die jobs first, and those are the HEAD repairs. The owner rule is pause, never kill. O7 is unanswered.
  - Owner: COORD to the owner (O7); FLEET.
  - Next: stop the S81 stage-2 t37 container by id under the owner's 03:45 yes; state which jobs earlyoom would kill first on epyc9.

- **R50-54 Out-of-scope stage 2 still runs under never_pause.**
  - Evidence: EXTRACTED COORD.md l.3376: "NOT frozen: never_pause PLACE-KV pc/A + pc/D (intel3), KV-AREA v12e (epyc8), S81-DISPATCH eco_t11hc (epyc8)", with epyc8 t11 at 63 GB. AUTO-CLOSE.md l.620 (20:58): kv3_pv_v12e close FAILED and re-placed (SMELL-WATCH.md 21:46: WNS -1188 ps). AUTO-EXPORT.md l.1887: S81 t11 stage-2 record exported, TT -893.95.
  - Why: the owner's yes covered S81/KV stage 2. Four jobs are exempt by an older list.
  - Owner: FLEET.
  - Next: remove the four never_pause entries and freeze them.

- **R50-55 Jobs stopped by lanes that did not launch them.**
  - Evidence: EXTRACTED S81-DSDV-REBUILD.md 19:24: docker stop of PLACE-S81-DSDV's 2-day container "per COORD go". AUTO-CLOSE.md l.608: "DECISION (mine, ATTEND is not live): cancel" oth-ubuntu-156736-1796879730 (execution UNVERIFIED). OWNER-RULES-1206.md (12-07 17:35): "only a job you launched".
  - Why: each is defensible. Neither is recorded as a COORD decision line.
  - Owner: COORD.
  - Next: one line per stop in the decisions record.

- **R50-56 Paused memory keeps growing.**
  - Evidence: ESTIMATE from FAIRSHARE-STATUS.txt: 95 jobs / 1,492 GB paused by others (1,427 at R49), after about 15 container stops.
  - Why: the stop order addressed S81/KV stage 2 only; other pausers add more.
  - Owner: FLEET.
  - Next: a table of paused jobs by pauser (fairshare, memguard, tier-2, lane).

- **R50-57 Ten SIGSTOPped tile workers and 559 orphan processes.**
  - Evidence: EXTRACTED COORD.md l.3459: 10 epyc9 worker loops stay stopped, "ending those loops only on your word". ORPHAN-WATCH.md l.10333: "559 process(es) ... REPORT ONLY", with pids 166-173 h old (PG-AUDIT, TOOL-SINKLAT). COORD.md l.3417: two ot-run clients blocked 110 h on a host-key error.
  - Why: stopped loops hold admission slots; orphans are never acted on.
  - Owner: COORD decision; FLEET.
  - Next: end the 10 loops by pid; kill-list for orphans older than 100 h of dead lanes.

- **R50-58 AGIdock lock and pre-stage.**
  - Evidence: EXTRACTED COORD.md l.3315 (R49-73): bulk pre-stage "PROPOSED, waits your go". RECORDS-HYGIENE.md l.311: the scan driver was killed and restarted for lock priority, losing a transfer.
  - Why: one slow pipe still limits sweep, repairs and scans.
  - Owner: COORD says go; FLEET + SIGN-HQ.

- **R50-59 Delete guard still WARN.**
  - Evidence: EXTRACTED COORD.md l.3315 (R49-76): list done, "guard change waits COORD". O4 unanswered.
  - Owner: COORD.

### G. Stuck, duplicate, ownerless lanes and jobs

- **R50-60 P1 Dead lanes still own open units.**
  - Evidence: EXTRACTED GAP-UNITS.tsv (my count):
    - S81-RESUME aed513059776dc769 is live_owner of 17 units.
    - Eight units have no owner id: S81-GRT-OVERFLOW 4, S81-DEAD-RESUME 2, S81-SLIVER-SHORTS 1, S81-SVC-PLANROWS 1.
    - Tally owners ATTEND, QC-PLACE, KV-DISPATCH, S81-DSDV are aliases of dead lanes.
    - 37 DEAD rows carry ovr_fix "no" and 41 are blank.
  - Why: R49-58 is not done. 78 of 153 open units are DEAD and at most 4 show a running fix.
  - Owner: COORD.
  - Next: reassign the 17 by name today; a fix owner per DEAD row or a "retired" label.

- **R50-61 S81 service and DSDV families have no routable arm.**
  - Evidence: EXTRACTED PLACE-S81-SVC.md 04:56-04:58Z: svc_lo rs t1 "BLOCKED: cause = GPL divergence", cause not established; PVG_F2 answer in 11-20 h; rs t2_att dead at 57,175 violations. S81-DSDV-REBUILD.md 20:48: one example (lepw_mus) in global placement; 14 arms retired; iq arm B blocked. BLOCKERS.tsv: S81-SUPERSEDED 4 (svc_lo rs t3/t5/t6, rs_w t1) fix_running "no", although COORD unheld them at 18:56.
  - Why: 39 open units (S81-SVC 23, S81-DSDV 16) depend on two probes.
  - Owner: PLACE-S81-SVC; S81-DSDV-REBUILD.
  - Next: launch the four unheld svc_lo units; start lepe_mu in parallel with lepw_mus (owner rule 10: no pilots).

- **R50-62 S81 leaf examples.**
  - Evidence: EXTRACTED BLOCKERS.tsv: t52 in route (13.9 cpu-h), t22 in GRT, t46 "waits for the t22 pair result", t36 and t7 dead on overflow (46,555 / 43,327), t72 paused 25.9 h. PLACE-S81-LEAF.md: last substantive entry 17:40.
  - Why: one leaf example is routing and 20 units wait behind it. The lane has posted only watch lines for four hours.
  - Owner: PLACE-S81-LEAF; S81-GRT-OVERFLOW (posts absent, state UNVERIFIED).
  - Next: post the t52 detail-route violation count; start t46 on the wall move without waiting.

- **R50-63 Column families held for examples that are not running.**
  - Evidence: EXTRACTED COL-CREDIT.md 20:47: col_h10_r0_p1 (2 units) and p4 (3 units) HELD; the old examples fail die_pads (22-35 pads). 19:52: pv5c8f2166 and pv637e5d47 "never launched". The p3 tap-pad fix has started on one of three.
  - Owner: COL-CREDIT.
  - Next: relaunch the two PRL-failed arms (R50-35); run the pad window fix on all three p3 records in parallel.

- **R50-64 KV non-candidates and duplicates on intel3.**
  - Evidence: EXTRACTED BLOCKERS.tsv: kv3_pv_v1 in GRT on intel3 (11 cpu-h); v3e, v2e paused. GAP-UNITS.tsv: kv3_pc r817e6c402 and r825eb3cd0 each have 2 running jobs; kv3_hg_v1p5 has 2. KV-PVPC.md l.234: 13 dead rows, 14 never started.
  - Why: R49-36 is not done. Twin jobs run on two PC units.
  - Owner: KV-PVPC.
  - Next: stop the PV routes that cannot count, by id; state which twin of each PC unit is the candidate.

- **R50-65 KV hg siblings wait on a gate.**
  - Evidence: EXTRACTED KV-HG-REBUILD.md l.38-40: 19 of 19 sibling kits READY, lint PASS, "NOT LAUNCHED"; gate = example at 4_cts clean. The older example already has 4_cts.odb and PG rail PASS.
  - Why: by the lane's own gate text ("or older example routed" aside), the evidence asked for exists on one lineage. Owner rule 10: no waiting.
  - Owner: KV-HG-REBUILD.
  - Next: launch the 9 hg kits and kv3_hgi_v5 now on the hub and epyc7.

- **R50-66 BLOCKERS die rows are not rewritten.**
  - Evidence: EXTRACTED BLOCKERS.tsv l.10, l.18: still "4 simplified-spine merges in GRT", "S81 no GRT", "QC 261 of 2193 tiles routed", "S81 die GRT on epyc7: copying inputs"; source "hand-kept, re-verify".
  - Why: R49-87 is not done.
  - Owner: RECORDS-HYGIENE.

- **R50-67 Stage-2 queue no-progress jobs.**
  - Evidence: EXTRACTED NOPROG-FIX-1115.md 20:52: S81 t17 (epyc8, 20.3 h) and t59 (epyc9, 19.0 h) silent; the header still says the watchdog "DOES ot-heavy-stop NO-PROGRESS jobs".
  - Why: both are out of scope and should be gone under the owner's yes.
  - Owner: FLEET.
  - Next: stop by unit id; add an "action taken / exempt" column (R49-40).

### H. Coordination, agent usage, Codex

- **R50-68 P1 Owner answers are not recorded.**
  - Evidence: EXTRACTED: the owner answered at 12-12 03:45 UTC. STACK-TOOLS.md l.257 quotes "owner 12-12 03:45 UTC: '3. yes'"; COORD.md l.3376 cites "owner's yes 12-12 03:45". OWNER-RULES-1206.md has no entry after "2026-12-11 COORD operating rules". MILESTONES.md ends 12-06. Rules (a)-(d) are cited by three lanes and defined in no file of the bundle.
  - Why: a waiver that changes what may be SIGNED rests on a quote in a tool post. Sixth review on the milestone file.
  - Owner: COORD.
  - Next: write the 03:45 answers verbatim, with rules (a)-(d), into OWNER-RULES; die dates into MILESTONES.

- **R50-69 P1 Owner decisions still open.**
  - Evidence: EXTRACTED COORD.md l.3314 plus the posts above:
    1. Receipt + drc_truth as the DRC basis for SIGNED (R50-14).
    2. Macro-obstruction markers real or not (R50-24).
    3. Die-level hold into the lane cores of the six QC su parents (R50-04).
    4. KV narrow or wide (R50-11).
    5. Headline 372 or 401 and credit withdrawal (R50-13).
    6. S81 34.24 mm and PVG_F (R50-10).
    7. Delete guard (R50-59).
    8. Root memory settings (R50-53).
    9. Die-bay mark by rebuild.
    10. Tile markers under signed units.
    11. bank_stale waiver scope.
  - Why: items 1-6 each block a P1.
  - Owner: COORD.
  - Next: items 2 and 3 are new; send both with a recommendation today.

- **R50-70 COORD wrote one entry in three hours.**
  - Evidence: EXTRACTED COORD.md lines after 18:49: 159 dated entries, 1 by COORD (l.3311), 110 periodic alarms. Decisions still appear as relays: "COORD reversal" (AUTO-CLOSE.md l.623), "COORD-accepted seam fix" (DIE-QC.md l.423), "Rebinding ruling (COORD)" (RECORDS-HYGIENE.md l.315), "WORKER CAP (COORD)" (DIE-ASSEMBLY.md l.245).
  - Why: R49-79 is partly done (one decisions entry). Later decisions are unauditable.
  - Owner: COORD.

- **R50-71 Agent turns on unchanged lines.**
  - Evidence: EXTRACTED:
    - PLACE-S81-LEAF.md l.404-414: 11 identical watch lines in 2.5 h.
    - DIE-ASSEMBLY.md l.236-244: 9 WATCH lines, six flagging "STALL-T4" with no action.
    - COORD.md: the epyc8 and epyc14 alarms every 10 min.
    - HOST-WATCH.md: repeated HOST-DOWN lines.
    - HOURLY-WRITEUP, OPS-WRITEUP, CBC-RULES-1119, QC-REPIN: identical hourly lines.
    - SMELL-WATCH 3.2 MB, ORPHAN-WATCH 1.9 MB.
  - Why: R49-84 is not done. Results are buried. T4 stalled 2 h under a watcher that only printed.
  - Owner: COORD.
  - Next: post on change only; alarms to one overwritten status file.

- **R50-72 Lanes without a reachable agent.**
  - Evidence: EXTRACTED: SIGNED-DRC-SWEEP2 (RH l.303), QC-GLUE ("not a reachable agent", COORD.md l.3389), PLACE-S81-LEAF ("not reachable by name", RH l.316), ATTEND (AUTO-CLOSE.md l.608), EXPLORER-PACKS (R49-88).
  - Why: jobs of these lanes run with nobody reading them.
  - Owner: COORD.
  - Next: LIVE-LANES.tsv with an id per lane name; a successor for each of the five.

- **R50-73 Codex.**
  - Evidence: EXTRACTED BLOCKERS.tsv l.5: ORPHAN-JOBS-NO-LANE unchanged since 12-06 (two CODEX3-QCNODE containers, CODEX-X column route). l.4: a Codex HEAD arm. KV-PVPC.md l.234: kv3_pc_v1__cl23f6a148 is an "old-LEF CODEX kit". No Codex build-lane post in the bundle; only the Codex R49 review. On the useful side, QC-TILE-PG's working fix is the "Codex v7 native PG opening" (22 of 26 tiles).
  - Why: R49-86 is not done. Codex ran as reviewer only.
  - Owner: COORD; FLEET.
  - Next: keep or stop each orphan by id; move the v7 opening scripts to main under QC-TILE-PG.

- **R50-74 R49 follow-through.** My reading of the 88 items:
  - Done: 14.
  - Partly done or in progress: 38.
  - Not done: 27.
  - Not verifiable: 9.
  - Done: R49-08 (except hd_ctl), 09, 11, 17, 18, 22, 39, 45, 59 (with R50-54's exceptions), 60, 72, 75, 80 (questions put), 71.
  - Not done: R49-13, 14, 20, 23, 26, 27, 29, 32, 36, 37, 40, 44, 46, 49, 51, 58, 68, 70, 83, 84, 86, 87, and the die items 01, 04, 05, 06, 07.
  - Owner: COORD.
  - Next: carry the not-done list into the R50 dispatch.

## 3. Rates against the Dec 31 need

Left is EXTRACTED. Required = left / 20.1 days (ESTIMATE). Observed = change since R49 (3.0 h) and since R48 (15:46, 5.9 h).

| Measure | Left | Required per day | Observed | Note |
|---|---|---|---|---|
| Unit stage 1, four dies | 153 (+7 old-stack re-routes) | 7.6 (8.0) | +3 in 3 h; +8 in 5.9 h | fast records only; 78 open units DEAD |
| S81 units | 94 | 4.7 | +3 | svc/dsdv 39 and leaves 20 have no routed example |
| KV units | 57 (+6) | 2.8 (3.1) | 0 | PV 30 wait for varF7; hg example at CTS |
| QC units | 2 | 0.1 | 0 net (one in, one out) | |
| HEAD + QC signed, headline | 32 | 1.6 | 0 in 21 h | |
| HEAD + QC signed, strict | 61 | 3.0 | -13 in 3 h | six repaired units held |
| HEAD + QC signed, strict after the full sweep | about 95-100 (ESTIMATE, 32 % fail rate) | about 4.8 | | plus five signed su parents (R50-04) |
| Die stage-1 routes | 4 of 4 | 4 in 20.1 d | 0 | HEAD T3 tile route ETA 12-13 (lane ESTIMATE) |
| Die sign-off HEAD, QC | 2 of 2 | 2 in 20.1 d | 0 | no HEAD timing inputs; QC die hold fails |

Reading: unit stage 1 is ahead of its plain rate only on easy records. The sign-off rate is negative for the second review. The die rows are at zero for the fifth.

## 4. Replication outlook per die (ESTIMATE)

- **HEAD.** Units 32 of 32 at stage 1 (31 real); signed 29 counted, 22 strict.
  - Blocks the die route: 40 die pins without access (R50-01); the tile path is unproven past routing (R50-02).
  - Blocks sign-off: no SDC for the repaired types; clock-over-spot hits; no die timing inputs (R50-03).
  - Die stage 1 by Dec 31: about 30 % by the tile path. Die sign-off: under 5 %.
- **QC.** Units 193 of 195; signed 166 counted, 144 strict.
  - Tile repair replicates for PG slivers (22 of 26) and partly for class C by clipping.
  - Blocks the die route: about 1,755 unchecked tiles, class C/D (82 open), band opens not published.
  - Blocks sign-off: the six su parents, the receipt rule, the unfinished sweep.
  - Die stage 1: about 20 %. Die sign-off: under 5 %.
- **S81.** Units 380 of 474 (out of sign-off scope).
  - Columns replicate as units; none has merged (one pin, clip3 untested).
  - Leaves: one example in route. Service and DSDV: none.
  - Die plan unbound and over the width limit.
  - All 474 units: about 30 %. Die stage 1: under 10 %.
- **KV.** Units 120 of 177 (114 net).
  - PC replicates slowly. hg has 20 kits ready behind a gate. PV waits for one bind.
  - Die size undecided.
  - All 177 units: about 30 %. Die stage 1: under 10 %.

## 5. Die-size growth risk

- **S81:** q6 is 34.24 mm against the 34 mm limit, and PVG_F adds width (R50-10).
- **QC:** cbf_q00_s2 routed only at 2.09x its plan area and is now out of the count; the in-plan rebuild is the test (R50-44).
- **KV:** kv3_pv_v12e is counted at 2x plan width as "layout to be replaced" (EXPORT-GATE.md l.92). Wide arm G is 20.08 x 29.05 mm, inside the reticle.
- **HEAD:** no outline change posted. hd_tile's database size is unread (R50-17).

## Summary

- 74 problems, 16 first-class.
- Signed 401 / routed 725 published; strict signed 372 and falling. The sweep has no lane, and repaired units cannot be booked until the owner rules on the receipt basis.
- No die routed. The HEAD flat route failed a fifth time on pin access. S81 columns fail on one pin. KV is undecided. All six QC su parents fail hold at die level.
- Memory admission is bypassed by small die-class slots. epyc9, epyc13 and intel3 are 2x oversubscribed while the hub and epyc7 hold 1.3 TB free. epyc14 has about 150 GB and epyc8 about 500 GB of disk left.
- The owner answered two questions at 03:45 UTC and neither answer is in OWNER-RULES. Eleven decisions are open, two of them new (macro-obstruction markers, die-level hold).