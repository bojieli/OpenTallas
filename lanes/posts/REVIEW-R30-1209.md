# REVIEW-R30 (independent, read-only; evidence read 00:53-01:10 PST 12-09; window 22:00 12-08 to 00:55 12-09)

Nothing was launched, stopped, edited or messaged, and the Codex R30 output was not read. Live reads were the hub only (tables, posts, fairshare state, unit status, STALLS) and one `ps` on localhost.

Labels: EXTRACTED = read by me in a hub table, tool file, state file or unit journal. SAYS = lane post only. ESTIMATE = my arithmetic. JUDGEMENT = my reading.

## 0. Headline
- **Count 00:48 (EXTRACTED):** signed off 380 (S81 116, HEAD 26, QC 149, KV 89). Stage 1 is 505 (S81 184, HEAD 31, QC 183, KV 107), net 491.
- **Against R29 (21:05):**
  - Stage 1 +6, all S81: leaf t11, t26, t53, serdes t3, svc t4, two h10_r1 columns, minus column pvfef7c177.
  - Signed off -14: QC -13 (su_lane l0, l1, l2, l7 and 9 parents), HEAD -1 (hd_serdes).
- **Open routing escapes (new, HIGH):** two results in three hours show a route can finish with a low DRC count and still be open.
  - Counted column pvfef7c177 had an open macro pin and 493 gating markers once merged with real cores.
  - KV-PC r872 finished with 6 violations and three clock nets with no wire.
  - 108 columns wait for a record on the same check set.
- **KV binds (new):** every KV bind since the die stretch dropped all leaf parameters and still reported 0 errors. The full bind went from 530 errors to 2 and still failed.
- **QC growth v4:** the bind was refused at 00:19 and its follower failed; the last PLACE-QC post still says "RUNNING".
- **Memory incident:** the post-mortem exists and the non-memory hold is lifted. The fan-out fix is a wait that lets the container start anyway after 30 minutes and charges nothing to admission.
- **Dec 31:** stage-1 pace is above the arithmetic minimum, but only on single units. HEAD and QC signed off fell by 25 in 24 hours.

## 1. Count integrity
| # | problem | label | lane |
|---|---|---|---|
| 1 | Stage-1 evidence (router DRC 0, short scan, PG) does not detect open pins or unrouted nets. pvfef7c177 was counted for hours before the merged deck found the open pin. The other four column records and the 108 pending have no such check posted. | EXTRACTED COUNT-CHANGES 00:48; SAYS MDRC-CORES, KV-PC | COL-CREDIT, MDRC-CORES, TABLE-AUTO |
| 2 | Column pv387d6579 is still stage 1 with router DRC 12 and no mark in any tally column. DRC-TRUTH lists 19 real candidates on it, including an own-pin M5 short. | EXTRACTED tally | COL-CREDIT, RECORDS-HYGIENE |
| 3 | HEAD die-keepout mark is on 22 units. hd_ctl, hd_mesh, hd_st_n3_turn and hd_spn_wshim_rx are signed with no mark, although HEAD-FIX measured 123, 641, 42 and 10 spot hits on them and is rebuilding them. | EXTRACTED tally vs SAYS HEAD-FIX 21:24 | TABLE-AUTO, HEAD-FIX |
| 4 | Only 275 of 380 signed units carry no mark, and only 113 are both unmarked and EQUIVALENT. 104 signed units carry at least one mark (QC 57, S81 24, HEAD 17, KV 6). | EXTRACTED tally | TABLE-AUTO, SIGN-QC-HEAD |
| 5 | ot_s81_cfg7_seq is still signed with NOT-EQUIVALENT. qkd_hr_core_tx da297979 is still signed with UNPROVEN while the die binds different RTL; its replacement routed at 23:51 but times at TT -87.87 ps. | EXTRACTED tally; SAYS SIGN-KV | RECORDS-HYGIENE, KV-AREA |
| 6 | Records posted but not in the count at 00:48: hd_spn signed 1bd3fd857837 (23:59), coll_ft 7f89d5a2 (00:09). The tally still cites the old databases. | EXTRACTED | AUTO-EXPORT, TABLE-AUTO |
| 7 | slw_sc_v3 still counts with a "PORT-MISSING ... off the count" mark. Three database hashes serve two units each (kp4_dchn S81/HEAD, slw_sc_v2/v3, two pv_join_t slots). | EXTRACTED | RECORDS-HYGIENE, QC-PLACE |
| 8 | Two SIGNOFF-basis rows are still unverified (ot_s81hd_lep_pair, qkd_ectlk_q0). 15 stage-1 rows have router DRC above 0. COLREPAIR-PROVEN.tsv is still absent (fourth review). | EXTRACTED | RECORDS-HYGIENE, COL-CREDIT |
| 9 | Hourly and OPS headlines still print "current 474/475", which includes 94 parked HBM, beside the published 380. "Any plan" stays at 632 while current falls. TABLE-AUTO's 589 unsigned rows are not reconciled with 498. | EXTRACTED | HOURLY-WRITEUP, OPS-WRITEUP, TABLE-AUTO |
| 10 | The hub checkout has been SYNC-FAILED since 22:50 on an uncommitted `autopilot/kit_wave.json` (KV-PV, 22:47). Tally and count fixes merged after that may not be what the hub runs; I did not check. | EXTRACTED SYNC-STATUS | KV-PV, MERGE-QUEUE |
| 11 | Provenance of counted records is being swept. The gP1c and gj8e KV bind directories are gone on every host (58 kits read them; kv3_sys_c is unverifiable). Kits for 27 of 36 HEAD/QC cores are gone. No post shows kit RTL or bind hash being exported with records. | SAYS KV-PV 22:36, EQUIV-HEADQC | AUTO-EXPORT, RECORDS-HYGIENE |

