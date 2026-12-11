# REVIEW-R29-1208 (independent, read-only; evidence read 21:54-22:00 PST 12-08; window 18:55 -> 21:55)

Nothing was launched, stopped, edited or messaged, and the Codex R29 output was not read. I made one light read on epyc14 (`df`, `free`, `docker ps` names).

Labels: EXTRACTED = read by me in a hub table, post or process list. SAYS = lane post only. ESTIMATE = my arithmetic. JUDGEMENT = my reading.

## 0. Headline
- **Count 21:05 (EXTRACTED):** signed off 394 (S81 116, HEAD 27, QC 162, KV 89); stage 1 is 499 (S81 178, HEAD 31, QC 183, KV 107), net 484.
- **Against R28 (18:42):** stage 1 +3 (serdes t15, kv3_io_cor, one h9_r0 column). Signed off -2: +3 (coll_ftc, kv3_head_eighth_e2, qkd_ectlk_q0 replacement) and -5 (coll_ft wrong reset tree; su_lane_w l3-l6 built from stale RTL).
- **Signed off over the day:** 421 -> 394. Every removal is a real defect found; nothing replaces them yet.
- **Memory incident (20:40-20:54 PST):** it has no post-mortem on the hub, and the fan-out shape that caused it is running again on epyc14 for both die cuts.
- **HEAD (new, HIGH):** under the owner's strict rule, all 26 die-bound HEAD blocks have signal wire on die clock spots (SAYS HEAD-FIX 21:24). HEAD "31 of 32 routed, 27 signed off" is therefore on paper until a ruling or an ECO plus re-time of every block.
- **QC (new, HIGH):** signed netlists were built from RTL older than the die RTL. Four are out of the count; four more cores and nine parent types with the same likely cause are still counted.
- **KV:** the full strict bind failed (530 errors in 10 types). Only a 9-type scoped view exists, and the one example launched from it stopped on a checker fault.

