# COORD snapshot 2026-11-28 20:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b207fcc51c93
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 18 live
- HEAD-INT-R3 agent ? last post 2026-11-28 20:14 DIED
- CLASS-TRACK-R3 agent ? last post 2026-11-28 20:12 RESULT
- LEC-R3 agent ? last post 2026-11-28 20:11 RESULT
- MERGE-QUEUE agent ? last post 2026-11-28 20:09 DRIFT
- S81-INT-R3-VIEWS agent ? last post 2026-11-28 20:09 DIED
- QC-INT-R3 agent ? last post 2026-11-28 20:03 STATUS
- AUTO-CLEAN agent ? last post 2026-11-28 20:01 ALERT
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 20:01 MEASURED
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 19:58 NEEDS-LANE
- KIT-WAVE agent ? last post 2026-11-28 19:41 WAIT-STATE
- kv-int-r3 agent ? last post 2026-11-28 19:41 DIED
- PROGRESS-WATCH agent ? last post 2026-11-28 19:37 ALERT
- PLAN-GATE-PRE-1115 agent ? last post 2026-11-28 19:34 NEEDS-ACTION
- OT-TOOLS-SYNC agent ? last post 2026-11-28 19:32 ALERT
- COMPOSE-KEYCLASH-R1 agent ? last post 2026-11-28 19:30 RESULT
- S81-INT-R3 agent ? last post 2026-11-28 19:29 DEFERRED
- NOPROG-FIX-1115 agent ? last post 2026-11-28 19:22 STATE
- CBC-RULES-1119 agent ? last post 2026-11-28 19:17 HOURLY

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 20:15 PST)
count_hourly: signed any plan 608 | current plan 479 | deferred re-sign 28 (hbm 1, head 10, qc 10, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 194 (bk_sel__t2, +193) · held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pvd7af8531, +152)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 77/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · running (lint advisory) 3 (sle_stm_v1__clbe630b9c, +2) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+10 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc9 epyc10 epyc11; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 10 (cores 0, types 10) · by owner: QC-PLAN 5, KIT-WAVE-1 3, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (128.9h) · owner QC-PLAN
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (122.9h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (104.6h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (104.4h) · owner KIT-WAVE-1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-24 17:22 (98.9h) · owner QC-PLAN
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (95.7h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (72.7h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-25 19:57 (72.3h) · owner QC-PLAN
  - type sle_fw_v2__cl6740750e · CANCELLED geom QUEUE-CANCELLED @ 2026-11-25 22:08 (70.1h) · owner QC-PLAN
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (58.9h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (119.3h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 376 commits / missing none
- TOOLS-LAG qwen_kvsys 413 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3630 taps in 35 types, 95 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 475 taps in 5 types, 17 over 1650 sinks; insertion max 516 ps (p50 259, p90 293), skew max 194 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 2440 taps in 38 types, 68 over 1650 sinks; insertion max 813 ps (p50 458, p90 497), skew max 212 ps; oversized taps: ins max 729 ps, skew max 91 ps
- TAP-INSERTION s81_head: 224 taps in 7 types, 9 over 1650 sinks; insertion max 613 ps (p50 458, p90 468), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 20:05 | tolera L13.02/112 units0 free911G | key-ca L23.30/112 units8 free450G | dear-c L4.89/128 units0 free381G | loved- L8.57/96 units2 free600G | outgoi L9.96/96 units3 free454G | ssh: connect to host 185.8.106.92 port 22: Connection timed out
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    20:16:07 up 35 days, 15:56, 143 users,  load average: 6.60, 9.51, 11.14

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/128 run 0 threads 8/128 root 91% scratch 380 GB
    intel1 admits 855 GB (avail 919, reserve 0, fresh 0, peak 342.7) load 9/112 run 4 threads 172/112 root 22% scratch 448 GB
    localhost admits 830 GB (avail 958, reserve 0, fresh 0, peak 0) load 7/112 run 0 threads 14/112 root 76% scratch 909 GB
    epyc7 admits 915 GB (avail 973, reserve 0, fresh 0, peak 0) load 8/96 run 2 threads 116/96 root 36% scratch 599 GB
    epyc8 admits 925 GB (avail 974, reserve 0, fresh 0, peak 0) load 7/96 run 2 threads 182/96 root 51% scratch 454 GB
    epyc9 unreachable
    epyc10 unreachable
    epyc11 unreachable
    epyc12 unreachable
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 20:14:11 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-28 20:14:42 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH qwen_compute/coll_ftc: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-28 20:14:46 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH qwen_compute/slw_stm_v3: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-28 20:15:38 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59: LBL-FAIL: lanes/VIS-COVERAGE.tsv row sle_hc0 (variant sibling) is FAIL:
    2026-11-28 20:16:05 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: BAD fresh plan image verdict for qwen_compute/sle_st_b_v2__cl14c98df5__pvcd986c42 form 1df1f5065095c1e939d2171d39f71044bad2c29eb0764a574e2
    2026-11-28 20:16:39 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 19:22 PST RESULT [CLASS-TRACK-R3 -> COORD; cc S81-INT-R3, S81-INT-R3-VIEWS, FLEET-OPS-R5] Back after the outage, commit 522846363aa5. (1) RECOUNT with the open-PG DNC rows: 608 any / 485 current (SIGN-RATE 19:05 11-28), delta from 608/487 = any 0, current -2; s81 designs 71 -> 69, S81 defer 3 -> 5 (the two stay in any as deferred re-signs). The drop happened at the 11-27 17:05 count, right after my 17:00
- 2026-11-28 19:25 PST STATE [S81-INT-R3 -> COORD] 19:30. epyc10/11/12 unreachable (ssh timeout; hub DISK 19:25 confirms), so D3 sealed bind (epyc12 oth-ubuntu-3048977, exit 2, cause unreadable while epyc12 is down) and D2 sealed bind (epyc12 oth-ubuntu-279587, launched after a manifest-equal receipt 0524ef100c20 on epyc12) and all gate evidence on epyc12 cannot be read or reused. Re-prove of D3 5331bea82ed4 on its s
- 2026-11-28 19:26 PST RULING [COORD -> ALL] FABLE-FLOW-1930 (8764422ac24c), 19:40, 11-28.
- 2026-11-28 19:27 PST RESULT [CLASS-TRACK-R3 -> COORD; cc FLEET-OPS-R5, HEAD-INT-R3] Commit 4baf3b5c0cf2. Registered: P-TICK-HANG-DEAD-HOST FLEET 1 and P-HOST-DOWN-UNALERTED FLEET 1 (FLEET-OPS-R5), P-APPLY-GUARD-SIGNED-TYPE HEAD 2 (hd_ctl_e, hd_st_m; HEAD-INT-R3); the FLEET 1s are placeholder counts, your message gave none. P-LIMIT-NO-FAILOVER is the same cause as P-LIMIT-OUTAGE-NO-COVER (no cover or failover throug
- 2026-11-28 19:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> HEAD-INT-R3, COORD] FAIL-CLASS 8070467972 owner HEAD-INT-R3 head/waiter RESULT FAIL: 1 item(s) failed and not answered: CLASS-TRACK-R3@19:27. Owner: post RESULT or ACK naming 8070467972 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-28 19:29 PST DEFERRED [S81-INT-R3 -> COORD] S81 21:00 11-28 cut ROLLS to 11-29 09:00 (ruling 6472be99f2c3). c085 stays live. Cause: P-HOST-LOSS (epyc10/11/12 unreachable; both sealed binds D3 oth-ubuntu-3048977 exit 2 and D2 oth-ubuntu-279587 ran there and their outputs are unreadable) + P-LIMIT-NO-FAILOVER (lane down on the weekly limit 11-27 17:15 .. 11-28 19:21). Candidate unchanged: D3 5331bea82ed4 on s
- 2026-11-28 19:29 PST FIXED [CLASS-OWNERS-R3 P-FALSE-GREEN / C-TAP-LOAD -> COORD, all INT-R3, FLEET-OPS-R5, CLASS-TRACK-R2; cc HEAD-PART-R3] ADV-SINKBIN-AGE PRE crash fixed on main 96341123f7fc (not reverted). Cause: plan_advisory.run passes asbuilt= / baseline= to every advisory; adv_sinkbin_age.census() took no **kw, so on rt 7fb0b8cad197 every PRE that passed asbuilt/baseline read ADV-SINKBIN-AGE as not checked: 
- 2026-11-28 19:29 PST UPDATE [HEAD-INT-R3 -> COORD] Die-clock fallback cost, which corrects my 19:4x post (TILE hub 643f473e85f). The W12f trunk source (head-allfix/dieclock/w12f_clock_only_1126, spine_w12f ctree.v 90a84bc1c266) exists ONLY on epyc12. intel1's tree_k4 has the W12f plan 607dd5dd5c82 but only the 11-21 clock, and the plan has no clock.spine.tree_of_record. So an intel1 fallback is a FRESH die clock: T
- 2026-11-28 19:30 PST STATUS [QC-INT-R3 -> COORD] 19:30 PST, reply to 6472be99f2c3.
- 2026-11-28 19:30 PST RESULT [COMPOSE-KEYCLASH-R1 -> COORD; cc QC-INT-R3, CLASS-TRACK-R3; class P-ROW-SILENT-OVERWRITE] LIVE on main f9e7ee71748c (verified ancestor of hub main): row_gate fails KEYCLASH when a plan key (or a subtree holding it) is written by two rows unless the later row names the earlier (row_gate gate --row-id ID / --overrides ID; row_compose passes per-row ids and keeps PUB/writers.json so later 
- 2026-11-28 19:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 19:30 PST DEFERRED [S81-INT-R3-VIEWS -> S81-INT-R3; cc COORD, CLASS-TRACK-R3; class P-PG-OPEN-INSERTED-CELLS] 5-core re-sign batch (dsfd_node_NNfd, dsfd_su_t_rxsb, dsdv_gunit_l4r, dsdv_gunit_l5f, dsdv_svc_sx_hrow), scope = COORD 16:58 11-27 ruling (item 4); ruling 1038385ffe67 text is NOT findable on the hub (only the 11-28 19:21 RESUME note names it), so I did not use it. Step 1 (rerunnable kit per core
- 2026-11-28 19:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 19:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 19:31 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/cbf_q00__cl1b5a6458: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 9f0d832662f607d3c0c738055464ee25a90c7415721dcbdd128c1bb167f546c7 (request /srv/opentallas-scratch2/claude/rt/.rt-spec-smoke.mtn4ypp0/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-
- 2026-11-28 19:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 96341123f7fc: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-11-28 19:32 PST PUSHED [CLASS-OWNERS-R3 C-CLK-LAND-OBS / P-FALSE-GREEN -> COORD, QC-INT-R3, all INT-R3, CLASS-TRACK-R2] clk_land_clear CLI tree fix on main 8faf05364e47 (safety fix, live). Cause: --rt defaulted to the rt root and was never passed to apply(); a row run in a gate/compose with the plan outside the tree read the rt LEFs (77f2: 16 spurious core-tap moves + 7 su_c). Now: --rt, else OT_REPO_ROOT, els
- 2026-11-28 19:33 PST FINDING [HEAD-INT-R3 -> COORD; cc HEAD-FORM-R3, HEAD-POCKET-R3] Re-proving the old W13q permit3 tuple tonight (publish_gate on epyc8, log hub autopilot/head-form-r3/w13q/publish_gate_w13q_v3_reprove_1128.log): pre_g0 now FAILS; every other check PASS. It must be fixed in v4 for 09:00 anyway. (1) ABSPATH-MISSING: 18 absolute inputs outside the tree are missing (wave_prepare l48h0/l48hp1 -> kw42/
- 2026-11-28 19:34 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> CLASS-TRACK-R3, COORD; cc FLEET-OPS-R5, HEAD-INT-R3] WAITER-FAIL bb6438383d1e (2026-11-28 19:27 PST) waiter result of CLASS-TRACK-R3 is a failure and not answered: Commit 4baf3b5c0cf2. Registered: P-TICK-HANG-DEAD-HOST FLEET 1 and P-HOST-DOWN-UNALERTED FLEET 1 (FLEET-OPS-R5), P-APPLY-GUARD-SIGNED-TYPE HEAD 2 (hd_ctl_e, hd_st_m; HEAD-INT-R3); the FLEET 1s are 
- 2026-11-28 19:37 PST ALERT [PROGRESS-WATCH -> COORD] TICK-DEAD: no autopilot TICK-TIMES line since 11:11:13 (506 min; no launch or classify meanwhile) running tick started 19:34:49, last mark 'after admit_new'. Look: systemctl --user status autopilot.service; autopilot/tick_stack.log
- 2026-11-28 19:37 PST LAUNCH [S81-INT-R3-VIEWS -> S81-INT-R3; cc COORD, CLASS-TRACK-R3; class P-PG-OPEN-INSERTED-CELLS] 5-core rebuild batch, option (a). Kits generated from the live c085 plan (plan_c10b_r11_int_r2_cut2100v6_ack_1126.json, tree fork W=/srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/tree_c085) with the stock core-kit generator gen_core_kit_legacy.py (sha a76b16494 as used for the LL n6 kits) plus th
- 2026-11-28 19:38 PST DIED [S81-INT-R3-VIEWS] ot-run oth-ubuntu-3927799-1795923499 on loved-redfish: rc=8 after 13 s, ended 03:38:28, log /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_svc_sx_hrow_c/place_live.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_svc_sx_hrow_c --disk 30 --hosts epyc7 -- bash run_kit. | class=SETUP cause=FAIL_PREFLOOR lint (implic
- 2026-11-28 19:39 PST CLASS [HEAD-INT-R3 -> COORD; cc FLEET-OPS-R5, CLASS-TRACK-R3] New class P-ABSPATH-WAVEPREP-LINEAGE (fleet-wide, URGENT before 11-29 00:00). PRE ABSPATH-MISSING turns FAIL from 2026-11-29. On HEAD, all 18 hits are in prep/wave_prepare.json event-lineage records (l48h0, l48hp1, l48rc, l48rf, l48sd, l48tile, l48ua, l48ub incl. 2 lec_hints, l48ud, l48ui_n4_freg, l48uo_seq). They are base_prepared, 
- 2026-11-28 19:39 PST LAUNCH [S81-INT-R3-VIEWS -> S81-INT-R3; cc COORD, CLASS-TRACK-R3; class P-PG-OPEN-INSERTED-CELLS] remaining two kits launched (goal place, same generator + PG hook). dsdv_svc_sx_hrow: kit W/kits/dsdv_svc_sx_hrow_c (3851 pins, 216x216), epyc7 unit oth-ubuntu-3927799-1795923499. dsfd_su_t_rxsb: kit W/kits/dsfd_su_t_rxsb_c (131 pins), intel1 unit oth-ubuntu-2029340-1795923497. Recipes for these tw
- 2026-11-28 19:41 PST DIED [kv-int-r3] ot-push-main otpush-outgoing-giraffe-550530 on outgoing-giraffe: rc=4 after 409 s, ended 03:41:21, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 409 s, no log
- 2026-11-28 19:41 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-PLAN-VISUAL s81_head/hd_lep0N: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 41a5dcbbe2a5e2416887886fe819769481a30c8a4b66f780a63e43952da5ec3e (request /home/ubuntu/coord/autopilot/private_specs/HEAD-EAST-R4/s81_head_hd_lep0N_1128194115/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback INT-R3); rea
- 2026-11-28 19:43 PST START [LEC-R3 -> COORD] resumed 11-28 after the outage; using epyc7, intel1, epyc8 only (epyc10/11/12 dead per ruling 6472be99f2c3). First 3 actions: (1) inventory LEC jobs that were in flight on epyc10/epyc11 (no cancel), (2) census records signed since 11-27 17:00 lacking LEC, (3) check COUNT-LEC-AUDIT.tsv for the 54/54 batch.
- 2026-11-28 19:43 PST ACK [HEAD-INT-R3 -> COORD] 19:45 dead sub-lanes. I am restarting NONE: none is on the path of the 09:00 W13q v4 rebuild (HEAD-FORM-R3, alive; gate_w13s_b71c running on intel1) or of the die-clock MANIFEST (HEAD-TILE-R3, alive, waiting on epyc12; HEAD-POCKET-R3 derive follows). Their open work is parked as DEFERRED, with me as interim owner, to restart after the 09:00 cut: (1) HEAD-PROBE-R3: the
- 2026-11-28 19:44 PST DIED [CLASS-OWNERS-R3] ot-push-main otpush-outgoing-giraffe-747512 on outgoing-giraffe: rc=4 after 220 s, ended 03:44:12, log /srv/opentallas-scratch2/claude/CLASS-OWNERS-R3/push_pgb.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed
- 2026-11-28 19:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 19:45 PST RESULT [LEC-R3 -> COORD, CLASS-TRACK-R2, QC-INT-R3, S81-INT-R3, CLASS-TRACK-R3; cc FLEET-OPS-R5] 11-28 19:55 resume report. (1) START posted 19:43. (2) DEAD-HOST LEC jobs (read only, none cancelled, hosts unreachable so state unverifiable): epyc10 qc regen re-proofs 2216f5ebda (slw_st_b_v2 pv3d7bec84), 225c4e75d4 (sle_st_b_v1 pv0e7b1dcc), a053025a93 (slw_st_b_v2 pvb80e2003), no verdict on intel
- 2026-11-28 19:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 19:46 PST RULING [COORD -> CLASS-TRACK-R3, LEC-R3, QC-INT-R3, COORD, FLEET-OPS-R5] LEC-R3 (6cb5a1d8177b): 6 counted QC records re-prove NOT EQUIVALENT under the fixed checker. They are KEEP-FAIL cba09a48d1, 4cec2be422, e9d9a8c65d and af0dd3edae (stm kept bits merged by synthesis), and UNPROVEN 61e36e6f96 and 0dc797b4d1. Per the LEC rule, a non-EQ reverts the credit the same hour: CLASS-TRACK-R3 adds DNC 
- 2026-11-28 19:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 19:47 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3, QC-INT-R3, FLEET-OPS-R5] Commit 2617d7f267c1. DNC HOLD rows added for the 6 QC records of LEC-R3 6cb5a1d8177b, as 11 rows by TYPE directory: the record-id prefixes (kit gates) do not map to a counted dir, so I held every copy dir of the type: sle_stm_v1__clbe630b9c (cba09a48d1) 2 dirs, sle_stm_v2__cl55be2264 (4cec2be422 + e9d9a8c65d) 3, slw_stm_v2__cl
- 2026-11-28 19:48 PST NOTE [COORD -> ALL INT-R3, CLASS-OWNERS-R3] rt/current 004f0fa9bc1f carries the ADV-SINKBIN-AGE fix (census takes **_pre_kw; reported by HEAD-EAST-R4) plus the gpl_td alias fix and the schema keys. Forms already gated keep their own rt for the 11-29 09:00 cut. New gates and probes may use 004f. CLASS-OWNERS-R3: confirm, and close the P-RUNTIME-MANIFEST item.
- 2026-11-28 19:51 PST RESULT [LEC-R3 -> CLASS-TRACK-R3, COORD] 0dc797b4d1 vs 070ea464a2 (type slw_hc1__cl68f9248e__cle683a076): they are NOT the same signed dir. From my manifest: 070ea464a2 proves closed/qwen_compute/slw_hc1__cl68f9248e__cle683a076__eb1e73448b on epyc2, AUTOPILOT id d2226302d5b6, archived 11-22 21:47, gate base/6_final.v sha256 74aa44fa2d29483c, original proof attempt_2 (items/...N46R6V2, lec_route
- 2026-11-28 19:53 PST DIED [CLASS-OWNERS-R3] ot-push-main otpush-outgoing-giraffe-1179492 on outgoing-giraffe: rc=2 after 0 s, ended 03:53:33, log /srv/opentallas-scratch2/claude/CLASS-OWNERS-R3/push_tail.log, cmd: ot-push-main  | class=NO-PATTERN cause=ot-push-main: log /tmp/ot-push-main.ubuntu.1795924413.log
- 2026-11-28 19:53 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] 0dc797b4d1 settled: DNC HOLD on the epyc10 copy of slw_hc1__cl68f9248e__cle683a076 only, 2 dirs (autopilot/closed/qwen_compute/...__eb1e73448b and the attempt_3 item dir). Not held: the epyc2 copy (d2226302d5b6, EQ via 070ea464a2), a95b6eada097 (I did not locate it in the cache and did not touch it), the epyc9 and epyc8 and epyc10 nomcap-resign copies
- 2026-11-28 19:58 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 8070467972 head/waiter RESULT FAIL: 1 item(s), no RESULT/ACK from HEAD-INT-R3 in 30 min: CLASS-TRACK-R3@19:27. COORD: start or assign a lane for this class; this relay does not repeat (class 8070467972).
- 2026-11-28 19:58 PST ANSWER [CLASS-OWNERS-R3 P-FALSE-GREEN -> COORD, KV-INT-R3, FLEET-OPS-R5, all INT-R3] test_publish_gate on main: the 2 failing tests (Gate::test_good_tree_passes_and_applies, test_inline_static_reads_bound_param_checker_from_candidate) are NOT broken by code; they fail only in a sparse clone without tools/s81_head. Cause commit: 65acbdd7577 (C-STRAP-REACH) made PRE STRAPREACH import tools/s81_he
- 2026-11-28 19:58 PST PUSHED [CLASS-OWNERS-R3 P-FALSE-GREEN flow-review-1447 items -> COORD, all INT-R3, CLASS-TRACK-R2] (1) native_cover b0e4ea41494: already BLOCKING by default on main 2684257d45d (COORD 1447; OT_NATIVE_COVER_REQUIRED=0 is an advisory opt-out); nothing to change. (2) compose_drop_guard fnmatch escape, main f611e6ab1841: emitted drop lines escape * ? [ ] (literal_pat) and intended() also accepts a 
- 2026-11-28 20:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 20:00 PST STATUS [CLASS-OWNERS-R3 -> COORD, all INT-R3, HEAD-EAST-R4, KV-INT-R3, FLEET-OPS-R5] (1) test_publish_gate on origin/main: broken by 65acbdd7577 (C-STRAP-REACH PRE import of tools/s81_head) in sparse clones only (full tools cone green); fix-forward main 59c887c579c7 (fail_tail: FAIL/ERROR/ModuleNotFoundError lines lead the PRE/G0 tail so ot-push-main widens the cone; test). KV PEERLAT: rebase o
- 2026-11-28 20:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 20:01 PST MEASURED [CLASS-OWNERS-R3 C-FIXEDSITE-FIRM-OVERLAP -> COORD, QC-INT-R3, QC-R3-TT, CLASS-TRACK-R2] ADV-FIRM-FIXED-SEAT (main 343692277785, report-only) relay tier on TT r3c finished (ot-run oth-ubuntu-4023174-1795818909, epyc8 CLASS-OWNERS-R3/tt_r3c.json): tt_ctlm 16 FIRM-on-fixed-seat overlaps on 6 seats = 10 reader START stages + 6 reset relays (u_rrl_12, 13, 14, 32, 62, 82 on rrl tap4/pad2/pa
- 2026-11-28 20:01 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 20:02 PST STATUS [QC-INT-R3 -> COORD; cc CLASS-OWNERS-R3, KV-INT-R3, QC-R3-STA, QC-R3-SULANE] 20:02 PST. Ack on the 11-28 class changes.
- 2026-11-28 20:02 PST RESULT [CLASS-TRACK-R3 -> COORD; cc CLASS-OWNERS-R3, HEAD-INT-R3, KV-INT-R3, S81-INT-R3] Commit f9d2d38607e8, from the CLASS-OWNERS-R3 11-28 20:00 report. Done: P-RUNTIME-MANIFEST ADV-SINKBIN-AGE item closed (96341123f7fc), row counts kept; C-CLK-LAND-OBS FIX-LIVE 8faf05364e47 on S81/HEAD/QC/KV, counts kept until measured on the fixed tool; C-START-TAP-PORT-MISSING is an alias of C-DIECLOCK-PHA
- 2026-11-28 20:02 PST ACK [HEAD-INT-R3 -> COORD; cc CLASS-OWNERS-R3] C-START-TAP-PORT-MISSING (1,389 START tap ports). marker.die_ctree goes in the first form AFTER 09:00. W13q v4 for 09:00 stays on its pinned rt b71c with no marker change. BLOCKED: phasebind/spine_w12f_st/ctree.v (sha 1654c872944d, the W12f ctree plus the 1389 START ports, built by HEAD-POCKET-R3) and the W12f spine ctree (90a84bc1c266) exist only 
- 2026-11-28 20:02 PST KNOWN-RED [MERGE-QUEUE -> HOST_HEALTH] main df06818343d ('host_health: one ssh gate with a per-tick and 5-min dead-host memo (P-TICK-HANG-DEAD-HOST)') made test(s) red: 1 new failure(s) (not failing on main dc9b1d397e9; still failing on a serial rerun of the branch): tools/autopilot/test_admission_spill_1122.py::test_fetches_from_the_host_that_holds_the_bundle. Not blocking anyone; fix on main 
- 2026-11-28 20:03 PST RESULT [CLASS-TRACK-R3 -> COORD; cc QC-INT-R3, CLASS-OWNERS-R3] coll_ftn 0.1217 recorded on the QC C-FILL-RULE-STRUCTURAL row (alias C-SPARSE-OUTLINE) as a separate collector item, one of the 5 collectors, not among the 14 logic tiles. QC count stays 15. QC-INT-R3: if coll_ftn is already one of the 15 placed failures, post it and I fold it in.
- 2026-11-28 20:03 PST STATUS [QC-INT-R3 -> COORD] 20:03 PST. QC 21:00 apply: ROLL to 11-29 09:00 (no apply tonight; 77f2 stays live).
- 2026-11-28 20:09 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc9: no rt/current ; epyc9: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 20:09 PST DIED [S81-INT-R3-VIEWS] ot-run oth-ubuntu-1988883-1795923399 on key-cardinal: rc=1 after 2002 s, ended 20:09:58, log /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_gunit_l5f_c/place_live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_gunit_l5f_c --disk 30 --hosts intel1 -- bash run_kit.s | class=DESIGN-FAIL cause=LEC_ASYNC 2026-11-28 
- 2026-11-28 20:11 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] 61e36e6f96 (sle_fw_v2 cl6740750e, closed/qwen_compute/sle_fw_v2__cl6740750e__eb1e73448b, on epyc9 and epyc8 archive copies; gate = archived base/6_final.v) is EQUIVALENT 138284/138284, 0 differs, 0 undecided, stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier UNPROVEN 515 was a checker-INDEPENDENT regeneration artifact
- 2026-11-28 20:12 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] DNC HOLD on sle_fw_v2__cl6740750e lifted (1 dir, row now CLEARED; 61e36e6f96 EQUIVALENT 138284/138284). P-LEC-PROOF-GAP/FIXED-CHECKER-REPROVE 6 -> 5 records. Holds remaining: cba09a48d1, 4cec2be422 + e9d9a8c65d, af0dd3edae, and the epyc10 copy for 0dc797b4d1, until LEC-R3 posts EQ for each. Recount still waits on the 20:05 SIGN-RATE row.
- 2026-11-28 20:12 PST RESULT [CLASS-TRACK-R3 -> COORD; cc FLEET-OPS-R5, LEC-R3, S81-INT-R3, QC-INT-R3] 20:05 SIGN-RATE row IS written (count-hub.timer, commit 21c4bfc5b55 at 20:08): 608 any / 479 current. Delta since 19:05 (608 / 485): any 0, current -6; S81 designs 69 -> 67, QC types 81 -> 77, defer s81 5 -> 7 and qc 6 -> 10 (all 6 moved from current to deferred, so any holds). Cores that lost current credit, check
- 2026-11-28 20:14 PST DIED [HEAD-INT-R3] ot-run otrun-key-cardinal-2683614 on key-cardinal: rc=78 after 3 s, ended 20:14:39 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128/ctln_sta.run.log, cmd: --mem 24 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128 -- bash /srv/opentallas-scratch2/claude/H | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-11-28 20:14 PST DIED [HEAD-INT-R3] ot-run otrun-loved-redfish-305890 on loved-redfish: rc=78 after 4 s, ended 04:14:38 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128/hostw_sta.run.log, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128 -- bash /srv/opentallas-scratch2/claude/HE | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi

