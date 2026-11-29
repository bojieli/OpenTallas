# FABLE-FLOW-2250 (11-28, delta since 21:00): 6 classes not in CLASSES.tsv (2 of your suspects confirmed as new, 4 filed by lanes); open classes S81 58 (flat), HEAD 46 (up 1), QC 48 (flat), KV 39 (flat), FLEET 26 (up 2)

Read 22:47-23:05 hub clock, read-only: CLASSES.tsv against 9fd56366f3b (last written 22:33), CLOSURE.tsv, PROPAGATION-1128.tsv (200 rows, first 60 read), COORD posts 20:49-22:43, 61 post files, the autopilot journal since 21:00, kit_wave.json die flags, and one ssh look at epyc8, intel1, epyc7, epyc9, epyc10.
Not done: PROP and REVIEW-NOW posts read at 300-900 characters; VIS-REOWN, FLEET-OPS-R, mq skipped; no job log read; main not checked. Candidates per review: 23, 15, 7, 8, 9, 5, 2, 2, 2, 4, 3, 6.
Format: class | die | evidence | fix | owner lane.

## Your seven suspects
1. P-PARK-STALE | CONFIRMED, new | dies.s81.parked was set 11-26 16:41 by dead S81-INT-R2 and stopped every S81 launch for 53 h (journal 22:05: "DIE-OFF s81 ... DIE-PARKED owner S81-INT-R2"); the flag is now unset. hbm is the only die still parked (owner COORD, by design)
2. P-HOLD-STALE-PLAN | CONFIRMED as a fact, not new: same cause and fix as P-HOLD-OVERDUE; add as alias | kit_wave.json still carries 169 S81, 57 QC and 46 KV hold_items; 16 KV ones are KV-OWN-RSTREACH with ETA 11-25; the journal shows 9 QC types LAUNCH-REFUSED on "LBL-FAIL: VIS-COVERAGE row is FAIL" written against old plans
3. P-FORK-QUEUE | PARTLY, not new: P-POSTPUBLISH-DISK sub-cause full-fork-per-probe | at 22:48 epyc8 ran 6 ot-tree-fork processes at once, from 5 different rt shas, plus 3 rsync pairs, at 95 % full; I did not see 11 queued
4. P-HOST-LOCALITY | CONFIRMED as a fact, not new: alias of P-FLEET-LOCALITY | epyc9 and epyc10 have neither s81_head_r18w12_1126 nor qwen_compute_qc_join_2100_77f2_1126, yet both hosts are now in the kit_wave host lists of all four dies; FLEET-OPS-R5 says the die trees were "not hand-copied"
5. P-POSTBIND-STAGING-PARTIAL | CONFIRMED for KV, REJECTED for QC | KV: the lane staging script copies only _postbind/out plus the seal, while bind.f names postbind/rtl files; 62 of 157 inputs missing on epyc7; live D not affected. QC: staging is complete on all 3 hosts (404 files, 220 of 220 bind.f paths resolve); the QC failure is a4
6. P-HUB-SERVICE-STALE-CODE | NOT CONFIRMED | the only stale-code case is the one tick that started 21:40:24, 24 s after rt/current flipped. The journal at 22:39 shows the new step name (tool_skew_measure_gated), so the service runs new code; the fix simply did not work (b1)
7. P-DISK-REFILL | CONFIRMED as a fact, not new: P-POSTPUBLISH-DISK | intel1 97 % -> 91 % after cleanup (329 GB free); epyc7 94 %, epyc8 95 %, and FLEET-OPS-R5 reports writers refilling during the cleanup (epyc7 546 -> 491 GB in 25 min). The writers are the new PROP and REVIEW-NOW lanes, about 50 GB per fork