## 1. Count integrity
| # | problem | label | lane |
|---|---|---|---|
| 1 | su_lane_w l0, l1, l2, l7 are still counted signed off although QC-STAGE expects the same old-head cause as l3-l6. The nine parent types containing l0-l7 (sle_su_l0 x2, sle_su_l1 x2, slw_su_l0 x3, slw_su_l1 x2) are also still counted and must be re-timed. QC 162 is likely 158 or lower. | SAYS QC-STAGE 20:35 | QC-STAGE, RECORDS-HYGIENE |
| 2 | Stale-RTL exposure is unknown for 27 of 36 counted HEAD/QC cores: build kits are deleted on every host and in AGIdock. Of the 9 that could be compared, 8 cland cores have differing files. | SAYS EQUIV-HEADQC 20:35 | EQUIV-HEADQC, AUTO-EXPORT (export kit RTL with every record from now) |
| 3 | The tally marks "die keepout violated" on HEAD 3, while HEAD-FIX measures strict clock-spot hits on 20 die-bound types plus its own six. The table understates. | EXTRACTED summary vs SAYS | TABLE-AUTO, HEAD-FIX |
| 4 | qkd_hr_core_tx da297979af3f stays signed although the die has bound different RTL (predecode variant) since 11-10. The justification is random simulation of the packet module only, not the netlist. | SAYS KV-AREA 19:40/19:47 | RECORDS-HYGIENE, KV-AREA |
| 5 | kv3_hgi_v7: two records of the same database 896f9622f642 disagree (NOT-ROUTED on die pads at 20:37, ROUTED at 21:18). "Check which wins before counting" has no owner action. | SAYS KV-DISPATCH | KV-PV, TABLE-AUTO |
| 6 | COUNT-CHANGES 19:34, qkd_ectlk_q0: the row moves it to signed yes with reason text "KNOWN-DEFECT ... not equivalent ... replaced by f2a913dd3c9b". The reason reads as a defect on a row that adds credit. | EXTRACTED | TABLE-AUTO |
| 7 | Column example pv387d6579 is a stage-1 record with 1,543 strict markers, 984 between different nets, "do not replicate". The line carries a literal "%F %H:%M" stamp. The other two column records (h9_r2, h9_r0 pv6398a5b7) have no such check posted. | SAYS COL-CREDIT | COL-CREDIT |
| 8 | COLREPAIR-PROVEN.tsv is still absent. Controls show identical marker sets before and after repair (529=529, 383=383) and "ruling asked"; no answer is posted. | EXTRACTED hub 21:54 | COL-CREDIT (owner decision, section 12) |
| 9 | Records signed with "router DRC 0 carried" while a fresh check_drc on the same bytes finds markers "reported, not gating": kv3_head_eighth_e2 447, coll_ftc 685/685, crh_rp1 a6f9 128. The owner definition is DRC 0, so state which DRC the count means. | SAYS SIGN-KV, SIGN-QC-HEAD, QC-STAGE | SIGN-QC-HEAD, SIGN-KV, RECORDS-HYGIENE |
| 10 | New stage-1 records that are not DRC-clean or lack reservations: slw_hc3 router DRC 5, kv3_hgi_v6 DRC 3 with no die bays, kv3_hgi_v7 DRC 14, and svc t4 without the new tap-pad keepout. They are valid as tier "routed" but will carry "layout to be replaced" at once. | SAYS | QC-PLACE, KV-PV, S81-SVC |
| 11 | R27 #7 / R28 #4 "two public numbers" is not a discrepancy. SIGN-RATE "current 488" = 394 + HBM 94 (parked), and "any 632" = 488 + 120 retired + 24 deferred. The hourly headline should drop HBM or label it. | ESTIMATE, exact | HOURLY-WRITEUP, OPS-WRITEUP |
| 12 | Proven stage 1: 428 of 499 on hash-bound evidence, 71 on the signed flag only (68 database verified, 3 not). 9 scans are pending, 317 are equivalence pending, 7 not equivalent, 49 slot fit, 61 keepout, 19 merged-DRC re-check, 89 to be replaced. | EXTRACTED | TABLE-AUTO |
| 13 | 42 counted child views have no live copy at any staged path (VIEW-CANARY 19:17), including qkd_hr_core_* and 19 S81 cores. Kits that bind them fail. No lane answered. | EXTRACTED | QC-PUB, AUTO-EXPORT |

