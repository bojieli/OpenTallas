# REVIEW R53 (Fable) - 2026-12-12 ~13:00 PST - independent, read-only

Inputs: only the files in `/tmp/codex_race_r53` (tally run 1212124557-ddf98199 written 12:45, counter scan 12:35, BLOCKERS / GAP-UNITS 12:50, fairshare 12:52, post tails to ~13:20) plus `AGENTS.md`. Nothing was launched, stopped or changed. I did not log in to any host or re-run any tool.

Labels: **EXTRACTED** = read from a file here, or a deterministic join / sum of those files that I ran myself. **ESTIMATE** = my interpretation, projection, or lane assignment. A lane post proves only that the lane reported it.

Lane names used for assignment: KV-LANE, S81-LANE, QC-HEAD-LANE, OPS-LANE, DIE-ASSEMBLY, HEAD-STA, Codex tracks (CODEX-VISUAL-1212 / CODEX-VISUAL-REVIEW / codex-seam / CODEX-LEP0N), COORD for decisions only.

---

## 0. Verdict in ten lines

1. **EXTRACTED** Headline is arithmetically sound: routed 737 = S81 387 + HEAD 32 + QC 193 + KV 125; signed 401 = 117 + 29 + 166 + 89; open 141 = 878 - 737; GAP-UNITS has exactly 141 rows; no signed unit lacks stage 1.
2. **EXTRACTED** Signed count has not moved since R50 (401 on 12-11, 401 now). Routed moved 733 -> 737 since R52 (all four in S81).
3. **EXTRACTED** The fresh DRC sweep contradicts the HEAD/QC signed number far more than the marks say: HEAD 12 clean / 10 with real markers / 5 failed runs; QC 36 clean / 72 with real markers / 22 failed / 30 not run. Only 46 units carry the DRC FAIL mark; my join finds 46 more signed units with real markers and no mark (HEAD 4, QC 42).
4. **ESTIMATE** Dec 31 sign-off for HEAD + QC is the item most at risk: 32 more needed on the published basis, 78 on the marked basis, about 124 if the unmarked sweep positives are real, against zero net gain in more than 30 hours.
5. **EXTRACTED** Twenty KV PV containers of the new F8 wave are paused with 0.0 h CPU on epyc7 / epyc8, while epyc7 shows 110/192 threads and 286 GB available. 21 of 52 open KV units are paused.
6. **EXTRACTED** The S81 column merge example ended with 564 shorts and PG FAIL (Full7); 187 counted columns have no valid merged deck.
7. **EXTRACTED** Three hosts are heading to the disk floor this evening (epyc14 135 GB falling 21-33 GB/h, epyc8 142-156 GB, epyc7 falling 52 GB/h) and epyc9 fell to 49 GB of memory at 12:52 with die-class jobs running.
8. **EXTRACTED** The four successor lanes made a census but S81-LANE started nothing for 87 open units (57 dead); automated watchers still send notices to dead lanes.
9. **ESTIMATE** Codex produced at least nine private candidates that look like near credits (list in section 9); none has an adopter with a date.
10. **ESTIMATE** No die has a routed, merged, scanned and exported assembly. HEAD is the furthest (T4 cut 106 of 851 tiles routed, on a stand-in roster).

---

## 1. What changed since R52 (06:46 cut)

| Item | R52 | Now | Label | Direction |
|---|---|---|---|---|
| Routed, four dies | 733 | 737 (S81 383 -> 387) | EXTRACTED | better |
| Signed | 401 | 401 | EXTRACTED | flat |
| Open units | 145 | 141 | EXTRACTED | better |
| Net stage 1 (minus 7 old-stack) | 726 | 730 | EXTRACTED | better |
| Clean routed, no mark / unmarked signed | 306 / 254 | 307 / 254 | EXTRACTED | flat |
| Block-pin short scan pending | 18 | 23 (S81 14, QC 2, KV 7) | EXTRACTED | worse |
| Explorer snapshot | 12-10 19:25 | 12-10 19:25, awaiting pack 225 -> 229 | EXTRACTED | worse |
| Equivalence pending | 554 | 558 | EXTRACTED | flat (not a mark, owner 12-09) |
| Signed with DRC FAIL mark | 46 | 46 | EXTRACTED | flat, while sweep positives grew to 82 |
| GAP states DEAD / RUNNING / PAUSED / NEVER / QUEUED | 74 / 51 / 8 / 11 / 1 | 72 / 38 / 24 / 6 / 1 | EXTRACTED | worse (13 fewer running, 16 more paused) |
| Running job threads, fleet | 1001 / 1600 | 905 / 1600 (sum of the 12:52 lines) | EXTRACTED | worse |
| Paused by others | 61 jobs, 840 GB | 78 jobs, 837 GB, plus 13 fairshare-paused jobs holding 520 GB on epyc9 | EXTRACTED | worse |
| epyc8 scratch free | 349 GB | 142-156 GB (98-99 %) | EXTRACTED | worse |
| epyc14 scratch free | 179 GB | 135 GB at 12:50 | EXTRACTED | worse |
| Cleaner copy on hosts | confirmed on 2 | same sha1 on all 8 (OPS-LANE 12:10) | EXTRACTED | fixed; timer exists only on intel2 |
| GAP rows owned by dead lanes | 14 + 5 without id | 68 rows reassigned to KV-LANE 33 / S81-LANE 33 / QC-HEAD-LANE 2 | EXTRACTED | fixed in the owner column only |
| Signed-record disagreements | 129 | 129 classified (113-114 differ on the same database, 15-16 blank); reconciliation not done | EXTRACTED | partial |
| Two-running KV rows | 9 | kv3_pv, kv3_pv_v6n, kv3_pc_v1 r8f64f1de3 | EXTRACTED | better |
| S81 column merge | Full7 in detail route | Full7 ended: 564 shorts, PG FAIL; Full3 final layer overflow 1,266,732 | EXTRACTED | answered: not usable |
| HEAD T4 tile cut | prep only | 851 cut, 234 fixed, 106 routed, 105 clean (12:16) | EXTRACTED | better |
| T3 tile cut | - | 778 of 851 routed, unchanged from 07:43 to 12:05 | EXTRACTED | stalled |
| T3 mergetest merge silent | 7.5 h | 12.0 h (NOPROG-WATCHDOG 11:31) | EXTRACTED | worse |
| Lane roster | about 27 Claude lanes | KV-LANE, S81-LANE, QC-HEAD-LANE, OPS-LANE (first posts 12:00-12:10) | EXTRACTED | changed |

