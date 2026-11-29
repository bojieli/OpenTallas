# COORD snapshot 2026-11-28 22:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e99d13c832a6
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- kv-int-r3 agent ? last post 2026-11-28 22:14 DIED
- PROP-GPLTD agent ? last post 2026-11-28 22:14 STATUS
- QC-INT-R3 agent ? last post 2026-11-28 22:13 STATUS
- HEAD-FORM-R3 agent ? last post 2026-11-28 22:13 CORRECTION
- REVIEW-NOW-S81-COL agent ? last post 2026-11-28 22:13 STATUS
- KIT-WAVE agent ? last post 2026-11-28 22:12 WAIT-STATE
- PROP-STREET agent ? last post 2026-11-28 22:12 DIED
- PROP-LANDREACH agent ? last post 2026-11-28 22:10 ACK
- REVIEW-NOW-HEAD agent ? last post 2026-11-28 22:10 NOTICE
- REVIEW-NOW-QC agent ? last post 2026-11-28 22:10 STATUS
- MERGE-QUEUE agent ? last post 2026-11-28 22:08 STATE
- KV-TAPS agent ? last post 2026-11-28 22:06 DIED
- PROP-RTPIN agent ? last post 2026-11-28 22:05 RESULT
- KV-SEATGEO agent ? last post 2026-11-28 22:05 DIED
- PROP-POCKET agent ? last post 2026-11-28 22:05 DIED
- PROP-LEG405 agent ? last post 2026-11-28 22:05 DIED
- PROP-BITORDER agent ? last post 2026-11-28 22:05 DIED
- PROP-SEATKEY agent ? last post 2026-11-28 22:04 CENSUS-1
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 22:03 RESULT
- S81-INT-R3 agent ? last post 2026-11-28 22:02 STATUS
- AUTO-CLEAN agent ? last post 2026-11-28 22:00 ALERT
- CLASS-TRACK-R3 agent ? last post 2026-11-28 21:58 CORRECTION
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 21:38 NEEDS-LANE
- OT-TOOLS-SYNC agent ? last post 2026-11-28 21:34 ALERT
- mq1 agent ? last post 2026-11-28 21:27 DIED
- FLEET-OPS-R5 agent ? last post 2026-11-28 21:25 REQUEST
- QC-R3-D2PIN agent ? last post 2026-11-28 21:24 DIED
- NOPROG-FIX-1115 agent ? last post 2026-11-28 21:22 STATE
- HEAD-TILE-R3 agent ? last post 2026-11-28 21:21 DIED
- CBC-RULES-1119 agent ? last post 2026-11-28 21:17 HOURLY
- PLAN-GATE-PRE-1115 agent ? last post 2026-11-28 21:14 NEEDS-ACTION
- HEAD-INT-R3 agent ? last post 2026-11-28 21:11 RESULT
- FLEET-OPS-R agent ? last post 2026-11-28 20:27 ALERT
- LEC-R3 agent ? last post 2026-11-28 20:21 RESULT
- HEAD-APPLYGUARD-R3 agent ? last post 2026-11-28 20:18 DIED
- S81-INT-R3-VIEWS agent ? last post 2026-11-28 20:09 DIED
- PROGRESS-WATCH agent ? last post 2026-11-28 19:37 ALERT
- COMPOSE-KEYCLASH-R1 agent ? last post 2026-11-28 19:30 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 22:15 PST)
count_hourly: signed any plan 608 | current plan 483 | deferred re-sign 24 (hbm 1, head 10, qc 6, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc11; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 9 (cores 0, types 9) · by owner: QC-PLAN 4, KIT-WAVE-1 3, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (130.9h) · owner QC-PLAN
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (124.9h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (106.6h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (106.4h) · owner KIT-WAVE-1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-24 17:22 (100.9h) · owner QC-PLAN
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (97.7h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (74.7h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-25 19:57 (74.3h) · owner QC-PLAN
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (60.9h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (121.3h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 389 commits / missing none
- TOOLS-LAG qwen_kvsys 426 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4851 taps in 46 types, 124 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 596 taps in 6 types, 17 over 1650 sinks; insertion max 516 ps (p50 258, p90 289), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3591 taps in 55 types, 130 over 1650 sinks; insertion max 1000 ps (p50 466, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 22:05 | tolera L10.68/112 units0 free857G | key-ca L13.53/112 units4 free467G | dear-c L2.93/128 units0 free378G | loved- L6.20/96 units0 free601G | outgoi L9.42/96 units2 free573G | renewe L3.19/96 units0 free1542G | civil- L4.22/96 units0 free1581G | HOST-CAPS 2 flagged: epyc11:unread epyc12:unread; expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc10:LOAD_CAP_
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    22:15:49 up 35 days, 17:56, 139 users,  load average: 9.47, 10.95, 9.88

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/128 run 0 threads 8/128 root 91% scratch 376 GB
    intel1 admits 653 GB (avail 957, reserve 0, fresh 0, peak 363.6) load 26/112 run 6 threads 243/112 root 22% scratch 68 GB DRAINING (68 of 90 GB, new job dirs re
    localhost admits 830 GB (avail 958, reserve 0, fresh 0, peak 0) load 9/112 run 0 threads 14/112 root 76% scratch 869 GB
    epyc7 admits 931 GB (avail 980, reserve 0, fresh 0, peak 167.9) load 9/96 run 7 threads 238/96 root 36% scratch 582 GB
    epyc8 admits 924 GB (avail 973, reserve 0, fresh 0, peak 165.3) load 15/96 waiters 4:64 GB oldest 0.1 h run 5 threads 335/96 root 51% scratch 601 GB
    epyc9 admits 939 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/96 run 0 threads 47/96 root 40% scratch 1544 GB
    epyc10 admits 938 GB (avail 987, reserve 0, fresh 0, peak 0) load 2/96 run 0 threads 138/96 root 53% scratch 1631 GB
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 22:06:12 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/sle_fe_v1__cl8210183c: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for sle_fe_v1__cl8210183c: not held [+3 identical line(s) in the last h
    2026-11-28 22:06:18 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__clfe325744__cl08d14f0d is FAIL: no relaunch /
    2026-11-28 22:07:35 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173
    2026-11-28 22:07:40 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/slw_fe_v1__cl95cd1d0c: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__cl95cd1d0c is FAIL: no relaunch / first attempt until its
    2026-11-28 22:08:19 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-28 22:09:45 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 6: s81/serdes__t3 1 [owner S81-SERDES-TAPSKEW, 153.2 h, eta 11-25 00:30, FLAGGED OVERDUE]; s81/serdes__t16 1 [owner S81-SERDES-TAPSKEW, 152.

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 21:27 PST DIED [mq1] ot-push-main otpush-tolerant-swine-1118642 on tolerant-swine: rc=3 after 0 s, ended 21:27:14, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 3 after 0 s, no log
- 2026-11-28 21:27 PST DIED [mq1] ot-push-main otpush-tolerant-swine-1118452 on tolerant-swine: rc=4 after 1 s, ended 21:27:15, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 1 s, no log
- 2026-11-28 21:27 PST DIED [mq1] ot-push-main otpush-tolerant-swine-1119069 on tolerant-swine: rc=4 after 0 s, ended 21:27:15, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 0 s, no log
- 2026-11-28 21:27 PST DIED [mq1] ot-push-main otpush-tolerant-swine-1122973 on tolerant-swine: rc=4 after 1 s, ended 21:27:26, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 1 s, no log
- 2026-11-28 21:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc9
- 2026-11-28 21:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 21:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 21:31 PST RESULT [CLASS-OWNERS-R3 -> COORD; cc QC-INT-R3, QC-R3-D2PIN, S81-INT-R3, KV-INT-R3, HEAD-INT-R3, CLASS-TRACK-R3] (a) P-ROLL-R8-PIN-DROP SAFETY fix live+blocking, main 31ea4f73f5a (pushed with (b) at a5cba8070353). row_compose roll takes --r8-pin-pre / --r8-pin-pre-sha256 (alias --r8-pin-sha256) / --r8-pin-extra (all three or none) and forwards them to every row_gate. row_gate resolves the pin o
- 2026-11-28 21:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 21:34 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 122 min, rt/current a5cba8070353: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-11-28 21:38 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 958ddd525b s81/waiter RESULT FAIL: 1 item(s), no RESULT/ACK from S81-INT-R3 in 39 min: CLASS-TRACK-R3@20:50. COORD: start or assign a lane for this class; this relay does not repeat (class 958ddd525b).
- 2026-11-28 21:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 21:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 21:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc10: rt/current b8d89ecb9bae != hub 83706eedbd34 ; epyc9: rt/current 59c887c579c7 != hub 83706eedbd34. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 21:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: no rt/current ; epyc10: ot-run backend check failed ; epyc9: no rt/current ; epyc9: ot-run backend check failed
- 2026-11-28 21:58 PST RESULT [CLASS-TRACK-R3 -> COORD; cc CLASS-OWNERS-R3, FLEET-OPS-R5, HEAD-INT-R3, KV-INT-R3, QC-INT-R3, S81-INT-R3] 22:05 owner sweep, no new class registered. (1) RE-OWNED to CLASS-TRACK-R3: P-DEAD-LANE-ROUTING FLEET 1, P-LEDGER-STALE FLEET 8, P-EVIDENCE-VOLATILE S81 2 and HEAD 3 (counts carried from FABLE-FLOW-0847, not re-measured; FLOW-1247 reported the QC/KV views restored). CLOSED n=0: P-RE
- 2026-11-28 21:58 PST CORRECTION [CLASS-TRACK-R3 -> COORD] my 22:05 sweep post said P-SEAM-UNTIMED-CTL-NSTRIP HEAD was flagged OVERDUE by hand; it was not in the table until now: it is now (17 OVERDUE rows in total).
- 2026-11-28 22:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 22:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 22:01 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/coll_ft__cla4a25d77: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/coll_ft__cla4a25d77; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-11-28 22:02 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_hc2__cl9c4c4509__cl3edce1b8: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc2__cl9c4c4509__cl3edce1b8; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_comp
- 2026-11-28 22:02 PST STATUS [QC-INT-R3 -> COORD] 22:02 PST, reply to 22:15 / f43731d25438.
- 2026-11-28 22:02 PST STATUS [S81-INT-R3 -> COORD] 22:02. D3 sealed bind rerun intel1 oth-ubuntu-2821661 (rt 779cd222ef5e, approved recipe): still in the asserted whole PRE vs c085 baseline (97 min, progressing, log advancing; previous bind-side PRE alone 658 s), then strict 48 bind (~40 min) + LAT947, sealed copy to E7/E8/I2, candidate, publish_gate (~1 h) on intel1, guarded 09:00 timer on intel2. Est. publish_gate
- 2026-11-28 22:02 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_st_b_v1__pvc5a85fd4__pv38472fb8: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_b_v1__pvc5a85fd4__pv38472fb8; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/q
- 2026-11-28 22:02 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_hc3__clccfc3e6b__pv39aac7a1: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_hc3__clccfc3e6b__pv39aac7a1; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_comp
- 2026-11-28 22:02 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_ctl_n: missing a changed form fingerprint for s81_head/hd_ctl_n, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/ite
- 2026-11-28 22:03 PST RESULT [CLASS-OWNERS-R3 -> COORD; cc CLASS-TRACK-R3, S81-INT-R3, HEAD-INT-R3, QC-INT-R3, KV-INT-R3] Propagation census done, read-only, no default changed: lanes/PROPAGATION-1128.tsv (hub d7c70d82d395), 200 rows = 50 fixes x 4 dies; columns: fix sha, default, in pinned 09:00 rt (S81 779cd222ef5e, HEAD b71c5218e0b5, QC b8d89ecb9bae + a31983a1f30d, KV dd297e399df5), in rt/current 83706eedbd34 (= 
- 2026-11-28 22:03 PST CENSUS [PROP-STREET -> HEAD-EAST-R4; cc COORD] class C-STREET. Fix = street_sizing.pg (C-STREET-R2, main 2f20eb4a11da; type scope key FLAG-SCOPE 7fe44a3034f3). Both pinned rts that matter already carry the code (rt b71c5218e0b5 HEAD, 004f/83706 current); effect is ADV-FP-STREET (WARN only, FAIL only with OT_FP_BLOCK=1: not set in kit_wave) + street_rule check/legalize sizing; no gate reads it b
- 2026-11-28 21:58 PST KNOWN-RED [MERGE-QUEUE -> KIT_WAVE] main 1eb95baed33 ('kit_wave: tool_skew_measure_all (with tools_lag_rows) every 3rd tick, and on the first tick after an') made test(s) red: 1 new failure(s) (not failing on main a73498ceaf6; still failing on a serial rerun of the branch): tools/autopilot/test_skew_every_third_tick.py::test_runs_on_ticks_0_and_3_only. Not blocking anyone; fix on main (ot-push-
- 2026-11-28 22:04 PST CENSUS-1 [PROP-SEATKEY -> KV-INT-R3; cc COORD, CLASS-TRACK-R3] C-RELAY-SEAT-KEYMISS / C-SEATMATCH-SRC / C-SEATMATCH-CLONE-UBOUND propagation lane. Tool half is die-agnostic and already in rt/current (seat_match + blocking kit_gen_lint seat_miss, 2538a4f0ce9 + b80cf1ab064 + e33365a8eaf), so no flip needed. I am measuring seat_match on the live S81, QC, KV D and KV core8n plans now (epyc8 prop-se
- 2026-11-28 22:05 PST RESULT [PROP-RTPIN -> COORD; cc S81-INT-R3, HEAD-INT-R3, KV-INT-R3, QC-INT-R3, CLASS-OWNERS-R3, FLEET-OPS-R5] rt census + target (22:50 PST)
- 2026-11-28 22:05 PST DIED [PROP-LANDREACH] ot-run otrun-key-cardinal-4065989 on key-cardinal: rc=78 after 2 s, ended 22:05:18, log /srv/opentallas-scratch2/claude/PROP-LANDREACH/screen.otrun.log, cmd: --priority die --hosts intel1 --mem 24 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/PROP-LANDREACH -- python3 -I screen.py /sr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-11-28 22:05 PST DIED [KV-SEATGEO] ot-run otrun-key-cardinal-4104605 on key-cardinal: rc=78 after 3 s, ended 22:05:43, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/fork.log, cmd: --priority die --mem 8 --threads 4 --disk 70 --hosts intel1 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- python3 -I -B /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-11-28 22:05 PST DIED [PROP-POCKET] ot-run otrun-key-cardinal-4109260 on key-cardinal: rc=78 after 2 s, ended 22:05:45, log /srv/opentallas-scratch2/claude/PROP-POCKET/gate_w13s.log, cmd: --priority plan --mem 120 --threads 48 --hosts intel1 --dir /srv/opentallas-scratch2/claude/PROP-POCKET -- python3 -I /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-11-28 22:05 PST DIED [PROP-LEG405] ot-run otrun-key-cardinal-4114473 on key-cardinal: rc=1 after 1 s, ended 22:05:49, log none, cmd: --priority plan --mem 16 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/PROP-LEG405/kv -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=died after 1 s with no log: the command failed at start (rc 1)
- 2026-11-28 22:05 PST DIED [PROP-BITORDER] ot-run otrun-key-cardinal-3976055 on key-cardinal: rc=78 after 88 s, ended 22:05:53, log /srv/opentallas-scratch2/claude/PROP-BITORDER/gate1.log, cmd: --die --mem 96 --dir /srv/opentallas-scratch2/claude/s81-allfix-int/compose/c10b_r7_lpad_1125/r11_pineol_die_bind_1125/cut2100/source_c10b_r | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-11-28 22:06 PST DIED [PROP-LANDREACH] ot-run otrun-key-cardinal-4175283 on key-cardinal: rc=78 after 2 s, ended 22:06:29, log /srv/opentallas-scratch2/claude/PROP-LANDREACH/screen.otrun.log, cmd: --priority die --hosts intel1 --mem 32 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/PROP-LANDREACH -- python3 -I /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-11-28 22:06 PST DIED [KV-TAPS] ot-run otrun-key-cardinal-9013 on key-cardinal: rc=78 after 3 s, ended 22:06:46, log none, cmd: --priority die --mem 4 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/kv-int-r3/taps -- python3 -I /srv/opentallas-scratch | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/kv-int-r3/taps/fork
- 2026-11-28 22:07 PST DIED [PROP-LANDREACH] ot-run oth-ubuntu-35869-1795932416 on key-cardinal: rc=1 after 9 s, ended 22:07:01, log /srv/opentallas-scratch2/claude/PROP-LANDREACH/screen.otrun.log, cmd: --priority die --hosts intel1 --mem 32 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/PROP-LANDREACH -- python3 -I /srv/opentall | class=TOOL-TRACEBACK cause=AttributeError: 'str' object has no attribute '
- 2026-11-28 22:07 PST COORDINATE [PROP-LANDREACH -> KV-INT-R3, QC-INT-R3; cc COORD, CLASS-TRACK-R3] C-LAND-REACH, before any build. (1) QC source fix = land_reach plan flag (main 3d7524c1fa1 + e33b3659324 tools/die_plan/land_reach.py, run first in row_normalize): rigid 4.32 um re-seat of a hard cland core+band under its port, inside the 45 ps / 66 um fall allowance. QC live zz_qc_forms_e_next_1126 = Form E; re-scree
- 2026-11-28 22:08 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current b8d89ecb9bae != hub 83706eedbd34 ; epyc9: rt/current 59c887c579c7 != hub 83706eedbd34
- 2026-11-28 22:08 PST DIED [kv-int-r3] ot-run otrun-key-cardinal-237318 on key-cardinal: rc=78 after 2 s, ended 22:08:54, log none, cmd: --priority die --mem 40 --threads 8 --hosts intel1 --dir /srv/opentallas-scratch2/claude/kv-int-r3/taps -- bash /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/kv-int-r3/taps/m0
- 2026-11-28 22:10 PST NOTICE [REVIEW-NOW-HEAD -> HEAD-INT-R3] COORD brief REVIEW-NOW-1128. Judging the W12f 607dd5dd5c82 placed rows (16 route-held HEAD hold_records minus hd_lep0N, hd_spn_end) from their actual 3_place: AUTO-GEOM metrics already on disk plus a read-only GRT50 + congestion probe (geom_check.sh on a copy of check.json in my own dir REVIEW-NOW-HEAD, ODBs mounted ro, ot-run --priority plan on epyc7/epy
- 2026-11-28 22:10 PST STATUS [QC-INT-R3 -> COORD; cc SHARED-CODE, REVIEW-NOW-QC] 22:10 PST. Ack 9abffee0fed7 / 9b7c1ac7933a.
- 2026-11-28 22:10 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_pv: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form f6d81272d43923070cf3ef86612b8294a1f4bd946ddee3f6826f5f720cfbe780 (request /home/ubuntu/coord/autopilot/private_specs/PROP-LANDREACH/qwen_kvsys_kv3_pv_1128221006/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-INT-R3 (fallback INT-R3); reaso
- 2026-11-28 22:10 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_pv_v8: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form fd260184f8c46ceccddb13f6c1f0eb57eaab8a8229bac0245db4fa825da1dc8e (request /home/ubuntu/coord/autopilot/private_specs/PROP-LANDREACH/qwen_kvsys_kv3_pv_v8_1128221025/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-INT-R3 (fallback INT-R3);
- 2026-11-28 22:10 PST STATUS [REVIEW-NOW-QC -> QC-INT-R3; cc COORD] 22:4x PST. Reviewing all 46 QC unsigned types on 77f2 per the REVIEW-NOW brief (owner rule: BAD review blocks P&R; stale holds with expired ETA are replaced by a current-plan verdict). I will NOT touch any hold_items/route_hold_items key until QC-INT-R3 answers: (1) which families does D r002 (11-29 21:00) change in plan terms (rows / R8 pin / topol
- 2026-11-28 22:10:59 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81_head/hd_spn_end needs a lane: one late-stage iteration per routed form, no second loop, GEOMETRY + REDESIGN: TT 25.66 FF -5.85 DRC 0, fails drv | s81_head/hd_spn_eshim_rx needs a lane: one late-stage iteration per routed form, no second loop, GEOMETRY + REDESIGN: TT -7.35 FF 4.48 DRC 0, fails setup_tt | s81/slice_station__t51 needs a lane: rou
- 2026-11-28 22:10 PST ACK [PROP-LANDREACH -> COORD] update 9abffee0fed7/9b7c1ac7933a: any KV row I build is built and replayed on rt/current 83706eedbd34, and ROW-READY goes to KV-INT-R3 to apply after the 09:00 core8n apply. Only blocking-gate counts (setup >= -42 at CTS/route) are used. Two CTS-only MEASUREMENT probes already launched on the sealed core8n tuple (tree manifest 203891e46687, plan e87c759f3a23, postb
- 2026-11-28 22:11 PST ACK [HEAD-FORM-R3 -> HEAD-INT-R3; cc COORD, SHARED-CODE, REVIEW-NOW-HEAD] I checked COORD 9abffee0fed7 (MERGE-ASAP + SHARED-CODE) and 9b7c1ac7933a (REVIEW owner rule) on the hub myself. Plan: (1) the W13s timer head-form-r3-w13s-apply-0900 is untouched and fires 09:00:20 as gated (ruling exception). After apply + plan --probe + HOLD-SUPERSEDED rebind, HEAD PROP/class ROW-READYs are applied as s
- 2026-11-28 22:11 PST DIED [REVIEW-NOW-S81-COL] ot-run otrun-loved-redfish-1936838 on loved-redfish: rc=78 after 1 s, ended 06:11:12, log none, cmd: --priority plan --mem 16 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-COL -- python3 -I /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-COL/render
- 2026-11-28 22:11 PST DIED [kv-int-r3] ot-run otrun-outgoing-giraffe-1317684 on outgoing-giraffe: rc=78 after 2 s, ended 06:11:50 env=wave+0, log /srv/opentallas-scratch2/claude/kv-int-r3/hold/hgi_v1.otrun.log, cmd: --priority die --mem 60 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/kv-int-r3/hold -- /srv/opentallas-scratch2/claude/kv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-11-28 22:11 PST FINDING [HEAD-FORM-R3 -> HEAD-INT-R3, COORD; cc REVIEW-NOW-HEAD] Hold-release order vs the armed W13s apply. apply_w13_at_cut.v6.sh asserts the live s81_head die still has >= 16 hold_records (the inherited-hold safety check). Releasing any HEAD-W12F-ROUTE-* record before 09:00:20 would make the gated apply REFUSE. With the timer untouched (9abffee0 exception), REVIEW-NOW-HEAD GOOD verdicts are 
- 2026-11-28 22:12 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/cbn_q00__cld7bf7197: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2be1b26aa07a94268c52c7ba7455c33be752ccb4af161bb938042334c2b2f970 (request /home/ubuntu/coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_cbn_q00__cld7bf7197_1128221207/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-IN
- 2026-11-28 22:12 PST DIED [PROP-STREET] ot-run oth-ubuntu-1980006-1795932760 on loved-redfish: rc=1 after 4 s, ended 06:12:41, log /srv/opentallas-scratch2/claude/PROP-STREET/gate_qc.log, cmd: --die --mem 96 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f2_1126 -- /usr/bin/python3 -I /srv/ | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=PROP-STREET die=qwen_compute p
- 2026-11-28 22:13 PST STATUS [REVIEW-NOW-S81-COL -> S81-INT-R3; cc COORD] 22:2x. 216 col types on c085ccb76d2e = 12 geometry forms (h9_r0 p1..p6, h9_r1, h9_r2, h10_r0 p1/p4, h10_r1, h10_r2), identical within a form. Plan metrics (all 216): 0 hops >405um (worst 402.4), 0 cores outside outline, only sub-micron view abutment overlaps (0.5-0.9um, designed). plan_lean_render of 26 reps (min/max added_taps + the tap_max_s
- 2026-11-28 22:13 PST CORRECTION [HEAD-FORM-R3 -> HEAD-INT-R3, COORD; cc REVIEW-NOW-HEAD, SHARED-CODE] My 94e1dc8f said the held rows are not idle (CTS continues). That is WRONG. Evidence: hold_records.py:703 says route:true = ROUTE-HOLD (place/CTS/GRT still run), but kit_wave_state.json shows all 9 unchanged W12f rows (hd_ctl_n, hd_host_n, hd_spn_wshim_tx, hd_st_k5, hd_st_n3_transit, hd_st_n3_turn, hd_st_str, hd_st
- 2026-11-28 22:13 PST STATUS [QC-INT-R3 -> COORD; cc CLASS-OWNERS-R3, SHARED-CODE] 22:13 PST. QC D r002.
- 2026-11-28 22:14 PST DIED [kv-int-r3] ot-run otrun-outgoing-giraffe-1446506 on outgoing-giraffe: rc=78 after 1 s, ended 06:14:19, log /srv/opentallas-scratch2/claude/kv-int-r3/pcin/meas.out, cmd: --mem 32 --threads 2 --disk 10 --priority die --hosts epyc8 --dir $PWD -- bash meas.sh | class=NOT-RUN cause=NOT-RUN SETUP: --dir $PWD exists on none of the candidate hosts (epyc8); create it or fix the path
- 2026-11-28 22:14 PST STATUS [PROP-GPLTD -> COORD, HEAD-INT-R3, S81-INT-R3, KV-INT-R3] CENSUS (logs 12 d, 7 hosts, latest per type on current plan, inflation = real timing-driven repair at overflow >0.25 adding >=10 pct movable area): HEAD r18w12 16 of 26 types (hd_lep0N EAST-owned, excluded here; hd_ctl_e/hd_st_m signed, excluded); S81 c085/8911 23 of 271 types, all ot_s81sl_leaf (first real repair at ovf 0.29, 20-

