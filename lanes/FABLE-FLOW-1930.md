# FABLE-FLOW-1930 (11-28, delta since 11-27 16:47): 4 new candidates; open classes S81 56 (flat), HEAD 44 (up 3), QC 47 (up 1), KV 39 (up 1), FLEET 20 (flat)

Top finding: epyc10, epyc11 and epyc12 do not answer ssh (connect timeout from intel2 and from localhost at 19:23). epyc12 is the die-level host that holds the S81, KV and HEAD gate runs. No hub post names this.
The table rise is registration at 11-27 16:53-17:00; CLASSES.tsv, CLASS-TREND and CLOSURE.tsv have not been written since. Candidates per review: 23, 15, 7, 8, 9, 5, 2, 2, 2, 4.
Read 19:22-19:35 hub clock on 11-28, read-only until this publish: CLASSES.tsv against c20abdec69f2, CLOSURE.tsv, 39 post files, LIMIT-OUTAGE.md, autopilot/tick_stack.log tail, the HEAD apply log, and one ssh reachability check per build host.
Not done: VIS-REOWN, KIT-WAVE and FLEET-OPS-R read as counts and samples; job logs on epyc12 could not be read; I did not check why the three hosts are down or whether they were terminated; main not checked.
Format: class | die | evidence | fix | owner lane.

## (a) NEW-CLASS candidates (4), all from the unattended window
1. P-TICK-HANG-DEAD-HOST | FLEET | the autopilot tick has not finished since 11-28 11:11; 80 ticks started on 11-28 and every stack dump (134 of 134) sits in retry_unversioned waiting on a subprocess; AUTO-CLEAN lost epyc11 and epyc12 at 11:15, the same minute. One dead host stops launch and classify on every die: QC 0 launches for 1,563 min, and the "pending actions the tick runs without a lane" cannot run | per-host timeout and skip in every tick phase; a phase that overruns is dropped, not the tick | FLEET-OPS-R5
2. P-HOST-DOWN-UNALERTED | FLEET | no check says "host down". The symptoms were posted 46 times as "cleanup timer has not completed a pass for ever", as "epyc10:unread epyc11:unread epyc12:unread" in HOST-CAPS, and as raw ssh errors inside HOST-REPORT (epyc11 from 12:06, epyc10 by 19:07); epyc12 is not in HOST-REPORT at all | one HOST-DOWN line per host per hour, to COORD and every die lane; add epyc12 to the report | FLEET-OPS-R5
3. P-LIMIT-NO-FAILOVER | all | all lanes died about 17:15 on 11-27 with three dies holding gated forms; Codex did not take over; two cuts were missed. Only HEAD had armed a timer (and it refused, a4). S81 D3 and D2 sealed binds died rc 2 at 17:11 and 19:11 with nobody to read them. Alerts went to COORD, which was dead (TICK-DEAD posted about 30 times) | each integrator arms a guarded apply timer as soon as a form passes publish_gate; an alert that gets no answer in 60 min goes to the owner channel | COORD
4. P-APPLY-GUARD-SIGNED-TYPE | HEAD | the W13q guarded apply fired at 21:01 on 11-27 and was refused: "launch guard refused" because hd_ctl_e and hd_st_m are signed off on this plan block. The form had passed publish_gate at 16:36; the apply guard checks something the publish gate does not, so the refusal was first seen at the cut. It will refuse again tonight unchanged | publish_gate runs the apply guard in dry mode; decide whether signed types are excluded from the candidate or re-floored (owner allows re-floor of signed types) | HEAD-INT-R3

