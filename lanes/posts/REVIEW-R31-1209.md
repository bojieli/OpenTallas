# REVIEW-R31 (independent, read-only; evidence read 07:28-07:45 PST 12-09; window 00:55-07:30, agent outage 03:20-07:25)

Nothing was launched, stopped, edited or messaged, and the Codex R31 output was not read. Live reads were the hub `~/coord` and one `ps`/`df` on localhost; no build host was opened.

Labels: EXTRACTED = read by me in a hub table, journal or unit state. SAYS = lane post only. ESTIMATE = my arithmetic. JUDGEMENT = my reading.

## 0. Headline
- **Count 07:05 (EXTRACTED):** signed off 384 (S81 116, HEAD 27, QC 152, KV 89); stage 1 is 524 (S81 201, HEAD 31, QC 184, KV 108), net 511.
- **Since R30 (00:48):** stage 1 +19 (S81 +17, QC +1, KV +1); signed off +4 (cbf_q01, two cbx_q10, hd_spn), all before 01:44.
- **During the outage:** stage 1 +9 (7 columns, leaf t71 and t45), signed off 0. The count timer took records in with nobody reading them.
- **Main risk (HIGH):** 11 flat columns entered stage 1 after 01:44 with no merged-deck or pin-landing check and no mark. The only two columns ever checked both had an open pin and were removed.
- **Codex was the only agent for 4 hours.** The full-access takeover session posted 15 results, applied a QC plan event at 05:10 and launched trials on S81, HEAD, QC and KV. No handback is posted, so resumed lanes and Codex now act on the same units.
- **Nobody acted on:** tool runtime sync failing 324 minutes, hd_lep0N route flat at 584 violations, 13 failed units, KV with no launch for 16 hours, epyc13 idle all night.
- **Dec 31:** unchanged judgement, under 10 % for all four dies routed plus HEAD and QC signed off.

## 1. Count integrity
| # | problem | label | lane |
|---|---|---|---|
| 1 | 14 columns are stage 1. Three carry "merged deck not run"; the 11 taken in from 01:44 to 07:05 carry no mark. That mark was a one-time list, not a rule. | EXTRACTED tally | TABLE-AUTO, COL-CREDIT |
| 2 | Column checks so far: pvfef7c177 (493 gating markers, 1 open pin) and pv387d6579 (1 open pin), both removed. No pin-landing result is posted for any of the 14 counted or the 110 "routed, record pending". | SAYS MDRC-CORES, DRC-TRUTH | MDRC-CORES, COL-CREDIT |
| 3 | DRC-TRUTH confirms the merged gate subtracts parent-only markers, so nobody counts parent M4/M5 S.5 spacing on a stock-table route. COL-CREDIT has not confirmed the spacing table. | SAYS DRC-TRUTH 01:05 | COL-CREDIT, STACK-TOOLS |
| 4 | 14 stage-1 rows have router DRC above 0 (four dsdv lep 4-16, leaf t1/t16/t65/t70, serdes t4, hd_lep0N 2, kv3_hg_v1p2 19, hgi_v5 18, hgi_v8 21, hub_Eo 11). | EXTRACTED | RECORDS-HYGIENE |
| 5 | `OLD-STACK.tsv` lists 13 databases (HEAD 1, KV 12); the summary says 12 (KV 11) and names only 6. | EXTRACTED | TABLE-AUTO, STACK-TOOLS |
| 6 | Signed units with no mark: 273 of 384. Unmarked and EQUIVALENT: 113 (S81 57, QC 40, KV 15, HEAD 1). 224 signed are equivalence PENDING. | EXTRACTED | TABLE-AUTO, SIGN-QC-HEAD |
| 7 | qkd_hr_core_tx and qkd_hr_core_order are still signed with UNPROVEN. | EXTRACTED | RECORDS-HYGIENE, KV-AREA |
| 8 | coll_ft passed stage-2 closure at 03:24 (hold -38 to 0, setup +126 ps) and is still unsigned at 07:05. | EXTRACTED AUTO-CLOSE, tally | AUTO-EXPORT, SIGN-QC-HEAD |
| 9 | Three database hashes still serve two units each (kp4_dchn, slw_sc_v2/v3, two pv_join_t slots). | EXTRACTED | RECORDS-HYGIENE |
| 10 | Routed-but-unsigned units have an empty owner in the tally: QC 32, HEAD 4 (lep0N, lep0N_w, mesh_e, serdes). | EXTRACTED | TABLE-AUTO, SIGN-QC-HEAD |
| 11 | Hourly and OPS headlines still print "635 any / 478 current" beside the published 384 (fifth review). | EXTRACTED 07:09, 07:18 | HOURLY-WRITEUP, OPS-WRITEUP |
| 12 | `COLREPAIR-PROVEN.tsv` is still absent (fifth review). 36 pin scans pending; one signed-flag row unverified. | EXTRACTED | COL-CREDIT, STACK-TOOLS |
| 13 | Codex reports CBX94 "repaired Stage1 ROUTED" after the scanner "hit a missing tool". A missing tool produced a NOT-ROUTED verdict, not an error. | SAYS CODEX 03:51, 04:29 | STACK-TOOLS, QC-STAGE |

