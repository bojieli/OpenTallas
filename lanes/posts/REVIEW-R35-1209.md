# REVIEW-R35 (independent, read-only; bundle read 18:55 PST 12-09)

Evidence paths are relative to `hub/lanes/` unless they start with `hub/` or `hosts.txt`. Nothing was written, launched or contacted.

Labels used:
- **EXTRACTED**: read in a bundle table or post.
- **SAYS**: a post or the brief states it and the artifact is not in the bundle.
- **ESTIMATE**: my arithmetic.
- **JUDGEMENT**: my reading.

This review runs on Sonnet. R34 is the baseline.

## 0. Headline
- **Count (EXTRACTED, `PUBLISHED-COUNT.txt` 18:51):**
  - Signed off 384 (S81 116, HEAD 27, QC 152, KV 89). It has not moved since 01:44, which is 17 h.
  - Routed (stage 1) 537 (S81 208, HEAD 32, QC 189, KV 108). Net is 524 after removing 12 old-stack credits and 1 unverified signed-flag credit.
- **Stage 1 since R34:** 536 to 537 in 3.8 h. This is net of a landing-gate demotion of 10 columns at 16:05 (S81 209 to 199), so gross intake was about 16 rows.
- **Dec 31 (JUDGEMENT):** all four dies routed plus HEAD and QC signed off is under 5 %. No die route exists (0 of 4). No die sign-off has started (0 of 2).
- **Most urgent (EXTRACTED):**
  - epyc14 scratch is falling about 180-215 GB/h and the cleaner freed 0 (section 5).
  - Fable lane successors have posted nothing that takes over jobs, waivers or watchers (section 3).
  - `OWNER-RULES-1206.md` still ends 12-08 17:42 (third review running).
- **Capacity:**
  - 796 of 1,600 cap threads run (50 %; 689 at R34).
  - epyc13 runs 17 of 192 threads at load 16 while epyc14, epyc9 and intel3 sit at 1.5-2x their cores.

## 1. R32-R34 items: done / not done
| item | status | evidence |
|---|---|---|
| epyc13 hold lifted | DONE (SAYS plus journal read). The host is not used: 17 of 192 threads. SMART still not run. | `posts/ALL.md` 18:36, `FAIRSHARE-STATUS.txt` |
| Column landing check before counting (R34 1.1) | PARTLY. 10 columns demoted 16:05, 22 down to 18 counted. Of those 18, 15 still have deck=none, 5 have PRL=no and 2 are not audited. Only 3 have deck PASS. | `COUNT-CHANGES.tsv`, `COLUMN-ROSTER.tsv` |
| PRL header generated (1.3) | DONE: "yes 26, no 37" matches the rows. | `COLUMN-PRL-AUDIT.tsv` |
| Intake added, not replaced; die-bay read-back gate (new) | DONE as a gate. `DIEBAY-READBACK.tsv` has 0 rows, so no read-back has ever run. | `DIEBAY-GATE.tsv` |
| HEAD channel decision (R4) | PARTLY. COORD kept the channel on 12-09 12:59 with a condition (channel-local overflow after GRT2). It is not in the owner file and there is no GRT2 number yet. | `posts/COORD-DECISIONS-1209.md` |
| HEAD fresh check_drc on rebuilds | PARTLY. 2 of 4 classified (59 and 32 markers, "REAL 0"). ctl (582) and host_e (143) are still running. | `posts/HEAD-FIX.md` 18:05 |
| PV example (W7, C1, C2) | PARTLY. pv_v12e_pv2 placed 18:49. Route waits for a `LOOK_GO` file the lane writes. `sitecheck_rc=1` is now explained (25 sites near macro edges). `lattice_points_without_room=102` is not. | `posts/PLACE-KV.md` 18:49 |
| Stage-2 closer setup repair (KV core-tx) | DONE on main (`11022e43216b`). Result is not in yet. | `posts/COORD.md` 18:45 |
| `acl.odb` written with rc 0 (C4) | NOT DONE. The 18:48 AUTO-CLOSE row on `pv5752c4ff` still prints "wrote no certified acl.odb (rc 0)". | `posts/AUTO-CLOSE.md` |
| Headline in HOURLY, OPS, SIGN-RATE (R34 1.8) | NOT DONE (ninth review). They print "635 any / 478 current, +0/+0". | `posts/HOURLY-WRITEUP.md` 18:09, `posts/OPS-WRITEUP.md` 18:14, `SIGN-RATE.tsv` |
| `hub/MILESTONES.md` | NOT DONE (ends 12-06). | file |
| `HOLD-PROBLEMS.tsv` | NOT DONE (header only). | file |
| `DIE-FIT.tsv` | NOT DONE. Dated 12-08 17:58, 31 h old. | file |
| `OWNER-RULES-1206.md` | NOT DONE. The file ends at 12-08 17:42, so these are absent: the Dec 31 scope, the S81 34 x 28 mm cap, example-first, and the later owner rulings listed in memory. | `hub/OWNER-RULES-1206.md` |
| QC 22-row checks and `BLOCKERS.tsv` hand rows | PARTLY. Blockers regenerated 18:20, but the class list still has old classes with `fix_running = no`. | `BLOCKERS.tsv` |
| epyc14 scratch prune (D1) | NOT DONE (section 5). | |
| Die sizes posted for KV, QC and the S81 frame | NOT DONE. | |
| No-progress watchdog stops by `ot-heavy-stop` | FIX IN PROGRESS only. The audit found 3 stopped jobs that could have signed. | `posts/FLEET-OPS-R.md` 16:11 |
| Mixed time bases | NOT DONE. S81-SVC and PLACE-S81-SVC post headings "2026-12-10" with no time, and it is 12-09. | `posts/S81-SVC.md`, `posts/PLACE-S81-SVC.md` |
| Codex PID 4053287, ES2 acknowledgement, merge item 80f3985178af | NOT DONE. COORD "not decided here (owner)". | `posts/COORD-DECISIONS-1209.md` |
| Fail-closed missing reports | NOT DONE. Only the generic checks fixed so far. | |