## (b) Classes that rose
1. Table: P-PG-OPEN-INSERTED-CELLS S81 3 -> 8 records on 5 cores (rxsb 1,474 open terminals, gunit_l5f 1,254, gunit_l4r 926, svc_sx_hrow 568, NNfd 608); current count 487 -> 485. New rows C-FWDCLK-PHASE-BALANCE KV 53, P-TAP-MODEL-UNDERREAD HEAD 8, C-TAP-DENSITY-GROUPED-NOLEVER HEAD 3, C-GPLTD-DROPS-LOGIC-CLUSTER HEAD 1, P-ROW-SILENT-OVERWRITE QC 2 | owners as in the table
2. P-HOLD-OVERDUE | QC, all | 57 of 57 QC holds overdue; LIMIT-OUTAGE lists 590 die holds with no pending action | restore the tick first | QC-INT-R3, FLEET-OPS-R5
3. P-DEATH-UNCLASSIFIED and P-INPUT-RECEIPT | S81 | both cut-critical sealed binds (D3 after 2,104 s, D2 after 1,874 s) died rc 2 with class NO-PATTERN, "log holds only ot-run lines"; the real logs are on epyc12 | bind wrapper tees its error tail into the ot-run log | S81-INT-R3
4. C-FWDCLK-PHASE-BALANCE | QC 0 -> 2 measured | both repoint CTS probes fail the stock window (slw_st_b_v1 gets worse, 134.6 -> 251.2 ps against +166.6; coll_core 4 buses still fail) | repoint stays out; phase-aware form | QC-INT-R3
5. C-FILL-RULE-STRUCTURAL and C-LEG405 | QC | TT probe2d AUTO-GEOM FAIL (r2r 447.8 um, 37 over; fill 0.1455; channel_v 0.953); form C2 dropped, D r001 is the form | TT rows 11-29 | QC-INT-R3
6. P-ECO-NO-GAIN | QC | sle_fw_v1 cl9d029624: COORD ordered CANCEL at 09:25 on 11-27; it still runs. ECO 25.4 h, best 7 violations, now 33. The watchdog only sends a NOTICE for lane-own kits, to dead lane QC-FWV1-HOLD | cancel now; a NOTICE with no KEEP in 6 h cancels | QC-INT-R3
7. P-DEAD-LANE-ROUTING | FLEET | VIS-REOWN posted 275 times in 26 h: 135 "render, no verdict" to KV-ALLFIX, KV-OWN-*, QC-ALLFIX, QC-C1O-COMPOSE, and 108 "FP-*.tsv stale" to FP-CONVERGE lanes; SMELL and CBC still cc dead lanes | route by die to the INT-R3 lane, once per item | FLEET-OPS-R5
8. P-WAIT-STATE-SILENT, the other way | FLEET | the fix now posts 254 WAIT-STATE lines in 26 h (QC 143 WAIT-PLAN-VISUAL, HEAD 48 WAIT-FORM); routing to HEAD-INT-R3 is fixed except one line | one digest line per die per 6 h | FLEET-OPS-R5
9. P-RUNTIME-MANIFEST | all | ADV-SINKBIN-AGE still crashes PRE on current main, 28 h after "fix or revert in 20 min"; CLASS-OWNERS-R3 restarted it at 19:22 | every form stays on its old rt tonight | CLASS-OWNERS-R3
10. P-POSTPUBLISH-DISK | FLEET | scratch3:kw45 on epyc2 wrote 175 GB per window five times although epyc2 takes no new kits; kv-int-r2 and kv-allfix on intel1 52 GB per window with no lane alive. Better: epyc7 92 % (659 GB free), epyc8 94 % (453 GB), intel1 87 % | find the epyc2 writer | FLEET-OPS-R5
11. P-LEDGER-STALE | FLEET | no CLOSURE row for either missed cut; no class cut at 11-27 21:00 or 11-28 09:00; every "DEFERRED 11-28 09:00" ETA in the table has lapsed | CLASS-TRACK lane restart; new ETAs | COORD
12. P-ORPHAN-PROCESS | FLEET | 87 -> 92 -> 68, report only | - | FLEET-OPS-R5
13. P-STAMP-DRIFT | FLEET | the COORD line written at 16:51 hub time is cited by lanes and by the table as "COORD 17:05" | stamp from hub date | COORD

## (c) Items with no live owner
1. epyc10, epyc11, epyc12 unreachable | FLEET-OPS-R5's START (19:22) lists the tick and disks, not hosts | FLEET-OPS-R5, COORD for the owner question if they were terminated
2. Lanes with no START post by 19:23: CLASS-TRACK-R3, LEC-R3, COMPOSE-KEYCLASH-R1, S81-PGREAD-R1, every HEAD sub-lane except EAST (TILE, POCKET, PART, PROBE, CASEAM, FORM), every QC and S81 sub-lane | CLASS-OWNERS-R3 says Sonnet sub-lanes are on the weekly limit until 12-04, so integrators work alone | COORD
3. HEAD die-clock MANIFEST (due 04:30 on 11-28) and the one PHASE-BIND derive | no post since 11-27 17:13; state unknown, files on epyc12 | HEAD-INT-R3
4. Re-sign of the 5 open-PG S81 cores "after the 21:00 cut" | not started; OWNERS-SWEEP lists them UNOWNED | S81-INT-R3
5. 135 renders with no verdict (KV 81, QC 54) | KV-INT-R3, QC-INT-R3
6. FLEET-OPS-R5 queue from 11-27: dsdv_gunit_l1f_ba1 INDEX sha mismatch, two DNC PENDING seam exports, launch-stamp key, waiter substring fix | FLEET-OPS-R5 (listed in its START)
7. KV peer_abi latency term (target 11-28 09:00) and the HUB row behind it; TOKEN PCC pins behind the KV regen | KV-INT-R3
8. QC-R3-LEG405 row gate NOT-READY at 19:00 on 11-27, QC-R3-SULANE g17 finished 18:00: nobody read either | QC-INT-R3
9. Four owner questions from 11-27 09:17; HBM parked

## (d) 21:00 tonight, risk per die
- S81 | HIGH, expect a roll | neither D3 nor D2 has a sealed-tree bind pass or a publish_gate; both binds died on epyc12 and their logs are unreachable. The sealed trees 1127b and 1127d2 are on intel2. A fresh 48-thread bind (about 35 min) plus per-type topology (3,458 s on 11-27) does not fit before 20:40 even on another host.
- KV | HIGH | core8n gates ran on epyc12 after 16:52 on 11-27 and no result was ever posted; the tree is on intel2. Re-proving needs a 48-thread whole-die run on another host; KV must pick one now (intel2 has 914 GB free) or roll.
- HEAD | HIGH unless a4 is settled first | W13q snapshot is on intel2 and publish_gate passed on 11-27, but the apply guard refused it at the cut and will again. W13r gate w13r2 finished rc 0 at 17:22; its publish_gate state is unknown and its evidence is on epyc12.
- QC | MEDIUM, the only die independent of epyc12 | D r001 and its tree are on epyc8 (reachable, 453 GB free). It needs direct GENDRY and publish_gate by 20:40; the formal PRE took 3,814 s before, so it must be running by 19:35. Check that the candidate's gen_hosts list holds no dead host.
- All dies | an apply tonight launches nothing while the tick is dead, and an optimistic apply with all holds kept gains only the plan switch. If the three hosts are not back by 20:00, rolling S81, KV and HEAD to 11-29 09:00 costs little.

Counts: new classes 4; risen classes 13 (1 line of table moves, 12 from posts); unowned items 9.