---

## 2. Count integrity

**C1. The "EVIDENCE" label is stronger than what was checked.** **EXTRACTED** All 737 routed rows carry basis EVIDENCE; the summary defines EVIDENCE as "hash-bound, short scan 0, powered"; 23 of the 737 have no short scan yet; `db_verified` is PASS on 64 rows and blank on the rest. **ESTIMATE** R52 found the predicate is export-only; that is still what the numbers show. Lane: OPS-LANE (tally tool), with the 23 scans split S81-LANE 14, KV-LANE 7, QC-HEAD-LANE 2.

**C2. Signed units with real DRC markers and no mark.** **EXTRACTED** Join of the 11:45 SIGNED-DRC-SWEEP2 list against the tally `die_obligation` column: HEAD hd_ctl, hd_spn_end, hd_st_turn, ot_s81_kp4_dchn; QC 42 units (cbf_q01, cbn_q00__cld7bf7197, cbn_q01__cldd6ea846, coll_ft__cla4a25d77, coll_ftc, glue, the sle_hc0 / hc1 / hc2 and sle_st_a / st_b groups, slw_hc2 / hc3, slw_st_a_v1, slw_stm_v2__cl1ca9c415, sta_cland_w1574_e_s26 and others; same set R52 listed). Codex 09:07 reports 111 distinct HEAD/QC databases under review, 46 marked and 65 other candidates. **ESTIMATE** The strict alternative of 355 understates the exposure; a second alternative "also withholding unmarked sweep positives" would be about 309 (HEAD 16, QC 87, KV 89, S81 117). It should be published as a labelled alternative, not deducted, until each is classified. Lane: QC-HEAD-LANE (classification), OPS-LANE (mark propagation into the tally).

**C3. The DRC sweep has stopped.** **EXTRACTED** Three hourly posts (09:4x, 10:44, 11:45) are identical and say "newest result row 07:55"; QC 30 of 160 never ran; 27 runs failed (HEAD 5, QC 22). **ESTIMATE** A failed or missing run is being read as "no mark", so the absence of a mark proves nothing for 57 signed units. Lane: OPS-LANE to restart, QC-HEAD-LANE to own the results.

**C4. Marked set and sweep set disagree both ways.** **EXTRACTED** Marked DRC FAIL but not in the sweep's positive list: HEAD hd_host_e, hd_host_w, hd_serdes; QC seven units (qfd_dv_s8_station_tail1_h15_n9_s11_bt3, sle_su_l1 x2, slw_hc1__cl68f9248e__cle683a076, slw_su_l0__cl1e5219ea, slw_su_l1 x2). A substring search for "DRC FAIL" gives QC 38, the published figure is 37 (the extra row is sle_sc_v1__cl115da35f, which R52 says cites a historical failure). **ESTIMATE** Either those marks come from an older run on a different database, or the sweep failed on them; each needs its database hash checked. Lane: QC-HEAD-LANE.

**C5. Same database, different signed status.** **EXTRACTED** ODB ceda73b2ce30 is counted for two KV rows of ot_qwen_tp8_pv_join_t (outline keys 85aaf398 signed yes, a837e3a5 signed no). ODB 3afdd80f74ad (ot_s81_kp4_dchn) is counted signed on both S81 and HEAD and is a sweep positive (28 markers per R52) with no mark on either row. 735 distinct databases back 737 credits. Lane: KV-LANE (pv_join), QC-HEAD-LANE (kp4_dchn).