## 2. Claims and checks that can pass without looking
| id | claim | why it can pass unseen | lane |
|---|---|---|---|
| C1 | "COUNTED HEAD CUT STARTED" (DIE-ASSEMBLY 20:30) | Its own label says not signable: 6 types off the agreed spot list, hd_lep0N stand-in, pst placeholders. 1,325 reset/START nets had no guide in the M12-M13 pass. The column check against 26 real databases crashed and was still being rerun. It is a trial; name it so. | DIE-ASSEMBLY |
| C2 | hd_serdes "does NOT have the defect" (HEAD-FIX 19:26) | Posted before the slow PSM pass was read, then corrected at 20:11 (72 nm VSS break). The lane corrected itself; rule: no verdict before the slow check ends. | HEAD-FIX |
| C3 | hd_tile af7d "PASS 0 of 3,729" (R28 item 3) | It used the relay rule on M1/M2 only. The strict rule gives 3,355 of 3,756 spots hit. | HEAD-FIX |
| C4 | Block spot checks that skip occupied spots: PLACE-HEAD restore skips any spot with a fixed cell (57 of 902); QC-PLACE bay_tapfix.tcl trims bay and relay blockages off fixed taps; 55 QC relay rects were skipped earlier | The block passes and the failure moves to the die. No die-side gate is posted (R28 C4 not done, and the class widened). | DIE-QC, QC-PLACE, PLACE-HEAD, DIE-ASSEMBLY |
| C5 | PLACE-KV check_kit "failed" with identical hashes (ae8e4d1f0f53 want ae8e4d1f0f53, rc 1) | A check that fails without a difference is a checker fault. It stopped the first KV hg example and no fix is posted. | PLACE-KV, KV-AREA |
| C6 | KV "EXAMPLES VIEW READY, 0 errors" | Scoped to 9 types with no pv and no pc. The full bind has 530 errors. The collector fix depends on which sidecar the bind reads (KV-AREA says unknown). | KV-AREA |
| C7 | 11-03 LEC "EQUIVALENT" for su_lane | It compared the netlist with its own old kit RTL, and the stamped build commit was a tool commit. The same weakness applies to any LEC whose reference is the kit copy. | EQUIV-HEADQC, CORE-DEFINES |
| C8 | crh_rp1 a6f9421e "merged deck 0, stage 2 signed" | 16 M4 stubs were added after route, router DRC is not re-bound to the edited database, and release_qualified is false. It is already swapped into parent kits. | QC-STAGE |
| C9 | kv3_hgi_v5 A "overflow 0" | Early GRT on the placed database without clock tree or pad keepouts. The lane says so; treat it as a screen. | PLACE-KV |
| C10 | S81 die "106 FIT" | 48 abstracts were generated from counted databases; 17 pad intrusions are kept as a listed defect; t43 does not fit. | DIE-S81-KV |
| C11 | t3_rs width arms | The E-face pins are moved privately and m9stack pads cover only the original 388.8 um. The GRT numbers are valid only as a width screen. | PLACE-S81-SVC |
| C12 | The "false-pass guard for sign-off records" named in the brief | I found no lane post or test result for it in the bundle or hub posts since 18:30. Not verifiable by me. | SIGN-QC-HEAD, RECORDS-HYGIENE |

## 3. R27 / R28 items
- **Done:**
  - QC growth v3 bind PASS.
  - QC die route launched with 41 workers.
  - HEAD cut started.
  - hd_serdes PG break found and repaired (7853e16df296, short scan 0); handed to SIGN-QC-HEAD.
  - KV bind no longer waits on the TOKEN proof.
  - SIGN-S81 moved 9 closes off epyc13.
  - COL-FP stopped 8 col_h9_r0_p6 siblings and held 10 until the example routes.
  - Grown and width examples launched for svc.
  - The KV-PV stalled job was ended.
- **Partly:**
  - R28 #2 count inputs: COUNT-ALARM reads OK at 21:54, but no post shows the "refuse to publish on an uncommitted input" rule.
  - R28 #4: DIE-S81-KV still writes "growth remains the owner decision" at 19:06 and 19:49. The plan is not published; the arms are GRT-only.
  - R28 #1: 1 of 11 QC re-pins routed (sle_sc_v2), record not yet written. Five others restarted from synthesis.
- **Not done:**
  - R28 #3 / R27 #1 column record path: 104 routed with no record (was 98), 3 records.
  - R28 #7 die-side relay gate.
  - R28 #13 hub at 101 of 112 threads with 7 paused (269 GB) and no stated reason.
  - R28 #14 watch and relay posts as agent turns.
  - R28 #15 Codex full-access session PID 4053287 still alive on localhost (EXTRACTED 21:57, elapsed 2 d 10 h). This is the third review.
  - R28 #17 unequal treatment of the 11 QC excluded rows.
  - R28 C3 (merged DRC of a routed pc with the real core), C6 (TOKEN gate on MU modules), C7 (reservations in cbx_q10, slw_fe_v1, eng_rr_e).
  - R27 #12 die reset on M10-M11: 10 exception rows unchanged (8 KV, HEAD, 1 S81 probe).
  - R27 #13 merged-DRC re-checks: still 19.
  - sle_ctl via definition (STACK-TOOLS silent since 17:42).
  - Stale task table.
  - Hub root 80 GB free (83 %).