## 2. Checks that can pass without looking
| id | check | why | lane |
|---|---|---|---|
| C1 | Stage-1 intake for columns | Router DRC 0, short scan and PG pass do not see open pins at real cores (rows 1-2 above). | TABLE-AUTO, MDRC-CORES |
| C2 | HOST-WATCH | Reported intel3 down for 1,318 minutes while it ran 20 jobs at 207 threads; the cause was a broken ssh alias. It also logged the hub down three times for 9-12 minutes. | FLEET-OPS-R |
| C3 | EARLYOOM-WATCH | All zeros overnight. R30 showed it logged 1 of 34 kills. The hub journal agrees on the hub only; other hosts not verified. | FLEET-TRIAGE |
| C4 | Auto-clean on intel3 | "has not completed a pass for ever", alert repeated all night, unanswered (second review). | FLEET-OPS-R |
| C5 | Tool runtime sync | Failing since 01:48 (exit 4) while rt/current changed three times. Which tools each host runs is unknown. | MERGE-QUEUE, FLEET-OPS-R |
| C6 | PLACE-S81-LEAF watch | 17 identical lines; still lists dead b57-growN; "no NEXT_ITERATION record" reads as fine for GRT runs with no verdict. | PLACE-S81-LEAF |
| C7 | COL-CREDIT watch | 13 near-identical lines; 47 failed and 16 held never change and nobody is named. | COL-CREDIT |
| C8 | Task table | 75 of 79 tasks stale (was 61), some with no evidence for 766-898 hours. | COORD |
| C9 | Exclusion lift by flop count | Unchanged from R30: a count match is not a function match. | RECORDS-HYGIENE |
| C10 | Sign-off false-pass guard | Still no rollout post or negative-control receipt. | SIGN-QC-HEAD |
| C11 | Codex "All active die lanes advanced" | Progress claim with no number or path (06:48, 07:23). | COORD |
| C12 | Lane quota alert | Alert only; kw45 61 GB, S81-INT-R3 80 GB, S81-SERDES-1207 82 GB, no answer. | FLEET-OPS-R |

## 3. R30 items
- **Done (EXTRACTED unless noted):**
  - Hub sync is OK again (07:26).
  - Column pv387d6579 was removed from the count.
  - The HEAD keepout mark now covers 26 units, including hd_ctl, hd_mesh, hd_st_n3_turn and hd_spn_wshim_rx.
  - hd_spn signed was taken in.
  - ot_s81_cfg7_seq now shows EQUIVALENT; the cause was not checked.
  - Fairshare shows the hub at 166 of a 224-thread cap (2 x).
  - Paused jobs fell from 45 (797 GB) to 3 (129 GB, epyc7).
  - HEAD die route workers started as one admission unit each (SAYS DIE-ASSEMBLY).
  - HEAD-FIX, DIE-S81-KV and QC-PLACE answered their failed-unit items.
  - Dead column hold owners were moved to COL-CREDIT.
- **Partly done:**
  - Column check: the two examples were tested and failed, but intake was not gated.
  - The M10-M11 exception list has 10 unit rows; eight are KV reset nets, not blocks.
  - KV reset-name fix is proven on two types; the control run and the full bind result are not posted.
  - HEAD spot ECO proof is not clean (DRC 4, 28 unripped nets changed).
