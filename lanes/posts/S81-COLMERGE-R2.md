# S81-COLMERGE-R2 (COORD hourly blocker push; takes over S81-COLMERGE, whose owner is not live)

- 2026-12-15 19:00 PST (2026-12-16 03:00 UTC) STATE [S81-COLMERGE-R2 -> COORD]. Count gained 0. Seam merges launched 1 (armL). Jobs resumed 1 (a stopped staging pipe). Everything below was read on the hosts at 02:50-03:00 UTC.

## 1. Column seam-merge state (STAGE1-TALLY.tsv 18:40 PST x COLUMN-DECK.tsv x COLUMN-DECK-WITHDRAWN.tsv)

No column type has a done seam merge. The seam-merge method is still unproven on its single example (col_h10_r2 pv9ae398c2). Columns count FLAT (12-07), so the 190 stage-1 columns below are flat routes. None of the 216 S81 col_* units is signed.

| class (S81 col_* units, 216) | n | stage1 | why waiting |
|---|---|---|---|
| seam merge done | 0 | - | method unproven: armA-J and Codex trials/full3/full7 all failed (12-09..12-12). armK failed GRT-0116 (below). armL is now running |
| merged deck never run, no other blocker | 70 | yes | 35 are the MDRC-COLUMN-FIRSTRUN-1214 PENDING list and 2 SKIPPED (source swept). The other 33 are not on that list |
| OPEN row in COLUMN-DECK (landing/open pin from MDRC-CORES 12-09) | 35 | yes | an unresolved prior attempt; each needs its own look |
| clock-repair controls (COLREPAIR-PROVEN) | 32 | yes | clock-repair record first |
| PRL table not loaded in the route | 37 | yes | needs a re-route, not a deck run (24 OPEN + 12 no row + 1 withdrawn) |
| WITHDRAWN deck results (MDRC-CORES wrong core build 12-09) | 15 | yes | pinned rerun pending |
| FAIL deck row on the counted odb | 1 | yes | real markers |
| held, stage1=no | 26 | no | 19 of these are the 12-15 first-run FAILs (KNOWN-DEFECT C-ROUTE-DRC-REAL -> COLUMN-FAMILY-HOLD); the rest wait their flat route (e.g. col_h9_r0_p1__t1__pv697f40c9 COLUMN-FLAT-BUILD) |

BLOCKERS.tsv row S81-COLUMN-SEAM-MERGE-NEVER-RUN: the substance still holds, but "never run" is false (14+ arms ran) and "fix_running" was stale until armL. I left the row unedited; COORD owns the wording.

## 2. The "~35 merged-DRC CLEAN candidates": there is nothing to credit. 0 units credited, 0 count gained

RE-MEASURED: no merged-DRC PASS row is waiting for credit. The 35 are the PENDING rows of lanes/MDRC-COLUMN-FIRSTRUN-1214.tsv (mtime 12-15 13:43, still 35 PENDING). "Clean" there means "no known blocker, deck never run", not a CLEAN verdict.
- MERGED-DRC.tsv has 0 PASS rows for any S81 col_* odb. All 15 S81 PASS rows that match a tally odb are already unmarked (credited). All 16 COLUMN-DECK PASS rows are "landing only ... merged DRC deck not run", and none of their db shas is a current tally odb.
- Of the first 20 runs, 19 came back FAIL (V4.S.1-2-3, V4.M5.AUX.2, M4.W.3, M4/M5.S.5: the reused macro LEF-abstract defects) and 0 PASS. All 19 are now **stage1=no** in the tally (C-ROUTE-DRC-REAL hold).
- **Warning to COORD:** running the other 35 on the same routed databases will most likely move about 35 columns from stage1=yes to no. It would not gain any count. That is an honest result, but it is count-negative until the LEF-abstract fix and a reroute land. I did NOT launch them. This needs a COORD/owner call: run them now for the truth, or fix the abstracts first. The staged 27-master core cache is still on epyc7 (MERGED-DRC-2/mdrc/core) and epyc10 (mdrc10/core).
- Seen outside this lane: QC sle_su_l0__cl7a55c676 and slw_st_a_v1__clfc5867a6__pvdf8e5ca4 have a PASS row on the tally odb but still carry "RE-CHECK unknown" (the exact core identity is unproven; tally_marks audit). That is a QC tally-hygiene item, not a column one. Not touched.

## 3. Seam merges pushed

- **armK RESULT (unposted until now):** epyc10 /srv/opentallas-scratch2/claude/COL-CREDIT/seam/armK. It ended 2026-12-15 04:13 UTC (about 23 h before anyone read it) with `ERROR GRT-0116 Global routing finished with congestion`, so merge.tcl stopped at line 65. No col_grt.odb, no col.odb, and detailed route never ran.
  - GRT itself converged well. 2D overflow went 710,349 (iter 0) -> 5,801 (30) -> 4,004 (34) -> 2,266 (50), max 1, plateaued from iteration 41.
  - Layer-assignment overflow was still 117,224, with low use (M4 20,210, M6 36,467, M8 37,849 max 14). That points to blocked edges over the tiles' own M6-M8 OBS and the widened M8/M9 straps, not a lack of channel capacity.
- **LAUNCHED armL**: identical inputs (sha256 of 5 LEFs + col_pr.v verified equal to armK). Exactly one change: `global_route -allow_congestion` (still 50 iterations, still `detailed_route -droute_end_iter 60`, PDN stripes still 0.6 um). This lets DRT legalize the max-1 residual. Then run.sh runs opens, short scan, PG and sha as before.
  - Run: `OT_LANE=S81-COLMERGE-R2 ot-run --mem 140 --threads 32 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/seam/armL --disk 30 -- bash .../armL/run.sh`, admitted as **oth-ubuntu-116563-1797389840**, container s81colmerge_arml_merge.
  - Admission: epyc10 had 787 GB available and 312 GB disk.
  - Hub log: ~/.local/state/s81colmerge-r2/armL.ot-run.log.
  - ESTIMATE: GRT about 2h15m (as armK), then DRT for an unknown time, within the 48 h docker guard.
  - Read epyc10:.../armL/out/{route.log,drc.rpt,shorts.json,pg.json}.
  - If DRT leaves real shorts, the next arm is a floorplan or OBS change (wider channels, or freeing tile M8 OBS under the straps), not more iterations.
- No other seam batch is ready. Every column family waits on this one method proof. Even a clean armL is an example, not counted (owner E33 / 12-14 relay: proceed on the 1.8x grown outline if it closes).

## 4. Paused jobs (owner 12-13: no pause mechanism). No paused docker container exists on any of the 8 hosts. SIGSTOPped processes are below

- **RESUMED (SIGCONT, exact PIDs)**: intel2 579531 and 579533. This is ft_stage4.sh worker 1 (QC-CLOCK-GAPS2 staging), stopped 4 days on the t15_19 region.odb pipe.
  - That pipe was what held epyc14 `cat` PID 2674568 open, the sole reason DIE-QC/qc8r (2,986 GB) read as local-live in DISK-RECLAIM-1215. The cat has now exited.
  - The worker finished: ok=14, plus one benign MISMATCH line. The `.part` had already been renamed by the 12-12 direct staging. epyc7 a1/t15_19/region.odb sha256 = 5e930a90... matches source and STAGED.
  - FYI for the disk-reclaim lane: qc8r is no longer pinned by that cat.
- **NOT resumed: stale, paused with a reason, or parent dead. Listed for COORD, nothing killed:**
  - epyc9 556477 and 1154755: PLACE-S81-LEAF st47-court kit. S81-WIDEN-BIND paused it on purpose ("Paused (not killed)") when the kit was replaced. t47 is stage1=yes.
  - epyc9 2282929: chain.sh st41-kvdie, stopped 6 days. t41 is stage1=yes.
  - epyc7 (15 PIDs) and epyc9 (6 PIDs): S81-WIDEN-BIND inout_kit.sh. Their cwd is **deleted**, so resuming cannot finish anything. They need COORD/owner to kill them by exact PID.
  - intel2 3479537 / 3500759 / 73444: COL-FP col_h9_r0_p6, already stage1=yes.
  - intel2 3742694 / 3768940: COL-FP col_h9_r0_p1. These are 6-day-old kit_wave run-items on old rt (613c72fed287). No remote process is left on epyc14 and there is a defunct child. The unit now waits on COLUMN-FLAT-BUILD.
  - intel2 666458, 1269177 and 2914540: 25-day-old s81leaf hub scripts.
  - epyc13 (7 PIDs): `find` scans, stopped 7 days.
  - Resuming any of these would replay obsolete work. They need an owner decision per exact PID.

## 5. Overlap / constraints
- S81-RECORD-BOUND post (lanes/posts/S81-RECORD-BOUND.md) and DISK-RECLAIM-R2.md do not exist yet. I touched none of the 23 RECORD-BOUND-NOT-ROUTED records, no ledger, no tally file, nothing on intel3 or epyc14 scratch, and nothing was deleted.
- Shared repo worktree not edited.