## 4. epyc14 memory incident and memory safety
- **What happened (SAYS lanes; counts from the brief):** the HEAD chain3 tile cut started 20:28 and ran about 10 containers under one admission unit. earlyoom killed 34 processes and 22 jobs.
- **Victims named in posts:**
  - QC die route.
  - 5 COL-FP column routes (1.3-1.6 h of detail route lost each).
  - 2 KV hgi pad ECOs.
  - QC cbf_q01_s2 route (rc 143, "sender not identified").
  - sle_fe_v2 CTS.
  - svc t2att_A and t3rs_w486.
  - SIGN-S81 t30, t58, t34.
- **1. No post-mortem (HIGH).** FLEET-TRIAGE last posted 18:19, DIE-ASSEMBLY 20:30, DIE-QC 20:00; HOST-WATCH did not log it. Nobody has written what changed before the chain restarted. Lanes: FLEET-TRIAGE, DIE-ASSEMBLY.
- **2. The same shape is live (HIGH).** `docker ps` on epyc14 at 21:57 (EXTRACTED) shows tiles_chain3_tiles, tiles_headcnt_fix_t13 and t14, tiles_qc8r_tiles, and tiles_qc8r_fix_t26 and t27. DIE-QC reported 41 workers at 13.3 GB peak each, about 545 GB (ESTIMATE). DISK-RATE lists two DIE-QC units, so the route appears to sit under one or two admission units (JUDGEMENT). Lanes: DIE-QC, DIE-ASSEMBLY, FLEET-TRIAGE.
- **3. Fix needed (JUDGEMENT).**
  - Every worker container is its own admission unit with its own memory request, or the parent declares workers x peak.
  - Admission reads the unit's real cgroup memory, not the declared figure.
  - A unit over its declaration has its own children paused, not other lanes' jobs killed.
  - Die jobs carry the kill-protection of the 11-24 rule, so an unaccounted die fan-out makes every block job the victim. That has to be stated in the tool.
  - Lane: FLEET-TRIAGE (tool), with DIE-QC and DIE-ASSEMBLY to conform.
- **4. Not one event.** The same evening: the hd_ctl_e ECO route was cut off when epyc7 ran out of memory (SAYS HEAD-FIX 21:24); an 80 GB short scan was OOM-killed on intel2 (HEAD-FIX 20:11); sle_fw_v3 insert got rc 137 (AUTO-CLOSE 21:23). Lane: FLEET-TRIAGE.
- **5. Paused jobs hold the memory (EXTRACTED fairshare 21:52).** Paused jobs hold about 1.47 TB: epyc9 491 GB (34 jobs, 58 GB available), intel3 290 GB (31 GB available), hub 269 GB, epyc8 223 GB, epyc10 153 GB. intel3 is the only host that admitted during the hold, so every lane relayed there; it is the next candidate. Lane: FLEET-TRIAGE.
- **6. FLEET-DIEROUTE hold conflicts with the owner rule.** New block jobs are refused on epyc7/8/9/10/14 from 19:03 to 23:30.
  - This is a non-memory admission gate; the owner rule is that admission is memory only (12-03).
  - Cost: QC-SIGNFIX coll_core died rc 78 four times (20:56-21:48); five re-pinned QC kits restarted from synthesis ("hours lost"); tt_ctlm route was delayed.
  - epyc7 had 237 GB available and 18 idle threads while held.
  - The hold did not prevent the incident.
  - Replace it with correct memory accounting of the die units. Lane: FLEET-TRIAGE, COORD.