**C6. Signed-record cross-check.** **EXTRACTED** 15 signed rows have a blank `signed_record` (S81 7, QC 7, KV 1); 114 name a different record of the same database. OPS-LANE 12:10: "full by-unit / bound-RTL / plan / ODB / corner reconciliation NOT done". Lane: OPS-LANE.

**C7. Counted S81 units whose database no longer exists.** **EXTRACTED** S81-LANE 12:00: "21 WIDEN-BIND leaf units + leaf kv t1/t3 are NO-DATABASE (rtx-pro keeps metadata-only records) ... need COORD decision rebuild vs write off". OPS-LANE 12:10: "S81 22 units with no routed database: not re-measured". **ESTIMATE** If these are counted rows, about 22 S81 credits cannot be placed in a die or re-checked; this is the largest unlabelled count risk I found and the tally has no column for it. Lane: S81-LANE to list the units and whether each is counted; COORD decision.

**C8. Columns.** **EXTRACTED** 187 S81 columns are counted with no valid merged deck; 65 have open pins on cfg7_seq; 105 cfg7-clock-open databases are held out of the count; 8 counted columns have router DRC 1-136. Owner ruling 12-09: repaired columns count at routed with marks. **ESTIMATE** The count is within the owner rule, but 48 % of S81 stage 1 rests on a merge that has not worked once (see S1). Lane: S81-LANE.

**C9. Stale marks with no live owner.** **EXTRACTED** The tally `owner` column still names COL-CREDIT 216 rows, S81-WIDEN-BIND 80, KV-PV 31, S81-SVC 30, KV-PC 24, S81-DSDV 21, KV-DISPATCH 21, QC-PLACE 17 and others; the summary's "remaining by owner" lines repeat them. Marks to clear include 154 layout-to-replace, 91 keepout, 18 slot fit, 15 no read-back, 7 old stack, 2 default parameters, 2 unverifiable hold gates, 1 NOT-EQUIVALENT (S81 dsdv_svc_sx_hrow). **ESTIMATE** No mark has been cleared since R52 (307 vs 306 clean); the owner's 12-09 instruction "other marks should be fixed and rerouted" has no measurable progress. Lane: OPS-LANE to remap the owner column; die lanes for the marks.

**C10. Old-stack credits.** **EXTRACTED** Seven counted units still use signal wire on M10 or above (HEAD hd_lep0N; KV hg_v1p2, hgi_v1 x2, hgi_v6, v7, v8); net 730 already subtracts them. No reroute record appears in the posts. Lane: KV-LANE 6, DIE-ASSEMBLY 1.

**C11. Second counter still published.** **EXTRACTED** HOURLY-WRITEUP posted "signed any plan 639 | current 495" unchanged every hour from 00:09 to 12:09 (495 = 401 + HBM 94). **ESTIMATE** Two headline numbers remain in circulation (R50-27, still open). Lane: OPS-LANE.

**C12. Explorer.** **EXTRACTED** Viewable 508 of 737; snapshot is 65 h old at this review. Owner counting rule 11-29 includes "viewable". Lane: OPS-LANE.

---

## 3. Pace against Dec 31

**EXTRACTED** Scope (owner 12-08/12-09): stage 1 on all four dies, sign-off for HEAD and QC only. Time left from 12-12 13:00 PST to the end of 12-31: 19.5 days.

| Need | Units | Per day | Observed | Label |
|---|---|---|---|---|
| Stage 1, all | 141 | 7.2 | +4 in the last 6 h; +28 in the 24 h before R52 | EXTRACTED counts, ESTIMATE rate |
| S81 | 87 | 4.5 | +4 since R52 | same |
| KV | 52 | 2.7 | 0 since R52 | same |
| QC | 2 | 0.1 | 0 | same |
| HEAD + QC signed, published basis | 32 (HEAD 3, QC 29) | 1.6 | 0 since 12-11 | same |
| HEAD + QC signed, marked basis | 78 | 4.0 | 0 | same |
| HEAD + QC signed, also clearing unmarked sweep positives | about 124 | 6.4 | 0 | ESTIMATE |
| HEAD + QC with a fresh clean sweep today | 48 of 227 (HEAD 12, QC 36) | - | - | EXTRACTED |

**ESTIMATE** Stage 1 raw count is reachable only if three family blockers break (KV PV wave unpaused, S81 DSDV example, S81 service split); the easy rows are gone: 72 of 141 are dead and KV-LANE found that three of four KV "routed, not exported" rows already have records that fail the short scan. Codex 08:50 found the same on S81: of 17 dead final paths, 14 had short-scan failures. Sign-off for HEAD and QC will not reach 227 at the present rate; without a mass method (the Codex private CLAND fixes cleared 8 blocks in one pass) it misses by a wide margin.

---

## 4. Wrong tracks and misplaced effort