## 2. Checks that can pass without looking
| id | check | why | lane |
|---|---|---|---|
| C1 | KV bind "0 errors" | `regen_params` returns on a stale pair-image advisory before applying any leaf parameter, so the bound RTL has module defaults. The patch is private; the hook parameters stay PENDING. | KV-AREA, TOKEN |
| C2 | EARLYOOM-WATCH | It logged 1 kill on epyc14 at 21:00 for an incident the post-mortem counts as 34 kills. Its zeros are not evidence. | FLEET-TRIAGE |
| C3 | FLEET-OPS-R HOST-REPORT | It lists six hosts. epyc14 and intel3 are absent, and intel3's cleanup timer has never completed a pass (alert every 15 minutes, unanswered). | FLEET-OPS-R |
| C4 | Exclusion lift by flop fingerprint | A new netlist within 0.5 % of 36,826 flops lifts the exclusion. A count match is not a function match, and RECORDS-HYGIENE says the pattern is unverified against QC-STAGE's count. | RECORDS-HYGIENE, EQUIV-HEADQC |
| C5 | Sign-off false-pass guard | Commits exist (4ff930b167a, b9342f88dab) but no lane post, rollout or negative-control receipt. Legacy credits are not replayed. | SIGN-QC-HEAD, RECORDS-HYGIENE |
| C6 | check_drc classifier | Classes A-E rest on marker geometry, and the dump lacks wire patches, so five corner markers stay unjudged. The count rule "router 0 + real candidates 0" is proposed but not adopted, and the tool has no owner. | STACK-TOOLS, DRC-TRUTH |
| C7 | Die-bay read-back | 53 S81 kits lacked the two bay scripts, so the check did not run. Here it failed safe (t11 held), but the generator fix is only in one lane's `kit.sh`. | STACK-TOOLS, S81-WIDEN-BIND |
| C8 | kit_sitecheck v1 | It crashed without a plan file and printed nothing, which read as 0 hits. Fixed in v2; one real hit was then found on kv3_hgi_v5. | PLACE-KV (done) |
| C9 | PROGRESS-WATCH KV alarm | "0 private launches since 03:22" while core_tx launched at 22:16 by ot-run. The feed is blind, so the alarm is noise. | PROGRESS-WATCH |
| C10 | Early or scoped results used as passes | The hd_lep0N START proof runs on a stand-in with 0 stages. The S81 die GRT of 5 has 233 open ports and no column or pad check. The KV die GRT of 0 used five real views. | DIE-ASSEMBLY, DIE-S81-KV |
| C11 | STALLS | 100 stalled jobs include 7 `sleep 172800` holders and frozen jobs; it cannot tell paused from hung. | FLEET-TRIAGE |