- **7. epyc14 disk.** Free space is falling 677-691 GB/h, with DIE-QC writing 960-1,179 GB/h (EXTRACTED DISK-RATE 21:22 and 21:44). The 50 GB floor is about 03:15 PST (ESTIMATE); `df` at 21:57 shows 3.5 T free. DIE-QC must delete per-tile intermediates as tiles finish. Lanes: DIE-QC, FLEET-OPS-R.
- **8. Cleanup swept live lane scripts.** epyc8 PLACE-KV/{pv,hub,shared} were removed ("dir had no live process"), so the first KV example launch failed rc 127. Lease lane tool directories. Lanes: FLEET-OPS-R, PLACE-KV.
- **9. Hub.** Root 80 GB free, scratch 722 GB; a 5-minute ssh timeout at 19:50. Lane: FLEET-OPS-R.
- **10. epyc13.** 2 jobs, 18 of 192 threads, 898 GB available: one eighth of the fleet is idle. SIGN-S81 t34 and t65 and SIGN-QC-HEAD sle_fw_v3 still run there. Any record from it needs a hash re-check. Lanes: FLEET-TRIAGE, SIGN-S81, SIGN-QC-HEAD (owner decision, section 12).
- **11. Editing a hook file of a running kit made make redo placement** (QC-PLACE 21:33: slw_su_c lost its CTS; sle_sc_v1 and sle_fe_v2 restarted early). The lane fixed its own installer; other lanes copy hooks into running kits the same way (HEAD-FIX copied die_bays.py into six running kits at 19:39). Lanes: STACK-TOOLS, HEAD-FIX.

## 5. Wrong tracks and conflicts
- **HEAD clock spots (HIGH, Dec 31).** Three spot lists and three remedies run at once.
  - At 19:00 DIE-ASSEMBLY had a tree built only on spots free of metal in the routed blocks (reach 402.5 of 405 um, 0 blocked).
  - At 19:52 it "agreed" to the main die_spots list instead (tile: 357 of 4,142 in common).
  - On that list, 20 die-bound blocks have signal wire on spots (hd_serdes 808 of 1,321, spn 414, lep0N_w 232).
  - HEAD-FIX now plans an ECO rip and reroute of all 20 plus a rebuild of six, each needing re-time. The proof arm (hd_ctl_e, 12 nets) has not finished; hd_serdes alone is estimated at 6-12 h.
  - The strap-only question (360 serdes spots, 21 types) waits on a COORD ruling open since 19:26.
  - JUDGEMENT: for HEAD signed off by Dec 31, the lowest-risk path is the metal-free list for the 20 signed blocks, with the six rebuilds reserving those same positions. I did not verify which list the running cut uses. Lanes: DIE-ASSEMBLY, HEAD-FIX; ruling by COORD tonight.
- **hd_lep0N: six arms on one block.**
  - PLACE-HEAD has v1 (overflow 234), v2-ring3 (20) and v3-spots (waiting for memory on epyc9); HEAD-BLOCK has pout-seat and rx-write-seat; AUTO-CLOSE has lepwest.
  - The v2 route is armed at 32 threads for a layout that cannot count (57 occupied spots).
  - v1 and rx-write-seat have no end rule.
  - HEAD-BLOCK has not posted since 17:51 while holding live arms.
  - 11 tap/edge spots wait on DIE-ASSEMBLY, which has been silent since 20:30.
  - Lanes: PLACE-HEAD (floor), HEAD-BLOCK (ends rx-write-seat), DIE-ASSEMBLY.
- **S81 narrow rs types.** The six share one 1.00 mm width budget (max uniform +33 %; +50 % exceeds 34 mm). The +100 % arm (t3rs_w777) can only be afforded for one or two types. Choose by measured E/W crossings. Lanes: PLACE-S81-SVC, DIE-S81-KV.
- **S81 die plan.** Variant a (33.00 x 26.52 mm) is "planning only, not published"; 10 lanes still have no legal station site and G0 shows 30 errors. The all-views GRT on intel3 runs on the un-grown candidate. Two S81 die tracks without a merge point. Lane: DIE-S81-KV.
- **KV plan.** At least the 16th gate attempt.
  - The 23:30 commitment is met only as an examples view.
  - The full bind is now "tomorrow morning", serial: sidecar fix -> 7-collector scoped bind -> full chain about 3 h.
  - PROGRESS-WATCH: 0 KV wave launches for 356 min; 83 holds, 59 overdue, 5 without ETA.
  - The stale-sidecar class recurred (third time by memory notes).
  - Lane: KV-AREA.