**W1. KV stage-2 timing work while the KV stage-1 wave sits paused.** **EXTRACTED** KV-LANE's 13:20 post is mostly the kv3_pc_v1 reset recovery analysis (-2370 ps, one BUFx2 driving 69 reset pins) and stage-2 relaunches; KV sign-off is outside the Dec 31 scope; 21 KV units are paused. **ESTIMATE** The reset finding is a real bad-physical-design item (owner 12-07: fix now), but the first job of KV-LANE today should be to get the 20 paused PV kits running. Lane: KV-LANE.

**W2. S81 seam merge by repeated global route.** **EXTRACTED** Full3 1.27 M overflow; Full7 271,918 overflow then 437,213 violations, final 564 shorts and PG FAIL; Codex's own conclusion: "Redesign BF launch or spine landing inside source tile". **ESTIMATE** More merge routes on the same tile pins are wasted; the fix is in the tile pin plan. Lane: S81-LANE with Codex seam track.

**W3. HEAD assembly effort on a stand-in roster.** **EXTRACTED** T4 cut is "CANDIDATE ON STAND-IN ROSTER (hd_lep0N stand-in)"; hd_lep0N has no DRC-clean database (v8h 76 real markers; Codex repowered copy needs place, clock and route). **ESTIMATE** Useful as a flow proof, but the tiles around lep0N will be recut; the lep0N rebuild is the critical path and has four arms and no single owner (BLOCKERS still names HEAD-LEP0N and HEAD-FIX). Lane: DIE-ASSEMBLY to name one arm.

**W4. Retired DSDV rebuilds being run by Codex.** **EXTRACTED** dsdv_slice_c1x_C__t5 / t6 / t9 and dsdv_slice_iq_C__t1 are class RETIRED-REBUILD ("dead by design: superseded by the narrow-RTL rebuild") yet each has one running CODEX-VISUAL-1212 job. **ESTIMATE** Either the retirement is wrong or the runs are; someone must say which. Lane: S81-LANE.

**W5. Column siblings built during a family hold.** **EXTRACTED** col_h10_r0_p1 pv3d0d4d97 was NEVER-STARTED-COLUMN-FAMILY-HOLD at R52 and is now in global route under CODEX-VISUAL-1212. Owner rule 12-08: counted siblings wait for the example. **ESTIMATE** May be the family example itself; if not, it breaks example-first. Lane: S81-LANE to confirm.

**W6. Duplicates left running on purpose.** **EXTRACTED** KV-LANE: "r8e08b358d / r8898d69cf duplicates left running", both failed stage 2 with the same reset defect at 10:02-10:27. Lane: KV-LANE.

---

## 5. Checks that can pass without looking

**K1.** **EXTRACTED** GAP `fix_running = yes` and state RUNNING count any process on the unit. For 9 units the only unpaused job is tagged CODEX-VISUAL-1212 (kv3_pv_v1n: wrapper running, real kit paused; leaf t46, t67; col pv3d0d4d97, pv4cfde03b; dsdv c1x t5 / t6 / t9, iq t1); svc pvso_entry__t2_rs has two Codex jobs and a third whose tag is cut off in my read. **ESTIMATE** True production-lane RUNNING is about 28-29, not 38. Lane: OPS-LANE (GAP-AUDIT).

**K2.** **EXTRACTED** Class ROUTED-DB-NO-EXPORT-RECORD says "export + short scan + PG now"; KV-LANE found records exist and fail (hub_Wo 3 shorts, pc_v3 24 shorts and 4 open macro pins, pc_v1 r877307f5d 24 shorts). **ESTIMATE** The class infers "not scanned" from "not exported"; the 18 rows are not 18 cheap credits. Lane: OPS-LANE.

**K3.** **EXTRACTED** Exit code is not a verdict, again: seam Full7 "ot-run rc 0" with 564 shorts and PG FAIL; QC-REPIN "ENDED rc 0 FAILED"; cbf_q00_s2 strict bind died twice after the plan gate with no bind_report and no error. Lane: QC-HEAD-LANE (cbf), S81-LANE (seam).

**K4.** **EXTRACTED** die_sta refuses a die top that instantiates standard cells; QC-HEAD-LANE wrapped the 28 hold buffers as fake parts and labels the result ESTIMATE-grade; no ctree.spef. **ESTIMATE** No HEAD die-level hold verdict can be called EXTRACTED until the tool reads real top cells and clock parasitics. Lane: HEAD-STA / QC-HEAD-LANE, tool fix OPS-LANE.

**K5.** **EXTRACTED** macro_short_waiver.py strips escapes on one side only (Codex 03:12: 2 own-pin hits vs 1). Lane: OPS-LANE.

**K6.** **EXTRACTED** Short-scan "expected pins" were hardcoded per R52; no post today reports a fix. **ESTIMATE** Still open. Lane: OPS-LANE.

**K7.** **EXTRACTED** PROGRESS-WATCH 08:41 and 09:42: autopilot TICK-DEAD since 08:13; no recovery line in the tail. UNIT-FAIL 12:25: intel2 ot-push-wave-config.service failed. **ESTIMATE** If the tick is still dead, nothing classifies or launches from the queue; unverified here. Lane: OPS-LANE.