## 2. Count integrity
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| 1 | The headline 537 / 384 counts marks: 93 layouts to be replaced, 85 keepout, 43 slot-fit, 55 pin-scan pending, 12 old-stack, 14 router DRC above 0, 71 signed-flag-only and 273 of 384 signed with no mark. There is no "clean routed, no mark" figure. HEAD `hd_lep0N` is counted at routed with 1,486 fresh bare DRC markers and is also on the old stack. | `STAGE1-SUMMARY.txt` | EXTRACTED | RECORDS-HYGIENE (tally owner) | Publish a "clean routed" line beside 537, and an "unmarked signed" line. |
| 2 | 15 of 18 counted columns have no landing or deck run. 5 are PRL=no (stock 24 nm table) and 2 are not audited. All 5 PRL=no are still counted. | `COLUMN-ROSTER.tsv`, `COLUMN-DECK.tsv` | EXTRACTED | COL-CREDIT, MDRC-CORES | Hold the 5 PRL=no and 2 unaudited until audited or re-routed; run landing on all 15. |
| 3 | `pv5752c4ff` attempt 6 is counted as routed and ran stage 2 at TT -264 ps with 3,053 internal hold ends. The loop's register, clock and pads steps all failed. | `posts/AUTO-CLOSE.md` 18:48 | EXTRACTED | COL-CREDIT, AUTO-CLOSE | Do not spend stage 2 on S81 columns (see 4.1). Audit that the stage-1 record has no defect in common with attempt 5. |
| 4 | 198 routed databases have no stage-1 record (S81 179, KV 15, QC 3, HEAD 1). Only 9 of the 179 S81 ones are running, 8 are paused-only and 3 are queued-only. About 159 of them have no work in flight. The count was 195 at R34. | `BLOCKERS.tsv` 18:20 | EXTRACTED | COL-CREDIT (157), KV-PC (9), AUTO-EXPORT | This is the largest stage-1 lever, but only after item 2. Backfill scan, PG and records for the column rows with landing. |
| 5 | Pin scans pending: 55 in the summary (60 at R34). The number is falling slowly. | `STAGE1-SUMMARY.txt` | EXTRACTED | RECORDS-HYGIENE, STACK-TOOLS | Drain. Reconcile with the RECORDS-HYGIENE count of 28. |
| 6 | Equivalence pending is 354 of 537 and not equivalent is 7. The counts are consistent with the owner's "equivalence later" rule. The risk is that nothing counts the 7 non-equivalent routed units as defects. | `STAGE1-SUMMARY.txt` | EXTRACTED | QC-PLACE, S81-DSDV | List the 7 as defects with a repair or retire owner. |
| 7 | QC `qfd_dv_s5_ctl_repair4_leaf` was added at 18:51 and is on the NOT-EQUIVALENT list. | `COUNT-CHANGES.tsv`, `STAGE1-SUMMARY.txt` | EXTRACTED | QC-PLACE | Say whether the repair record keeps the count or replaces it. |
| 8 | HEAD `hd_tile` was added at 18:51 with router DRC 1 and the known defect C-CORE-BUILD-TIMING (signed with core libs whose databases no longer exist). HEAD `drc_truth` classifies everything into non-real classes (REAL 0 on both classified records), with no negative control. | `COUNT-CHANGES.tsv`, `posts/HEAD-FIX.md` | EXTRACTED; JUDGEMENT on the classifier | HEAD-FIX, SIGN-QC-HEAD | Run the classifier on a database with a known real violation before using "REAL 0" to waive. |
| 9 | `DIEBAY-GATE.tsv` lets every record that existed when the gate was written pass without a read-back ("databases credited ... are the listed ones"). Batch-1 sibling t27 is not in the gate list. | `DIEBAY-GATE.tsv` | EXTRACTED | RECORDS-HYGIENE, S81-WIDEN-BIND | Run read-backs on the grandfathered counted databases too, or label them "no read-back". Add or explain t27. |
| 10 | The HOURLY and OPS writers keep printing 478 current. | | EXTRACTED | HOURLY-WRITEUP, OPS-WRITEUP | Print the published headline. Merge the two writeups. |