- **KV core_tx re-harden** waits on a reproduction check "paused by the thread cap", and the lockstep rerun with the capture flop is not done. Latency and proofs do not gate builds: launch. Lane: KV-AREA.
- **KV hgi.** Three generations run at once: old-kit hgifix routes without bays (v6, v7), focused pad ECOs (v3; hgi and cl2862 killed), and PLACE-KV re-seats (v1A/B, v5A/B/C). The old-kit and ECO arms produce records that are "to be replaced" on arrival. Keep them only where they are the sole stage-1 evidence for a unit. Lanes: KV-PV, PLACE-KV.
- **TOKEN.** GB provider all-ages qualification, L0 recompile and soft-reset epoch analysis are stage-3 function, outside the Dec 31 need. The epoch-abort obligation is "owner to be named by COORD". Lane: TOKEN (record the obligation in the known-defect table, then stop turns).
- **QC su_lane.** Correct and aggressive (8 re-hardens launched). Missing: the parent re-time batch for the 9 types is not scheduled. Lanes: QC-STAGE, SIGN-QC-HEAD.
- **Columns.** 104 routed with no record, 44 routes submitted, 41 failed, 16 held. COL-CREDIT's only output in three hours is the 30-minute watch line. Lanes: COL-CREDIT, AUTO-EXPORT.

## 6. Stuck, duplicate, ownerless, silent
- **Stuck.**
  - PLACE-S81-LEAF b57-growN (the one grown leaf example): IO_FAIL since 20:36, reported in six watch lines, no action.
  - PLACE-S81-LEAF a37-court: in global placement since 19:21.
  - cbn_q11__cl49ae4555: 4 attempts on the same failing stage with unchanged input. Lanes: ATTEND, QC-PLACE.
  - AUTO-CLOSE t74: no result after 48 h.
  - slw_su_c: CTS WNS -3,136 ps, 7.4 h. The watchdog notice went to QC-SUC-FTSITE, which is not in LIVE-LANES. Lane: QC-PLACE.
  - S81-ENG-RR: job at WNS -1,905 ps under a 30-minute cancel notice.
  - KV hg example: not launched (C5).
- **Silent with live work.** DIE-QC (20:00), DIE-ASSEMBLY (20:30), HEAD-BLOCK (17:51), FLEET-TRIAGE (18:19), COORD.md (17:09), MERGE-QUEUE (16:10), STACK-TOOLS (17:42), MDRC-CORES (19:05), and SIGN-QC-HEAD (18:58; no acknowledgement of the hd_serdes handoff at 20:41).
- **Ownerless.**
  - The epoch-abort obligation.
  - The VIEW-CANARY list of 42.
  - The kv3_hgi_v7 record conflict.
  - Watchdog notices to dead lanes (KV-INT-R3, QC-SUC-FTSITE).
  - ORPHAN-WATCH: 212 h shell loops on the hub (S81-COREGDS, MERGED-DRC).
- **Duplicate or near-duplicate.**
  - DIE-ASSEMBLY and DIE-S1-OTHERS: one job under two names (R27).
  - S81-SVC and PLACE-S81-SVC both hold kits of t2, t3_rs, t5 (duplication is avoided by notes, not by a table).
  - QC-PLACE and PLACE-QC passed sle_fe_v2 back and forth within 3 minutes.
- **Stamps.** KV-AREA "22:46 PST" written at 21:46; COL-CREDIT literal "%F %H:%M"; PLACE-KV self-corrections. Use `date`.