**K8.** **EXTRACTED** ot-autoclean timer exists only on intel2; "mechanism not located, by-design not proven" for the other seven hosts. Lane: OPS-LANE.

---

## 6. Lanes and jobs: stuck, duplicate, ownerless, conflicting

**L1. KV PV wave paused at zero CPU.** **EXTRACTED** 20 dpkit containers (epyc7: v12, v1e, v2ne, v3n, v4, v4e, v6e, v6ne, v8, v8e, pve; epyc8: v4ne, v5, v5e, v5n, v5ne and the v4n wrapper; epyc14 v2e; intel2 v3e) show PAUSED, cpu 0.0 h. Fairshare on epyc7: 110/192 threads, 286 GB available, "paused by others 17 jobs 2 GB". BLOCKERS: "0 running, 10 paused-only ... same 10" and "if same stays high for 2 runs the family is starved". **ESTIMATE** They were paused at launch by something other than fairshare (disk-rate state or a FLEET auto-hold) and nobody owns the resume; admission should be memory only (owner 12-03). Lane: OPS-LANE to find and lift the pauser, KV-LANE to confirm each resumes.

**L2. kv3_hub_Wi paused 61.4 h; kv3_hub_C dead since 12-09.** **EXTRACTED** GAP rows. Lane: KV-LANE.

**L3. S81-LANE is passive.** **EXTRACTED** 12:00 post: "no job started, nothing stopped ... Next: no change by me; waiting on FLEET memory and the DSDV lepw_mus example ... Will re-census on request." It owns 87 open units: 57 dead, 21 running (8 of them Codex-only), 6 never started, 3 paused. **ESTIMATE** One lane cannot work columns, services, DSDV and leaves at once; owner 12-11 says independent work gets its own lane. If the roster is fixed at four, COORD should say which S81 family goes first. Lane: S81-LANE; COORD decision.

**L4. Never-started service types need a split nobody owns.** **EXTRACTED** svc_hi_dsdv_svc_pvso_entry__t2: "SPLIT-NEEDED est 6,758,234 flat std cells > 400,000: split the type"; four rows never started since 12-10. Lane: S81-LANE.

**L5. Stagnant placements.** **EXTRACTED** svc_lo_dsdv_svc_rs__t7 stagnant 16.1 h (31 CPU-h), rs__t1 6.4 h, both with placement overflow rising (0.22 -> 0.37 / 0.45); svc_lo rs__t3 is classed SUPERSEDED but has a running kit. Lane: S81-LANE.

**L6. Plateaued routes flagged cancel-eligible and still listed.** **EXTRACTED** leaf t52 and t33 (83 violations, flat 3 h), kv3_pv_v6n and v2n (76), hd_lep0N on epyc10 (123), bk_sel__t2 (2764). Notices went to dead lanes. Lane: S81-LANE, KV-LANE, DIE-ASSEMBLY.

**L7. Hung jobs.** **EXTRACTED** NOPROG: epyc7 "scan" 9.5 h; slw_su_c__cl19bb38ef s2close.queue 7.7 h; epyc13 col_h9_r1 pvc382fb14 and col_h9_r0_p1 pvb49c16c8 with no stage log and idle CPU for 3.5-4.6 h; kv3_pv_v6n s2close 1.2 h; leaf t38. T3 mergetest merge silent 12 h. Lane: OPS-LANE to route, die lanes to act.

**L8. Notices go to dead lanes.** **EXTRACTED** SMELL-WATCH addresses KV-INT-R3, S81-INT-R3, QC-INT-R3, PLACE-HEAD, PC-REBUILD, QC-CL622B, ATTEND; PLATEAU-ACT addresses S81-ALLFIX-INT, S81-GRT-OVERFLOW; NOPROG-WATCHDOG addresses DIE-S1-OTHERS and PLACE-S81-SVC; KIT-WAVE names "reviewer lane COORD (fallback INT-R3)"; CBC-RULES copies four dead lanes. **ESTIMATE** Every structural-smell and plateau notice since noon lands nowhere. Lane: OPS-LANE (one alias table for all watchers).

**L9. BLOCKERS contradicts itself on ownership.** **EXTRACTED** Owner column says KV-LANE / S81-LANE while the next-action text of the same rows says "[was X; reassigned OPS-LANE 12-12]"; die-level rows still name HEAD-LEP0N, HEAD-FIX, DIE-S81-KV, SIGN-HQ-PG, KV-REFLOW, S81-DSDV-REBUILD; one row lists "QC-HEAD-LANE + QC-HEAD-LANE". Lane: OPS-LANE.

**L10. No named owner for the S81 and KV die assemblies.** **EXTRACTED** BLOCKERS rows S81-DIE-DETAIL-ROUTE, END-TO-END and RESET-AND-RELAY name DIE-S81-KV a6a4af799301847ec; the new roster has no such lane and no post from it appears in the tail. **ESTIMATE** S81 and KV die work is ownerless unless S81-LANE and KV-LANE take it explicitly. COORD decision; default S81-LANE and KV-LANE.