## 3. Lanes, jobs and the Sonnet swap
Five Fable lanes were replaced at 18:35-18:58. The bundle shows no handover post that lists jobs, waivers or watchers.

| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| 3.1 | S81-WIDEN-BIND has no post after 18:03 (about 52 min). Its 11 batch-1 chains on epyc9 depend on a watcher it wrote and a waiver (`OT_GRT_ABORT_FINAL_OVF=1200` on the t43 second floor). The rule "first DRC-clean routed wins, the other stopped by unit" still needs an actor. No post says the successor owns them. | `posts/S81-WIDEN-BIND.md` 346-362 | EXTRACTED; JUDGEMENT on the gap | S81-WIDEN-BIND (successor), COORD | The successor posts a handover table: chains, watcher PID, waivers, who stops the losers. |
| 3.2 | PLACE-S81-LEAF posts only timer lines since 17:00 and repeats dead arms (a37-court, b57-growN, st41-ft1). 15 sibling kits sit at `prep` for 50 min. The `st14-slot` detailed route (launched 16:21 after a global route of 0) shows FAIL_route in the watch line with no result post. The t43 second-floor waiver route (since 16:10) also has no result post. | `posts/PLACE-S81-LEAF.md` 18:00-18:45, `posts/S81-WIDEN-BIND.md` 348-349 | EXTRACTED | PLACE-S81-LEAF, S81-WIDEN-BIND | Post t14 and t43 outcomes; drop dead arms from the watcher. |
| 3.3 | Multiple arms run on one unit: t43 (3), t41 (3), t57 (3), t3 (4 named a37). Only t43 has an announced stop rule. | `posts/PLACE-S81-LEAF.md` | EXTRACTED | PLACE-S81-LEAF | Add a stop-by-unit (pause) rule for t41, t57 and t3. |
| 3.4 | The KV-PV and KV-PC lanes are silent: last posts 16:03 and 16:02. They own 55 open KV units (31 and 24). The 3 h live-lane window in `GAP-AUDIT/live_lanes.txt` drops them at about 19:02, after which those units have no live owner. The PV example work moved to the PLACE-KV-PV successor. | `posts/KV-PV.md`, `posts/KV-PC.md`, `GAP-AUDIT/live_lanes.txt` | EXTRACTED | KV-PV, KV-PC, PLACE-KV | State which lane owns pv and pc rows after the swap. |
| 3.5 | `live_lanes_extra.txt` counts S81-BLOCKS, S81-LEAF-ERR, S81-COLUMNS, HEAD-BLOCK, QC and KV as "always live". Blocker owners therefore point to lanes that do not post (for example S81-COLUMN-SEAM-MERGE-NEVER-RUN to S81-COLUMNS). | `GAP-AUDIT/live_lanes_extra.txt`, `BLOCKERS.tsv` | EXTRACTED | GAP-AUDIT, COORD | Drop dead names from the always-live list; reassign their classes. |
| 3.6 | Large dead classes still have `fix_running = no`: about 75 S81 units in DEAD-AFTER-CTS / GRT / PLACE / TERMINATED (S81-SVC, S81-WIDEN-BIND, COL-CREDIT, S81-DSDV) and about 45 KV units (KV-PV, KV-PC, KV-DISPATCH). | `BLOCKERS.tsv` | EXTRACTED (my sums are ESTIMATE) | S81-SVC, S81-WIDEN-BIND, S81-DSDV, COL-CREDIT, KV-PV, KV-PC, KV-DISPATCH | Relaunch or disposition each row today. |
| 3.7 | DIE-ASSEMBLY runs two hedge arms (A: serial, B: parallel) on epyc14 and plans to "stop the loser by exact PID". | `posts/DIE-ASSEMBLY.md` 17:28 | EXTRACTED | DIE-ASSEMBLY | Pause, never kill (owner rule). |
| 3.8 | HEAD hd_serdes full rebuild was `NOT RUN` at 16:10 because epyc13 was held. The hold was lifted at 18:36. No post says it was relaunched. | `posts/HEAD-FIX.md` | EXTRACTED | HEAD-FIX | Launch now (10-20 h per stage). |
| 3.9 | The H8LX bound gate (S81-SVC) ran 11.4 h before ending with a bind failure (84,006 tied bits). A bisect started. | `posts/S81-SVC.md` | EXTRACTED | S81-SVC | Add an early-fail check on tied-bit counts before the long gate. |
| 3.10 | The PLACE-QC `sle_ctl` stage-1 resume was overridden by the runner's auto-resume: placement re-ran for 4 h. The QC-PLACE v4d kit directory was cleaned before its database was used. | `posts/PLACE-QC.md` 97-98, `posts/QC-PLACE.md` 70 | EXTRACTED | PLACE-QC, QC-PLACE | Keep kit directories until the owner confirms export. |
| 3.11 | Codex: no post in the bundle. PID 4053287, ES2 acknowledgement and the merge item are open. The paused `CODEX3-HICHAIN t69-stretch` (78 GB class) has no owner. | `posts/COORD-DECISIONS-1209.md`, `posts/FLEET-OPS-R.md` 16:05 | EXTRACTED | COORD, MERGE-QUEUE | Name an owner; write a cover brief for the next limit. |