- **Not done:**
  - Codex session PID 4053287 is alive (2 d 20 h; fifth review).
  - epyc13 decision.
  - Hub root at 80 GB free.
  - 22 merged-DRC re-checks (was 19).
  - `COLREPAIR-PROVEN.tsv`.
  - Headline 478/635.
  - Never-pause list expiry.
  - Fan-out gate charging (no FLEET-TRIAGE post since R30).
  - EARLYOOM-WATCH.
  - intel3 cleaner.
  - Stale task table.
  - S81 variant a unpublished.
  - KV die size not posted.
  - Grown hd_lep0N not in the die plan.
  - W5 recut before QC tile volume.
  - No owner decision recorded (OWNER-RULES unchanged since 12-08 17:42).

## 4. Wrong tracks and conflicts
- **Columns.** Volume intake continues on an unproven check set. Run the landing check and merged deck on all 14, then gate intake on it. Lanes: COL-CREDIT, MDRC-CORES, TABLE-AUTO.
- **hd_lep0N.** The v2-ring3 detail route is flat at 584 violations (3.9 % better in 4.1 h, cancel-eligible since 05:47). It is on a layout that cannot count. v3-spots has no posted result. Lane: PLACE-HEAD.
- **HEAD.** 20 ECOs wait on a proof that is not clean. The four rebuild arms had ETAs of 3-14 h from 01:04 and no result is posted. hd_serdes waits on a timing run nobody has posted. Lanes: HEAD-FIX, SIGN-QC-HEAD.
- **KV.** No kit-wave launch for 973 minutes; 83 holds, 76 overdue, 5 with no ETA. The full bind was due 02:05 and KV-AREA's last post is 03:23. Still no PV, PC or hg example routing on the new plan. Lanes: KV-AREA, PLACE-KV, KV-PC, KV-PV.
- **S81 in-slot M9 trials failed unread:**
  - t4_att: GRT overflow 35,209 (04:23).
  - mus.nwc and mus.nar: over the residual allowance (04:14, 04:54).
  - t9.hops: FAIL_route (01:28).
  - a37-court: overflow 9,769.
  - These need the owner rule applied (widen, then exception), not another unchanged arm. Lanes: PLACE-S81-SVC, PLACE-S81-DSDV, PLACE-S81-LEAF, S81-STAGES.
- **QC.** 10 current-plan rows are cancelled or superseded with no successor since 05:13. That is 3 minutes after Codex applied plan event `cland23_1209` (JUDGEMENT on cause). Lanes: QC-PUB, QC-STAGE.
- **Stage 2 on unready layouts.** serdes t3 timed at -1,264 ps with 6,867 setup ends. Leaf t15 closure failed again (incremental route failed) after 15 h paused. Lanes: AUTO-CLOSE2, SIGN-S81.
- **Two actors per lane.** Codex posts as and to S81-STAGES, PLACE-S81-LEAF, QC-PUB, HEAD and KV-AREA while those lanes resume. Lane: COORD.

## 5. Stuck, duplicate, ownerless, silent
- **Failed units nobody read (EXTRACTED UNIT-FAIL 07:25):**
  - epyc10 (8): `head-v4-coll-wide-apply`, `head-v4-coll-wide-preview`, `head-v4-txi0-banks-place`, `qc-west-sta-v1-interior-place` and its r2, `s81-t33-south-ve-m-bind` and its r2, r3.
  - epyc9 (2): `s81-t75-native-tap-recentre`, `s81-t75-ve-main-west-place`.
  - epyc14: `qc-sta-a4-output-shelf-preview`.
  - epyc8: `explorer2-refresh` (points to a missing path).
  - Hub: `s81-t32-plateau-render` (05:52).
  - Most names match Codex trials (JUDGEMENT). Three failures in a row on t33 bind suggest a repeat on unchanged input. Lanes: COORD for handback, then PLACE-HEAD, PLACE-QC, PLACE-S81-LEAF.
- **Stalled:**
  - 68 stalled and 34 runaway of 332 jobs.
  - Two `generate_abstract` scopes have been idle 24 h in the short scan (epyc7 leaf t71, epyc14 KV-DISPATCH).
  - 14 dead scopes remain on epyc13.
  - 30 stalled jobs have no lane.
  - Lanes: FLEET-TRIAGE, owners.