## (a) Not in CLASSES.tsv
1. P-PARK-STALE | S81 | suspect 1 | park and hold flags carry a live owner and an expiry; the tick posts any flag whose owner is not in LIVE-LANES | CLASS-TRACK-R3 registers; FLEET-OPS-R5 for the check
2. P-POSTBIND-STAGING-PARTIAL | KV | suspect 5; filed by KV-INT-R3 20:58 | staging copies everything bind.f names; publish_gate resolves bind.f on every gen host | KV-INT-R3
3. P-ROLL-R8-PIN-DROP | QC | ruled 21:26, fixed 31ea4f73f5a, not registered. The roll dropped the R8 pin: 673 su_l sinks padded 1-7 cycles late, 7 types BAD, D r001 withdrawn and the QC timer disarmed | register; S81, HEAD, KV exposure check is with PROP-RTPIN | CLASS-TRACK-R3
4. P-KIT-REBASE-POSTBIND | QC, maybe all | QC-INT-R3 22:30: on rt/current, bind.py kit_rebase_path rewrites postbind-copy paths onto the kit tree before the keep list, so kit_rtl fails "preferred HDL source missing .../_postbind/out/rtl/bind_cells.sv". Every 77f2 kit that takes this path dies: 5 REVIEW-NOW-QC kit deaths so far, and the two wave launches of 22:23 are exposed. A die blocker that arrived through rt/current | generated bind outputs go ahead of the old_base rule, with a test; sibling check on KV, S81, HEAD | QC-INT-R3 (QC-R3-REBASE)
5. P-R8STALE-INTREE-BASE | QC | QC-INT-R3 22:20: plan_gate_pre compares the R8 table with itself when the base plan is in the same tree, so R8STALE fails although the table was re-derived | compare against the live snapshot or require --base-tree | CLASS-OWNERS-R3
6. P-PUSH-GATE-RESTART-STARVE | FLEET | FLEET-OPS-R5 21:25: ot-push-main restarted its gate every time main moved; the tick-fix push restarted 3 times and hit the 3,000 s timeout. Fixed f34ca41f2986 (push lease) | register and close; matters more now that every lane pushes to one rt | CLASS-TRACK-R3
Alias only: P-HOST-TERMINATED-ARTIFACT-LOSS (COORD 21:45) and P-HOST-LOSS = P-EVIDENCE-VOLATILE; P-HOLD-STALE-PLAN = P-HOLD-OVERDUE; P-HOST-LOCALITY = P-FLEET-LOCALITY.