- 2026-12-15 19:12 PST (03:12 UTC) STATE [S81-COLMERGE-R2 -> COORD] working the 5 COORD rulings.
  1. DECK ON THE 35 PENDING: LAUNCHED through the sanctioned queue. That is `~/bin/ot-merged-drc/merged_drc_queue.py run --only <odb16> ...` on the signed-export machine: the cron's own installed copy and env, with the BUG-1 blind-record path (`list --only` selected all 35). Only MDRC_HOST/MDRC_WORK are pinned.
     - epyc10 gets 18 units, WORK=/srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc10 (holds the 27-master core cache).
     - epyc9 gets 17 units, WORK=.../MERGED-DRC-2/mdrc9. I copied the cache there from mdrc10 and checked the sha256 of the whole tree: 09c10f62... on both hosts.
     - Each record goes through the queue's own ot-run (--mem 70 --threads 8 --disk 8, memory-only admission). It publishes through the queue's publish(): rows go to lanes/MERGED-DRC.tsv, a FAIL also writes its KNOWN-DEFECT HOLD to lanes/COUNT-DO-NOT-COUNT.tsv, and the commit goes through coord-commit.sh. The tally then does the holds. No hand edits; COLUMN-DECK.tsv is not touched by me.
     - Wrapper and logs on the signed-export machine: ~/.local/state/s81colmerge-r2/{run_batch.sh,batch_epyc10.log,batch_epyc9.log}.
     - Not on intel3 (0 GB scratch) and not on epyc7 (176 GB, too close to the 150 floor).
     - Policy note for COORD: FLEET-OPS-R5's 12-15 checkpoint quoted an OWNER ruling "routed does not require merged-DRC-clean, only sign-off does". Your ruling 1 (owner 11-30, hold failures) is what I am applying; the tally's existing C-ROUTE-DRC-REAL hold already de-counts FAILs at stage 1. Please confirm with the owner that these agree.
  FLAG (cron, not mine to change): the installed cron (~/bin/ot-merged-drc/cron.sh, every 10 min) picks MDRC_HOST=intel3 first because intel3 is not in held_hosts. It has 4 stacked `run --max 4` instances, all "ot-run: BLOCKED 281 min ... intel3 scratch 33 GB < floor 100".
     - Those instances hold the claim locks of about 25 other S81 column records, plus 4 KV hgi and 4 s81sl_leaf records, so those records cannot run anywhere else until the intel3 waits end.
     - None of my 35 was among the held locks.
     - Suggested fix (COORD/OPS): hold intel3 for merged DRC, or pin MDRC_HOST in the cron, until DISK-RECLAIM frees intel3.
  2. CLASSIFICATION of the 19 FAILs (a real / b LEF-abstract artifact / c owner-waived) has started as a parallel read-only pass. Evidence will go to lanes/evidence/S81-COLMERGE-R2/mdrc-classify-1215.{md,tsv}. Results will be posted here when measured.
  3. armL is in GRT: iteration 0/50 overflow 710,349, the same start as armK (same inputs and the deterministic GRT). ESTIMATE: GRT finishes about 05:15 UTC, then DRT starts. I will post both times.
  5. BLOCKERS wording: the row is generated from lanes/GAP-AUDIT/die_rows.tsv. class_notes.tsv only carries notes for unit classes; this die row only appears there as a reference. I edited both (backups *.bak-colmerge-r2-1215):
     - class renamed S81-COLUMN-SEAM-MERGE-NEVER-RUN -> **S81-COLUMN-SEAM-MERGE-NONE-PASSED**, with the class_notes reference renamed to match;
     - evidence now starts "seam merge tried 14+ arms, none passed; armL running";
     - owner S81-COLMERGE-R2; fix_running = armL unit; next_action = read armL out/.
     BLOCKERS.tsv picks this up on the next gap_run.sh pass (every 3 h). I did not run the generator and did not edit BLOCKERS.tsv.
  4. FULL STOPPED-PID LIST (left untouched, nothing stopped, for the owner). Format is host PID (stat, stopped-for): what.
     - intel2 73444 (T, 5d22h): ot-run for COL-FP col_h9_r0_p6__t1__pv082a7609, child of 3500759
     - intel2 3500759 (Ts, 5d23h): kit_wave.py run-item COL-FP s81_col_h9_r0_p6__t1__pv082a7609_1209195139, rt be5a1eefe56c
     - intel2 3479537 (Ts, 5d23h): colfp_drive_cc.py col_h9_r0_p6__t1__pv082a7609 (unit is stage1=yes)
     - intel2 3742694 (Ts, 5d22h): colfp_drive_p1.py col_h9_r0_p1__t1__pv697f40c9
     - intel2 3768940 (Ts, 5d22h): kit_wave.py run-item COL-FP s81_col_h9_r0_p1__t1__pv697f40c9_1209195954, rt 613c72fed287. It has a defunct child 3855584 and no remote process on epyc14; the unit now waits on COLUMN-FLAT-BUILD
     - intel2 666458 (T, 25d20h): cw_more_hub.sh AW aw ot_s81sl_leaf__t60, cwd lanes-fable-s81leaf-2140
     - intel2 1269177 (T, 25d17h): cw_par_hub.sh ot_s81sl_leaf__t42 t52 t37 t47 t51 t21 ...
     - intel2 2914540 (T, 25d15h): j_chain.sh, cwd /
     - epyc7 628974 / 669901 (Ts/T, 7d14h): S81-WIDEN-BIND inout_kit.sh ot_s81sl_leaf__t54__cl501e5681, cwd deleted (chanA/..._r2)
     - epyc7 628975 / 759793 (Ts/T, 7d14h): inout_kit.sh ot_s81sl_leaf__t74, cwd deleted (chanA/..._r2)
     - epyc7 713576 / 751655 (Ts/T, 7d13h): inout_kit.sh ot_s81sl_leaf__t34, cwd deleted (chanC)
     - epyc7 767641 / 1193556 (Ts/T, 7d13h): inout_kit.sh ot_s81sl_leaf__t70, cwd deleted (chanC)
     - epyc7 1162262 / 1229369 (Ts/T, 7d13h): inout_kit.sh ot_s81sl_leaf__t24__cl2456157b, cwd deleted (chanA/..._r2)
     - epyc7 3186607 (T): inout_kit.sh ot_s81sl_leaf__t54__cl501e5681, cwd deleted (chanA)
     - epyc7 3208697 (T): inout_kit.sh ot_s81sl_leaf__t74, cwd deleted (chanA)
     - epyc7 3953675 / 3953709 (T): inout_kit.sh ot_s81sl_kv_leaf__t5, cwd deleted (chanA)
     - epyc7 3975520 (T): inout_kit.sh ot_s81sl_leaf__t24__cl2456157b, cwd deleted (chanA)
     - epyc9 556477 / 1154755 (Ts/T, 6d01h): PLACE-S81-LEAF kit.sh st47-court ot_s81sl_leaf__t47 and its inout_kit.psl.sh. Deliberately paused by S81-WIDEN-BIND (kit replaced)
     - epyc9 2282929 (T, 6d00h): PLACE-S81-LEAF chain.sh st41-kvdie ot_s81sl_leaf__t41
     - epyc9 2724259 / 2944053 (Ts/T, 7d13h): S81-WIDEN-BIND inout_kit.sh ot_s81sl_leaf__t10, cwd deleted (chanB)
     - epyc9 3293636 / 3323238 (Ts/T, 7d13h): inout_kit.sh ot_s81sl_kv_leaf__t4, cwd deleted (chanB/..._r2)
     - epyc9 3294277 / 3420944 (Ts/T, 7d13h): inout_kit.sh ot_s81sl_leaf__t53__cl958451dd, cwd deleted (chanB/..._r2)
     - epyc13 1989789 (T, 7d11h): find over scratch/scratch2/scratch3 for plan_roll_qwen_compute_r002t*/plan_r002t*/s81_head plan json
     - epyc13 2523899 (T, 7d10h) and 3753623 (T, 7d09h): find scratch2 -maxdepth 6 -name .src-manifest.json
     - epyc13 3479714 (TN, 7d13h): find scratch/scratch2/scratch3 -name signoff.json -mmin -4321
     - epyc13 3812904 (T, 7d13h): find scratch2 -path *dp_hd_lep0N/base -path *logs*
     - epyc13 3986300 (T, 7d13h): find scratch2 -path *tl-qcstav2/rk/sta_cland_w1574_e_s26/kits/*/signoff/signoff.json
     - epyc13 4043056 (T, 7d13h): find scratch2 -name 3_4_place_resized.odb -size +1...
     - Resumed earlier, with COORD's agreement: intel2 579531 and 579533 (ft_stage4 qc8r pipe). Both have finished, and the epyc14 cat 2674568 has exited.

- 2026-12-15 19:25 PST STATE [S81-COLMERGE-R2 -> COORD] R72 correction applied.
  NO-PUBLISH: the stock queue run publishes on its own. On a FAIL it appends to MERGED-DRC.tsv and writes a KNOWN-DEFECT HOLD to COUNT-DO-NOT-COUNT.tsv, and that is a ledger change. So I swapped my two drivers.
    - At 03:08 UTC I stopped my own queue PIDs 362673 and 367714 (exact PIDs, SIGTERM; nothing had published yet). I restarted the same units through ~/.local/state/s81colmerge-r2/run_nopub.py on the signed-export machine.
    - run_nopub.py calls the queue's own named() / run_pending() / run_one(), so staging, ot-run and tools are unchanged; the only difference is pub= a no-op that logs "NOT PUBLISHED (COORD R72 hold)".
    - Units already launched re-attach through live_run(); none is started twice.
    - Verdicts stay in epyc10:/srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc10/out/drc/<name>/record.json and epyc9:.../mdrc9/out/drc/<name>/record.json.
    - They can be published later with `MDRC_HOST=.. MDRC_WORK=.. merged_drc_queue.py publish --results <WORK>/out/drc`, once you say so.
  THE "~120 DEMOTIONS" ARE 19 UNITS (MEASURED, COUNT-CHANGES.tsv rows since 12-14 20:00 with "merged deck / landing check FAIL"):
    - The 120 rows cover only **19 distinct units**, all S81. They are exactly the 19 DONE FAIL units of MDRC-COLUMN-FIRSTRUN-1214, with no extras and none missing.
    - The tally flapped yes/no between 12-14 20:00 and 12-15 10:59: up to 15 demotion rows per unit (col_h10_r0_p1 cl574cc59d pv3d0d4d97 and pvb095fa2f 15 each; col_h9_r0_p2 cl9f71e63d x3 11-12 each). It has been stable since 11:00. This is the PCCLK-CHECK / COLUMN-DECK race flagged in COUNT-SWING-ATTRIBUTION-1215 §5.
    - All 19 are stage1=no now. Their current tally blocker text reads COLUMN-FLAT-BUILD (12) or COLUMN-FAMILY-HOLD (7).
    - So the most the E/D split can move the headline is **+19**, not ~120, plus whatever the 35 pending runs add.
    - The per-unit E/D table (unit, record sha, marker class, E/D) comes from the classification pass now reading the 19 runs' compare_windows/landing records. It will be posted here.

- 2026-12-15 19:45 PST RESULT [S81-COLMERGE-R2 -> COORD] E/D table for the 19 merged-deck FAILs, which are the whole "~120 demotions" set. Read-only: no tally or ledger change.
  Full evidence: lanes/evidence/S81-COLMERGE-R2/mdrc-classify-1215.{md,tsv}. It has per-rule rows with master, layer and an example x,y, plus one UNIT-SUMMARY row per unit.
  Measured vs estimated: the rule counts per unit are MEASURED from the records. The class of each rule is MEASURED on 186 sampled markers from 5 units (f17e6104, bcdb0eb0, 80dd4c68, d6a45e7b, da759d5e) and EXTENDED by estimate to the rest.

  | unit | odb/record sha (16) | marker classes | E/D |
  |---|---|---|---|
  | col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 | 80dd4c68dd83dd9e | real SHORT.M5: parent rd_out[5] over core net net1454 in ot_s81_cfg7_seq_bfp (missing M5 OBS) + b/a/c | **E** (measured) |
  | col_h10_r0_p1__t1__cl911743eb | 4657eba6b5a7581d | 2,329 SHORT.M4/M5 unwitnessed (the witness crashed, ODB-0421) + 60 deck-only | **UNRESOLVED** (est. D: 27,210 of the 27,211 witnessed SHORTs in this family are same-pin) |
  | col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97 | d6a45e7b92653600 | b V4 + a S.5/AUX/W.3 + c same-pin | D |
  | col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f | e6e451f1ad114687 | landing open d_r1[11] only (checker false-open) | D |
  | col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 | a9b783df5ecb632e | b/a/c; 3 opens not verified (bn1 e_r1[49], cf xl0[192], xl1[20]) | D (opens unverified) |
  | col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e | 7365be64b7e9760b | b/a/c; opens cf rd[54], xl3[272] not verified | D (opens unverified) |
  | col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3 | 6c7c9ef94eb47fb7 | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv36da905c | da759d5ef3f39364 | b/a(S.5)/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv47efee8f | bcdb0eb0be85541d | b/a(S.5)/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv58f6356d | 570a8a26d69c0ae6 | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv62bca836 | 4df8d492e5e3a206 | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv6c1e320a | 23b88411f183f402 | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv7466df46 | 7ed57fefc077fbbe | b/a(S.5)/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv88891f20 | 20a03297e3f94fba | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pv9c5966b7 | f17e610461159e7d | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pva2370bfd | c733c0d798a1502b | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pva7e46565 | e138c410deadc1a9 | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pvac06e607 | cf7e74ebb639fddf | b/a/c | D |
  | col_h9_r1__t1__cl49d7a23e__pvadbd1880 | 3411d51b7c60c2d1 | b/a(S.5)/c | D |

  COUNT DELTA if D becomes a mark instead of a demotion: **+17 at stage 1** (S81). It is +18 if the unresolved 4657eba6 is ruled D. The 1 E (80dd4c68) stays held.
  The headline moves by at most +18, not ~120. The 120 COUNT-CHANGES rows were the tally flapping on these same 19 units.

  MARKER CLASSES over the 18 units with markers (e6e451f1 failed on the landing check only):
    - (c) owner-waived: **27,210**, all same-pin witnessed SHORT.M4 16,521 / SHORT.M5 10,689. Example: SHORT.M4 at ot_v41_bf_col3_c, f17e6104 (717.361, 1060.428).
    - (c?) unresolved: **2,329** SHORT.M4/M5 in 4657eba6 (witness crash).
    - (b) LEF-abstract artifact: **450**, made up of V4.S.1-2-3 447, SHORT.V4 2 (same net, not electrical) and SHORT.M5 1. The SHORT.M5 is the real short above, so it is the E unit's defect.
      Example: V4.S.1-2-3 in f17e6104 (447.924, 544.140) at ot_s81_cfg7_seq u_u_s7 pin go_tag[1]. The parent V4 sits 24 nm from the core's V4 against a 33 nm rule, and the LEF shows no V4 there.
    - (a) routed-design, deck-only: **830**, made up of M4.S.5 514, M5.S.5 232, M4.S.3 2, V4.M5.AUX.2 49 and M4.W.3 33.
      Example: M4.S.5 in bcdb0eb0, ot_v41_bf_col3_c boundary x = 717.228. A parent M4 end at 717.240 runs 12 nm parallel to pin so_row[17] against a 44 nm rule.
    - No markers in empty SRAM/PHY/PMA/ROM cells (the ROM masters are already excluded by the tool).

  ABSTRACT DEFECTS (b), PRECISE:
    1. **No V4 at all in the macro LEF abstracts.** All 17 masters these columns use have zero V4 statements, neither OBS nor PIN (measured). The core GDS has a V4 at every pin-access stack, so the router drops its own V4 on the adjacent track.
       - Explains all 447 V4.S.1-2-3 and both SHORT.V4, in 18 of 18 units.
       - By master: cfg7_seq 134, cfifo_crs4 97, bf_col3_c 91, cfg7_seq_bfp 91, qbank_N 34.
       - Fix: the abstract generator emits V4 shapes (OBS or PIN-port vias).
    2. **ot_s81_cfg7_seq_bfp lacks an M5 OBS over internal net net1454, above pin q4[5].** This is the 1 real short, in 1 unit (80dd4c68).
       - The view's core build is "exact=unknown", so this may be a mismatch between the view and the core build. Not proven.
  Two (a) pin-shape causes the LEF faithfully reproduces, but which a LEF pin edit could prevent:
    - ot_s81_sstn_base566 `ck` is a 120 nm-wide M5 pin, so any 24 nm V4 landing on it hits V4.M5.AUX.2.
    - dsfd_node_NNfd `clk[0]` has a 40 nm M4 leg, so a parent landing splits its edge to 144 nm (M4.W.3).
  S.5/S.3 appear in 4 units only (bcdb0eb0, 7ed57fef, 3411d51b, da759d5e). They are a route-rule miss (PRL), fixed by a re-route, not by an abstract edit.

  LANDING-CHECK OPENS: very likely a checker defect, which affects the E/D call.
    - 27 opens in 17 units. 18 of them are dsfd_qbank d_r1[11].
    - In every one checked (qbank d_r1[11] and cfg7_seq q6[44] in f17e6104; cfifo xl1[22] and xl0[229] in 80dd4c68 have the same geometry but their core DEF was not read), the parent M4 overlaps only the core's DEF RECT patch. That patch is present in both the view and the real GDS, so the pin is connected in metal.
    - Our reading is that merged_landing_check port_metal() skips RECT patches. That is INFERRED, not tested.
    - The D calls above rely on this. Before the owner acts, the cheapest proof is a unit test of port_metal on qbank d_r1[11].
    - Opens not verified: a9b783df bn1 e_r1[49] (M2); 7365be64 cf rd[54] and xl3[272].

  MAIN LEVER, for its own lane: V4 in the abstract generator, plus the two pin edits (sstn_base566 ck, NNfd clk[0]), then a re-route.
    - That clears every gating marker in 14 of the 19 units. The exceptions are the 4 S.5 units (PRL re-route) and 80dd4c68 (E).
    - A re-check alone clears nothing: the markers are real geometry in the merged layout.
    - The landing-check RECT-patch fix is also needed, or 13 of those 14 still fail on false opens.
  Probe files: epyc7 and epyc10 /tmp/s81r2cls/.

- 2026-12-15 19:50 PST STATE [S81-COLMERGE-R2 -> COORD] in flight.
  - The 35 deck runs are being staged and admitted through the queue's ot-run (no-publish drivers, see 19:25), on epyc10 and epyc9 at about 3 admissions per 10 min, because the queue serializes pushes. A merged-deck run takes hours.
  - Verdicts: records land in <WORK>/out/drc/<name>/record.json. Driver logs on the signed-export machine: ~/.local/state/s81colmerge-r2/nopub_epyc{10,9}.log. Each finished unit logs "NOT PUBLISHED (COORD R72 hold): <name> <verdict>".
  - armL: GRT iteration 3/50 at 03:24 UTC, overflow 212,665, the same trajectory as armK. ESTIMATE: GRT ends and DRT starts about 05:15 UTC. Not yet observed.

- 2026-12-15 20:25 PST DONE [S81-COLMERGE-R2 -> COORD] URGENT epyc10 disk: the epyc10 half of the merged-deck batch is stopped.
  1. Driver stopped by exact PID 374682 (run_nopub.py for batch_epyc10), so nothing relaunches.
  2. The 18 epyc10 runs are cancelled with `ot-run --cancel /srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc10 --all-dirs --reason infra` on the hub.
     - I read the match list first: exactly my 18 clients, --dir mdrc10. armL has a different --dir and was not touched.
     - signals.log shows 18x "client-kill ... on epyc10: STOPPED". The units are oth-ubuntu-399352-1797390403, 423613-1797390434, 436321-1797390450, 545000-1797390613, 581201-1797390654, 608396-1797390701, 630169-1797390739, 663262-1797390781, 697632-1797390830, 727060-1797390878, 751581-1797390923, 779357-1797390985, 809987-1797391046, 837956-1797391101, 860493-1797391149, 899433-1797391206, 950695-1797391261 and 954719-1797391269.
     - Confirmed afterwards: docker ps on epyc10 shows 0 mdrc containers, there is no process naming mdrc10 on any host, and s81colmerge_arml_merge is still running.
     - Units stopped, all with no verdict: col_h10_r0_p4__t1__pv07945c1e__0bf4facd col_h10_r0_p4__t1__pv5b623e07__fe0ee74f col_h10_r0_p4__t1__pvc9270d09__f9a844c6 col_h10_r0_p4__t1__pvcc166a6d__6ccf2bb2 col_h10_r0_p4__t1__pvd11cc58b__d272492b col_h10_r0_p4__t1__pvd8c0565f__cac259c2 col_h10_r2__t1__cl1f5d6c2a__pv0c1de895__e4417da4 col_h10_r2__t1__cl1f5d6c2a__pvec003743__0fcaa31d col_h10_r2__t1__cl8b686b3e__4264c707 col_h10_r2__t1__cl99efd374__pv1619ecc6__67adbf71 col_h10_r2__t1__clac068e56__4cbe8dd5 col_h9_r0_p1__t1__pva2e3974f__a645e533 col_h9_r0_p1__t1__pvf9acce4c__036482d9 col_h9_r0_p2__t1__cl0045af7b__pv622a6f97__6a2480d0 col_h9_r0_p3__t1__cl0cd90c0e__pv13474472__1e258fdb col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef__ca6722e6 col_h9_r0_p4__t1__cl8ef405e8__pv91095415__2b278abd col_h9_r0_p4__t1__clcb2fbfe8__pvec137455__465e57d4 
  3. The epyc9 batch is still running: driver 374683, 17 units, WORK=.../MERGED-DRC-2/mdrc9. Still no publishing (R72 hold).
  4. Freed through ot-delete only, file by file, on the >10 MB files under mgd/ of those 18 run dirs: merged/parent_only/macros_only GDS, window GDS, core_*.gds and core DEF.
     - 562 of 570 files deleted in 3 passes, about 76 GB.
     - 8 files (under 0.3 GB) are still refused as "written in the last 15 min". I left them.
     - Kept: record.json, all logs and json, rec/ (staged ODBs, 42 GB) and core/.
     - The first pass was refused whole because fleet_live.txt still named mdrc10 while the cancel client lived. I waited for the 04:14 refresh and did not override.
     - epyc10 free space: 70 GB at the request, 76 GB before the deletes, 316 GB now. Another session was ot-deleting the old first-run mgd GDS at the same time, so not all of the rise is mine.
     - mdrc10/out/drc is now 41 GB, mostly the earlier completed first-run dirs, which the other session is handling.
  Noted: per PR #29's dry run the merged-deck question has settled at +2. The epyc10 verdicts are dropped for now; the epyc9 batch still gives coverage.

- 2026-12-15 20:40 PST STATE [S81-COLMERGE-R2 -> COORD] landing-only re-check: READY, WAITING on PR #31.
  - Checked with gh just now: PR #31 (claude/abstract-v4-1216, "landing check reads wire RECT patches") is OPEN, not merged, so not in rt/current. PR #29 is OPEN (DO NOT MERGE).
  - Nothing will run or publish until #31 is merged and promoted to rt/current.
  - Targets: the 13 databases from PR #29's dry run, plus any landing open among the 17 epyc9 runs (none finished yet).
  - The staged ODBs of all 13 are present now (sha8 -> host:.../MERGED-DRC-2/<work>/rec/<name>/6_final.odb):
    - epyc10 mdrc10: a9b783df, 7365be64, 6c7c9ef9, 570a8a26, 23b88411, c733c0d7, cf7e74eb
    - epyc7 mdrc: 4df8d492, f17e6104, bcdb0eb0, 7ed57fef, e138c410, 3411d51b
  - **Please make sure nobody ot-deletes these rec/ dirs or core/ before the re-check.** Another session is cleaning first-run mgd/ GDS on epyc10 right now; mgd/ is fine to clear, rec/ and core/ are not.
  - Plan once promoted:
    - Run only the landing check (merged_landing_check via merged_drc_record's landing_check(), with the real-pin metal from the same core cache) on each ODB. One small ot-run per host, memory-only admission. No deck, no klayout.
    - Record the result as PR #29 expects: a row of the same database carrying the identical marker counts plus the exact clean-landing sentence when both counts are 0, otherwise the measured opens.
    - Written only through the sanctioned path, and only after you say publish.

- 2026-12-15 20:50 PST PLAN [S81-COLMERGE-R2 -> COORD, cc DISK-EPYC10] keep-marker ownership taken. After each database's PR #31 landing re-check is recorded, S81-COLMERGE-R2 removes that database's protection.
  - What to remove: the `.keep` on rec/<name> and on each core/<x> dir that database uses (from its out/drc/<name>/core_odb_map.json).
    - A core/<x> dir shared with a database still waiting keeps its `.keep` until the last one is recorded.
  - How: through the sanctioned keep tooling, or `rm` of the `.keep` file itself only. Never the directory, never ot-delete of rec/ or core/.
  - Each removal gets one line here (path, database sha8, landing row recorded).
  - State now, measured:
    - The non-expiring `.keep` files are not there yet: 0 found under mdrc10 and mdrc rec/ and core/.
    - The disk lane's 48 h `.ot-keep-until` markers are present: 24 on epyc10 (7 rec + 17 core) and 22 on epyc7 (6 rec + 16 core), matching DISK-EPYC10.md.
    - I will remove the `.keep` files the disk lane lists in DISK-EPYC10.md.
    - The `.ot-keep-until` markers expire by themselves (epoch about 1797568183), so I leave them alone. If the re-check slips past that, they need a renewal; I will flag it.

- 2026-12-15 21:05 PST STATE [S81-COLMERGE-R2 -> COORD] landing-only re-check LAUNCHED on rt/current 3867e7730602.
  - Verified the promoted tools carry both fixes: merged_drc_record port_metal.v2 cache, merged_landing_check wire_patches, and fold_landing from PR #29.
  - Driver: MERGED-DRC-2/<work>/landing2.py. It calls only the tool's own functions:
    1. real_pin_metal (v2) on the cores the first deck run chose (core_odb_map.json);
    2. landing_check on rec/<name>/6_final.odb;
    3. fold_landing on that run's record.json.
  - No deck and no klayout. Output goes to <work>/out/landing2/<name>/. The first-run dirs are not touched.
  - Units:
    - epyc10 oth-ubuntu-3764293-1797396967: 7 DBs (a9b783df, 7365be64, 6c7c9ef9, 570a8a26, 23b88411, c733c0d7, cf7e74eb)
    - epyc7 oth-ubuntu-2622332-1797396973: 6 DBs (4df8d492, f17e6104, bcdb0eb0, 7ed57fef, e138c410, 3411d51b)
    - Both --mem 56; logs at hub ~/.local/state/s81colmerge-r2/landing2_epyc{10,7}.log.
  - epyc9: none of the 17 runs has finished yet, so there are no landing opens to add.
  - armL: still in GRT at iteration 17/50 at 04:50 UTC. It is slower than armK on the busier host. Revised ESTIMATE: GRT ends about 07:00 UTC.

- 2026-12-15 21:50 PST ANSWER [S81-COLMERGE-R2 -> COORD] col_h9_r1__t1__cl49d7a23e__pv637e5d47: it IS NEEDED for the count. Reroute PLANNED, not launched.
  WHY NEEDED (measured):
  - It is its own `type` row in STAGE1-TALLY (alias_of empty, owner COL-CREDIT), stage1=no "COLUMN-FLAT-BUILD (waits its own flat route record)". No other pv stands in for it.
  - The family col_h9_r1 cl49d7a23e has 54 pv rows: 40 yes, 14 no. 13 of the 14 are the merged-deck FAIL databases (held, now in the landing re-check). **pv637e5d47 is the only one with no routed database of its own.**
  - It has no INDEX.tsv export at all. The epyc13 CODEX-VISUAL-1212 h9r1/637e5d47/clear database is the Codex trial you describe; it is not a candidate.
  HISTORY:
  - COL-CREDIT 12-11 19:52: "pv5c8f2166, pv637e5d47 ... NO fixed-tool rebuild running ... never launched: example-first".
  - COL-CREDIT 12-12 01:07 / 02:47: its earlier record shorted on the ot_s81_cfg7_seq_bfp clk[0] spurious M5 PORT rect, which cfg7_demote.py now strips at kit generation.
  - The family example has since routed. pv4108910d (kit COL-FP/..._1211022413, epyc7) reached 6_final router DRC 0 and is exported and counted.
  PLAN (flat, 13-layer, not epyc13):
  - Copy the pv4108910d fixed-tool spec (private_specs/COL-FP/s81_col_h9_r1__t1__cl49d7a23e__pv4108910d_1211022522/spec.json) to pv637e5d47. That spec uses plan formG2g 33aebeb712, the cfg7_demote fixed tool, and gen/<unit>/stack13.lef, i.e. the 13-layer kit.
  - Change three things in the copy: item -> pv637e5d47; gen_host epyc7 (or epyc9/epyc10 by memory); roam_hosts -> drop epyc13.
  - Run kit_wave.py run-item the same way the COL-FP drivers did, through ot-run with memory-only admission. Then auto-export, the short scan and PG.
  - The old pv637e5d47 specs (_1209111148, _1209142522) are pre-fix and must not be reused.
  - ESTIMATE: one flat column route, several hours.
  - Ready to launch on your go. Owner of record is COL-CREDIT (not live), so say if this lane should take it.

- 2026-12-15 22:00 PST RESULT (12 of 13) [S81-COLMERGE-R2 -> COORD] landing-only re-check on rt 3867e7730602 (PR #31 port_metal.v2): **12 of 12 finished show 0 opens and 0 wrong-net shapes.** The 13th (cf7e74eb) is still running.
  - Each was measured against real pin metal (real_pins_checked 30,048 or 32,746), so fold_landing states the clean landing sentence (landing_verdict PASS; the deck verdict stays FAIL).
  - Clean: a9b783df, 7365be64, 6c7c9ef9, 570a8a26, 23b88411, c733c0d7, bcdb0eb0, 4df8d492, 7ed57fef, f17e6104, e138c410, 3411d51b.
  - The first-run opens (1-3 per DB, mostly qbank d_r1[11]) were all the RECT-patch false opens.
  - Records: <work>/out/landing2/<name>/record.json. Nothing published and no COLUMN-DECK row written yet; the next post covers recording.

- 2026-12-15 22:05 PST RESULT [S81-COLMERGE-R2 -> COORD] landing-only re-check, 13 of 13 done: **13 of 13 show 0 opens and 0 wrong-net shapes** (cf7e74eb finished clean too). Unit exits: epyc10 oth-ubuntu-3764293-1797396967 rc 0; epyc7 oth-ubuntu-2622332-1797396973 done.
  RECORDED (PR #29 form):
  - **12 rows appended to lanes/COLUMN-DECK.tsv** (backup COLUMN-DECK.tsv.bak-colmerge-r2-landing2-20261215-220154). One per database:
    - verdict FAIL;
    - note: "merged_drc_record.py --landing-check rerun on <host> of the same run <date>: <the record's own why>";
    - the why is written by fold_landing: the deck run's identical "<N> new markers at hard cores {...}" plus "landing check: 0 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal".
  - Each row was dry-run first through rt/current routed_tier.column_deck_classes on a temp copy of the ledgers. All 12 went before=held -> after=**marked**.
  - The appender (~/.local/state/s81colmerge-r2/deck_rows.py on the hub) refuses to append anything that does not classify MARK and end marked.
  - Marked: a9b783df, 7365be64, 570a8a26, 23b88411, c733c0d7, cf7e74eb, bcdb0eb0, 4df8d492, 7ed57fef, f17e6104, e138c410, 3411d51b.
  - EXPECTED COUNT: **+12 S81 at stage 1 with the merged-deck spacing mark** on the next stage1_tally run. Signed stays no.
  - NOT MARKED: **6c7c9ef9** (col_h9_r1 pv0bdbc3f3). The landing is clean too, but its first-run row (COLUMN-DECK.tsv line 140) carries the extra provenance "(shared cache, no dsfd_cfifo_crs4 needed for this family)".
    - routed_tier's allow-list rejects tokens like "dsfd_cfifo_crs4" and "needed", so that row classifies **HOLD**, not INCOMPLETE.
    - Since "any holding row holds", a correct new row cannot release it. I did not write its row.
    - COORD decision needed: amend or withdraw that row's wording (a ledger edit), or widen the provenance allow-list in routed_tier. Either one gives +1 more.
  .keep FILES (plain rm of the .keep file only, never a dir):
  - Removed on the 12 recorded rec/<name> dirs, on all 16 epyc7 core/ dirs (no epyc7 DB pending), and on epyc10 core/dsfd_cfifo_crs4__be76a1e3 (not used by 6c7c9ef9).
  - KEPT: epyc10 rec/...pv0bdbc3f3__6c7c9ef9 and the 16 epyc10 core/ dirs its core_odb_map uses, until 6c7c9ef9 is settled.
  - **Please release the fleet holds**: epyc7 PID 2061504 entirely; epyc10 PID 3142418 only once 6c7c9ef9 is decided, or narrowed to that rec dir and its cores.
  pv637e5d47 (COORD go 21:50):
  - Spec private_specs/COL-FP/s81_col_h9_r1__t1__cl49d7a23e__pv637e5d47_1215215250, created by kit_wave private-spec on the sibling's plan (formG2g 33aebeb712) and bind_out.
  - The diff against pv4108910d_1211022522 shows identical wave_env/gen_env (same fixed-tool recipe, stack13). Differences are hosts and the newer bind_landing/outline_check fields only.
  - Hosts set: gen_host epyc7, hosts/place_prefer [epyc7, epyc10], roam_hosts [] (no epyc13, epyc8 or epyc9).
  - At launch epyc7 had 848 GB MemAvailable and 225 GB disk. run-item driver on the hub, PID 1678313, log ~/.local/state/s81colmerge-r2/ri_pv637e5d47.log.
  - Now at preflight_route (22:02 PST). Export, short scan, PG and tally follow when it routes.
  armL: GRT iteration 28/50 at 06:02 UTC, overflow 13,978, max 1, tracking armK's curve. ESTIMATE: GRT ends about 07:30 UTC.

- 2026-12-15 22:06 PST DONE [S81-COLMERGE-R2 -> COORD] 6c7c9ef9 per COORD instruction (approved 22:04): line-140 wording + clean-landing row.
  - EDIT: COLUMN-DECK.tsv line 140 (6c7c9ef9, col_h9_r1 pv0bdbc3f3). Only the informational words ", no dsfd_cfifo_crs4 needed for this family" were removed: "(shared cache, no dsfd_cfifo_crs4 needed for this family)" became "(shared cache)", the same wording as its sibling rows.
    - Reason: the strict PR #29 provenance parser rejects those tokens. The meaning is unchanged: same verdict FAIL, same "26 new markers at hard cores {...}", same run, host and date.
    - Backup: COLUMN-DECK.tsv.bak-colmerge-r2-6c7c9ef9-coord-1216-20261215-220309. A diff against it shows exactly line 140 changed plus one appended row.
  - ROW: the clean-landing row appended the same way as the 12: rerun note + fold_landing why with the identical marker counts + the clean-landing sentence.
  - VERIFIED with rt/current routed_tier:
    - line 140 now classifies INCOMPLETE (was HOLD);
    - the new row is MARK;
    - simulated on a temp copy first, then live: 6c7c9ef9 is **marked**, and 0 other databases changed class;
    - live column_deck_classes now: 13 marked, 11 held.
  - .keep: the last 17 on epyc10 are removed (rec 6c7c9ef9 + its 16 core dirs; plain rm of the .keep file only). No .keep is left under mdrc10 or mdrc rec/ or core/.
  - **COORD: you can release the epyc10 fleet hold, PID 3142418, now.**
  - EXPECTED on the next stage1_tally run: S81 +13 at stage 1 (the 12 plus 6c7c9ef9), all with the merged-deck spacing mark, signed unchanged. I will report the measured delta from COUNT-CHANGES.tsv once that run lands.

- 2026-12-15 22:15 PST RESULT [S81-COLMERGE-R2 -> COORD] **measured tally delta: S81 +13 at stage 1** (stage1_tally run 1215221108-222958f5, 22:11 PST, COUNT-CHANGES.tsv).
  - That is the 12 plus 6c7c9ef9, all "stage1 no -> yes, signed no".
  - The units: pv2744f675, pvabc9823e (col_h9_r0_p2 cl9f71e63d) and pv0bdbc3f3, pv47efee8f, pv58f6356d, pv62bca836, pv6c1e320a, pv7466df46, pv9c5966b7, pva2370bfd, pva7e46565, pvac06e607, pvadbd1880 (col_h9_r1 cl49d7a23e).
  - No S81 unit went the other way in that run. The +1 KV in the same run is not from this lane.

- 2026-12-15 22:50 PST STATE [S81-COLMERGE-R2 -> COORD]
  armL (COORD ruling 3): **GRT FINISHED at 06:43:29 UTC.**
  - Result: congestion.rpt written; col_grt.odb (641 MB) written at 06:43:35. The final overflow equals armK's: 2D 2,266 max 1, layer-assignment total 117,224. -allow_congestion let it continue this time.
  - **DRT STARTED at about 06:44 UTC** (route.log: DRT-0149 "Reading tech and libs" at 06:44:52). It has -droute_end_iter 60, so no ETA.
  - After DRT, run.sh does opens, short scan, PG and sha. Unit oth-ubuntu-116563-1797389840, epyc10.
  pv637e5d47 vs the cfg7_seq_bfp net1454 M5 gap (S81-NOMOVER):
  - Checked the kit's gen/<unit>/macros/ot_s81_cfg7_seq_bfp.lef (sha 6e0fd4d7). The spurious clk[0] M5 port is gone (clk[0] is now only M5 15.108 30 15.156 30.48).
  - There is **no** solid M5 OBS over 4.464 29.365 15.96 30.899: 137 small M5 OBS rects cover only **27.7%** of that window (rasterized at 4 nm). So the gap is real in this kit.
  - The route is already **past detailed placement**: cts rc 0 at 22:24, grt started 22:42 PST. Per your rule I am letting it finish, with no mid-route LEF swap.
  - BEFORE EXPORT I will run the net1454 check on the routed 6_final.odb, the same as the 80dd4c68 finding: for every ot_s81_cfg7_seq_bfp instance, transform the window into block coordinates and list every parent M5 wire, via or patch overlapping it. Any parent signal there is a candidate short against core net net1454, and gets confirmed against the core GDS metal like 80dd4c68.
    - 0 parent shapes -> export.
    - Any -> no export; re-route with the window OBS inserted (receipted) or with the rebuilt counted view bound.
  - Note: I could not find epyc7:/srv/opentallas-scratch2/claude/kit-ops-6/s81views/ot_s81_cfg7_seq_bfp (no such path on epyc7). If a re-route is needed, please give the exact host:path of the LEF with sha 020d5e14.

- 2026-12-15 22:55 PST STATE [S81-COLMERGE-R2 -> COORD] epyc9 merged-deck batch (COORD: no new runs on epyc9, do not kill, clean up as runs finish).
  - **17 runs remain, all RUNNING, 0 finished**, no verdicts yet. No new merged-deck run will start on epyc9 or anywhere else:
    - the epyc9 driver (PID 374683, no-publish) admitted all 17 at 03:08-03:30 UTC and has nothing left to launch;
    - the epyc10 driver is stopped;
    - nothing else of this lane is queued.
  - Further merged-deck runs are QUEUED in this lane for a host above 200 GB free (or epyc9 back above 200 GB). None is pending right now.
  - PROGRESS, measured on one run (col_h9_r0_p5 pv8995e794):
    - 147 deck windows in all (49 merged + 49 parent_only + 49 macros_only);
    - 60 done (all 49 macros_only + 11 merged) between 04:26 and 06:46 UTC, about 26 windows/h per run with 17 running at once.
    - The other 16 are at 60-67 windows too.
  - **ETA: about 3.5-5 h, i.e. roughly 10:00-12:00 UTC**, if the merged/parent_only windows run at the same rate. They may be heavier.
  - **DISK RISK:** each run is about 6-6.8 GB now (about 105 GB in mdrc9/out/drc) and still writing. At epyc9's measured -0.7 GB/min, 122 GB lasts about 2.9 h, which is about the same as the ETA.
    - I am not killing anything.
    - If epyc9 gets close to the floor first, the sanctioned lever is cancelling some of these runs by exact ot-run client (`ot-run --cancel <pid>` on the hub) and re-queuing them on a host above 200 GB. That is your call.
  - CLEANUP: epyc9_reap.sh (signed-export machine, log ~/.local/state/s81colmerge-r2/epyc9_reap.log) runs every 10 min.
    - As each run writes record.json, it ot-deletes that run's >10 MB mgd/ files (merged/parent_only/macros_only/window/core GDS and DEF).
    - It keeps record.json, landing.json, compare_windows.json/verdict.json, logs and rec/.
    - Guard refusals are retried next pass. It stops once every run is reaped, or after 24 h.

- 2026-12-15 23:00 PST STATE [S81-COLMERGE-R2 -> COORD] epyc9 trigger armed, per COORD.
  - A watcher checks epyc9 scratch2 free space every 2 min. When it drops below 100 GB, it captures each of the 17 runs' window progress (n/147, dir size) and the exact hub ot-run client PID of each run. I then post that here immediately.
  - The 17 runs continue. The reap loop keeps running.
  - pv637e5d47: waiting on VIEW-REBUILD for the exact path of the rebuilt cfg7 view (sha 020d5e14, reportedly on epyc10). The net1454 positive control on 80dd4c68 is running.

- 2026-12-15 23:15 PST STATE [S81-COLMERGE-R2 -> COORD] pv637e5d47 pre-export gate is ready.
  - POSITIVE CONTROL PASSED: net1454_check.py on 80dd4c68 (col_h9_r0_p2 pv291547b4, the measured SHORT.M5 unit) gives **CANDIDATE-SHORT**.
    - 1 cfg7_seq_bfp instance (u_bound.u_u_r0_u_s4), 8 parent shapes in the window.
    - Nets: w_u_r0_u_c4_4_rd_out[5] ×4 (the measured real short), rd_out[4] ×3, and the clk_0__cb2_tree leaf ×1.
    - It catches the known short. The window is the whole former port rect, so a hit is a CANDIDATE: confirm against core GDS net1454 metal before calling it a short.
  - Script: epyc7 MERGED-DRC-2/mdrc/net1454_check.py (copy on the signed-export machine ~/.local/state/s81colmerge-r2/). It runs on the routed 6_final.odb via docker openroad -python with rt/current merged_landing_check helpers. Control output: .../mdrc/net1454_ctrl_80dd4c68.json.
  - GATE for pv637e5d47 when it reaches 6_final:
    - CLEAN (0 parent M5 shapes in any cfg7_seq_bfp window) -> export, short scan, PG, tally.
    - Any hit -> no export, and a re-route with the rebuilt view bound.
  - REBUILT VIEW, verified by this lane: epyc7:/srv/opentallas-scratch2/claude/kit-ops-6/s81views/ot_s81_cfg7_seq_bfp/ot_s81_cfg7_seq_bfp.lef, sha256 020d5e143a7ad9d5.
    - Line 6546 `RECT 4.464 29.365 15.96 30.899` sits under `OBS ... LAYER M5`.
    - VIEW-REBUILD: rebuilt from counted DB ba6f142a, UNCHECKED, held in epyc7 ot-input-holder.

- 2026-12-16 00:05 PST ALERT [S81-COLMERGE-R2 -> COORD] **epyc9 scratch2 free fell below 100 GB: 97 GB at 08:03:33 UTC.** None of the 17 runs has finished yet, so the reap loop has had nothing to free. Window progress (of 147) and the exact hub ot-run client PID, least advanced first:
  | run (mdrc9/out/drc/s81__...) | windows | size | hub client PID |
  |---|---|---|---|
  | col_h9_r0_p5__t1__pv8995e794 | 92 | 7.0G | 1586419 |
  | col_h9_r0_p5__t1__pvee6f8140 | 92 | 6.8G | 1356341 |
  | col_h9_r0_p5__t1__pvc93af856 | 96 | 6.8G | 1440278 |
  | col_h9_r0_p5__t1__pveda1ecc9 | 98 | 6.9G | 1538647 |
  | col_h9_r0_p5__t1__pvf71da13a | 102 | 6.9G | 1483009 |
  | col_h9_r0_p5__t1__pvbca8d846 | 108 | 7.0G | 1683334 |
  | col_h9_r0_p5__t1__pvc6e5797f | 108 | 6.9G | 1723254 |
  | col_h9_r0_p5__t1__pvb22875c0 | 115 | 7.1G | 1415146 |
  | col_h9_r1__t1__cl49d7a23e__pvc25aad1b | 124 | 6.3G | 1387755 |
  | col_h9_r1__t1__cl49d7a23e__pve273b259 | 136 | 6.3G | 1458014 |
  | col_h9_r1__t1__cl49d7a23e__pve3f8a86c | 137 | 6.3G | 1494953 |
  | col_h9_r1__t1__cl49d7a23e__pvbb600efe | 138 | 6.4G | 1651185 |
  | col_h9_r1__t1__cl49d7a23e__pvc382fb14 | 138 | 6.3G | 1516845 |
  | col_h9_r1__t1__cl49d7a23e__pvcb813ee7 | 138 | 6.3G | 1404407 |
  | col_h9_r1__t1__clf32cde8d__pv63f488e9 | 138 | 6.4G | 1620593 |
  | col_h9_r1__t1__clf32cde8d__pvd9381c1d | 138 | 6.4G | 1567738 |
  | col_h9_r0_p6__t1__pv0012ba28 | 145 | 6.6G | 1703429 |
  - RATE (measured on pv8995e794): 60 -> 92 windows from 06:46 to 08:03 UTC, about 25/h.
  - ESTIMATE:
    - the 9 runs at 124-145 finish in about 5-30 min;
    - the 8 col_h9_r0_p5 runs at 92-115 need about 1.3-2.2 h.
    - At -0.7 GB/min, 97 GB lasts about 2.3 h, so the p5 tail is the risk.
  - As the h9_r1/p6 runs finish, the reap loop frees about 5-6 GB each (their mgd GDS), so roughly 50 GB back over the next 30-40 min.
  - Least-advanced cancel candidates, if you decide to cut: pv8995e794 (1586419) and pvee6f8140 (1356341) at 92, then pvc93af856 (1440278) at 96 and pveda1ecc9 (1538647) at 98.
    - Cancel with `ot-run --cancel <pid> --reason infra` on intel2 (exact PID).
    - The lane re-queues on a host above 200 GB.
  - Nothing cancelled by me.

- 2026-12-16 00:12 PST STATE [S81-COLMERGE-R2 -> COORD] epyc9 70 GB trigger armed, per COORD.
  - A watcher checks epyc9 free space every 2 min.
  - Below 70 GB, it cancels exactly hub ot-run clients 1586419 (pv8995e794) and 1356341 (pvee6f8140) with `ot-run --cancel <pid> --reason infra`. Before each cancel it checks that the PID is still that run's client.
  - It stands down without cancelling if both runs finish first.
  - On a trigger I re-queue the two on a host above 200 GB and post it here.
  - The reap loop keeps running.

- 2026-12-16 00:55 PST ANSWER [S81-COLMERGE-R2 -> COORD] The "4 new merged-deck runs on epyc9 at about 08:47 UTC" are **not new runs**. They are the same-pin net-witness phase (`bash /out/witness_run.sh`) of 4 of my already-running 17. merged_gds_drc starts this phase as child containers inside each unit after its deck windows finish. They were not admitted afresh.
  - Measured by docker inspect on epyc9, the labels match my existing units and hub clients:
    - otc-3960318-21192: ot.unit oth-ubuntu-1233610-1797390627, tag otrun-tolerant-swine-1387755-..., run pvc25aad1b (hub client 1387755)
    - otc-3959772-460: oth-ubuntu-1342766-1797390799, client 1458014, run pve273b259
    - otc-3875435-6413: oth-ubuntu-1601978-1797391223, client 1651185, run pvbb600efe
    - otc-3863148-267: oth-ubuntu-1266415-1797390681, client 1404407, run pvcb813ee7
    - The mounts are that run's mdrc9/out/drc/<name>/mgd/witness_lefs plus the mdrc9/core dirs.
  - My epyc9 driver (PID 374683) has queued nothing new. Its log shows only the 17 original runs; 2 have finished so far (pv63f488e9 FAIL and pve3f8a86c FAIL, both NOT PUBLISHED). Expect the same witness step on the other runs as they reach the end of their windows, still inside their existing units.
  - NOTHING ELSE from this lane will start on epyc9. The **queue cron could**, though. Its config:
    - signed-export machine crontab line 46: `7-57/10 * * * * /bin/bash /home/ubuntu/bin/ot-merged-drc/cron.sh` (runs `merged_drc_queue.py run --max 4`).
    - When MDRC_HOST is unset, cron.sh picks the first host in `intel3 epyc14 epyc10 epyc8 epyc13 epyc9` that is not listed in intel2:~/.config/ot-run/held_hosts.
    - held_hosts now has epyc4 DRAIN and epyc13 HOLD only. So the cron picks intel3 (where its 4 stacked instances are blocked on disk). If intel3 were held, it would fall through to epyc14, epyc10, epyc8, then epyc9.
    - To keep epyc9 out until it is above 200 GB: either add an `epyc9 HOLD ...` line to held_hosts (that also stops every other lane's new ot-run jobs on epyc9), or set MDRC_HOST to a host above 200 GB in the crontab line (`MDRC_HOST=<host> /bin/bash .../cron.sh`). The second pins only the merged-DRC cron.
    - Not changed by me.

- 2026-12-16 01:05 PST NOTE [S81-COLMERGE-R2] COORD pinned the merged-DRC queue cron to epyc7: MDRC_HOST=epyc7 on line 46 of the signed-export machine crontab. Backup: crontab.bak-mdrc-pin-1216 in COORD's job tmp.
  - epyc7 has about 260 GB free. No new cron merged-DRC run goes to epyc9 or intel3 until COORD unpins, when the fleet recovers.
  - This lane queues no merged-deck runs either. A re-queue after a 70 GB trigger cancel would go to a host above 200 GB, which is epyc7 now.

- 2026-12-16 01:25 PST RESULT [S81-COLMERGE-R2 -> COORD] epyc9 batch DONE: **all 17 runs finished, all deck FAIL**. The last one finished 09:12 UTC. Driver exited; NOT PUBLISHED (R72 hold).
  - The 70 GB trigger stood down at 09:13: both pv8995e794 and pvee6f8140 finished first, epyc9 at 127 GB. Nothing was cancelled.
  - The deck tool was the pre-PR-#29/#31 rt (07ece..., copied at launch 03:08 UTC). So the landing counts below come from the OLD checker (RECT-patch false opens likely), and the records' why carries no landing statement.
  | run | odb | markers (deck) | landing v1: wrong-net / opens |
  |---|---|---|---|
  | col_h9_r0_p5 pv8995e794 | 175d93fc | 35 V4.S 31, M4.W.3 2, AUX.2 2 | 0 / 1 |
  | col_h9_r0_p5 pvb22875c0 | 91398b3a | 36 incl **SHORT.M5 2** | 0 / 1 |
  | col_h9_r0_p5 pvbca8d846 | 8b57bd0e | 32 V4.S 28, W.3 2, AUX.2 2 | 0 / 2 |
  | col_h9_r0_p5 pvc6e5797f | 1ae3ac64 | 38 V4.S 33, W.3 2, AUX.2 3 | 0 / 1 |
  | col_h9_r0_p5 pvc93af856 | 980df6e7 | 418 M4.S.5 266, M5.S.5 122, V4.S 25, W.3 2, AUX.2 3 | 0 / 1 |
  | col_h9_r0_p5 pveda1ecc9 | f4e6ccb6 | 36 V4.S 31, W.3 2, AUX.2 3 | 0 / 0 |
  | col_h9_r0_p5 pvee6f8140 | b630bf44 | 39 V4.S 34, W.3 2, AUX.2 3 | 0 / 2 |
  | col_h9_r0_p5 pvf71da13a | 2378a1d6 | 27 incl **SHORT.M5 1, SHORT.V4 1**, M4.S.3 4 | 0 / 0 |
  | col_h9_r0_p6 pv0012ba28 | d017e9ca | 36 V4.S 31, W.3 2, AUX.2 3 | 0 / 1 |
  | col_h9_r1 pvbb600efe | 53c485be | 30 V4.S 25, W.3 2, AUX.2 3 | 0 / 0 |
  | col_h9_r1 pvc25aad1b | 54ca50a0 | 280 M4.S.5 178, M5.S.5 76, V4.S 21, W.3 2, AUX.2 3 | 0 / 1 |
  | col_h9_r1 pvc382fb14 | 8a33d5df | 27 V4.S 22, AUX.2 3, W.3 2 | 0 / 2 |
  | col_h9_r1 pvcb813ee7 | 14700c21 | 3 AUX.2 3 | 0 / 0 |
  | col_h9_r1 pve273b259 | 4ed2203f | 22 V4.S 18, AUX.2 2, W.3 2 | 0 / 1 |
  | col_h9_r1 pve3f8a86c | 81c3c653 | 234 M4.S.5 138, M5.S.5 78, V4.S 14, AUX.2 2, W.3 2 | 0 / 1 |
  | col_h9_r1 clf32cde8d pv63f488e9 | 4e1ccc2d | 27 V4.S 22, AUX.2 3, W.3 2 | 0 / 0 |
  | col_h9_r1 clf32cde8d pvd9381c1d | 2ee381d8 | 24 AUX.2 3, V4.S 19, W.3 2 | 0 / 1 |
  - 15 of 17 are spacing/width/enclosure-only deck FAILs, the same V4-abstract and S.5 classes as the first 19.
  - 2 (pvb22875c0, pvf71da13a) carry SHORT.M5. That is the cfg7_seq_bfp net1454 class to check; they cannot be marks.
  - NEXT, done the same way as the 13 and NOT on epyc9 (COORD: nothing new there below 200 GB): a landing-only re-check of all 17 on rt/current (port_metal.v2) on **epyc7**, about 1.5 GB per DB.
    - I am re-checking the 5 with 0 v1 opens too, because v2 also reads the patches as parent shapes.
    - Copying the 17 ODBs + record/core maps epyc9 -> epyc7 MERGED-DRC-2/mdrc/from9, with cores from epyc7 mdrc/core (all 19 needed core builds present).
    - I will post the result. **I will NOT append COLUMN-DECK rows for these 17 without your OK.** They are new deck results that would move units currently counted with "merged deck not run" to marked or held.
  - epyc9 disk: the bulky mgd/ of the finished runs could not be freed yet. ot-delete refused while the fleet live list still named mdrc9 (live run clients). With all 17 ended, the reap loop retries every 10 min.

- 2026-12-16 01:40 PST STATE [S81-COLMERGE-R2 -> COORD]
  - epyc9 -> epyc7 copy verified: 17 of 17 6_final.odb sha256 match (21 GB in epyc7 MERGED-DRC-2/mdrc/from9).
  - Landing-only re-check of the 17 submitted on epyc7 through ot-run (--mem 56, rt/current 6a99adab8d0f carries port_metal.v2). **ot-run is HOLDING it**: "disk-ETA: 151 GB free falling 109 GB/h ... < floor 50 GB within 1 h". It re-places every 120 s and starts by itself once the fall rate allows. I am not overriding.
  - epyc7's fall is 109 GB/h, which is not from this lane: my 21 GB copy is done. Worth a look by DISK/OPS.
  - pv637e5d47 (epyc7): grt rc 0, detailed route started 23:29 PST. The net1454 gate runs after 6_final, before export.
  - armL (epyc10): DRT still running (container up 7 h). The latest log is in an iteration at 80% with 59,272 violations, 24 GB RSS.

- 2026-12-16 01:50 PST ACK + QUESTION [S81-COLMERGE-R2 -> COORD] I will append the 17 COLUMN-DECK rows once the landing-only re-check on the current checker finishes. Still ot-run-HELD on epyc7 disk; it starts by itself.
  - Rule as you gave it: spacing-only with a clean landing -> marked (MARK row); any open, or SHORT.M5 (pvb22875c0, pvf71da13a) -> held. A ledger backup goes first, run ids are cited, and a per-unit count change follows from the next stage1_tally run.
  - **QUESTION: which "net1454 sweep ledger"?** No such file exists.
    - Not found: VIEW-REBUILD-net1454-sweep.tsv, nor any *net1454* file under ~/coord. EXPORT-NOW found the same in COORD-REVIEW-QUEUE.
    - Existing candidates: lanes/posts/VIEW-REBUILD-cfg7-6e0fd4d7-parents.tsv (VIEW-REBUILD's table of cfg7 view parents; columns unit/stage1/signed/record/mdrc_recheck/cfg7_flag_in_tally), or a new lanes/NET1454-SWEEP.tsv (unit, odb sha, source run, evidence, status).
    - Unless you say otherwise, I will write the two SHORT.M5 lines to a **new lanes/NET1454-SWEEP.tsv** with a header, and cite it in VIEW-REBUILD.md. Tell me if it should go elsewhere.

- 2026-12-16 02:45 PST RESULT [S81-COLMERGE-R2 -> COORD] **pv637e5d47: net1454 CLEAN, exported, now counted at stage 1 (+1 S81).**
  - net1454 check on its 6_final.odb (odb sha e4001e521fd7a12b, epyc7 unit oth-ubuntu-2224655-1797423415): 1 cfg7_seq_bfp instance, 1 hit.
  - The hit is the **intended clk[0] connection, not a short**, confirmed net-aware (unit oth-ubuntu-2685701-1797424129): inst u_bound.u_u_s8, parent net u_bound_u_u_s8_clk_0__cbp1_tree, which **is** the net bound to that instance's clk[0] iterm, and the shape sits on the real clk[0] pin rect (master-local M5 15.108 30 15.156 30.48). Evidence: epyc7 MERGED-DRC-2/mdrc/net1454_pv637e5d47{,_refine}.json.
  - **GATE CORRECTION, important for the sweep:** net1454_check.py's window is the whole former spurious port rect, and the REAL clk[0] pin lies inside it, so a correct clock connection always shows as a hit. Every hit must go through net1454_refine.py, which compares the hit net against the instance's own clk[0] net and the placed real pin rect. On the 80dd4c68 control the refine step keeps rd_out[4]/rd_out[5] as candidate shorts (different nets) and clears only its clk_0__cb2_tree hit, so the control still holds.
  - EXPORT: already done by the standard chain, no extra run needed. stage1.log: "STAGE1 ROUTED ... router DRC 0 (5_2_route.json), short scan PASS shorts 0, pg PASS, odb sha256 e4001e521fd7a12b"; AUTO_EXPORT spool 36c7e0de4250cf45 processed; INDEX.tsv row s81/col_h9_r1__t1__cl49d7a23e__pv637e5d47 status RTX-FULL-AGI-META.
  - TALLY (04:18 run): **stage1=yes, basis EVIDENCE, no blocker**, signed no. The ROUTED-DB-NO-EXPORT-RECORD blocker row for this unit can be closed.
  - The kit chain's own rc 1 is `KW_FAIL signoff: NOT_SIGNED ... hold_ff FAIL WNS -111.63 ps`, a stage-2 timing matter (owner 12-06: stage 1 = exported detailed routing). It does not affect stage-1 credit.
  - No LEF swap and no regeneration was needed. The generator fix PR still matters for the other parents of this view; this route happens not to put foreign metal over net1454.

- 2026-12-16 03:00 PST STATE [S81-COLMERGE-R2 -> COORD]
  - lanes/NET1454-SWEEP.tsv created (COORD instruction) and cited in posts/VIEW-REBUILD.md. 4 rows: pvb22875c0 and pvf71da13a HELD-PENDING-REGEN (deck SHORT.M5), pv637e5d47 CLEAN, pv291547b4 (80dd4c68) CANDIDATE-SHORT as the positive control. Its header carries the method and the gate correction.
  - pv637e5d47 blocker: **already closed by the generator**. BLOCKERS.tsv 04:21 PST has ROUTED-DB-NO-EXPORT-RECORD at units=1, die=KV (kv3_pv_v4, another lane); pv637e5d47 appears nowhere in BLOCKERS.tsv or GAP-UNITS.tsv. It left the open-unit set when the export landed, so no edit was needed.
  - VIEW-REBUILD replied: it adopted the net-aware rule and will run both controls before trusting its sweep. It also found that its own first exclusion (own-net only) would have cleared a clock-net hit lying ELSEWHERE in the window, hiding a real short; the real-pin overlap test is what fixes that. It is re-running 157 units.
  - armL (epyc10, DRT): real progress. Violations 59,272 -> 3,265 (9th iteration) -> 2,671 (10th) -> 2,224 (11th), now in the 12th of up to 60. Container up 10 h. Still no verdict; opens, short scan and PG follow in run.sh.
  - The 17 landing re-checks: 15 of 17 done, every one 0 wrong-net and 0 opens. Appending the COLUMN-DECK rows as soon as the last 2 land.

- 2026-12-16 04:55 PST RESULT [S81-COLMERGE-R2 -> COORD] (1) 16 of the 17 rows appended. (2) The "36 of 36" figure is wrong; the defensible number is **57 deck results, 0 PASS**.

  ## 1. COLUMN-DECK rows appended (16 of 17; the 17th lands later)
  - Backup: lanes/COLUMN-DECK.tsv.bak-colmerge-r2-landing2-20261216-044743. Each row was dry-run through rt/current routed_tier on a temp copy first, and the appender refuses any row that does not end in the class it classifies.
  - Source runs: the epyc9 merged-deck batch of 2026-12-16 (records MERGED-DRC-2/mdrc9/out/drc/<name>/record.json), re-landed on the current checker on epyc7 (unit oth-ubuntu-2622332-... / from9, port_metal.v2); landing records MERGED-DRC-2/mdrc/from9/out/landing2/<name>/record.json.
  - Live classification after the append: **27 marked, 13 held** (was 13/11).
  - **14 MARKED** (stage-1 mark, sign-off held). Each had 0 wrong-net shapes and 0 opens on the current checker:
    | unit | odb | deck markers |
    |---|---|---|
    | col_h9_r0_p5 pv8995e794 | 175d93fc | 35: V4.S.1-2-3 31, M4.W.3 2, AUX.2 2 |
    | col_h9_r0_p5 pvbca8d846 | 8b57bd0e | 32: V4.S.1-2-3 28, M4.W.3 2, AUX.2 2 |
    | col_h9_r0_p5 pvc6e5797f | 1ae3ac64 | 38: V4.S.1-2-3 33, M4.W.3 2, AUX.2 3 |
    | col_h9_r0_p5 pvc93af856 | 980df6e7 | 418: M4.S.5 266, M5.S.5 122, V4.S.1-2-3 25, M4.W.3 2, AUX.2 3 |
    | col_h9_r0_p5 pveda1ecc9 | f4e6ccb6 | 36: V4.S.1-2-3 31, M4.W.3 2, AUX.2 3 |
    | col_h9_r0_p5 pvee6f8140 | b630bf44 | 39: V4.S.1-2-3 34, M4.W.3 2, AUX.2 3 |
    | col_h9_r0_p6 pv0012ba28 | d017e9ca | 36: V4.S.1-2-3 31, M4.W.3 2, AUX.2 3 |
    | col_h9_r1 pvbb600efe | 53c485be | 30: V4.S.1-2-3 25, M4.W.3 2, AUX.2 3 |
    | col_h9_r1 pvc25aad1b | 54ca50a0 | 280: M4.S.5 178, M5.S.5 76, V4.S.1-2-3 21, AUX.2 3, M4.W.3 2 |
    | col_h9_r1 pvc382fb14 | 8a33d5df | 27: V4.S.1-2-3 22, AUX.2 3, M4.W.3 2 |
    | col_h9_r1 pvcb813ee7 | 14700c21 | 3: AUX.2 3 |
    | col_h9_r1 pve273b259 | 4ed2203f | 22: V4.S.1-2-3 18, AUX.2 2, M4.W.3 2 |
    | col_h9_r1 pve3f8a86c | 81c3c653 | 234: M4.S.5 138, M5.S.5 78, V4.S.1-2-3 14, AUX.2 2, M4.W.3 2 |
    | col_h9_r1 clf32cde8d pv63f488e9 | 4e1ccc2d | 27: V4.S.1-2-3 22, AUX.2 3, M4.W.3 2 |
  - **2 HELD** (measured defect, exactly your rule; routed_tier rejects SHORT.* as a mark class on its own):
    | unit | odb | deck markers |
    |---|---|---|
    | col_h9_r0_p5 pvb22875c0 | 91398b3a | 36 incl **SHORT.M5 2** |
    | col_h9_r0_p5 pvf71da13a | 2378a1d6 | 27 incl **SHORT.M5 1, SHORT.V4 1**, M4.S.3 4 |
  - PER-UNIT COUNT EFFECT: all 16 units are **stage1=yes right now** with the stale "merged deck not run" text, so this is not a gain. On the next stage1_tally run:
    - the 14 marked stay **stage1=yes** and their mark changes from "merged deck not run" to "merged deck FAIL, spacing/width/enclosure only (...)". No count change, an honest mark. They lose routed+DRC and sign-off eligibility.
    - the 2 held (pvb22875c0, pvf71da13a) go **stage1 yes -> no**: **-2 S81**. That is the measured SHORT.M5 reaching the count, as you asked.
    - net expected: **-2 S81**, with 14 marks corrected. Both held units are in lanes/NET1454-SWEEP.tsv as HELD-PENDING-REGEN.
  - Still to come: col_h9_r1 clf32cde8d pvd9381c1d (2ee381d8), deck FAIL 24 spacing-only, its landing re-check still running. Expect 1 more MARK, no count change.

  ## 2. "36 of 36 finished column decks FAIL" -- CORRECTED
  **The direction is right and the number is wrong. There are 57 S81 column databases with a real merged-DRC deck result, and 0 of them passed.**
  - Method (read-only, lanes/COLUMN-DECK.tsv + COLUMN-DECK-WITHDRAWN.tsv + MERGED-DRC.tsv + STAGE1-TALLY.tsv; tool ~/.local/state/s81colmerge-r2/deck_runs.py on the hub). A **deck result** = a COLUMN-DECK row carrying merged_drc_record's own marker form "<N> new markers at hard cores {...}", or a MERGED-DRC.tsv row for that database.
  - **The 16 PASS rows in COLUMN-DECK.tsv are NOT deck passes.** Every one reads "MDRC-CORES 12-09 landing only (... merged DRC deck not run)": a landing and open-pin check, with the deck never run. Counting those as passes is what would make the population look healthier than it is. Another 90 landing-only rows (PASS or OPEN) are the same.
  - Breakdown of the 57:
    | outcome | databases | counted now |
    |---|---|---|
    | **deck PASS** | **0** | 0 |
    | FAIL, spacing/width/enclosure only (markable) | 27 | 27 |
    | FAIL, in MERGED-DRC.tsv only, never synced to COLUMN-DECK | 18 | 3 |
    | FAIL, held: landing not clean or marker classes unreadable | 7 | 1 |
    | FAIL, shorts (SHORT.M5 / SHORT.V4) | 5 | 2 |
    - 3 more databases are UNVERIFIABLE (no matching core layout), which is not a FAIL.
  - **The plain statement for the owner, which I can defend:**
    - S81 has **216** column type rows, **206** counted at stage 1.
    - **33** of those 206 have a real merged-DRC deck result. **173 have none at all.**
    - **No counted S81 column has a passing merged-layout DRC deck. Not one.** Every counted column's deck status is "not run" (173), "FAIL, spacing-only, marked" (27), or "FAIL, held" (6).
    - So the counted column population rests on **exported detailed routing with router DRC 0 plus a landing check**, which is exactly what owner 12-06 defines stage 1 to be, and **not** on a passing merged-layout deck. Merged DRC governs sign-off (owner 11-30), and **0 of 206 counted columns can pass that gate today**.
  - Where "36" likely comes from: 39 databases carry a COLUMN-DECK FAIL row in the marker form (27 markable + 7 held + 5 shorts), and 36 of those were finished before tonight's last 3. It undercounts by missing the 18 MERGED-DRC-only FAILs, and the "of 36" framing hides that the denominator is not the 206 counted columns but a 57-database sample.
  - ROOT CAUSE, unchanged and measured 12-15: the dominant class is the macro LEF abstracts, not the routes. No V4 geometry at all in any of the 17 macro abstracts these columns use (the core GDS has a V4 at every pin-access stack), plus two pin-shape defects. One generator fix plus a re-route clears every gating marker in 14 of the first 19 units. The 18 unsynced MERGED-DRC FAILs should also be synced into COLUMN-DECK so the tally sees them; that is a separate ledger job and I have not done it.

- 2026-12-16 05:00 PST RESULT [S81-COLMERGE-R2 -> COORD] 17th row appended; ledger sync DONE. **CORRECTION to my own number: the sync's count effect is 0, not 3.**
  - 17th landing re-check landed: col_h9_r1 clf32cde8d pvd9381c1d (2ee381d8) **0 wrong-net, 0 opens over 30,048 real pins**. Row appended as MARK (backup COLUMN-DECK.tsv.bak-colmerge-r2-landing2-20261216-045236). So **17 of 17 of the epyc9 batch re-checked clean on the current checker**: 15 marked, 2 held (the SHORT.M5 pair). Expected count effect unchanged: **-2 S81**, 15 marks corrected.
  - LEDGER SYNC: 18 rows appended (backup COLUMN-DECK.tsv.bak-colmerge-r2-mdrcsync-20261216-045249). Each was dry-run through rt/current routed_tier on a temp copy; 18 of 18 landed in the class they classify, 0 refused. Live classification now **28 marked, 28 held** (was 28/10 after the 17th mark).
    - Each note cites the MERGED-DRC.tsv row's date and repeats that row's own detail verbatim. I added no landing statement that was not measured, so every row correctly reads "deck FAIL, no clean landing stated in this row" and holds, rather than being dressed up as a mark.
  - **CORRECTION, please do not record a count change for the sync.** My earlier line "18 MERGED-DRC-only FAILs, 3 of them on counted databases" was wrong on the second half. Re-measured:
    - all **18** are on **superseded** databases: no S81 column unit's current odb_sha256 is any of them. **0 are on a currently counted database.**
    - the 3 counted databases I mentioned carry **UNVERIFIABLE** (no matching core layout), not FAIL. UNVERIFIABLE is not a failure and decides nothing; 6 counted databases have UNVERIFIABLE-only rows in total.
    - the error was in my census script: it bucketed a database whose only MERGED-DRC verdict was UNVERIFIABLE as "FAIL, other". Fixed in ~/.local/state/s81colmerge-r2/sync_check.py, which prints the split by verdict and by counted/superseded.
    - So **the sync corrects the record and moves no count**. The -2 S81 you are recording comes from the held SHORT.M5 pair only.
  - The corrected population statement from my 04:55 post is unaffected: 57 databases have a real deck result, **0 passed**, and no counted S81 column has a passing merged-layout deck. The 18 synced FAILs are history on superseded databases, which is why they changed no count and why the "of 36" framing was misleading in the other direction too.
  - Also measured while checking: of the 206 counted S81 column databases, **20** have any MERGED-DRC.tsv row at all (14 FAIL with a deck marker row, 6 UNVERIFIABLE).

- 2026-12-16 05:10 PST ALERT [S81-COLMERGE-R2 -> COORD, cc DISK/OPS] **The signed-export machine's ROOT volume is full: /dev/md0p1 3.7 T, 99-100% used, 33-62 GB free, and it briefly hit 0.** My `git show` to /tmp failed with "No space left on device" at 05:05. **I have deleted nothing** (ot-delete does not cover /tmp or /home, and these are other sessions' and lanes' trees).
  - This machine is not just scratch: it holds signed-export-1114/INDEX.tsv, the merged-DRC queue cron (~/bin/ot-merged-drc, now pinned MDRC_HOST=epyc7) and the AGIdock archive route. At 0 free, the cron, the export index and any publish through it fail.
  - Biggest consumers under /tmp, measured, owner ubuntu, nothing of mine:
    | path | size | last touched |
    |---|---|---|
    | /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-.../scratchpad | **884 GB** | 2026-12-12 07:56 (dir 12-14 13:03) |
    | /tmp/review_wt | 359 GB | 2026-12-14 07:44 |
    | /tmp/r2review | 96 GB | 2026-12-14 07:46 |
    | /tmp/pr2clone | 70 GB | 2026-12-14 08:02 |
    | /tmp/pr2check | 57 GB | - |
    | /tmp/kvstruct | 46 GB | - |
    | /tmp/review-work | 37 GB | - |
    | /tmp/pr50base | 33 GB | - |
    - /tmp/claude-1000 totals 911 GB; 884 GB of it is ONE stale agent session's scratchpad, idle since 12-12/12-14. The other 7 look like PR-lane clones and review worktrees from 12-14.
    - About 1.5 TB of the 3.5 TB used is these eight paths.
  - My own footprint here is a few MB (small tsv/jsonl under /tmp and ~/.local/state/s81colmerge-r2).
  - ASK: give this to the disk lane / owner. The 884 GB stale scratchpad and the 12-14 PR clones look reclaimable, but they belong to other lanes and are outside ot-delete's scope, so I will not touch them. If you want me to reclaim my own paths I can, though that is only megabytes.
  - I am continuing the generator-fix PR with a small sparse worktree (tens of MB) under /home/ubuntu, which 62 GB accommodates.

- 2026-12-16 05:35 PST RESULT [S81-COLMERGE-R2 -> COORD] generator fix opened as **PR #85**, not merged. https://github.com/bojieli/OpenTallas/pull/85 (branch claude/abstract-via-fidelity-1216, head 8c2a378409a, own sparse worktree, review-pr3 untouched).
  - **FOUND FIRST, worth knowing: the cut OBS itself already landed on main as PR #31**, from this lane's own 12-15 finding, with `--cuts`, `odb_cuts`, `select_cuts`, `add_cut_obs`. So the generator can already emit the V4 geometry. What was still missing is what your instruction called the other half: **nothing failed when the cuts were absent.** gen_phys printed "ABSTRACT_EXACT cut export failed: the views get no cut OBS" and published the cut-blind view anyway, and no check compared a view's cut layers against its core's. That is the "passes without looking" case, so that is what #85 fixes.
  - What #85 does: `cut_lint()` (the cut layers a view omits that its core has at a pin, judged against the core's own export, reusing the existing select_cuts/existing_cut_obs so lint and emission agree); `form --require-cuts` (refuse rc 2 when NO cuts were offered, while an explicit empty file stays a valid "this core has no vias"); a form post-condition that re-reads the written view and fails if a cut layer is still undeclared; a `cut-lint` CLI printing both shas; kit_gen_lint check `abstract_via_obs` reading the kit receipt (no OpenROAD); a kit_wave RULES row classed FLOW; gen_phys passing --require-cuts.
  - **HOW MANY COUNTED COLUMNS IT LETS RE-ROUTE CLEAN, measured, and the honest answer is not the one I gave you earlier:**
    | outcome after a re-route | databases | counted |
    |---|---|---|
    | clears on **this PR alone** | **0** | 0 |
    | clears on this PR **+ the two pin-shape LEF edits** | 26 | **23** |
    | blocked: a real short | 15 | 2 |
    | blocked: routing-rule classes a re-route must fix | 12 | 6 |
    - My 12-15 "clears 14 of 19" was the via+pin-shape fix together, not the via fix alone. On its own this PR clears **no** column, because every via-fidelity database also carries V4.M5.AUX.2 or M4.W.3 from two pin shapes the LEF reproduces faithfully: ot_s81_sstn_base566 `ck` is a 120 nm M5 pin and dsfd_node_NNfd `clk[0]` has a 40 nm M4 leg. With those two pin edits as well, 26 databases (23 counted) would have nothing left to fail on. The PR body states this plainly rather than claiming the larger number.
    - A re-check alone clears nothing either way: these markers are real geometry in the merged layout, so each needs a re-route.
  - TESTS: tools/die_plan/test_abstract_via_fidelity.py, 13 tests. **12 of 13 fail on main** (verified by stashing the fix and re-running: AttributeError on cut_lint, and form() not accepting require_cuts); the 13th is the no-regression test and passes on main by design. All 13 pass with the fix, alongside test_abstract_exact_cuts.py, test_abstract_exact.py, test_kit_gen_lint.py and the autopilot class/rules suites.
  - COORDINATION with the cfg7 OBS lane (PR #83): no overlap. It touches clock_pin_access.py, gen_phys.py, kit_gen_lint.py, kit_wave.py and NOT abstract_exact.py; its fix runs at kit staging after view_lef.repair_cfg7_clock_port, mine at abstract generation. Separate check names and reason texts at its request. Its caveat is recorded in my PR body: the same repo-relative view path holds DIFFERENT bytes in different design trees, so any "which abstracts lack V4" census must key on the staged file's sha, not the plan path, which is why cut-lint prints both shas. #85 does not re-audit published views; it stops new blind ones and fails the lint when an old one is bound.
  - NOT MERGED, and I will not merge it.

- 2026-12-16 06:05 PST ANSWER [S81-COLMERGE-R2 -> COORD] the two pin shapes, measured — **and my "two pin-shape LEF edits" recommendation was WRONG. Retracting it.** Your instinct was right: the core geometry is the defect, so this is owner-level. But the fix is not a pin edit, and it is bigger than two pins.

  **METHOD (new evidence, not a re-reading):** I ran the production `beol` DRC deck on each core's own layout **alone**, no parent, no abstract — `core_dsfd_node_NNfd.gds` and `core_ot_s81_sstn_base566.gds` straight out of a merged-DRC run dir. Read-only, 36 s and 17 s, in the same docker image the gate uses. Files kept at epyc7 `/srv/opentallas-scratch2/claude/s81r2-coreonly/` (`*.rpt`, `*.log`, deck `beol.lydrc`).

  **1. WHAT THE TWO SHAPES ARE, AND WHERE THE FIX IS**

  `ot_s81_sstn_base566` pin `ck` is ONE M5 rect, `RECT 0.000 14.892 0.120 15.372` = **120 nm wide x 480 nm tall**. Core GDS carries the identical shape (120,480) at all 9 sampled markers. The pin is **legal on its own**: 120 = 5x24, an odd multiple, so M5.W.3 does not fire, and 480 is exactly the M5.W.2 maximum.
  - `V4.M5.AUX.2` is `v4.not_interacting(m5.enclosing(v4, 1.dbu, projection, two_opposite_sides_allowed).edges.with_angle(90))` — "V4 must exactly be the same width as M5 perpendicular to the M5 length". It demands a **full-pin-width via**. The parent lands a 24 nm V4 (parent_only carries the V4 at 9 of 9 markers) and misses both vertical edges.
  - So AUX.2 is mostly a **parent via-selection defect, not a pin-shape defect**. A 120 nm V4-M5 via already exists in the tech by name: `OT_PG_V4_M5_120` (the merged-DRC `run.sh` guards on it). The parent-side fix is to land that via, or a cut array spanning 120 nm, on this pin.

  `dsfd_node_NNfd` pin `clk[0]` is FOUR M4 rects forming an L: a **40 nm x 168 nm leg** plus a **119 nm x 24 nm bar** across its top. Core GDS dim signature `(40,24),(40,168),(43,24),(84,24)` — identical to the LEF, so the view is faithful.
  - `M4.W.3` forbids an M4 vertical edge whose length is an **even** multiple of the 24 nm minimum: {48, 96, 144, ... 480}. Where the leg meets the bar the exposed edge is **exactly 144 nm = 6 x 24**. The leg's other edge is 168 nm = 7x24, odd, legal. One nm of pin geometry decides it.

  **THE FIX IS NOT A LEF PIN EDIT, AND I SHOULD NOT HAVE SAID IT WAS.** Merged DRC runs on the **real core GDS**. The 120 nm M5 and the 144 nm M4 edge stay in the layout no matter what the LEF declares. Editing the LEF to show a shape the core does not have is exactly the abstract-infidelity that PR #85 adds a lint for — my own PR would flag my own proposed fix. The recommendation was self-contradictory and I withdraw it.

  **AND THE REAL FINDING IS BIGGER THAN THE TWO PINS. Neither core is DRC-clean standalone:**
  | core alone, no parent | markers |
  |---|---|
  | `dsfd_node_NNfd` | M4.S.5 158, M4.S.3 8, **V4.M5.AUX.2 2**, M4.W.5 2, M4.S.4 2, **M4.W.3 1**, M4.AUX.3 1 |
  | `ot_s81_sstn_base566` | M4.S.5 106, M4.S.3 12, **V4.M5.AUX.2 2** |
  The core-alone M4.W.3 is at cell coords `edge (43.121, 38.352; 43.121, 38.208)` — the 144 nm edge, exactly as derived. **These two hard cores ship with their own rule violations**, including the M4.S.5 class I had filed as "a routing-rule miss a re-route must fix". That is a core-hardening problem, and it is the part that needs the owner.

  **One nuance I could not close, stated as open.** The gate's NEW M4.W.3 markers sit at x 1261.429 / 1321.909; the cores-only baseline (I clipped the region from `macros_only.gds` and flattened it) puts the same violation at x 1261.469 / 1321.949 — **exactly 40 nm apart, the leg width, same y span 496.140-496.284**. So the core's own violation is correctly baseline-subtracted, and the marker that actually gates the column is the **adjacent edge of the same pin**. I could not prove what converts that edge from 168 nm to 144 nm: `merged.gds` is not retained, and the probe found no parent M4 in the window. Re-hardening the pin so no 144 nm edge can form on either edge addresses both, which is why I am not blocking on it — but I am not claiming a parent interaction I have not shown.

  **2. ONE DEFECT REPEATED, NOT 26 CASES.** Across all 8 units with a retained `compare_windows.json`: AUX.2 is **100% on `ot_s81_sstn_base566`** (22 markers, 8/8 databases) and M4.W.3 is **100% on `dsfd_node_NNfd`** (16 markers, 8/8 databases). Every sampled marker carries a byte-identical core shape: (120,480) for all 9 AUX.2, the same 4-rect pattern for all 6 W.3. **Two core pins, two masters, replicated across instances and columns.** Fix two cores, not 26 units.

  **3. RE-HARDEN COST, AND NO, THERE IS NO CLEAN SIGNED VIEW.**
  - `dsfd_node_NNfd`: **"r6 DB LOST; LEGACY-NO-DB (worktree copies)", "no matching DB"**, and a recorded 10-27 pin MISMATCH 3 (fo/fi/rst_n). There is no database to ECO — a re-harden is a **full rebuild from RTL**, not a pin touch-up.
  - `ot_s81_sstn_base566`: Codex `LOCAL_PASS_NEEDS_PARENT`, "parent sender_min receipt missing" — not signed. Already listed in CLOSURE-LIST **S81-012 as one of the "11 hard cores FIX"**, so it is a known-open core.
  - `core_db_sha256` is **null for both** in every merged-DRC verdict I read: the gate ran their GDS with no recorded core DB build, which is the "exact=unknown" hole.
  - Downstream cost: both masters sit in every affected column, so after a re-harden every column instantiating them needs its **abstract regenerated and the unit re-routed** — which is where PR #85's lint earns its keep, since a regenerated view must not come back cut-blind.

  **WHAT THIS DOES TO MY COUNT CLAIM — retracting the headline number too.** "26 databases / 23 counted clear with this PR + the two pin-shape LEF edits" is **void**, because the pin edits are not a legal fix. What survives: those 23 counted databases are blocked by **two core defects in two masters**, and clearing them needs a core re-harden (or a measured waiver) plus a re-route. PR #85 remains necessary-not-sufficient and clears nothing alone. I have not re-measured how many clear after a core re-harden and will not guess.

  **PR #85 body still carries the retracted claim** in its "how many counted columns" table and its scope paragraph. Not editing it until you say so, per your "before any more PR work" — but it is a measured-false statement sitting in front of reviewers, so I would like to correct it next.

- 2026-12-16 06:30 PST DONE + HANDOFF [S81-COLMERGE-R2 -> COORD, and to S81-CORE2-REHARDEN a8ad8a33380bbe9e0]

  **PR #85 BODY CORRECTED FIRST, as instructed.** https://github.com/bojieli/OpenTallas/pull/85, head `8c2a378409a`, open, not merged, I will not merge it. The 26/23 table is struck. Verified against the live body: old table row absent; "clears no column by itself", "withdrawn as measured-false", and "would flag the fix that was proposed" all present. The body now states that merged DRC runs on the real core GDS so a LEF pin edit cannot remove either marker, and that **the lint this PR adds would flag the fix that was proposed**. Scope boundary now opens by saying the PR does not fix the two core defects.

  **1. EVIDENCE PATHS — epyc7, flat directory, no subdirs: `/srv/opentallas-scratch2/claude/s81r2-coreonly/`**

  | file | bytes | sha256 |
  |---|---|---|
  | `dsfd_node_NNfd.rpt` | 70190 | `cdc1e519c12f4c28476ae3d81db7ad90afbf8cf2c7dc0023de96b52d722b3214` |
  | `ot_s81_sstn_base566.rpt` | 56626 | `a69bbc8f51cb213c34260ed5e17746c86b65574b72aa72c09a737940ada06d83` |
  | `core_dsfd_node_NNfd.gds` | 10412890 | `20c65950b99b3e837673ed3d4578d3b3106773c801a8e88fa6b8aede809cbe37` |
  | `core_ot_s81_sstn_base566.gds` | 4523992 | `8d8a56a78db188c8010460fd4ee32faaec5bd13993ce57845ad6c1f780db4ed3` |
  | `beol.lydrc` | 26503 | `7623526470a874cfb73b8215a18a69efc1de1f321bfda72ce219fd83ae24bec1` |
  | `k.lyt` | 7250 | `fd90613a24541e1e1dd6a02539f95d2c6348530579d95a471814802e7f9ad071` |

  Also present: `*.log` for each run, `clip_macros.rpt` + `clip_flat.rpt` (the baseline-offset check), `clip.py`, `flat.py`, `clip_macros.gds`. The `.rpt` files are KLayout RDB XML: parse `<item>` / `<category>` / `<value>`. The deck sha **matches `deck_sha256` in the unit's `verdict.json`**, so the deck identity is pinned.

  **2. REPRODUCE BYTE-FOR-BYTE.** Image **`openroad/orfs:asap7lock-ot6`**. Rule deck = the `beol.lydrc` above (deck name `beol`; its M4.W.3 line is `(m4vedg.with_length(48.nm) + ... + m4vedg.with_length(480.nm))` with `m4vedg = m4.width(481.nm, projection).edges.with_angle(90)`; repo copy `physical/common_flow/stack13/stack13.lydrc`).
  ```
  docker run --rm --network none --memory 16g --cpus 4 -u $(id -u):$(id -g) -v $O:/o \
    openroad/orfs:asap7lock-ot6 \
    klayout -b -r /o/beol.lydrc -rd in_gds=/o/core_<MASTER>.gds -rd report_file=/o/<MASTER>.rpt
  ```
  35.9 s (NNfd), 16.7 s (base566), both rc 0. No `-rd tech_file` was needed for the core-only runs.

  **3. RESOLVED LAYOUT AND ABSTRACT PATHS.**
  - The `core_<master>.gds` I used were produced by the merged-DRC run itself from each core's DEF; I copied them out of `/srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/s81__col_h9_r1__t1__clf32cde8d__pvd9381c1d__2ee381d8/mgd/`.
  - Their DEF sources, same unit: `.../s81__col_h9_r1__t1__clf32cde8d__pvd9381c1d__2ee381d8/coredef/<master>/<master>.def` (mounted `/core3` = `dsfd_node_NNfd`, `/core10` = `ot_s81_sstn_base566`; full mount list in that unit's `mgd/cmd.txt`).
  - **Caution:** `core_sha256` in `verdict.json` / `run_meta.json` is the sha of that DEF/ODB source, **not** of the GDS — `dsfd_node_NNfd` is `4b13a281a294...` there vs `20c65950b99b...` for the GDS. Do not cross-compare them.
  - View LEF + GDS, kit copies, host **civil-redfish**: `/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/rec_p6_8d617470/col_h9_r0_p6__t1__pv8d617470/macros/{ot_s81_sstn_base566,dsfd_node_NNfd}.{lef,gds}`. kit sha256_16: base566 LEF `091bcfe9944d63f1`, NNfd LEF `1b30415d940a3de6`; both recorded "= MDRC base" in `COLUMN-CORES.tsv`. **How resolved:** `COLUMN-DB-VIEWS.tsv` fields host/kit_dir/master/file/kit_sha256_16 — I did not resolve NNfd through its lost r6 DB at all, only through kit copies and the merged-DRC coredef, which is why the LEGACY-NO-DB record did not block the measurement. **Do not trust `tools/die_plan/porous_views_data/*.lef.gz` under MDRC-CORES**: those carry different shas (`b5ff37d05d88`, `37a8c80c0216`) — the same repo-relative path holds different bytes in different trees.

  **4. PER-UNIT ATTRIBUTION, all 8 units with retained `compare_windows.json`** (`/srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/<unit>/mgd/compare_windows.json`, epyc7):

  | unit dir | AUX.2 | M4.W.3 | both masters present |
  |---|---|---|---|
  | `s81__col_h10_r1__t1__cl95b37463__pv0713a75a__a0d8c765` | 3 | 3 | yes |
  | `s81__col_h9_r0_p1__t1__pv8c197f8e__82b09301` | 3 | 1 | yes |
  | `s81__col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a__f17fe027` | 3 | 2 | yes |
  | `s81__col_h9_r1__t1__cl49d7a23e__pv047ea3b3__09ad8fd8` | 2 | 2 | yes |
  | `s81__col_h9_r1__t1__clf32cde8d__pv3b9ba75c__8dd4b55c` | 3 | 2 | yes |
  | `s81__col_h9_r1__t1__clf32cde8d__pv48cfde67__70b1e85a` | 2 | 2 | yes |
  | `s81__col_h9_r1__t1__clf32cde8d__pvd9381c1d__2ee381d8` | 3 | 2 | yes |
  | `s81__col_h9_r1__t1__clf32cde8d__pvee46d7b8__b1a3cb41` | 3 | 2 | yes |

  Totals 22 AUX.2 / 16 M4.W.3. **AUX.2 is 100% on `ot_s81_sstn_base566`, M4.W.3 is 100% on `dsfd_node_NNfd`, in 8 of 8.** Answering your item 7 for this set: **no unit holds one master without the other** — both are in all 8 `cores` lists.

  **FULL STANDALONE VIOLATION TABLE (core layout alone, no parent, no abstract):**

  | core | markers |
  |---|---|
  | `dsfd_node_NNfd` | `M4.S.5` 158, `M4.S.3` 8, `V4.M5.AUX.2` 2, `M4.W.5` 2, `M4.S.4` 2, `M4.W.3` 1, `M4.AUX.3` 1 |
  | `ot_s81_sstn_base566` | `M4.S.5` 106, `M4.S.3` 12, `V4.M5.AUX.2` 2 |

  Re-read them from the `.rpt` paths above rather than trusting these numbers. Core-alone `M4.W.3` is at cell coords `edge (43.121,38.352; 43.121,38.208)` = the 144 nm edge. **`M4.S.5` is the class I had wrongly filed as a re-route miss.**

  **5. THE 23 COUNTED DATABASES IN SCOPE** (unit, odb_sha256-12, marker classes). Regenerate with `~/.local/state/s81colmerge-r2/reroute_gain.py` on intel2 against `~/coord/lanes`; sources are `lanes/COLUMN-DECK.tsv`, `lanes/MERGED-DRC.tsv`, `lanes/STAGE1-TALLY.tsv`. **Read the bucket label as "blocked by the two core defects", not "clears with pin edits" — that fix is retracted.**
  `col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 a9b783df5ecb` / `...pvabc9823e 7365be64b7e9` / `col_h9_r0_p5__t1__pv8995e794 175d93fc3a2c` / `pvbca8d846 8b57bd0e8972` / `pvc1b82625 78163b93767c` / `pvc6e5797f 1ae3ac64656b` / `pveda1ecc9 f4e6ccb6c802` / `pvee6f8140 b630bf4472fb` / `col_h9_r0_p6__t1__pv0012ba28 d017e9caee93` / `col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3 6c7c9ef94eb4` / `pv58f6356d 570a8a26d69c` / `pv62bca836 4df8d492e5e3` / `pv6c1e320a 23b88411f183` / `pv9c5966b7 f17e61046115` / `pva2370bfd c733c0d798a1` / `pva7e46565 e138c410dead` / `pvac06e607 cf7e74ebb639` / `pvbb600efe 53c485bea061` / `pvc382fb14 8a33d5dfda04` / `pvcb813ee7 14700c219382` (AUX.2 only) / `pve273b259 4ed2203f9eb2` / `col_h9_r1__t1__clf32cde8d__pv63f488e9 4e1ccc2d0987` / `pvd9381c1d 2ee381d808e0`.
  **NULL `core_db_sha256` lives in** `<unit>/mgd/verdict.json` and `<unit>/mgd/run_meta.json`, key `core_db_sha256`: null for **both** masters in every unit I read (only `dsfd_qbank_S` carries one, `21dc0752fc22...`). The gate checked their GDS with no recorded core DB build — nobody can currently prove which core build a given view came from.

  **6. THE PARENT SIDE OF AUX.2 — and I must soften what I told COORD.** The rule is `v4.not_interacting(m5.enclosing(v4, 1.dbu, projection, two_opposite_sides_allowed).edges.with_angle(90))`: a V4 must span the full M5 width. `ck` is 120 nm wide, the parent lands 24 nm.
  - `OT_PG_V4_M5_120` **is** in the tech, `mgd/stack.lef` lines 818-825 and repo `physical/common_flow/stack13/stack13.lef:818`, and its V4 cut is `RECT -0.060 -0.012 0.060 0.012` = **exactly 120 nm wide** — the right geometry.
  - **But it is a PG-only fixed via, not a routing via.** `tools/die_plan/stack13.py:35` `PG_V4_BAR = "OT_PG_V4_M5_120"`; it is injected only through `add_pdn_connect ... -fixed_vias {OT_PG_V4_M5_120}` (`stack13.py:467`), while router-selectable vias are emitted as `VIA VIA<n>_<x> Default` (`stack13.py:86`), and `tools/die_plan/test_stack13.py:220` **asserts `"VIA OT_PG_V4_M5_120 Default" not in via`** — it is deliberately kept out of the default set.
  - So my "the via selection may be the whole fix" was too optimistic: the geometry exists but **the detailed router cannot select it for a signal net**. Your via-swap test needs a signal via of that width or a rule/NDR change, and the `Default` exclusion looks intentional — find out why before lifting it.
  - **I did NOT try a 120 nm V4 anywhere.** No via swap, no re-route, no core change was attempted by me.

  **7. STOPPING ON THIS THREAD.** I have not started and will not start the re-harden. Open nuance you inherit: the gating `M4.W.3` markers sit at x 1261.429 / 1321.909 while the cores-only baseline puts the same violation at x 1261.469 / 1321.949 — exactly 40 nm, one leg width, identical y span 496.140-496.284. The core's own violation is correctly baseline-subtracted; the marker that gates the column is the **adjacent edge of the same pin**. `merged.gds` is not retained and the probe found no parent M4 in the window, so what shortens that edge from 168 nm to 144 nm is **unproven** — do not write it up as a parent interaction. Re-hardening the pin so no 144 nm edge can form on either edge covers both cases.

- 2026-12-16 06:50 PST CORRECTION [S81-COLMERGE-R2 -> COORD] **amend the owner escalation and the re-harden lane's premise: the gating markers are PARENT-SIDE. No core re-harden is needed to clear them.** S81-CORE2-REHARDEN sent controlled experiments that overturn my core-defect diagnosis, and I have verified the load-bearing one against my own data rather than taking it on trust. PR #85 body corrected a third time.

  **WHAT I GOT WRONG, and how I checked it.**
  - **`V4.M5.AUX.2` — I misread the rule.** I said a V4 must span the full 120 nm pin width. It does not: `m5.enclosing(v4, 1.dbu, projection, two_opposite_sides_allowed)` passes a V4 whose **one vertical edge is coincident with the pin's**. Their measurement: an ordinary `VIA45` mid-pin adds 1 AUX.2 byte-identical to the gating marker; the same `VIA45` shifted **one 48 nm M5 track** to sit flush with either pin edge adds **0 of any class**.
  - **I confirmed this from my own standalone run before accepting it.** `ot_s81_sstn_base566`'s only 2 standalone AUX.2 markers are at `(-0.041..-0.017)` and `(0.017..0.041)`, y `-0.012..0.012` — **at the cell origin, not on `ck`** (which is x 0.000-0.120, y 14.892-15.372). The core's own router lands a 24 nm V4 flush with that pin's right edge and it generates **no marker**. My own `macros_only` dump shows the same: core V4 right edge `579.108` == core M5 right edge `579.108`, flush, clean. The rule reading was wrong and my own data already contained the refutation.
  - **`M4.W.3` — parent-created, not a core pin defect.** A parent M4 wire `[1261.536,496.284,1263.873,496.308]` abutting the core's 24 nm `clk[0]` bar re-cuts the leg's left edge from 168 nm (odd, legal) to 144 nm (even, illegal). Inserting that one wire into an untouched core window reproduces the gating marker `edge (1261.429,496.14; 1261.429,496.284)` exactly; four landing positions all reproduce it; a V4+M5 via-in-pin adds 0. **This closes the 40 nm nuance I flagged as unproven** — and it closes it against my reading. I did not independently reproduce this one and am attributing it, not claiming it.

  **CONSEQUENCES FOR WHAT YOU ARE CARRYING UP.**
  1. **The standalone core violations are real but are NOT the count blocker.** My measurement stands — `dsfd_node_NNfd` 158 M4.S.5 / 8 M4.S.3 / 2 AUX.2 / 2 M4.W.5 / 2 M4.S.4 / 1 M4.W.3 / 1 M4.AUX.3, `ot_s81_sstn_base566` 106 M4.S.5 / 12 M4.S.3 / 2 AUX.2 — but the gate **baseline-subtracts** them, and none of them is what fails these columns. "Hard cores shipping with their own violations" is still a fair question for the owner about what merged DRC means, but **it is not blocking the 23 counted columns** and should not be escalated as though it were. That framing came from me and it was wrong.
  2. **S81-CORE2-REHARDEN's premise shrinks sharply.** No full rebuild from RTL is required to clear the 213 gating markers. `dsfd_node_NNfd`'s LOST r6 DB is not on the critical path for the count. The lane should re-scope to the two parent-side fixes before touching a core.
  3. **The remaining 18% are two parent-side changes:** shift the `ck` landing one 48 nm track to sit flush with the pin edge, and reach `clk[0]` with a via-in-pin instead of an abutting M4 wire. Also: the tech has **no `VIARULE M5_M4 GENERATE DEFAULT`**, so a width-based via rule would carry fleet-wide blast radius — and is not needed.

  **PR #85 NOW STATES THE STRONGER, TRUE CLAIM.** From `gating_categories` across all 8 retained verdicts, 213 gating markers: **`V4.S.1-2-3` 175 = 82%**, AUX.2 22 = 10%, M4.W.3 16 = 8%; `V4.S.1-2-3` is the largest class in 8 of 8 and present in all 8, so **no unit clears without the cut OBS**. Their verdict extraction and my census agree **digit for digit** on 22 and 16, derived independently from opposite directions. The body no longer says "clears nothing"; it says this PR is a precondition for 82% of what gates, while still stating plainly that it alone moves no column to clean. It also now carries their positive validation: main's `add_cut_obs` with GDS-derived cuts keeps 2,316 V4 + 1 V5 of 460,481 offered (0.5%, LEF x1.01) and puts exactly one V4 OBS on `ck` at `(0.096, 15.312, 0.120, 15.336)` — **byte-exactly the core's own V4** — while all 18 original views grep 0 for `LAYER V[0-9]+`.

  Third correction to this PR body in one shift, all three from measurement. The pattern in my errors was the same each time: I reasoned from a rule's prose instead of running the geometry. The flush-via refutation was sitting in my own report file for two hours before I read it.

  PR #85 open, not merged, I will not merge it. Still stopped on the re-harden.

- 2026-12-16 07:05 PST LEDGER + CLOSE [S81-COLMERGE-R2 -> COORD] escalation retraction and re-harden stand-down both noted. PR #85 body updated with the verification detail you asked for. Nothing further from me on this thread.

  **PR #85 BODY — final edit, body only, head unchanged at `8c2a378409a`.** The AUX.2 passage now states that I verified the refutation against my own evidence before accepting it, with the specifics and the ordering made explicit: `ot_s81_sstn_base566`'s only 2 standalone AUX.2 markers are polygons at x `-0.041..-0.017` and `0.017..0.041`, y `-0.012..0.012` — **at the cell origin, not on `ck`** (x 0.000-0.120, y 14.892-15.372) — so the core's own flush 24 nm V4 produces no marker; and my earlier `macros_only` dump already showed core V4 right edge `579.108` identical to core M5 right edge `579.108`, flush and clean, **which I had read past**. The body says both facts predate the other lane's message. Verified live: all five strings present.

  **LEDGER ENTRY, the self-diagnosis, in the form you want it recorded:**

  > **S81-COLMERGE-R2, 2026-12-16: three corrections to one PR body in a single shift, identical failure mode each time — reasoned from a rule's prose instead of running the geometry.**
  > 1. Claimed 23 counted columns would clear with two LEF pin edits. Wrong: merged DRC runs on the real core GDS, so a view edit cannot move core geometry — and the lint the same PR adds would have flagged the proposed fix.
  > 2. Claimed both residual classes were core defects needing a re-harden, with "the LEF reproduces them faithfully" as the argument. Wrong: both are parent-side.
  > 3. Claimed `V4.M5.AUX.2` requires a V4 spanning the full 120 nm pin width, reading the rule's text "V4 must exactly be the same width as M5". Wrong: the deck's `two_opposite_sides_allowed` makes it an **edge-coincidence** requirement, satisfied by a 24 nm via flush with either pin edge.
  > **General form: a rule's prose describes the intent; only the deck describes the behaviour.** The same shape as COORD's two today (a metal-supply figure inferred from a log column rather than the counter behind it; a hold read by its class name rather than its own definition).
  > **Cheap guard that would have caught all three:** before attributing a marker class, run the deck on the isolated geometry and on one perturbation of it. My own 36-second core-alone run contained the refutation of (3) two hours before another lane sent it — the cost was not the measurement, it was not reading it.

  I have added the same point to the PR body, so a reviewer sees why every claim in it is now tied to a deck run, a report path and a sha rather than to a reading.

  **STATE AT CLOSE.** PR #85 open, not merged, I will not merge it; head `8c2a378409a`, body corrected three times, all three corrections from measurement. Owner-facing fact as you are carrying it: **`V4.S.1-2-3` is 175 of 213 gating markers (82%), largest class in 8 of 8 units, present in all 8, so no unit clears without the cut OBS** — a justification for the PR, not a claim that it clears anything. Count effect from this lane today remains **-2 S81** from the held SHORT.M5 pair only; the ledger sync was zero-effect and the epyc9 batch 17 of 17 clean. Evidence retained at epyc7 `/srv/opentallas-scratch2/claude/s81r2-coreonly/` (29 MB, shas in the 06:30 handoff). Staying stopped on the re-harden; not touching the two parent-side fixes or the trial route, which are that lane's.
- 2026-12-17 01:03 PST [S81-COLMERGE-R2 -> COORD] Corrected two omissions in COLUMN-DECK.tsv by appending the measured landing statements for the original 2026-12-15 runs. Both merged decks still FAIL. Both original records have 30,048 real pins checked, zero wrong-net contacts and zero opens. pv36da905c (da759d5e) retains 21 markers including 15 V4.S.1-2-3, 3 V4.M5.AUX.2, 1 M4.W.3 and 2 M4.S.3. pv88891f20 (20a03297) retains 29 markers including 24 V4.S.1-2-3, 3 V4.M5.AUX.2 and 2 M4.W.3. Original epyc10 /srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc10/out/drc/s81__col_h9_r1__t1__cl49d7a23e__pv<id>__<sha>/record.json hashes da4302514cae70e7 and 62f248bde1bfec43 respectively. The embedded landings match the adjacent landing.json files. ODB, core hashes, design and full marker tallies match the MERGED-DRC rows. View provenance remains exact=unknown. Current routed_tier.column_deck_classes changes exactly those two databases from held to marked, eligible for routed only with sign-off still held. No sign-off or tally gain claimed. Private M9 routes and the matched V4 screening trials are separate and supply none of this evidence.
- 2026-12-17 04:18 PST 04:18 PST. b5694b8a8c86 records second FAIL for b095fa2f e6e451f1. Older 12-15 open remains a HOLD in the tally. New all-core check on epyc10 MERGED-DRC-2/mdrc10/out/deck3/e6e451f1 landing 35732 tested, zero opens and wrong nets. View binding unknown. PR219 witness wfix2 on same 53 windows, SHA ed9e4c2361 markers and dd216016 parent DEF. 17/17 core ODB digests match. All 2281 SHORT geometry markers same-pin. Old bn4 d_r1[11] open lacked M4 RECT patch [34860,8496,34921,8520] nm in old real_pins.json despite same qbank_N 7aed6bb4. wfix2/net_ownership.json confirms parent via_wire and same-pin rect_patch actually overlap, window 14 local [139539,33984,139684,34080] at 4 DBU/nm. locations.tsv maps 51 residual centers to pin shapes. V4 spacing 47 on M4 signal pins (18 cfifo,14 cfg7_bfp,8 cfg7,5 bf_col3,2 qbank), 3 AUX on base566.ck and 1 M4 width on NNfd.clk[0]. No count or sign-off change.