**L11. QC-HEAD-LANE load.** **EXTRACTED** Its pickup covers three items (cbf_q00_s2 bind, sle_ctl, HEAD hold timing) and lists as untouched: hd_lep0N, the QC marker list, six QC su parents ("need owner method"). The tally shows 27 unsigned QC and 3 unsigned HEAD stage-1 units under dead owners (QC-PLACE 16, QC-STAGE 5, ATTEND 3, SIGN-QC-HEAD 3, HEAD-FIX 3). **ESTIMATE** The only lane on the Dec 31 sign-off scope is the most overloaded. COORD decision on a split; otherwise QC-HEAD-LANE.

**L12. QC-REPIN loop.** **EXTRACTED** The same "sle_sc_v1__cl7479a5ec ENDED rc 0 FAILED: clock: pair dump failed" line is posted hourly 05:10-11:10. Codex has a private signed-profile record for the same unit (e0cfcd079b83). Lane: QC-HEAD-LANE.

**L13. Two arms on sle_ctl.** **EXTRACTED** epyc7 route 47 CPU-h and a new epyc14 Codex CTS arm; SMELL 12:01 overflow 14,249 at iteration 10 on epyc8. Lane: QC-HEAD-LANE.

**L14. HG routes.** **EXTRACTED** Six kv3_hg routes at 60-132 CPU-h (five on intel2, the example hg_v1p5 on intel3); three siblings stopped at overflow 9,413-9,942; varCongFix bind has 4 EMIT errors (reset relays absent), fix chain started 19:56Z. **ESTIMATE** Siblings were launched before the example routed. Lane: KV-LANE.

**L15. Old waiters.** **EXTRACTED** ORPHAN-WATCH: TOOL-SINKLAT pgrep waiters 181-182 h old on epyc7. Lane: OPS-LANE.

**L16. Holds.** **EXTRACTED** PROGRESS-WATCH 07:21: S81 198 holds, 141 overdue, 19 eligible rows with no wave launch for 443 min; KIT-WAVE WAIT-STRUCTURE rows "missing the receipt named in the hold text". Lane: S81-LANE.

---

## 7. Capacity, disk, memory, safety

**F1. epyc9 memory.** **EXTRACTED** 12:51 die-memwatch: 6 % (62 GB) with four die-class units; 12:52: 49 GB; earlyoom fires at 3 %; "pausing frees nothing"; 13 fairshare-paused jobs hold 520 GB; the HEAD T4 cut (--mem 200) and T3 / T4 route workers run there. **ESTIMATE** The one Dec 31 die job is on the host most likely to hit the killer; S81 stage-2 containers of 41-46 GB each (outside the Dec 31 scope) hold the memory. A stop needs owner OK under "pause never kill"; at minimum no new admission and no resume there. Lane: OPS-LANE; COORD / owner decision.

**F2. Disk floors within hours.** **EXTRACTED** epyc14 149 GB at 12:41 "floor 50 GB in 4.6 h", 135 GB at 12:50; epyc7 335 GB falling 52 GB/h "floor in 5.5 h", top writer CODEX-VISUAL-1212 at 33 GB/h; epyc8 142-156 GB, new launches already stopped. Free elsewhere: epyc10 1.2 TB, epyc13 851 GB, epyc9 760 GB. OPS-LANE: "Cruft candidates by evidence: none proven; nothing deleted"; possible epyc8 candidates kw45 299 GB, kv-int-r4 204 GB, token-ds-v6-retime-1126 185 GB, SVC-ARRIVAL 185 GB. **ESTIMATE** Without a deletion or a move decision today, the T3 / T4 cuts on epyc14 and the PV wave on epyc7 / epyc8 stop tonight. Owner rule 12-06: export never blocked by disk, radical cleanup. Lane: OPS-LANE; Codex tracks to move private trial output to epyc10 / epyc13.

**F3. Idle capacity next to saturation.** **EXTRACTED** epyc13 45/192 threads with 581 GB memory and 851 GB disk; epyc14 58/192; epyc10 220/192 (over the cap, load 199 on 96 threads). BLOCKERS: 226 containers, 71 paused; "other 102 run / 47 paused" against 35 in route. **ESTIMATE** About 695 job threads are free while 91 jobs are paused; 102 running containers are not in any place-and-route stage (wrappers, probes, sweeps, watchers). Lane: OPS-LANE.

**F4. Swap.** **EXTRACTED** intel2 swap free 0 GB; epyc10 1 GB. Lane: OPS-LANE.

**F5. Agent and post waste.** **EXTRACTED** Repeated unchanged posts: HOURLY-WRITEUP 13 times, DIE-ASSEMBLY watch line "FT4 chain failed 08:59 UTC" 15 times, QC-REPIN 7 times, SIGNED-DRC-SWEEP2 three identical multi-kilobyte lists, DIE-QC disk line every 30 min, COORD file dominated by FLEET lines. **ESTIMATE** Change-only posting (R50-71) is still not done. Lane: OPS-LANE.