## 7. Capacity and agent usage
- **Fleet (EXTRACTED 21:52):** epyc8 192 of 192 threads, epyc9 214 of 192, epyc7 177, epyc10 180, epyc14 151, intel3 153 of 224, hub 101 of 112, epyc13 18 of 192. About 74 paused jobs.
- **Lost to the incident and the hold (ESTIMATE):** 22 jobs x 1-2 h, plus five QC kits back to synthesis, plus the QC die route restart. This is roughly 300-500 thread-hours on the two dies that Dec 31 depends on.
- **Agent turns with no state change.**
  - PLACE-S81-LEAF: 12 watch lines.
  - COL-CREDIT: 6.
  - AUTO-CLOSE ac2watch: repeats the same s2pgfix result at 20:53 and 21:23, plus "gone" lines.
  - KV-AREA: relays every sub-lane line.
  - PLACE-KV: watch and STATE lines.
  - If any of these are agent turns rather than hub timers, they are the saving available; the owner refused cutting lanes, not cutting polls. Lane: COORD.
- **Outside the Dec 31 need but taking turns:** TOKEN, SIGN-S81, SIGN-KV, and the AUTO-CLOSE S81 leaf closes. Their jobs keep equal CPU by owner rule; agent attention should go to items 1-4 of section 11.

## 8. Rates and 24 h projection
- **Need (ESTIMATE):** stage 1 = 379 open + 12 old-stack = 391 records in about 22.1 days = 17.7 per day (S81 296, KV 70 + 11, QC 12, HEAD 1 + 1), plus four die routes.
- **HEAD + QC signed off needs (ESTIMATE):**
  - 5 + 33 unsigned units.
  - QC marks: slot fit 15, to be replaced 43, merged re-check 18, keepout 39.
  - The su_lane set: 8 cores and 9 parents.
  - The HEAD clock-spot set: up to 26 blocks ECO and re-time.
  - Both die routes.
- **Achieved (EXTRACTED series):** stage 1 from 487 at 10:05 to 499 at 21:05 = +12 in 11 h, about 26 per day net, mostly singles. Signed off -27 over the day; in this window +3 / -5.
- **Stage 1 at 22:00 12-09 (ESTIMATE):** 505-565, central 518. Singles +10 to +15; columns +5 at the present intake of about 1 per 2 h, or +50 if the 104 routed are taken in.
- **Signed off at 22:00 12-09 (ESTIMATE):** 385-400, central 391. -4 if l0, l1, l2, l7 are excluded and more if the parents go; +3 to +5 from cbx_q10, sle_fw_v2, crh mif1 if merged DRC returns. A strict clock-spot ruling could remove HEAD units as well.
- **Verdict (JUDGEMENT):** stage 1 is numerically near the needed rate only if columns start landing. Signed off for HEAD and QC is moving away from the target.

## 9. Dec 31 outlook and replication (ESTIMATE / JUDGEMENT)
| die | replication 21:05 (EXTRACTED) | chance by Dec 31 | main reasons |
|---|---|---|---|
| HEAD routed + signed off | 31 of 32 stage 1, 27 signed | about 35 % (R28: 45 %) | clock-spot ruling or 26 ECOs plus re-time; lep0N has no record layout; hd_serdes not re-signed; the cut is a trial; reset still on M10-M11 |
| QC routed + signed off | 183 of 195, 162 signed | about 25 % (R28: 30 %) | su_lane cores and 9 parents; 10 re-pins not yet routed (5 back to synthesis); die route restarted, about 15 h per pass plus reroute; stale-RTL exposure unknown for 27 cores |
| S81 routed | columns 3 of 216; leaf 37 of 75; svc 1 of 24 after t4; dsdv 24 of 41; serdes 10 of 11 | about 20-25 % | columns by one record path; RS family needs width within a 1.0 mm budget; die plan with 30 G0 errors |
| KV routed | pv 1 of 32; pc 0 of 24; hg/hgi 12 of 23 (11 old-stack); hub/sys 30 of 34 | about 20 % | no fully bound plan; pv and pc have no example on the new plan (pc arm C overflow 0, in detail route) |

