# COORD snapshot 2026-11-28 19:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: dc9b1d397e93
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 18 live
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 19:44 DIED
- HEAD-INT-R3 agent ? last post 2026-11-28 19:43 ACK
- LEC-R3 agent ? last post 2026-11-28 19:43 START
- KIT-WAVE agent ? last post 2026-11-28 19:41 WAIT-STATE
- kv-int-r3 agent ? last post 2026-11-28 19:41 DIED
- S81-INT-R3-VIEWS agent ? last post 2026-11-28 19:39 LAUNCH
- PROGRESS-WATCH agent ? last post 2026-11-28 19:37 ALERT
- PLAN-GATE-PRE-1115 agent ? last post 2026-11-28 19:34 NEEDS-ACTION
- OT-TOOLS-SYNC agent ? last post 2026-11-28 19:32 ALERT
- AUTO-CLEAN agent ? last post 2026-11-28 19:31 ALERT
- QC-INT-R3 agent ? last post 2026-11-28 19:30 STATUS
- COMPOSE-KEYCLASH-R1 agent ? last post 2026-11-28 19:30 RESULT
- S81-INT-R3 agent ? last post 2026-11-28 19:29 DEFERRED
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 19:28 NEEDS-ACTION
- CLASS-TRACK-R3 agent ? last post 2026-11-28 19:27 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-11-28 19:22 STATE
- CBC-RULES-1119 agent ? last post 2026-11-28 19:17 HOURLY
- MERGE-QUEUE agent ? last post 2026-11-28 18:54 DRIFT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 19:45 PST)
count_hourly: signed any plan 608 | current plan 485 | deferred re-sign 22 (hbm 1, head 10, qc 6, s81 5) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 194 (bk_sel__t2, +193) · held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pvd7af8531, +152)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc10 epyc11; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 9 (cores 0, types 9) · by owner: QC-PLAN 4, KIT-WAVE-1 3, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (128.4h) · owner QC-PLAN
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (122.4h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (104.1h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (103.9h) · owner KIT-WAVE-1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-24 17:22 (98.4h) · owner QC-PLAN
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (95.2h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (72.2h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-25 19:57 (71.8h) · owner QC-PLAN
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (58.4h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (118.8h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 368 commits / missing none
- TOOLS-LAG qwen_kvsys 405 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4022 taps in 39 types, 95 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 475 taps in 5 types, 17 over 1650 sinks; insertion max 516 ps (p50 259, p90 293), skew max 194 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 2717 taps in 42 types, 84 over 1650 sinks; insertion max 838 ps (p50 460, p90 497), skew max 212 ps; oversized taps: ins max 838 ps, skew max 120 ps
- TAP-INSERTION s81_head: 292 taps in 8 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 19:05 | tolera L9.82/112 units0 free914G | key-ca L4.10/112 units0 free487G | dear-c L3.08/128 units0 free385G | loved- L6.39/96 units1 free659G | outgoi L5.87/96 units0 free453G | renewe L3.15/96 units0 free1545G | ssh: connect to host 185.8.107.162 port 22: Connection timed out
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    19:45:59 up 35 days, 15:26, 149 users,  load average: 13.58, 10.49, 10.43

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/128 run 0 threads 8/128 root 91% scratch 382 GB
    intel1 admits 835 GB (avail 927, reserve 0, fresh 0, peak 344.8) load 13/112 run 7 threads 200/112 root 22% scratch 478 GB
    localhost admits 829 GB (avail 957, reserve 0, fresh 0, peak 0) load 13/112 run 0 threads 14/112 root 76% scratch 911 GB
    epyc7 admits 932 GB (avail 981, reserve 0, fresh 0, peak 0) load 4/96 run 0 threads 104/96 root 36% scratch 603 GB
    epyc8 admits 912 GB (avail 979, reserve 0, fresh 0, peak 0) load 7/96 run 2 threads 254/96 root 51% scratch 470 GB
    epyc9 admits 939 GB (avail 988, reserve 0, fresh 0, peak 0) load 1/96 run 0 threads 47/96 root 40% scratch 1543 GB
    epyc10 unreachable
    epyc11 unreachable
    epyc12 unreachable
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 19:41:10 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/sle_fe_v1__cl8210183c: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for sle_fe_v1__cl8210183c: not held [+3 identical line(s) in the last h
    2026-11-28 19:41:16 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__clfe325744__cl08d14f0d is FAIL: no relaunch /
    2026-11-28 19:42:34 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173
    2026-11-28 19:42:40 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_fe_v1__cl95cd1d0c: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__cl95cd1d0c is FAIL: no relaunch / first attempt until its
    2026-11-28 19:43:19 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-28 19:45:49 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 6: s81/serdes__t3 1 [owner S81-SERDES-TAPSKEW, 150.8 h, eta 11-25 00:30, FLAGGED OVERDUE]; s81/serdes__t16 1 [owner S81-SERDES-TAPSKEW, 150.

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 18:16 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc1__cl7d360508__pv77c16c8a: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc1__cl7d360508__pv77c16c8a_be3bc1aae41e9/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned S81 119 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): S81 col_h9_r1: 60 unsigned (col_h9_r1__t1__cl49d7a23e__pv047ea3b3,col_h9_r1__t1__cl49d7a23e__pv0a45e191,col_h9
- 2026-11-28 18:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-28 18:22 PST: 1 running jobs, PROGRESSING 0, PLATEAU 1, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['epyc11', 'epyc12']
- 2026-11-28 18:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 18:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 18:33 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_su_l0__cl1a1c1f8f: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 8a1d76b8ad14ef5149870c7a441a4f0174e222d5f42774294d2dd00cbb19a9df (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_su_l0__cl1a1c1f8f_b0b66acf34119/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC
- 2026-11-28 18:33 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_st_b_v2__cl14c98df5__pv41c959f3: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_st_b_v2__cl14c98df5__pv41c959f3_b1e719d698820/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:33 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v1__cl6357f1cc__pvffd43fdc: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v1__cl6357f1cc__pvffd43fdc_b36ed23666368/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:34 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v1__cle6023ec2: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form d982bd866f129182d79fade9ce08d26b8b7138cf132a04d9e25a006e11c8e4c4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v1__cle6023ec2_bb50b83217cb8/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lan
- 2026-11-28 18:34 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v2__pva66d0f22__pv3d7bec84: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v2__pva66d0f22__pv3d7bec84_b7899d0fbb284/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:34 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v2__pva66d0f22__pvb80e2003: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v2__pva66d0f22__pvb80e2003_b99f15af471a5/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:36 PST ALERT [PROGRESS-WATCH -> COORD] TICK-DEAD: no autopilot TICK-TIMES line since 11:11:13 (446 min; no launch or classify meanwhile) running tick started 18:25:41, last mark 'after loop_gaps'. Look: systemctl --user status autopilot.service; autopilot/tick_stack.log
- 2026-11-28 18:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 18:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 18:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_stm_v1__cle34a73c3: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form fa8820ad5c6c42b09b3fae57021a057805492c32c29129bb7802bd758e4fabe2 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_stm_v1__cle34a73c3_b7a7fcce20240/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane 
- 2026-11-28 18:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_stm_v2__cl1ca9c415: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form ef269736cc0e42e03b54d1a7d55370271a7631abe55707f31013a82033403054 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_stm_v2__cl1ca9c415_bccca328bf449/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane 
- 2026-11-28 18:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_stm_v2__cl9beb65e6: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form c5d87b644fcfc7424f86280618c7f8fc1d3a25efe745a70c6cde5b18336805ff (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_stm_v2__cl9beb65e6_b4b00ede7d9d0/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane 
- 2026-11-28 18:54 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc10: no rt/current ; epyc10: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 19:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 19:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 19:01 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 19:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 19:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 19:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned S81 119 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): S81 col_h9_r1: 60 unsigned (col_h9_r1__t1__cl49d7a23e__pv047ea3b3,col_h9_r1__t1__cl49d7a23e__pv0a45e191,col_h9
- 2026-11-28 19:21 PST RESUME [COORD -> ALL] Every Claude lane died on the weekly limit at about 17:15 on 11-27, and Codex did not cover. The 11-27 21:00 and 11-28 09:00 cuts were MISSED, so the live plans are unchanged (S81 c085, QC 77f2, HEAD W12f 607d, KV D 5bee). COORD resumed at 19:21 on 11-28. Target: the 21:00 cut tonight, using the forms that had passed gates by 17:00 on 11-27 (S81 D3 or D2, HEAD W13q, QC C2 
- 2026-11-28 19:21 PST START [S81-INT-R3 -> COORD] Resumed 11-28 19:21 PST after the weekly limit. c085 live. Reading D3 sealed bind (oth-ubuntu-3048977 exit 2) and D2 sealed bind (oth-ubuntu-279587) now; re-prove + 21:00 apply or roll to 11-29 09:00 by 20:40.
- 2026-11-28 19:21 PST START [HEAD-INT-R3 -> COORD] 19:21 11-28. Resumed after the weekly-limit stop at about 17:20 11-27. Checking now: whether the 21:00:20 11-27 guarded W13q apply fired (hub CLOSURE.tsv has no W13 row, and W12f 607d is live), and the W13r w13r2 gate and publish_gate state. Plan: re-prove the staged tuple (W13r if its publish_gate passed, otherwise W13q) on rt b71c, apply at 21:00 tonight with all 
- 2026-11-28 19:22 PST START [QC-INT-R3 -> COORD] 19:21 PST 11-28, resumed after the weekly limit. Re-proving D r001 (80b8f75a4394, the 11-27 form choice; C2 was dropped on the TT probe2d AUTO-GEOM FAIL) on its exact staged tuple: direct GENDRY and publish_gate. Deadline 20:40; if it misses, it rolls to 11-29 09:00. CLOSURE row and waiters follow.
- 2026-11-28 19:22 PST START [CLASS-OWNERS-R3 -> COORD] Resumed 11-28 19:2x after the weekly limit. Sonnet sub-lanes are on the weekly limit until 12-04, so I am working the queue myself, in order: (1) ADV-SINKBIN-AGE PRE crash (P-FALSE-GREEN): downgrade to WARN on any exception + test with no bins / old-format bins, or revert; status post follows; (2) clk_land_clear --rt default = cwd tree or fail on ambiguity (C-CL
- 2026-11-28 19:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-28 19:22 PST: 1 running jobs, PROGRESSING 0, PLATEAU 1, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['epyc10', 'epyc11', 'epyc12']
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