## 4. Wrong tracks, overclaims, checks that can pass without looking
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| 4.1 | Stage-2 work on S81 and KV units is outside the Dec 31 scope (stage 1 on all four dies, sign-off on HEAD and QC only). Examples are the column `pv5752c4ff` at -264 ps, S81 leaf t40 `s2close`, and KV `qkd_hr_core_tx` stage 2. These take CPU shares equal to builds. | `posts/AUTO-CLOSE.md`, `posts/SIGN-KV.md` | JUDGEMENT (owner scope in memory) | AUTO-CLOSE2, SIGN-KV | Queue HEAD and QC stage 2 first. S81 and KV stage 2 runs only on idle capacity. |
| 4.2 | The loop proceeds when the register step writes no database (rc 0). | `posts/AUTO-CLOSE.md` 18:48 | EXTRACTED | AUTO-CLOSE2 | Non-zero exit when no database is written. |
| 4.3 | Two HEAD stage-2 results fall back to a CTS rebuild: `hd_st_str` (585 internal hold ends, -190 ps) and `hd_st_n3_transit` (12 hold ends, -115.74 ps, TT +187). The loop starts a full rebuild instead of a single hold pad. | `posts/AUTO-CLOSE.md` 18:52-18:53 | EXTRACTED | AUTO-CLOSE2, HEAD-FIX | Try a hold pad first on `transit`. |
| 4.4 | The route of `kv3_pv_v12e_pv2` waits for a `LOOK_GO` file written "by the lane after viewing". The PDN stage resumed with bay script 60563c7db975 while rt has 2abc2d45b184 ("not re-applied"). | `posts/PLACE-KV.md` 18:49 | EXTRACTED | PLACE-KV (PV successor) | Log what was viewed when writing `LOOK_GO`. Re-apply or show the bay-script diff does not matter. |
| 4.5 | HEAD `hd_lep0N` arms v6 and v7: after v7, 18 main clock positions stay on macros (17 on the upper core, 1 on a tx SRAM). Owner rule 12-08 says a record fails if a spot has anything drawn. DIE-ASSEMBLY adds no reservation for the 17. | `posts/PLACE-HEAD.md` 17:22, `posts/DIE-ASSEMBLY.md` 17:10 | EXTRACTED | PLACE-HEAD, DIE-ASSEMBLY, COORD | Get a ruling on the 18, or stay on the stand-in. |
| 4.6 | The combined HEAD kit uses a stand-in `lep0N`. The real block enters by roster swap after v6/v7 route (about 02:30 12-10, ESTIMATE) as a third tile re-cut. The route candidate "12-10 midday" is on the stand-in. | `posts/DIE-ASSEMBLY.md` 16:58-17:28 | EXTRACTED facts; JUDGEMENT on the re-cut | DIE-ASSEMBLY, PLACE-HEAD | Say which stage-1 candidate of the die route counts. |
| 4.7 | The QC cutoff-1 claims (3,778 re-snapped, 134 straddlers, 1,214 legs above 405 um, relay generator) have no DIE-QC post after 17:27. Option 1 defers the relay re-cut: 878 seam-crossing legs stay over 405 um through the stage-1 route. | brief; `posts/DIE-QC.md` | SAYS | DIE-QC | Post the numbers. State the cost of a later relay re-cut on top of a QC sign-off. |
| 4.8 | S81 batch-1 siblings are counted types. A rebuild replaces a counted layout and adds 0 to stage 1. The `leaf_resite` end-stage fix was tested only from `DIE-S81-KV/tools_ep` on epyc8 and is not on main. t35 was built with it. | `posts/S81-WIDEN-BIND.md` 359 | EXTRACTED | S81-WIDEN-BIND, DIE-S81-KV | Merge the patch to main before counting records built with it. Prioritise unrouted leaf (26), svc (22), dsdv (17). |
| 4.9 | The batch-1 siblings are all on epyc9 (load 140 on 96) while epyc13 has 953 GB free. | `posts/S81-WIDEN-BIND.md` 356-357, `FAIRSHARE-STATUS.txt` | EXTRACTED | S81-WIDEN-BIND | Launch batch 2 unpinned or on epyc13. |
| 4.10 | The H8LX class is not in the stage-1 count and needs a tool change (t3, t2, t54, t6 refused by `leaf_resite`). Owner is the "LEAF-REFUSED" lane, which does not post. | `posts/S81-WIDEN-BIND.md` 354-355 | EXTRACTED | DIE-S81-KV (tool owner), COORD | Assign a live owner and date. |
| 4.11 | SVC t4_att is on its fifth floorplan, and the svc macro-lift arms (PV_UP69, PV_UP147) measure only global route. | `posts/PLACE-S81-SVC.md` | EXTRACTED | PLACE-S81-SVC | One independent look before another arm. |
| 4.12 | KV cdc_pc move was rejected by G0 and the `hub_Wi` early route reads 557. KV has 0 launches for 1,617 min with 83 holds, 48 of them without an ETA. | `posts/PROGRESS-WATCH.md` 18:12 | EXTRACTED | KV-AREA, PLACE-KV | Give every hold an ETA or lift it. |
| 4.13 | KV `qkd_hr_core_tx`: the -58.15 ps result is after 4 clock steps (gate -42). The rebuild with bays (ETA 20:30-21:30) is the record to close. Structural equivalence run 3 timed out (inconclusive). | `posts/KV-AREA.md` 17:47-17:50 | EXTRACTED | SIGN-KV | Not a Dec 31 item (see 4.1). |
| 4.14 | `t41` growth is declined correctly (15 types, 9 counted). `t6` `e6-growW` (+146.88 um west) was launched on LEAF without a die-column check. | `posts/DIE-S81-KV.md` 154, `posts/PLACE-S81-LEAF.md` 208 | EXTRACTED | PLACE-S81-LEAF, DIE-S81-KV | Check the t6 die column before any record counts. |