---

## 8. Die size and replication outlook

**D1. S81 die size.** **EXTRACTED** Owner accepted 33.90 x 26.53 mm, limit 34 x 28. R52: q6 34.24 mm, q7 34.55 mm with bind errors and 134 of 403 types changed, 68 counted; q8 infeasible in 14 of 15 requests. No post in today's tail gives a newer S81 outline. **ESTIMATE** The S81 die is over the recorded limit with no accepted plan and no owner (L10); each outline change puts counted types at risk. The owner asked for the size to be reported after each change. Lane: S81-LANE; COORD to report to the owner.

**D2. KV die.** **EXTRACTED** Must stay within 26 x 33 mm. Tally notes outline changes such as "1200.96x1036.8 -> 3741..." on counted hgi types; F8 plan bound with 0 errors but 226 nested open-input warnings and a stale parameter pair (R52); varCongFix not clean. **ESTIMATE** No adopted KV outline is evidenced; 23 KV credits are "layout to be replaced". Lane: KV-LANE.

**D3. QC cbf_q00_s2.** **EXTRACTED** Record outline 1952.64 x 3352.32 vs plan slot 1235.52 x 2531.52; in-slot spread attempt had no effect (wrong knob); generator comment says it "needs a shape change"; Codex E7 trial reaches overflow 3,638 (limit 999). **ESTIMATE** May force a QC slot change. Lane: QC-HEAD-LANE.

**Outlook per die (all ESTIMATE, built on the EXTRACTED figures above):**

- HEAD: types 32 of 32 routed. Signed 29 published, 20 after marks, 16 after unmarked positives, 12 with a fresh clean sweep; 27 of 29 signed carry some mark. Die: T4 at 106 of 851 tiles routed (about 20 per hour over the last two hours, so more than a day to finish), T3 stuck at 778, no merge, all-layer scan, PG or export. Hold: 120 negative ends in six types on the T3 candidate. Achievable by Dec 31 only if lep0N gets one owner this week.
- QC: 193 of 195 routed. Signed 166 published, 129 after marks, about 87 after unmarked positives, 36 fresh clean. Sign-off for 195 is the least likely Dec 31 item.
- S81: 387 of 474. 187 columns have no merge path; 87 open with three family examples outstanding (DSDV lepw_mus, service split, column flats); about 22 leaf databases missing. Raw count may approach 474; a replicated die will not.
- KV: 125 of 177 (119 net). All 30 PV rows depend on the F8 wave now paused; hg example at 132 CPU-h in route. Reachable if L1 is fixed today.

---

## 9. Codex tracks

**X1. Adoption backlog.** **EXTRACTED** Private candidates posted today, each "no production change": kv3_hub_Wo edf4290de338 (3 shorts -> 0, PG pass; KV-LANE re-hashed it and started an independent stage-1 check); gunit__t1 PG closure f26c39ce91ca (PG and short scan pass); leaf t22 detail route 0 violations (stage-1 scan pending); col_h9_r2 pve3ab90e7 stage-1 gates pass (PRL hook missing); seven QC SLE CLANDs 10 -> 0 markers and sta_region_nb0_h17_n7_s8_bt3 1 -> 0; sle_sc_v1__cl7479a5ec private signed profile e0cfcd079b83; svc rs__t2_att 6688cc8d2f38; hd_lep0N repowered 8920bf745865; v1n placement trial. **ESTIMATE** That is up to 4 stage-1 credits and 9 DRC clears waiting only on a lane's independent check. Each needs an adopter and a date: KV-LANE (Wo), S81-LANE (gunit, t22, pve3ab90e7, t2_att), QC-HEAD-LANE (CLANDs, sta_region, sle_sc_v1), DIE-ASSEMBLY (lep0N).

**X2. Posting under dead lane names.** **EXTRACTED** Codex posts appear in HEAD-LEP0N, COL-CREDIT, KV-AREA-HUB, KV-DISPATCH, S81-SVC, S81-DSDV-REBUILD, PLACE-S81-SVC, QC-PLACE, DIE-QC files. **ESTIMATE** New lanes do not read those files. Codex tracks should address KV-LANE / S81-LANE / QC-HEAD-LANE.

**X3. Resource use.** **EXTRACTED** CODEX-VISUAL-1212 is the top writer on epyc7 (33 GB/h, 342 GB held) and writes 8 GB/h on epyc14; it has jobs on 29 open units. **ESTIMATE** Private trials are consuming the two hosts nearest the floor. Lane: Codex tracks with OPS-LANE.

**X4. Unassigned Codex findings.** **EXTRACTED** PV visual review: v1n port-to-station runs up to 4.4 mm, clock tap loads up to 8,295; "reject as ECO" for the SRAM move; HG D8 alignment on hold. **ESTIMATE** These are structural PV findings on the same types the paused F8 wave will route; KV-LANE should decide before those kits resume which findings change the kit.

---

## 10. Earlier review items still not done (R50 / R52)