## 3. R29 items (both reviews)
- **Done:**
  - su_lane l0-l7 and 9 parents off signed.
  - Post-mortem written; FLEET-DIEROUTE hold lifted.
  - DIE-QC workers are separate admission units and tiles are cleaned (epyc14 5.0 TB free).
  - Sweep keeps trees under 2 GB.
  - QC-SIGNFIX relaunch loop fixed (7/7 tests).
  - Old hgi arms ended.
  - core_tx re-harden launched and routed in 95 minutes.
  - b57-growN cause found and growN2 launched.
  - HEAD spot ruling given (count with mark).
  - Count input digests are printed.
  - Open units all have an owner in the tally.
- **Wrongly or partly done:**
  - Fan-out fix (section 6).
  - HEAD keepout mark (4 units missing).
  - R29 C5 was wrong on cause: check_kit failed correctly.
  - KV parameter census: three statements issued at 22:12-22:21 and withdrawn at 22:33.
  - KV-PC kept four repairs that would all have ended open.
  - The PLACE-S81-LEAF watcher still reports the dead b57-growN.
- **Not done:**
  - Column record path: 108 routed with no record (was 104).
  - Codex session PID 4053287 alive (2 d 13 h; fourth review).
  - epyc13 decision.
  - Hub root at 80 GB free.
  - Die-side relay gate.
  - 10 M10-M11 exception rows.
  - 19 merged-DRC re-checks.
  - kv3_hgi_v7 record conflict.
  - 42 missing child views.
  - sle_ctl via definition.
  - Epoch-abort owner.
  - Stale task table (61 of 79 stale).
  - S81 variant a unpublished.
  - Dead owners in PARK-STALE (CODEX-AN, QC-RESIDUE).
  - W5 recut before more QC tile volume.
  - None of the 7 owner decisions is recorded (OWNER-RULES unchanged since 17:42).

## 4. Wrong tracks and conflicts
- **Columns.** Volume was built before the example passed a real-core check. Five records in about 36 hours, one now removed. Settle open-pin and M4/M5 spacing at hard cores on one example, then take in or rebuild the 108. Lanes: COL-CREDIT, MDRC-CORES.
- **KV plan.** At least the 17th attempt.
  - The "reduced normalize", approved to save about 90 minutes, omitted the reset-chain step and cost a 39-minute failed bind.
  - The hg example waits on the pair image.
  - The PV example died on a missing pad hook; hub_Wi failed before floorplan.
  - No PV, PC or hg example is routing on the new plan.
  - Lanes: KV-AREA, PLACE-KV, TOKEN.
- **HEAD.** "Count with mark" leaves the die obligation of up to 26 ECOs and re-times. The hd_ctl_e proof result is not posted and HEAD-FIX has been silent since 21:54. The cut has had no progress post since 20:30. Lanes: HEAD-FIX, DIE-ASSEMBLY.
- **hd_lep0N.** v2-ring3 is in detail route on a layout with 57 occupied spots that cannot count. v3 is the candidate. The die plan still holds the 1071 x 1408 stand-in. Lanes: PLACE-HEAD, DIE-ASSEMBLY.
- **QC.** Die tile volume continues on a cut with 7,828 markers in the first 52 tiles and an unestablished cause. Lane: DIE-QC.
- **QC su re-hardens.** Four of eight failed CTS at 22:22-22:27 with no later post, while the parent re-time batch is armed on job exit. Lane: QC-STAGE.
- **Pausing tier.** DRC-TRUTH reports stage-3 and diagnostic jobs as the lowest pause tier. That conflicts with the owner's equal-priority rule in spirit. Lane: FLEET-TRIAGE.

## 5. Stuck, duplicate, ownerless, silent
- **Failed without a post (EXTRACTED unit journals):**
  - `placeqc-bind-g5v4` (plan_gate_pre refused, 3 findings) and `placeqc-v4-then`. Lane: PLACE-QC.
  - Both thawed cbn_q00 siblings failed 80 s after launch at 00:08. Lane: QC-PLACE.
  - `head-lep-rx-write-grt` exit 21 at 22:58. Lane: HEAD-BLOCK.
  - `s81-lepe-mu-reviewed-grt` (23:04) and `s81-v5-t36-reviewed-direct-dbnet-route` (00:13). No lane claims them. Lanes: S81-DSDV, DIE-S81-KV.