- **No-progress notices unanswered:**
  - svc_lo rs_w t1 in CTS: 28.7 h, 12.2 h silent.
  - kv3_hub_C in global placement: 17.5 h.
  - Leaf t8, t32, t75 placement plateaus.
  - Lanes: S81-SVC, KV-DISPATCH, PLACE-S81-LEAF.
- **Silent since before the outage:** STACK-TOOLS (01:09), MDRC-CORES (01:10), DRC-TRUTH (01:16), DIE-ASSEMBLY (01:25), ATTEND (01:43, owns 8 QC units), S81-WIDEN-BIND (01:23), QC-STAGE (01:22), RECORDS-HYGIENE (01:33), FLEET-TRIAGE, MERGE-QUEUE, SIGN-QC-HEAD, SIGN-S81, DIE-QC.
- **Ownerless or dead owners:** PARK-STALE lists 227 stale holds, including owner "QC (dead)" on native59. LIVE-LANES shows HGI-WIDEN and QC-WIDEN as live on a running job with last posts 12-07.
- **Duplicate:** DIE-ASSEMBLY and DIE-S1-OTHERS remain one job under two names. S81-SVC and PLACE-S81-SVC both hold t2_att and t4_att kits.

## 6. Disk, memory, safety
- **Hub.**
  - Root is at 80 GB free (83 %).
  - Scratch fell from 641 GB to 611 GB between 03:05 and 07:05, about 7.5 GB per hour, so about 3 days to empty (ESTIMATE).
  - Load was 160-213 on 112 threads all night, and the hub missed three ssh probes. Every timer and the count writer live there.
  - Lanes: FLEET-OPS-R, FLEET-TRIAGE.
- **Other disks.** epyc7 78 % and epyc8 79 % on scratch; the rest are under 66 %. epyc13 is described as "disk failing" in one lane post and nowhere else. Lane: FLEET-OPS-R.
- **Memory.** No kill is recorded overnight (weak evidence, C3). Available memory at 07:27 was 215-432 GB per busy host. Lane: FLEET-TRIAGE.
- **Paused by others.** 16 jobs hold 122 GB with no named owner, 84 GB of it on epyc10 (unchanged since R30). Lane: FLEET-TRIAGE.
- **Codex.** `codex -a never -s danger-full-access` (PID 4053287) ran unsupervised for 4 hours, applied a plan event on four hosts and repaired ssh aliases. Decide: hand back and stop, or give it named lanes. Lane: COORD.
- **Sweep.** No new provenance loss is posted. Kit RTL and bind hash are still not exported with records. Lane: AUTO-EXPORT.

## 7. Capacity, agent usage and the outage
| host | running threads / cap (07:27) | note |
|---|---|---|
| intel2 (hub) | 166 / 224 | load 168 on 112 threads |
| intel3 | 207 / 224 | full |
| epyc7 | 190 / 192 | 3 paused, 129 GB |
| epyc8 | 166 / 192 | |
| epyc9 | 176 / 192 | |
| epyc10 | 141 / 192 | 51 spare; 8 failed units |
| epyc13 | 2 / 192 | load 2-3 since at least 03:05; 919 GB available |
| epyc14 | 151 / 192 | |

- **Idle (ESTIMATE):** about 300 threads under the cap, 190 of them on epyc13 (about 1,300 thread-hours overnight). Use it or release it; the hub is the overloaded host. Lanes: COORD, FLEET-TRIAGE.
- **Outage cost (ESTIMATE):** 4 h 05 min with no lane.
  - Machines stayed 85 % busy, so the loss is in decisions, not CPU.
  - About 12 failed or finished results sat unread for 2-6 h.
  - One dead route held a 120 GB ask on epyc10 for 6.7 h.
  - KV had no launch.
  - Sign-off moved 0.
- **What ran without agents:** the count timer (+9 stage 1), stage-2 closure (coll_ft pass), watchdogs (report only), and Codex.
- **Agent usage (JUDGEMENT):**
  - The weekly limit is now the scarcest resource; this is the second outage in a week.
  - The repeated watch lines are timers, not turns.
  - Turns go to about 50 live lanes, 13 of which were silent before the limit.
  - Merge the duplicate and silent lanes' polling into fewer turns, without parking sign-off.
  - Keep execution on Sonnet.
  - Write a standing Codex cover brief so the next limit is planned.
  - Lane: COORD.