**EXTRACTED** evidence of closure today exists only for: cleaner copy on all hosts (R50-29/59 partly), GAP dead-owner column (R50-60), two stale KV duplicates stopped (R50-64 partly), signed-record disagreement classified (R52, partly).

**ESTIMATE** Still open with no receipt in these files:

| Item | State today | Lane |
|---|---|---|
| R52 export-only predicate labelled EVIDENCE (Codex R50-02) | open, 23 unscanned | OPS-LANE |
| R52 45 unmarked positives (R50-13 "worse") | now 46 by my join | QC-HEAD-LANE |
| R52 complete marker geometry lists | no receipt | QC-HEAD-LANE |
| R52 DIE-BOUND mismatches (sta_cland_w515_s_s10, sle_su_l0__cl7a55c676) | first re-pinned per Codex 09:07, still blank signed record and 3 real markers | OPS-LANE |
| R50-19 old-stack reroutes | 7 still counted | KV-LANE, DIE-ASSEMBLY |
| R50-22 explorer snapshot | unchanged | OPS-LANE |
| R50-23 marks growing | 430 routed carry a mark | all die lanes |
| R50-26 blank signed references | 15 | OPS-LANE |
| R50-27 / R50-38 639/495 and stamps | unchanged | OPS-LANE |
| R50-28 62 aliases, 15 no read-back, 1 not equivalent | unchanged | OPS-LANE, S81-LANE |
| R50-10 / Codex R50-25 S81 outline over 34 mm | no newer plan | S81-LANE, COORD |
| R50-09 / Codex R50-24 column merge | failed (564 shorts) | S81-LANE |
| R50-01 / Codex R50-15 HEAD access-point failures (30 on 18 types) | no receipt; T4 used swapped abstracts | DIE-ASSEMBLY |
| R50-03 / Codex R50-18 HEAD die hold, all groups, real clock parasitics | tool gap (K4) | HEAD-STA |
| R50-04 / 05 QC six su parents FF hold | "need owner method" | QC-HEAD-LANE, COORD |
| R50-44 cbf_q00_s2, sle_ctl | both still open | QC-HEAD-LANE |
| R50-45 QC-REPIN repeats | still repeating | QC-HEAD-LANE |
| R50-47 37 QC keepout marks | 37 | QC-HEAD-LANE |
| R50-30 / 37 / 48-53 fleet thresholds, admission, disk floors | disk worse | OPS-LANE |
| R50-57 / Codex R50-52 orphan dispositions | 182 h waiters remain | OPS-LANE |
| R50-67 silent rows | new set, T3 merge 12 h | OPS-LANE |
| R50-68 / 69 / 74 owner-decision ledger, R49 close-out | OWNER-RULES tail ends 12-11 | COORD |
| R50-71 change-only posts | not done | OPS-LANE |
| Codex R50-34 hub_C, PC gaps | hub_C dead, 8 PC open | KV-LANE |
| Weak-control regressions list (R52 last block) | no receipt | OPS-LANE |

---

## 11. Assignment summary by lane (ESTIMATE)

- **OPS-LANE**: L1 pauser, F1-F4, C1, C3 restart, C6, C9 owner remap, C11, C12, K1, K2, K5-K8, L7-L9, L15, F5.
- **KV-LANE**: L1 confirm resumes, L2, L14, W1, W6, C5 pv_join, C10 (6 old-stack), D2, X1 Wo, X4, 7 scans.
- **S81-LANE**: L3-L6, L16, W2, W4, W5, C7, C8, D1, X1 (gunit, t22, pve3ab90e7, t2_att), 14 scans, NOT-EQUIVALENT dsdv_svc_sx_hrow, S81 die ownership.
- **QC-HEAD-LANE**: C2, C4, L11-L13, K3 cbf, D3, X1 (CLANDs, sta_region, sle_sc_v1), 27 + 3 unsigned units, 37 keepouts, six su parents.
- **DIE-ASSEMBLY**: W3 one lep0N arm, T3 stall and merge silence, C10 hd_lep0N, HEAD access points.
- **HEAD-STA**: K4, full-group FF and TT on the real roster.
- **Codex tracks**: X2 address live lanes, X3 move output off epyc7 / epyc14, W4 / W5 state intent, seam pin-plan redesign.
- **COORD (decisions only)**: C7 rebuild or write off, F1 stop under owner OK, L3 / L11 lane split, L10 die owners, D1 report S81 size to the owner.

## 12. Limits of this review

**EXTRACTED** I read all of STAGE1-SUMMARY, PUBLISHED-COUNT, FAIRSHARE-STATUS, OWNER-RULES-tail, R52 in full; STAGE1-TALLY and GAP-UNITS by script; BLOCKERS first 40 rows trimmed; post tails trimmed per line (long lines cut), with the new-lane, COORD, DIE-ASSEMBLY, Codex and sweep posts read most fully. The two R50 reviews were read only through R52's disposition matrix. **ESTIMATE** Items stated as "no receipt" mean none in these files; a receipt may exist on the hub.