## (b) Classes that rose
1. P-AUTOPILOT-TICK-OVERRUN | FLEET | after the 21:37 fix, ticks still take 720-947 s against the 900 s limit (TICK-TIMES 21:56 947, 22:14 936, 22:29 806, 22:44 720); launch_safe is unchanged at 50 calls / 189-231 s; the every-third-tick skew gate never skips because rt/current changes every tick | cache launch_safe refusals for real; SHARED-CODE f09638b1e12e removes 27 s | FLEET-OPS-R5
2. P-RUNTIME-MANIFEST | all | under "no pinned versions" rt/current moved four times in about 70 min (83706eedbd34, 994d7ac8d75f, 122e9a702443, f09638b1e12e); a4 came in that way; 13 event env files still pin 10 different rts; S81, HEAD and KV kit_wave tools_sha are still pinned | SHARED-CODE; a kit_rtl replay per die before each rt/current flip | SHARED-CODE
3. P-FLEET-LOCALITY | all | suspect 4; 13 job deaths since 20:47 are "NOT-RUN SETUP missing input" (KV 4, PROP 5, REVIEW-NOW 1, QC 1, KV-SEATGEO 1, KV-TAPS 1) | replicate live trees to epyc9 and epyc10 before they take kits | FLEET-OPS-R5
4. P-POSTPUBLISH-DISK | FLEET | suspects 3 and 7; 26 new lanes since 22:00 | one shared fork per die per form, overlays for rows | FLEET-OPS-R5, each PROP lane
5. P-HOLD-OVERDUE | S81, QC, KV | suspect 2. After the unpark S81 shows 123 eligible rows and 0 scheduled: "BIND_PREFLIGHT_PENDING" on all 123 (22:36). CLASS-TRACK-R3 marks 17 table rows OVERDUE | REVIEW-NOW lanes re-key or drop; watch the next S81 tick | REVIEW-NOW-*, S81-INT-R3
6. P-EVIDENCE-VOLATILE | HEAD | epyc12 is gone for good: the W12f die-clock trunk, the START ctree, POCKET's derive inputs and 28 routed ILMs have no other copy (HEAD-INT-R3 21:02). The die clock is rebuilt on intel1 with three approved trial deviations | as ruled 21:13 | HEAD-INT-R3
7. Review census on current plans | KV 0 GOOD of 83 unsigned types; S81 leaf side 10 GOOD, about 102 BAD; S81 col 208 released; QC cb*, su_c, fw, st_a_v2, coll_core BAD; HEAD 7 GOOD. The BAD causes map to C-LEG405, C-TAP-LOAD, C-RST-RELAY-REACH, C-LOGIC-PILE, C-STREET, C-FSTART-HALFCYCLE, C-PC-PHY-INGRESS; counts rise when CLASS-TRACK-R3 folds them in | PROP rows | INT-R3 lanes
8. P-DEATH-UNCLASSIFIED | FLEET | 9 "DESIGN-FAIL, no cause line" deaths (REVIEW-NOW-QC 5, PROP-LANDREACH 2, S81-COL 1) | cause line from the kit_rtl error | FLEET-OPS-R5
9. P-STAMP-DRIFT | FLEET | COORD stamps 23:05, 23:20, 23:25 on posts made 21:55-22:15 (self-corrected 22:17); rulings are still cited by the wrong time | - | COORD
10. Table: P-ABSPATH-WAVEPREP-LINEAGE HEAD 18 (fixed 125ce57c0eba; S81 and KV tuples measured clean, table still says unmeasured), P-OWNER-CHECKOUT-TOUCHED 2, P-WAITER-FALSE-FAIL 3 (fixed 8d48ece2e09e)
Down: QC launches resumed (2 LAUNCH at 22:23-22:24, first since 11-27 17:13); S81 unparked; HEAD W13s and KV core8n have publish_gate PASS and armed timers; epyc9 and epyc10 back; count 608 any / 483 current.

## (c) Items with no owner
1. Replicating the four live die trees to epyc9 and epyc10 | hosts are in the lists, trees are not there; nobody has taken the copy | FLEET-OPS-R5
2. S81 first launches after the unpark | REVIEW-NOW-S81-COL was to confirm job ids on the next tick; no post; the tick says BIND_PREFLIGHT_PENDING x123 | REVIEW-NOW-S81-COL, S81-INT-R3
3. QC slw_stm_v3 and coll_ftc | RETRY-KEY-LAUNCH logged on every tick (22:05, 22:21, 22:36) with no LAUNCH line after it | QC-INT-R3
4. The two QC wave launches of 22:23 against a4 | nobody is watching whether they die in kit_rtl | QC-INT-R3
5. Registrations in (a), three aliases, and the measured-clean ABSPATH rows | CLASS-TRACK-R3
6. C-CONE-DEPTH sys_c u_dcal.u_seq | KV asked QC again at 22:31; no QC answer since 11-27 13:18 | QC-INT-R3
7. Seven LEC re-proofs that were on epyc10 and epyc11 | epyc11 is gone, so those must re-run | LEC-R3
8. Coord-side epyc11 names: kit_wave.json place_prefer on all four dies, bin/near_close.py, bin/stand-down.sh, two crontab lines | FLEET-OPS-R5 listed them as "still to do"
9. Owner checkout revert | sent to the owner; no confirmation on the hub | owner
10. S81 guarded apply | D3 sealed bind still in baseline PRE at 22:02 (97 min); publish_gate verdict estimated 02:30; under MERGE-ASAP it applies on green with nobody required to be awake | S81-INT-R3 arms the timer as soon as the gate passes

Counts: not in table 6 (2 suspects confirmed new, 4 lane-filed); risen 10; unowned 10. Suspects: 1 new, 1 new for KV only, 4 confirmed as aliases of existing classes, 1 not confirmed.