## 5. Disk, memory, safety, capacity
| # | problem | evidence | label | lane | fix |
|---|---|---|---|---|---|
| D1 | epyc14 scratch: 1.65 T free at 18:05, 1.5 T now (79 %). DIE-QC wrote 860 GB in the last 4 h (R34: 384). The cleaner freed 0 GB. FLEET's 18:07 check said "nothing needs deleting" by percent, not by rate. About 7-8 h to full if the rate holds. | `posts/FLEET-OPS-R.md` 18:05, 18:53; `hosts.txt` | EXTRACTED; ESTIMATE on hours | FLEET-OPS-R, DIE-QC | Prune the superseded tile trees (R34 ask, not done); report GB freed. |
| D2 | epyc14: load 191 on 96 cores, 194 of 192 cap threads (slightly over the 2x rule), 15 paused jobs (345 GB), 258 GB available. It is also the host with a 119 ms link and 0.3-1 MB/s copies. | `FAIRSHARE-STATUS.txt`, `posts/ALL.md` 17:52 | EXTRACTED | FLEET-TRIAGE | Hold new starts on epyc14. Move route workers next to the data only if the data is small. |
| D3 | Imbalance: epyc13 load 16, epyc8 50, epyc10 42, versus epyc9 140, intel3 142 on 112 cores, epyc14 191. Aggregate load is about 750 against about 800 cores. | `FAIRSHARE-STATUS.txt` | EXTRACTED | FLEET-TRIAGE | Rebalance; about 130 cores sit idle on epyc13, epyc8 and epyc10 (ESTIMATE). |
| D4 | The hub (intel2) timed out at 18:43 and 18:46 and recovered at 18:48. It runs the count writer. Its root was 81 % with 89 GB free in R34, and scratch fell 937 to 810 GB in 3 h. | `posts/HOST-WATCH.md`, `posts/FLEET-OPS-R.md` | EXTRACTED | FLEET-OPS-R | Find the stall cause. Keep heavy jobs off the hub. |
| D5 | Swap free is 4-7 GB on epyc10 and epyc14. | `BLOCKERS.tsv` header | EXTRACTED | FLEET-OPS-R | Watch memory pressure; admission is memory-only, which is correct. |
| D6 | Pause-by-others: 13 jobs, hub 94 GB, epyc10 84 GB, epyc7 and epyc9 4 and 5 jobs. | `FAIRSHARE-STATUS.txt`, `posts/FLEET-OPS-R.md` 16:05 | EXTRACTED | FLEET-TRIAGE | Name owners; resume or stop. |
| D7 | Signed block databases and 42 child views exist only in one place (VIEW-CANARY alert, unchanged since 09:17). | `posts/QC-PUB.md` | EXTRACTED | QC-PUB, FLEET-OPS-R | Archive a second copy. |
| D8 | The `ot-job` folder-delete after exit removed `constraint.sdc` for a route job (root cause found). The guard is lane guidance, not a tool change. | `posts/FLEET-OPS-R.md` 16:05 | EXTRACTED | FLEET-OPS-R | Make `ot-job` keep result directories until export. |
| D9 | Agent usage: 17 or more lanes are silent or watcher-only (see 3.1-3.4). Watch lines repeat identical dead arms every 15 min. | | JUDGEMENT | COORD | Post on change only. |

