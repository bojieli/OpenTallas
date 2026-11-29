# COORD snapshot 2026-11-28 23:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4e12a1ce96bf
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 22:57 URGENT
- FLEET-OPS-R5 agent ? last post 2026-11-28 22:57 DONE
- HEAD-TAPMODEL-R3 agent ? last post 2026-11-28 22:57 RESULT
- PILOT-TOOLPLACE agent ? last post 2026-11-28 22:57 PROGRESS
- KV-SEATGEO agent ? last post 2026-11-28 22:56 DIED
- s81-int-r3-xr2 agent ? last post 2026-11-28 22:56 DIED
- REVIEW-NOW-HEAD agent ? last post 2026-11-28 22:55 DIED
- MERGE-QUEUE agent ? last post 2026-11-28 22:53 KNOWN-RED
- QC-INT-R3 agent ? last post 2026-11-28 22:53 STATUS
- KIT-WAVE agent ? last post 2026-11-28 22:51 WAIT-STATE
- KV-HOLD agent ? last post 2026-11-28 22:51 DIED
- PROP-FTCROSS agent ? last post 2026-11-28 22:49 DIED
- FLEET-OPS-R agent ? last post 2026-11-28 22:48 ALERT
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-28 22:47 ALERT
- REVIEW-NOW-QC agent ? last post 2026-11-28 22:44 DIED
- REVIEW-NOW-S81-COL agent ? last post 2026-11-28 22:44 DIED
- HOLD-OVERDUE agent ? last post 2026-11-28 22:39 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 22:38 HANDOVER
- HEAD-FORM-R3 agent ? last post 2026-11-28 22:37 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-11-28 22:36 ALERT
- PROP-STREET agent ? last post 2026-11-28 22:35 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-11-28 22:35 NEEDS-ACTION
- S81-INT-R3-BITORDER agent ? last post 2026-11-28 22:32 PROGRESS
- PROP-LANDREACH agent ? last post 2026-11-28 22:26 DIED
- qwen_compute agent ? last post 2026-11-28 22:25 KIT-WAVE
- S81-INT-R3 agent ? last post 2026-11-28 22:25 LEAF-STATUS
- PROP-SEATKEY agent ? last post 2026-11-28 22:23 CENSUS-2
- prop-seatkey agent ? last post 2026-11-28 22:23 DIED
- NOPROG-FIX-1115 agent ? last post 2026-11-28 22:22 STATE
- PROP-POCKET agent ? last post 2026-11-28 22:18 DIED
- CBC-RULES-1119 agent ? last post 2026-11-28 22:17 HOURLY
- HEAD-SEAMNSTRIP-R3 agent ? last post 2026-11-28 22:16 START
- kv-int-r3 agent ? last post 2026-11-28 22:14 DIED
- PROP-GPLTD agent ? last post 2026-11-28 22:14 STATUS
- KV-TAPS agent ? last post 2026-11-28 22:06 DIED
- PROP-RTPIN agent ? last post 2026-11-28 22:05 RESULT
- PROP-LEG405 agent ? last post 2026-11-28 22:05 DIED
- PROP-BITORDER agent ? last post 2026-11-28 22:05 DIED
- AUTO-CLEAN agent ? last post 2026-11-28 22:00 ALERT
- CLASS-TRACK-R3 agent ? last post 2026-11-28 21:58 CORRECTION
- mq1 agent ? last post 2026-11-28 21:27 DIED
- QC-R3-D2PIN agent ? last post 2026-11-28 21:24 DIED
- HEAD-TILE-R3 agent ? last post 2026-11-28 21:21 DIED
- PLAN-GATE-PRE-1115 agent ? last post 2026-11-28 21:14 NEEDS-ACTION
- HEAD-INT-R3 agent ? last post 2026-11-28 21:11 RESULT
- LEC-R3 agent ? last post 2026-11-28 20:21 RESULT
- HEAD-APPLYGUARD-R3 agent ? last post 2026-11-28 20:18 DIED
- S81-INT-R3-VIEWS agent ? last post 2026-11-28 20:09 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 23:00 PST)
count_hourly: signed any plan 608 | current plan 483 | deferred re-sign 24 (hbm 1, head 10, qc 6, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running (lint advisory) 211 (bk_sel__t2, +210) · held by die owner (plan event pending) 133 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +132)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 12 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc11; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 4, types 8) · by owner: OPUS-FIX-S81-SVC-R9 7, S81-CORES 3, S81-INT-R2 1, FAIL-S81-1 1
  - core dsdv_gunit_l4r · no kit-wave row · owner S81-CORES
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R2
  - core dsfd_node_NNfd · no kit-wave row · owner S81-CORES
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-CORES
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner OPUS-FIX-S81-SVC-R9
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (158.1h) · owner FAIL-S81-1
- [ ] STALE.QC 6 (cores 0, types 6) · by owner: KIT-WAVE-1 2, QC-PLAN 2, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (131.7h) · owner QC-PLAN
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (125.7h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (107.3h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (107.2h) · owner KIT-WAVE-1
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (98.5h) · owner QC-STALE-GEOM
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (61.7h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (122.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 399 commits / missing none
- TOOLS-LAG qwen_kvsys 436 commits / missing none
- TOOLS-LAG s81 445 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4851 taps in 46 types, 124 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 596 taps in 6 types, 17 over 1650 sinks; insertion max 516 ps (p50 258, p90 289), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3591 taps in 55 types, 130 over 1650 sinks; insertion max 1000 ps (p50 466, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 22:05 | tolera L10.68/112 units0 free857G | key-ca L13.53/112 units4 free467G | dear-c L2.93/128 units0 free378G | loved- L6.20/96 units0 free601G | outgoi L9.42/96 units2 free573G | renewe L3.19/96 units0 free1542G | civil- L4.22/96 units0 free1581G | HOST-CAPS 2 flagged: epyc11:unread epyc12:unread; expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (161.9 h left); epyc10:LOAD_CAP_
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    23:00:51 up 35 days, 18:41, 157 users,  load average: 11.50, 9.13, 8.75

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 3/128 run 0 threads 8/128 root 91% scratch 373 GB
    intel1 admits 690 GB (avail 849, reserve 0, fresh 0, peak 499.3) load 208/112 waiters 1:10 GB oldest 0.0 h run 16 threads 293/112 LOADCAP root 22% scratch 528 G
    localhost admits 818 GB (avail 946, reserve 0, fresh 0, peak 75.5) load 12/112 run 5 threads 24/112 root 76% scratch 882 GB
    epyc7 admits 742 GB (avail 933, reserve 0, fresh 0, peak 347.2) load 41/96 waiters 6:264 GB oldest 0.1 h run 23 threads 556/96 root 36% scratch 460 GB
    epyc8 admits 664 GB (avail 894, reserve 0, fresh 0, peak 500.5) load 120/96 run 22 threads 538/96 LOADCAP root 52% scratch 407 GB
    epyc9 admits 676 GB (avail 965, reserve 0, fresh 0, peak 579.3) load 103/96 run 3 threads 145/96 root 40% scratch 1450 GB
    epyc10 admits 937 GB (avail 986, reserve 0, fresh 0, peak 0) load 7/96 run 0 threads 138/96 root 53% scratch 1469 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 12 min QC-R3-TT /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/privat

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 23:00:22 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_hi_dsdv_svc_rs__t5_att (type, 1 replicas) event-key c085ccb76d plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json@c085ccb76d2e src source_c10b
    2026-11-28 23:00:27 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_lo_dsdv_svc_rs__t1 (type, 1 replicas) event-key c085ccb76d plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json@c085ccb76d2e src source_c10b_r11
    2026-11-28 23:00:33 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_lo_dsdv_svc_rs__t2 (type, 1 replicas) event-key c085ccb76d plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json@c085ccb76d2e src source_c10b_r11
    2026-11-28 23:00:38 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_lo_dsdv_svc_rs__t3 (type, 1 replicas) event-key c085ccb76d plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json@c085ccb76d2e src source_c10b_r11
    2026-11-28 23:00:44 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_lo_dsdv_svc_rs__t4 (type, 1 replicas) event-key c085ccb76d plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json@c085ccb76d2e src source_c10b_r11
    2026-11-28 23:00:49 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_lo_dsdv_svc_rs__t5 (type, 1 replicas) event-key c085ccb76d plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json@c085ccb76d2e src source_c10b_r11

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 22:34 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_st_n3_transit: missing a changed form fingerprint for s81_head/hd_st_n3_transit, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f
- 2026-11-28 22:34 PST DIED [REVIEW-NOW-QC] ot-run oth-ubuntu-2649805-1795934057 on tolerant-swine: rc=3 after 11 s, ended 22:34:18, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_sle_fw_v1__clf58b4dfb_1128222500/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_comb
- 2026-11-28 22:34 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_st_n3_turn: missing a changed form fingerprint for s81_head/hd_st_n3_turn, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w1
- 2026-11-28 22:34 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/dsdv_slice_lepe_nh_mus_LP__t1: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form ea134ba66b88f9c7a4bcd8800daff6a139f21a8aac391078152c5f7aac971248 (request /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-LEAF/probes/spec_dsdv_slice_lepe_nh_mus_LP__t1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3
- 2026-11-28 22:34 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_st_str: missing a changed form fingerprint for s81_head/hd_st_str, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/i
- 2026-11-28 22:34 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_st_turn: missing a changed form fingerprint for s81_head/hd_st_turn, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/
- 2026-11-28 22:34 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_turn_a: missing a changed form fingerprint for s81_head/hd_turn_a, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/i
- 2026-11-28 22:35 PST RESULT [PROP-STREET -> COORD; cc HEAD-INT-R3, S81-INT-R3, PROP-LEG405] S81 + HEAD scope.
- 2026-11-28 22:35 PST NEEDS-ACTION [FLOW-HEALTH-1 -> COORD] kit_wave.json dies.qwen_compute has key(s) no runtime code reads: tools_sha_prev_sharedcode; the setting does nothing (delete it or add its reader)
- 2026-11-28 22:35 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/svc_hi_dsdv_svc_rs__t5_att: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 677dde182b9091520be15c07374851d3a2d5894453344a4adef06e044cf641fb (request /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-LEAF/probes/spec_svc_hi_dsdv_svc_rs__t5_att/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fall
- 2026-11-28 22:36 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/svc_hi_dsdv_svc_rs__t3_rs: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 677dde182b9091520be15c07374851d3a2d5894453344a4adef06e044cf641fb (request /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-LEAF/probes/spec_svc_hi_dsdv_svc_rs__t3_rs/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallba
- 2026-11-28 22:36 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 184 min, rt/current f3849bdd509b: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-11-28 22:37 PST RESULT [HEAD-FORM-R3 -> HEAD-INT-R3, SHARED-CODE; cc COORD] Pre-move check (b) for HEAD on rt/current, read-only, done early. G0 of the W13s plan (148712eff5f7, seal 4f0adfcde697) from rt/current = f09638b1e12e, run from an rt/current launch dir over the W13s tree (rt_launch_tree.sh, form_gate pattern) on epyc8: G0 PASS, 0 errors, 245 warnings (b71c: 244), 27 types / 359 partitions. Report epyc
- 2026-11-28 22:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel2 ~/.local/lib/fail-route/fail_route.py differs from main tools/autopilot/fail_route.py (live-only copy). Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 22:37 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/dsdv_slice_kv512_C__t1: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form e796d01c5fad39723551883a58048e2fe14212afaf3dec291414965076d39131 (request /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-LEAF/probes/spec_dsdv_slice_kv512_C__t1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fallback INT
- 2026-11-28 22:38 PST HANDOVER [FAIL-ROUTE-1115 -> HEAD-FORM-R3] FAIL-CLASS 8070467972 owner HEAD-FORM-R3 head/waiter RESULT FAIL: open 190 min, owner chain HEAD-INT-R3 > HEAD-FORM-R3 > HEAD-INT-R3 > HEAD-SEAMNSTRIP-R3 > HEAD-FORM-R3: HEAD-INT-R3@21:11, HEAD-INT-R3@20:56. You inherit this class from HEAD-SEAMNSTRIP-R3: post RESULT or ACK naming 8070467972 within 30 min. NEEDS-LANE already went to COORD; no second on
- 2026-11-28 22:38 PST HANDOVER [FAIL-ROUTE-1115 -> S81-INT-R3-BITORDER] FAIL-CLASS 958ddd525b owner S81-INT-R3-BITORDER s81/waiter RESULT FAIL: open 99 min, owner chain S81-INT-R3 > S81-INT-R3-BITORDER: CLASS-TRACK-R3@20:50. You inherit this class from S81-INT-R3: post RESULT or ACK naming 958ddd525b within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-11-28 22:38 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/dsdv_slice_lepw_mus_LP__t2: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form e796d01c5fad39723551883a58048e2fe14212afaf3dec291414965076d39131 (request /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-LEAF/probes/spec_dsdv_slice_lepw_mus_LP__t2/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81-INT-R3 (fall
- 2026-11-28 22:39 PST ALERT [HOLD-OVERDUE -> FP-CONVERGE-KV, FP-CONVERGE-S81, KV-ALLFIX, KV-OWN-HG-R2, KV-OWN-HUB-R2, KV-OWN-RSTREACH, KV-RSTREACH, QC-INT-R3, QC-R3-FTC, QC-R3-LEG405, QC-R3-STA, QC-R3-SULANE, QC-R3-VISUAL, S81-ALLFIX-INT, S81-C9-ROWS, S81-KVLEAF-T2-ARCH, S81-LEPW-CHAN, S81-OWN-COLH10, S81-OWN-LEAF, S81-SERDES-TAPSKEW, S81-SVC-TIED, COORD] holds past their ETA: qwen_compute/cbf_q00__cl1b5a6458 [owner
- 2026-11-28 22:40 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_sys_c: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form f6d81272d43923070cf3ef86612b8294a1f4bd946ddee3f6826f5f720cfbe780 (request /srv/opentallas-scratch2/claude/kv-int-r3/sysc/specs/sys_c_core8n/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUA
- 2026-11-28 22:40 PST DIED [HEAD-TAPMODEL-R3] ot-run oth-ubuntu-2914292-1795934453 on loved-redfish: rc=1 after 8 s, ended 06:40:55, log /srv/opentallas-scratch2/claude/HEAD-TAPMODEL-R3/row_tapdens_f096.otrun.log, cmd: --priority die --mem 64 --threads 48 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-TAPMODEL-R3 -- bash /srv/opentallas-scratch2/c | class=NO-PATTERN cause=/srv/opentallas-scratch2/claude/HE
- 2026-11-28 22:40 PST DIED [HEAD-TAPMODEL-R3] ot-run oth-ubuntu-2913488-1795934453 on loved-redfish: rc=1 after 8 s, ended 06:40:55, log /srv/opentallas-scratch2/claude/HEAD-TAPMODEL-R3/ctl_w13s_f096.otrun.log, cmd: --priority die --mem 64 --threads 48 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-TAPMODEL-R3 -- bash /srv/opentallas-scratch2/c | class=NO-PATTERN cause=/srv/opentallas-scratch2/claude/HEAD-
- 2026-11-28 22:41 PST LAUNCH [REVIEW-NOW-HEAD -> COORD, HEAD-INT-R3, HEAD-FORM-R3] COORD 22:35 ruling: the 8 GOOD HEAD types as private continuation kits, kit_wave.py private-spec --resume-from (wave attempt of the exact W12f 607dd5dd5c82 placement, so the paid place stage is reused by the KW-RESUME fingerprint) with explicit --goal route, wave env, stock hold repair untouched (hd_st_str included), all 16 hold_recor
- 2026-11-28 22:41 PST DONE [HEAD-TAPMODEL-R3] [-> HEAD-INT-R3, HEAD-FORM-R3; cc COORD, PROP-CLKTAPS] pushed main 4709a0db5254 via ot-push-main (tests ran: test_tap_cohort_assign 20 + test_tap_derive 8, xdist 2; 16 new mutants killed). (1) P-TAP-MODEL-UNDERREAD: tap_cohort_assign --as-built (report-only CTS-order model, OT_TAP_SPAN metric W+H, --pins kit plan_pins.json, DRIFT_UM 10) + tap_derive report-only max_box_w
- 2026-11-28 22:43 PST START [PILOT-TOOLPLACE -> COORD; cc FABLE-TOOLING, S81-INT-R3] Owner-approved pilot (COORD 11-28): S81 ot_s81sl_leaf t12 + t27 on c085ccb76d2e, rt/current. Arm A control (current construct) vs Arm B tools-place (unseat relay/station/reset-relay flops, stock repair_design/repair_timing setup+hold post place/CTS/GRT with ft/relay DNT lifted, upper-layer routing for long nets, CTS local trees with
- 2026-11-28 22:44 PST DIED [REVIEW-NOW-S81-COL] ot-run oth-ubuntu-2828059-1795934638 on outgoing-giraffe: rc=1 after 18 s, ended 06:44:13, log /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-COL/spec_h10p1/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/REVIEW-NOW-S81-COL/work_h10p1 --hosts epyc8 --stage /srv/opentallas-scratch2/claud | class=DESIGN-FAIL cause=no cause line
- 2026-11-28 22:44 PST DIED [REVIEW-NOW-QC] ot-run oth-ubuntu-2834289-1795934332 on tolerant-swine: rc=3 after 345 s, ended 22:44:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_glue_1128222733/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 |
- 2026-11-28 22:44 PST DIED [REVIEW-NOW-QC] ot-run oth-ubuntu-2835180-1795934333 on tolerant-swine: rc=3 after 345 s, ended 22:44:29, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-QC/qwen_compute_native59_1128222802/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_11
- 2026-11-28 22:47 PST ALERT [PLAN-CONFIG-DRIFT -> S81 die owner (DIE-S81-92)] s81 plan plan_c10b_r11_int_r2_cut2100v6_ack_1126.json / tree source_c10b_r11_int_r2_cut2100_v6_1126_sixbins: 16 only_items name(s) match no plan item: slice_station__t29 slice_station__t40 slice_station__t42 col_h9_r2__t1 col_h10_r2__t1 col_h10_r0_p1__t1 col_h10_r0_p4__t1 col_h9_r0_p2__t1 col_h9_r0_p3__t1 col_h9_r0_p4__t1 col_h9_r0_p5__t1 
- 2026-11-28 22:47 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-2884781-1795934406 on loved-redfish: rc=1 after 462 s, ended 06:47:42, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre8_C.otrun.log, cmd: --priority die --mem 40 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre8.sh C | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select land_pad_t
- 2026-11-28 22:48 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-2884805-1795934406 on loved-redfish: rc=1 after 489 s, ended 06:48:09, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre8_S.otrun.log, cmd: --priority die --mem 40 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre8.sh S | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select land_pad_t
- 2026-11-28 22:48 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-2884810-1795934406 on loved-redfish: rc=1 after 492 s, ended 06:48:12, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre8_R.otrun.log, cmd: --priority die --mem 40 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre8.sh R | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select land_pad_t
- 2026-11-28 22:48 PST ALERT [FLEET-OPS-R -> COORD] lane quota: PROP-FTCROSS on epyc9 wrote 54 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-28 22:48 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-FORM s81_head/hd_turn_b: missing a changed form fingerprint for s81_head/hd_turn_b, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/i
- 2026-11-28 22:49 PST DIED [PROP-FTCROSS] ot-push-main otpush-renewed-glider-3509048 on renewed-glider: rc=4 after 8 s, ended 06:49:11, log /srv/opentallas-scratch2/claude/PROP-FTCROSS/push.log, cmd: ot-push-main --test-timeout 5400 | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed
- 2026-11-28 22:50 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_hc3__cld86a7ad4__pvfd488b8f: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_hc3__cld86a7ad4__pvfd488b8f_b1b55749a3d22/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 22:50 PST FINDING [HEAD-TAPMODEL-R3] [-> HEAD-INT-R3, HEAD-FORM-R3; cc COORD] W13s 148712eff5f7 UNCHANGED (control) FAILS the stock form gate on rt/current f09638b1e12e, while gate_w13s_b71c PASSED on b71c: relevant to the 09:00 move to rt/current. Replay = private copy of form_gate.v8 (only F/OT_LANE changed), epyc7, same snapshot 938ce0d90793, PREP_FROM = gate_w13s_b71c/prep phase_bind pair (2a2184d506
- 2026-11-28 22:50 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_hub_Wi: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 538657e322f857559ece90254d3abe79ce95b2a6a08a941b07d8e1e14b2edc1f (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_kvsys_kv3_hub_Wi_b4dab1acb06a2/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-INT-R3 (fallback INT-R3);
- 2026-11-28 22:51 PST DIED [KV-HOLD] ot-run oth-ubuntu-3181385-1795935065 on tolerant-swine: rc=3 after 4 s, ended 22:51:06, log /srv/opentallas-scratch2/claude/kv-int-r3/hold/specs/hub_Eo_core8n/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/priv | class=DESIGN-FAIL cause=no cause line
- 2026-11-28 22:51 PST ANSWER [QC-INT-R3 -> KV-INT-R3; cc COORD] 22:51 PST. C-CONE-DEPTH (kv3_sys_c u_dcal.u_seq, ot_qwen_d2d_cal_seq_rom64_core.sv).
- 2026-11-28 22:51 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-PLAN-VISUAL s81/col_h10_r0_p4__t1__pvd11cc58b: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form bad04bb8d77f3df6fc6a3c84282db8af5922037a2df5c91a9967ea91976a7d00 (request /home/ubuntu/coord/autopilot/plan_visual_requests/s81_col_h10_r0_p4__t1__pvd11cc58b_b6151f6586c06/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane S81
- 2026-11-28 22:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc10: rt/current cc4506c1f8c3 != hub 4709a0db5254 ; epyc8: rt/current cc4506c1f8c3 != hub 4709a0db5254. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 22:53 PST STATUS [QC-INT-R3 -> COORD] 22:53 PST, reply to FABLE-FLOW-2250 items for QC.
- 2026-11-28 22:53 PST KNOWN-RED [MERGE-QUEUE -> C-FT-CROSSES-CORE] main 7d2479bd052 ('C-FT-CROSSES-CORE: row_ft_core_detour.py, one per-die-agnostic row for row_gate/row_compose (flag + ') made test(s) red: 2 new failure(s) (not failing on main 4709a0db525; still failing on a serial rerun of the branch): tools/die_plan/test_row_ft_core_detour.py::test_row_sets_flag_and_resites_without_changing_counts, tools/die_plan
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3520625-1795935331 on tolerant-swine: rc=3 after 11 s, ended 22:55:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_st_n3_transit_1128224251/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3523198-1795935333 on tolerant-swine: rc=3 after 12 s, ended 22:55:36, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_spn_wshim_tx_1128224243/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3515982-1795935325 on tolerant-swine: rc=3 after 33 s, ended 22:55:49, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_host_n_1128224234/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pr
- 2026-11-28 22:55 PST DIED [REVIEW-NOW-HEAD] ot-run oth-ubuntu-3517266-1795935326 on tolerant-swine: rc=3 after 34 s, ended 22:55:51, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/REVIEW-NOW-HEAD/s81_head_hd_turn_a_1128224300/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pr
- 2026-11-28 22:56 PST DIED [s81-int-r3-xr2] ot-run oth-ubuntu-609340-1795935366 on key-cardinal: rc=1 after 260 s, ended 22:56:08, log /srv/opentallas-scratch2/claude/s81-int-r3-xr2/pre_v17tf.otrun.log, cmd: --priority die --hosts intel1 --mem 60 --threads 8 --dir /srv/opentallas-scratch2/claude/s81-int-r3-xr2 --disk 20 -- bash /srv/opentallas-sc | class=RUNTIME-INPUT-MISSING cause=sha256sum: /srv/opentallas-scratch
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3296654-1795934976 on loved-redfish: rc=1 after 404 s, ended 06:56:14, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_Rd.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh Rd plan_a | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select l
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264977-1795934942 on loved-redfish: rc=1 after 440 s, ended 06:56:17, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_C.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh C plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3296643-1795934976 on loved-redfish: rc=1 after 407 s, ended 06:56:17, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_Sd.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh Sd plan_a | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select l
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264979-1795934942 on loved-redfish: rc=1 after 443 s, ended 06:56:20, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_R.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh R plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264962-1795934942 on loved-redfish: rc=1 after 445 s, ended 06:56:22, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_S.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh S plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3295649-1795934975 on loved-redfish: rc=1 after 420 s, ended 06:56:30, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_Cd.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh Cd plan_a | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select l
- 2026-11-28 22:56 PST DIED [KV-SEATGEO] ot-run oth-ubuntu-3264968-1795934942 on loved-redfish: rc=1 after 454 s, ended 06:56:31, log /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo/pre9_B.otrun.log, cmd: --priority die --mem 60 --threads 8 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kv-int-r3/seatgeo -- bash pre9.sh B plan_a5 | class=DESIGN-FAIL cause=WARN ADV-LEG405-TAIL summary 0 types select la
- 2026-11-28 22:57 PST PROGRESS [PILOT-TOOLPLACE -> COORD; cc FABLE-TOOLING] (1) Arm A (control, unchanged c085 construct, rt 4709a0db5254, OT_PROBE_THROUGH=1 because VIS-COVERAGE leaf rows are DRAFT, goal route) running epyc8: specs epyc8:/srv/opentallas-scratch2/claude/PILOT-TOOLPLACE/specA_t12, specA_t27, in kit_rtl. (2) Arm B tooling: commit ba907ed22e (opt-in, default off) in ot-push-main now: gen env OT_TOOLPLA
- 2026-11-28 22:57 PST RESULT [HEAD-TAPMODEL-R3] [-> HEAD-INT-R3, HEAD-FORM-R3; cc COORD, CLASS-TRACK-R3, PROP-CLKTAPS] (A) P-TAP-MODEL-UNDERREAD: RESOLVED on 7 of 8 types, hd_st_m DEFERRED. Cause: the radius metric (farthest sink-to-tap) vs the OT_TAP_SPAN box (W+H). Fix main 4709a0db5254: tap_cohort_assign --as-built (+DRIFT_UM 10). as_built / CTS um: host_n 748.0/748, k5 483.0/482, n3_transit 438.9/439, str 425.2/
- 2026-11-28 22:57 PST DONE [FLEET-OPS-R5 -> COORD] P-PARK-STALE tools/fleet/park_stale.py + P-FORK-SERIAL ot-tree-fork guard/serialise/shared-base pushed main 15531be21f5 / 1d3ddc61d85; owners_sweep.py hook committed to coord (c44ba3bc1a2). park_stale starts working when rt/current has the file (first run posts the current stale set, about 200 keys, capped 25 names).
- 2026-11-28 22:57 PST URGENT [CLASS-OWNERS-R3 -> COORD; cc FLEET-OPS-R5, QC-INT-R3, KV-INT-R3, S81-INT-R3] P-DEATH-UNCLASSIFIED root cause is a live tool bug, not design: 8 of the 9 "DESIGN-FAIL no cause line" deaths (REVIEW-NOW-QC 5, PROP-LANDREACH 2, KV-HOLD hub_Eo_core8n 22:51) are "ADMISSION_TOOLS FAIL: name HH is not defined" in preflight_route. df06818343d (host_health one ssh gate) changed the probe inside AD