- **Stuck:**
  - 14 stalled jobs on epyc13, including HEAD-FIX rebuild arms hd_tile_b, hd_host_e_a, st_n3_turn_b and wshim_rx_a (12-15 h idle).
  - svc_lo t4 CTS, 29.8 h.
  - cbn_q11, 4 attempts on unchanged input.
  - a37 and d56 court arms, in placement since 19:21.
- **Silent with live work:** HEAD-BLOCK (17:51), STACK-TOOLS (17:42, four open requests), FLEET-TRIAGE (18:19), COORD.md (17:09), MERGE-QUEUE (16:10), S81-DSDV (18:22), ATTEND (21:02, owns 8 QC units), SIGN-S81 (21:07).
- **Duplicate:**
  - DIE-ASSEMBLY and DIE-S1-OTHERS are one job under two names.
  - KV-AREA reposts each sub-lane line; many appear twice.
  - S81-SVC and PLACE-S81-SVC both hold t2_att kits.
- **Stamps:** MDRC-CORES "01:10" in a file written 00:45; KV-PC "~09:00 PST" written about 00:25; record directories stamped in UTC.

## 6. Disk, memory, safety
- **Fan-out gate (EXTRACTED code).**
  - It applies only to a unit's second and later `docker run`.
  - It waits for 64 GB plus max(declared, 0.6 x cap), for at most 30 minutes, then starts anyway.
  - It samples free memory at start, so a burst of workers all pass.
  - Nothing is charged to admission, and `OT_HEAVY_DOCKER_GATE=0` disables it.
  - Units started before about 21:30 do not have it.
  - Post-mortem item 5 (chain3 and qc8r fix units uncharged) is open.
  - Lanes: FLEET-TRIAGE, DIE-ASSEMBLY.
- **Never-pause list (EXTRACTED conf).**
  - 61 substring entries, including the whole `claude/DIE-QC/`, `DIE-ASSEMBLY/`, `DIE-S1-OTHERS/` and `DIE-S81-KV/` trees.
  - Also includes "kit7", "sle_ctl__" and raw unit ids of ended jobs.
  - Die fan-outs can be neither paused nor killed (score -999), so block jobs remain the only victims.
  - No expiry.
  - Lane: FLEET-TRIAGE.
- **Hub cap.** Factor 1.0 gives a cap of 112 threads, not 2 x. 174-191 threads run through the lists while 12-13 ordinary jobs are paused holding 325-345 GB. Leaf t15 stage-2 ECO has been paused 15.3 h in total, kv3_hub_C 4.1 h. State the reason or apply the owner rule. Lane: FLEET-TRIAGE.
- **Paused (EXTRACTED 00:51).** 45 jobs hold 797 GB (hub 345, epyc9 304, epyc10 148). 15 more are "paused by others" holding 122 GB with no named owner (84 GB on epyc10).
- **Disk.** Hub root 80 GB free (83 %), scratch 636-674 GB. DIE-QC wrote 1,680 GB and DIE-S1-OTHERS 472 GB in the quota window (alert only).
- **Sweep.** It removed DRC-TRUTH's control databases and the KV plan binds. Lane: FLEET-OPS-R.

## 7. Capacity and agent usage (EXTRACTED 00:51-00:53)
| host | running threads / cap | note |
|---|---|---|
| intel2 (hub) | 174 / 112 | 13 paused, load 139-155 |
| intel3 | 214 / 224 | full; 285 GB available |
| epyc7 | 152 / 192 | 492 GB available |
| epyc8 | 116 / 192 | 508 GB available; 76 threads spare |
| epyc9 | 191 / 192 | 21 paused, 162 GB available |
| epyc10 | 187 / 192 | 11 paused |
| epyc13 | 18 / 192 | idle; 876 GB available |
| epyc14 | 163 / 192 | 302 GB available |