## 6. Rates and 24 h projection
Rates (EXTRACTED, `STAGE1-SERIES.tsv`):
- **Stage 1:**
  - 12-08 20:05 was 498 (S81 177, HEAD 31, QC 183, KV 107). Now 537: +39 in about 23 h (S81 +31, QC +6, HEAD +1, KV +1).
  - Last 6.8 h (12:05 to 18:51): 535 to 537, +2 net.
- **Signed off:** 398 to 384 in the same 23 h (-14), flat since 01:44.
- **Open stage 1 units:** 341 (S81 266, KV 69, QC 6, HEAD 0). Over 22.2 days that is 15.4 per day. Observed net rate over the last 24 h is about 1.7 per h.

24 h projection to 18:55 12-10 (ESTIMATE):
- **Stage 1:** 540-552, central 546. Sources: S81 columns once the landing gate allows, leaf t43 and t14 second floors, QC `sle_ctl`, KV `pv_v12e_pv2`. Batch-1 siblings do not add units.
- **Signed off:** 384-388. HEAD+QC 179 to 179-183. A drop is possible as HEAD rebuilds bind unsigned.
- **Die routes:**
  - HEAD: first full-die candidate midday 12-10 on the stand-in (SAYS, DIE-ASSEMBLY ESTIMATE). A re-cut follows.
  - QC: opener route restarted; no completion date.
  - S81 and KV: no date possible.