## 8. Rates and 24 h projection
- **Achieved (EXTRACTED series):**
  - Stage 1: 499 (21:05) to 524 (07:05), +25 in 10 h; +19 since R30; outage rate 2.25 per hour, columns only.
  - Signed off: 394 (21:05) to 384, -10 in 10 h; 0 since 01:44.
  - HEAD + QC signed: 179 now, against 189 at 21:05 and 205 at 10:08 12-08.
- **Need (ESTIMATE, 22.7 days):**
  - Stage 1: 354 open + 12 old-stack = 366 records, 16.1 per day.
  - With 90 "layout to be replaced" and 48 slot-fit rebuilds: about 22 per day, plus four die routes.
  - HEAD + QC: 48 unsigned plus about 81 signed-with-mark is about 130 actions, 5.7 per day. The achieved rate is negative.
- **07:30 12-10, stage 1 (ESTIMATE):** 540-575, central 555, if column intake continues. If the landing check fails the columns as it did 2 of 2, it is 510-530.
- **07:30 12-10, signed off (ESTIMATE):** 380-392, central 386. Plus: coll_ft, hd_serdes re-sign, two spot-clean HEAD rebuilds. Minus: merged-DRC re-checks, core_tx.

## 9. Die size (SAYS lanes; nothing composed)
- **S81.**
  - The in-slot M9 failures tonight (t4_att 35,209, mus 34,000-50,000 residual) add growth pressure.
  - The 1.0 mm budget to the 34 mm cap is already used by +33 % on six rs types.
  - No die size was posted after any outline change.
  - Lanes: DIE-S81-KV, PLACE-S81-SVC, PLACE-S81-DSDV.
- **KV.** Stretched; the size is still not posted. Lane: KV-AREA.
- **QC.** v3/v4 extents are not posted. Lane: DIE-QC.
- **HEAD.** Grown hd_lep0N (1071 x 1668) is not in the die plan; the counted cut left 628 cells over the stand-in unchecked. Lane: DIE-ASSEMBLY.

## 10. Replication outlook (EXTRACTED table; chances are JUDGEMENT)
| die | state 07:05 | change since R30 | chance by Dec 31 |
|---|---|---|---|
| HEAD routed + signed | 31 of 32, 27 signed | +1 signed (hd_spn); lep0N route dead at 584; ECO proof not clean; 14 die route workers started, no result | about 30 % |
| QC routed + signed | 184 of 195, 152 signed | +3 signed, +1 routed; 10 rows with no successor; su re-hardens silent | about 20 % |
| S81 routed | columns 14 of 216; leaf 47 of 75; svc 1 of 24; dsdv 24 of 41 | +10 columns (unchecked), +7 leaf; three M9 trials failed | about 20 % |
| KV routed | pv 1 of 32; pc 0 of 24; hg/hgi 12 of 23 (old-stack) | +1 (hub_Ei); no launch for 16 h | about 10 % |

All four dies routed and HEAD + QC signed off by Dec 31: under 10 %.

## 11. Codex lanes
- One takeover session covered the outage; `CODEX-LOG.md` was last written 07:23.
- **Useful (SAYS):** restored 23 QC child views, HEAD origin contract 359/359, t37 reach measured, leaf t24/t71 exports, ssh alias repair.
- **Risk:**
  - The plan apply at 05:10 was unreviewed.
  - Private trials failed without a post.
  - Five "cross-lane" posts carry a title only.
  - An "Option A accounting decision" for 31 capped columns sits in `CODEX-LOG.md`, unrecorded in OWNER-RULES.
- **Action:** COORD posts a handback list (units Codex launched, by lane), then either ends the session or assigns it lanes no Claude lane holds.
- Merge item 80f3985178af and the regional cutter branch still have no disposition. Lane: MERGE-QUEUE.

## 12. Not checked
- Any database, kit or log on a build host; earlyoom journals off the hub.
- Why the runtime sync exits 4, and which runtime each host uses.
- The KV full bind result and the HEAD die route worker state.
- AGIdock, HBM, epyc13 disk health.