All four dies routed and HEAD + QC signed off by Dec 31: under 10 % at today's rates.

## 10. Die size
- **S81:** variant a is 33.00 x 26.52 mm. With t4_att +146.88 um alone it is 33.00 x 26.13 mm (21 types change outline, 3 counted rebuilds). All six narrow rs types at +25 % gives 33.76 mm width (88 types change, 34 counted rebuilds); +50 % gives 34.49 mm, over the 34 x 28 cap. Variant B takes another 0.12 mm. Risk: the width budget is consumed by the first two types measured. All figures are static maps, not composed or G0-clean (SAYS DIE-S81-KV).
- **KV:** unbound. The column pad flops rose from 474,658 to 623,864 (+31 %); no area or outline effect is posted, and hgi and pc re-seats are pending. The die size has not been posted since R26 (19.08 x 27.04 ESTIMATE). Lane: KV-AREA to post it with the bind.
- **QC:** growth v3 bound; size not posted. Lane: DIE-QC.
- **HEAD:** 17.7 x 17.7 mm; lep0N outline 1071.36 x 1667.52 um is in a private plan.

## 11. What would move the counts (in order)
1. Fix die fan-out accounting and write the post-mortem before the next cut; then lift FLEET-DIEROUTE. FLEET-TRIAGE, DIE-QC, DIE-ASSEMBLY.
2. Rule the HEAD clock-spot list tonight (metal-free list vs ECO of 20 blocks). COORD, DIE-ASSEMBLY, HEAD-FIX.
3. Take in the 104 routed columns, with the pv387 different-net marker class settled first. COL-CREDIT, AUTO-EXPORT.
4. QC: su_lane l0-l7 to signed off, then one re-time batch of the 9 parents; route the 10 re-pins. QC-STAGE, QC-PLACE, SIGN-QC-HEAD.
5. Re-sign hd_serdes 7853e16df296; record the hd_tile rebuild. SIGN-QC-HEAD, HEAD-FIX.
6. KV: fix check_kit, launch the hg and hub_Wi examples; full bind. PLACE-KV, KV-AREA.
7. S81: restart b57-growN; publish variant a after the t3_rs width numbers. PLACE-S81-LEAF, PLACE-S81-SVC, DIE-S81-KV.

## 12. Decisions that are the owner's
1. HEAD clock spots: is a power strap over a spot with a clear via column acceptable, or does "anything drawn" include straps?
2. Repaired old M8 columns: count them or not (open since R26; controls now measured as identical marker sets).
3. FLEET-DIEROUTE-style holds: allowed as die-first priority, or memory-only admission as ruled 12-03?
4. Sign-off DRC: router DRC 0 with a non-zero fresh check_drc "not gating" — accepted?
5. epyc13: replace or drop.
6. Codex takeover session PID 4053287: close.
7. Signed records whose build RTL can no longer be shown (27 cores): stay counted until re-proven, or carry a mark?

## 13. Codex lanes
- No Codex lane posted in the window; the stand-in ended 17:29.
- Codex residue:
  - The full-access session is still alive (section 3).
  - Three Codex-era helper branches are named in posts (head-regional-block-port and others) with no merge state posted.
  - Codex-started HEAD regional diagnostics are the base of chain3's M12-M13 guide merge, which "has never run" before tonight.
  - EQUIV-HEADQC lists 8 "_codex" cland cores among the stale-RTL differences. This is SAYS; the cause is not attributed.
- MERGE-QUEUE has been silent since 16:10. The disposition of item 80f3985178af and the epyc14 ssh denial for the queue are unverified.

## 14. Not checked
- Any database, kit or log on a build host.
- The earlyoom journal on epyc14. My read returned no lines, which is not evidence of no kills.
- Which spot list the running HEAD cut uses.
- Whether watch lines are timers or agent turns.
- Admission-unit membership of the tiles_* containers (names only).
- AGIdock, HBM, and epyc13 contents.