## 7. Die size
- **S81:**
  - Candidate 33.90 x 26.53 mm with t41 growth. Width margin to 34 mm is 0.10 mm and height margin to 28 mm is 1.47 mm. It is unpublished.
  - Declined: the t41 growth (15 types change outline, 9 counted).
  - Risks not in the candidate (JUDGEMENT):
    - `t6` `e6-growW` +146.88 um west width.
    - The `t4_att` T4Q2 height (+406 um).
    - 41 "needs room" types at +142.56 um on one side (plan chanJ).
  - Any second widening in a shared column breaks 34 mm. Lanes: DIE-S81-KV, PLACE-S81-LEAF.
- **KV:** no size posted since the band, boot-field and pad-flop changes. "Within 26 x 33 mm" is unmeasured (`kv3_pv_v12e_pv2` is a block, 2160 x 1521 um). Lane: KV-AREA.
- **HEAD:** +259.2 um north; the 514-bit channel is kept on a condition (section 1). Lane: DIE-ASSEMBLY.
- **QC:** `cl622` extents still unposted. Lanes: PLACE-QC, DIE-QC.

## 8. Replication outlook per die (EXTRACTED `REPLICATION.tsv`; chances JUDGEMENT)
| die | state 18:51 | blocker | chance by Dec 31 |
|---|---|---|---|
| HEAD routed | 32 of 32 blocks (lep0N old-stack, hd_tile DRC 1) | die kit on stand-in, roster swap, 18 clock spots, serdes rebuild unstarted | about 40 % |
| HEAD signed off | 27 signed (22 being rebuilt); every stage-2 result today is NOT CLOSED | holds on `st_str`, `transit`; die timing not started | about 10 % |
| QC routed | 189 of 195, 6 open (su_c seat 3, cb 1, ...) | cutoff-1 re-cut, `cl622`, relay legs | about 45 % |
| QC signed off | 152 | su-lane parents, su_c hold, die sign-off | about 10 % |
| S81 routed | columns 18 of 216 (3 with deck PASS), leaf 49 of 75, svc 2 of 24, dsdv 24 of 41 | landing proof, svc floorplans, frame | about 12 % |
| KV routed | pv 1 of 32, pc 0 of 24, hg/hgi 12 of 23 (11 old-stack) | no countable example yet, die frame | about 10 % |

All four dies routed plus HEAD and QC signed off: under 5 %.

## 9. Not checked
- Any database, kit, log or journal on a host.
- The posts of lanes with no entries in the bundle: MDRC-CORES, TOKEN, S81-DISPATCH, KV-DISPATCH, FLEET-TRIAGE, MERGE-QUEUE. The brief's QC cutoff-1 numbers and the five lane handovers are SAYS only.
- Which host each block in `hosts.txt` belongs to; the fair-share table is used for per-host figures.