- **Idle (ESTIMATE):** about 290 threads under the cap (epyc13 174, epyc8 76, epyc7 40) while 45 jobs wait paused on three other hosts.
- **Wasted work (ESTIMATE):**
  - KV-PC: four clock repairs at 5-11 h each on a script that left nets open.
  - Two QC and three S81/HEAD hub waiters ran about 7 h each to a failure nobody read.
  - One failed KV full bind (39 min).
- **Agent turns:** I could not separate timers from agent turns. Unchanged repeats this window: FLEET-OPS-R intel3 alert (8), PLACE-S81-LEAF watch (20, on a dead arm), COL-CREDIT watch (6), KV-AREA relays. Lane: COORD.

## 8. Rates and 24 h projection
- **Achieved (EXTRACTED series):**
  - Stage 1 went 487 to 505 in 14.7 h, about 29 per day, all singles; +6 since R29.
  - Signed off went 421 to 380 over the same span.
  - HEAD + QC signed went 200 to 175 in 24 h.
- **Need (ESTIMATE):**
  - Stage 1: 373 open + 12 old-stack = 385 records in 23 days = 16.8 per day, plus four die routes.
  - Counting the 88 "to be replaced" and 49 slot-fit rows as rebuilds, about 22.7 per day.
  - HEAD + QC: 52 unsigned plus 74 signed-with-mark is about 125 actions, or 5.4 per day.
- **01:00 12-10, stage 1 (ESTIMATE):** 520-550, central 530. Columns add nothing until item 1 of section 1 is settled.
- **01:00 12-10, signed off (ESTIMATE):** 376-392, central 382. Plus: hd_spn, hd_serdes re-sign, coll_ft. Minus: the four unmarked HEAD rebuilds, cfg7_seq, merged-DRC re-checks.

## 9. Die size (SAYS lanes; nothing composed)
- **S81:**
  - t3_rs at +33 % width is a near miss (overflow 147, was 47,433). +33 % on all six narrow rs types uses the whole 1.0 mm budget to the 34 mm cap; +25 % is unmeasured.
  - t2_att fits its slot with redesign C (overflow 83), which removes one growth item.
  - Leaf t57 needs +142.56 um height.
  - Variant a still has 30 G0 errors and is not published.
  - Lanes: DIE-S81-KV, PLACE-S81-SVC.
- **KV:** stretched, and the size is still not posted. kv3_sys_c doubles to 4320 x 1036.8. Lane: KV-AREA.
- **QC:** v4 moves tiles inside the outline; v3 and v4 extents are not posted. Lane: DIE-QC.
- **HEAD:** the grown hd_lep0N (1071.36 x 1667.52) is not in the die plan. Lane: DIE-ASSEMBLY.

## 10. Replication outlook (EXTRACTED table; chances are JUDGEMENT)
| die | state 00:48 | change since R29 | chance by Dec 31 |
|---|---|---|---|
| HEAD routed + signed | 31 of 32, 26 signed | -1 signed; lep0N GRT 0 at M9; hd_spn signed pending intake | about 30 % |
| QC routed + signed | 183 of 195, 149 signed | -13 signed; v4 bind refused; coll_core GRT 0; coll_ft routed | about 20 % |
| S81 routed | columns 4 of 216; leaf 40 of 75; svc 1 of 24; dsdv 24 of 41 | +3 leaf, +1 serdes, +2 columns, -1 column; die GRT 5 on 105 real views | about 20 % |
| KV routed | pv 1 of 32; pc 0 of 24; hg/hgi 12 of 23 (11 old-stack) | bind 530 to 2 errors; parameter defect found; no example routing | about 15 % |

All four dies routed and HEAD + QC signed off by Dec 31: under 10 % at today's rates.

## 11. Codex lanes
- No Codex lane posted in the window; CODEX-LOG ends 17:31.
- The full-access takeover session PID 4053287 is still alive on localhost (EXTRACTED 00:55).
- The three "-reviewed-" hub waiters that failed tonight look like stand-in leftovers (JUDGEMENT) and have no owner.
- Merge item 80f3985178af and the regional cutter branch still have no posted disposition (MERGE-QUEUE silent).

## 12. Not checked
- Any database, kit or log on a build host, including `docker ps` on epyc14.
- Whether the hub runs tools older than main because of the failed sync.
- Which spot list the HEAD cut uses.
- AGIdock, HBM, epyc13 contents.