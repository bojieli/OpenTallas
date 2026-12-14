# COORD snapshot 2026-12-14 12:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f50872147635

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 15 live
- OT-TOOLS-SYNC agent ? last post 2026-12-14 12:13 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-14 12:12 STATUS
- hub-git-sync agent ? last post 2026-12-14 12:02 FLEET
- NOPROG-WATCHDOG agent ? last post 2026-12-14 12:00 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-14 11:52 STATE
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-14 11:46 STATE
- PLATEAU-ACT agent ? last post 2026-12-14 11:45 PLATEAU-ACT
- AUTO-CLOSE agent ? last post 2026-12-14 11:40 RESULT
- KIT-WAVE agent ? last post 2026-12-14 11:35 WAIT-STATE
- CBC-RULES-1119 agent ? last post 2026-12-14 11:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-14 11:15 SMELL
- KV-PC-A1 agent ? last post 2026-12-14 11:11 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-14 11:05 STATE
- AUTO-CLEAN agent ? last post 2026-12-14 10:54 INFO
- S81-COL-LANE agent ? last post 2026-12-14 09:37 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-14 12:15 PST)
count_hourly (row 2026-12-14 12:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · timing after route 1 (slw_su_c__cl19bb38ef) · other flow error 1 (slw_su_c__cl92142dac)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 14 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (86.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (86.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (86.4h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (86.4h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (86.4h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (86.4h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (83.8h) · owner QC-PUB
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (851.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (86.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (86.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (85h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (56.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (17.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1286 commits / missing none
- TOOLS-LAG qwen_kvsys 1830 commits / missing none
- TOOLS-LAG s81 1830 commits / missing none
- TOOLS-LAG s81_head 16 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 134 taps in 1 types, 0 over 1650 sinks; insertion max 282 ps (p50 269, p90 279), skew max 52 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11599 taps in 132 types, 150 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-14 12:05 | tolera L31.88/112 units0 free65G | loved- L62.36/96 units17 free524G | outgoi L47.08/96 units27 free4G | renewe L89.30/96 units43 free17G | civil- L6.19/96 units1 free476G | mighty L6.68/96 units18 free485G | exact- L19.66/96 units14 free68G | helped L4.35/112 units2 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   83G  82% /
    12:15:20 up 51 days,  7:55, 124 users,  load average: 37.85, 35.48, 34.33

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 68 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 452 GB (avail 620, reserve 0, fresh 0, peak 398.9) load 62/96 run 17 threads 232/96 root 53% scratch 532 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 1 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FLO
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 14 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 admits 935 GB (avail 983, reserve 0, fresh 0, peak 46.4) load 6/96 run 1 threads 4/96 root 50% scratch 475 GB
    epyc13 admits 776 GB (avail 853, reserve 0, fresh 0, peak 0) load 8/96 run 18 threads 144/96 root 32% scratch 485 GB
    epyc14 admits 504 GB (avail 807, reserve 0, fresh 0, peak 314.4) load 23/96 run 14 threads 200/96 root 8% scratch 61 GB DRAINING (61 of 90 GB, new job dirs refu
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 1607 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 12:08 --disk 20 GB
    ot-run status: BLOCKED 1162 min F3-S81-LEAF /srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75: 12:
    ot-run status: BLOCKED 951 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 12:06 --disk 20 GB (default); localhost: scratch disk /srv/o
    ot-run status: BLOCKED 946 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 12:13 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 0 GB f
    ot-run status: BLOCKED 508 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p5__t1__pv35382794/col_h9_r0_p5__t1__pv35382794: 09:38 
    ot-run status: BLOCKED 454 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv11c696bc/col_h9_r1__t1__cl49d7a23e__
    ot-run status: BLOCKED 148 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv70f04488/col_h9_r1__t1__cl49d7a23e__
    ot-run status: BLOCKED 93 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pvafa6f454/col_h9_r1__t1__cl49d7a23e__p
    ot-run status: BLOCKED 59 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r2__t1__clb8d86cd5__pv8d57997d/col_h9_r2__t1__clb8d86cd5__p

## KIT-WAVE (autopilot log, last 6)
    2026-12-14 12:13:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1830 commits / missing none
    2026-12-14 12:13:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 16 commits / missing none
    2026-12-14 12:13:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 1286 commits / missing none
    2026-12-14 12:13:48 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 33.7s (after 25 launch(es))
    2026-12-14 12:13:49 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-14 12:13:56 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 86.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 86.4 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-14 10:54 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 1 GB, top writers 4 h: KV-HG-REBUILD 36 GB, moved 5 GB, precheck-cache 0 GB, ABSTRACT-PINRULE 0 GB, ATTEND 0 GB | epyc7 freed 0 GB, top writers 4 h: KV-PVPC 31 GB, S81-LANE 19 GB, PC-REBUILD 13 GB, MERGED-DRC-2 5 GB, HEAD-DRC-B 3 GB | epyc8 freed 0 GB, top writers 4 h: KV-PVPC 10 GB, KV-LANE 9 GB, F3-S81-LEAF 9 GB, PC-REBUILD 8 GB
- 2026-12-14 10:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T10:31:54-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 141, real 0 36, real>0 81 ['sta_cland_w259_s_s6'
- 2026-12-14 10:59 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1273980-1797273102 on loved-redfish: rc=1 after 1679 s, ended 18:59:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_stm_v3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_stm_v3 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH
- 2026-12-14 11:00 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/trim_pv_v2 (epyc14 None stats_before, job 12.2 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-14 11:00 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/trim_pv_v2n (epyc7 None stats_before, job 12.2 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-14 11:01 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 63 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 2)
- 2026-12-14 11:01 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/trim_pv_v6n (epyc9 None stats_before, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-14 11:01 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1353772-1797273261 on loved-redfish: rc=1 after 1638 s, ended 19:01:31, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q11__cl5cc92dfe/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q11__cl5cc92dfe -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-14 11:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 84 containers {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 17, 'NO-DATA': 30, 'KEEP': 9, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 2362814 grt_route [NO-PROGRESS: repair_TNS best 712048 vs 713861 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 kvpvtrim_sb_pv_v2 stats_before [NO-PROGRESS:
- 2026-12-14 11:00 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/trim_pv_v2 (epyc14 None stats_before, job 12.2 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-14 11:00 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/trim_pv_v2n (epyc7 None stats_before, job 12.2 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-14 11:00 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/trim_pv_v6n (epyc9 None stats_before, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-14 11:02 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 63 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-14 11:03 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 64 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:04 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 65 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:05 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 66 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:05 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches resume: hub disk above the floor again
- 2026-12-14 11:06 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 68 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:07 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 69 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:08 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 70 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 71 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:11 PST DIED [KV-PC-A1] ot-run oth-ubuntu-1577446-1797263929 on renewed-glider: rc=21 after 11554 s, ended 19:11:13, log /srv/opentallas-scratch2/claude/KV-PC-A1/kv3_pc_v1__cl7f648944__r8f64f1de3_rb1/launch.log, cmd: --mem 64 --threads 16 --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PC-A1/kv3_pc_v1__cl7f648944__r8f64f1de3_rb1/gen/ | class=CANCEL cause=OT-RUN-EVIDENCE ./run_rout
- 2026-12-14 11:14 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_pv_v6ne: FAILED: setup: RESTORE: no gain: margin -741.83 -> -818.78, failing ends 8714 -> 8918 (2621 setup ends, 6093 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -783.83, "setup_ends_below_gate": 2621, "internal_hold_wns_ps": -211.16, "internal_hold_ends": 6093, "port_hold_ends_par
- 2026-12-14 11:15 PST SMELL [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 kit-class(es): kv3_pv_v4e abstract_exact [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7d35/kv3_pv_v4e/work/gen/kv3_pv_v4e/smell_review/abstract_exact-1214-1115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runni
- 2026-12-14 11:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 81 containers {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 16, 'NO-DATA': 29, 'KEEP': 8, 'PROGRESS': 19}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 kvpvtrim_sb_pv_v2 stats_before [NO-PROGRESS: no new non-iteration log line for 12.3 h] REPORT-ONLY: lane-own kit (K; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iter
- 2026-12-14 11:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-14 11:18 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_pc_v1__cl7f648944__r8e7d31598: FAILED: clock: RESTORE: no gain: margin -561.95 -> -395.36, failing ends 13965 -> 14360; pads: RESTORE: the step's database has 126 shorts (short scan FAIL); setup: step failed: insert failed (ins/drv.log): rc 139 SIGSEGV; host MemAvailable 922 GB (3341 setup ends, 10624 internal hold ends still open) | time
- 2026-12-14 11:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1992620-1797274805 on loved-redfish: rc=1 after 1691 s, ended 19:28:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_stm_v2__cl9beb65e6/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_stm_v2__cl9beb65e6 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-14 11:29 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2099365-1797274921 on loved-redfish: rc=1 after 1655 s, ended 19:29:30, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v2__cle312294d/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v2__cle312294d -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-14 11:30 PST NOTICE [NOPROG-WATCHDOG -> NOPROG-FLOW-RESUME] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-DEAD-TRIAGE/svc_lo_dsdv_svc_rs__t2_1213221500/gen/svc_lo_dsdv_svc_rs__t2 (epyc13 oth-ubuntu-139200-1797245106 3_3_place_gp, job 8.7 h): overflow best 0.2269 vs 0.218 before window: < 2 % in 6 h; overflow best 0.218 last 0.3598 ro
- 2026-12-14 11:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 81 containers {'NO-PROGRESS': 12, 'GRT-LABEL': 1, 'YOUNG': 15, 'NO-DATA': 30, 'KEEP': 8, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2269 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 2362814 grt_route [NO-PROGRES
- 2026-12-14 11:30 PST NOTICE [NOPROG-WATCHDOG -> NOPROG-FLOW-RESUME] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-DEAD-TRIAGE/svc_lo_dsdv_svc_rs__t2_1213221500/gen/svc_lo_dsdv_svc_rs__t2 (epyc13 oth-ubuntu-139200-1797245106 3_3_place_gp, job 8.7 h): overflow best 0.2269 vs 0.218 before window: < 2 % in 6 h; overflow best 0.218 last 0.3598 ro
- 2026-12-14 11:34 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-14 11:35 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-14 11:35 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 67 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:36 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 61 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:37 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 71 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:38 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 70 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:40 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_pc_v1__cl7f648944__r8898d69cf: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log); register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r8898d69cf_rb1/gen__s2r1__s2r1/kv3_pc_v1__cl7f648944_
- 2026-12-14 11:45 PST PLATEAU-ACT [PLATEAU-ACT -> KV-HG, KV-LANE; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): kv3_hg_v1p2 epyc7 oth-ubuntu-2107392-1797226757: DRT flat but low (21 violations, best fell 0.0 % (< 5 %) over the last 21 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now. Evidence lanes/PLATEAU-ACT.tsv.
- 2026-12-14 11:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 38 · 29 registered arms running (includes analysis and queued trials), 3941 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0038]
- 2026-12-14 11:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 77 containers {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 16, 'NO-DATA': 26, 'KEEP': 7, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2317 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 kvpvtrim_sb_pv_v2 stats_befor
- 2026-12-14 11:46 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 69 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:48 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 67 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:49 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 65 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 11:52 PST: 55 running jobs, PROGRESSING 42, PLATEAU 0, SLOW 3, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 11:56 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3421736-1797276519 on loved-redfish: rc=1 after 1659 s, ended 19:56:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-14 11:56 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T11:56:20-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 11:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T11:56:20-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:00 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3485280-1797276600 on loved-redfish: rc=1 after 1822 s, ended 20:00:15, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-14 12:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 76 containers {'NO-PROGRESS': 11, 'GRT-LABEL': 1, 'YOUNG': 19, 'NO-DATA': 23, 'KEEP': 7, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2317 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 2362814 grt_route [NO-PROGRES
- 2026-12-14 12:02 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 5120 min (since 2026-12-10 22:42 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: autopilot/OWNERS.tsv autopilot/kit_wave_stages.tsv autopilot/tick_hosts.tsv tools/count_hourly.py (writers: autopilot/OWNERS.tsv[mtime 11
- 2026-12-14 12:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 66 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:10 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 67 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:11 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 68 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:12 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 68 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-14 12:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:13 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 68 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)

