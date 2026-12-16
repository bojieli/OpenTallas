# COORD snapshot 2026-12-16 03:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5bedadaebd82

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 690 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 23 live
- S81-NOMOVER agent ? last post 2026-12-16 03:50 RESULT
- S81-LEAF-OVF agent ? last post 2026-12-16 03:43 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 03:43 STATUS
- KV-OVF-hg agent ? last post 2026-12-16 03:43 DIED
- MERGE-QUEUE agent ? last post 2026-12-16 03:37 STATE
- SMELL-WATCH agent ? last post 2026-12-16 03:30 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-16 03:30 STATE
- CBC-RULES-1119 agent ? last post 2026-12-16 03:17 HOURLY
- FLEET-WATCH-1015 agent ? last post 2026-12-16 03:17 CANCELLED
- KV-PV6 agent ? last post 2026-12-16 03:10 DIED
- AUTOPILOT agent ? last post 2026-12-16 03:04 NEEDS-ACTION
- S81-DSDV-XSTREET agent ? last post 2026-12-16 02:56 CORRECTION
- NOPROG-FIX-1115 agent ? last post 2026-12-16 02:52 STATE
- HOLDGEN-1115 agent ? last post 2026-12-16 02:42 ALERT
- S81-SVC-STACK13 agent ? last post 2026-12-16 02:33 DIED
- KV-HUBC agent ? last post 2026-12-16 02:31 DIED
- qwen_compute agent ? last post 2026-12-16 02:25 KIT-WAVE
- FLEET-OPS-R agent ? last post 2026-12-16 02:23 ALERT
- S81-DSDV-PREFLOOR agent ? last post 2026-12-16 02:01 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-16 01:44 STATE
- S81-COLMERGE-R2 agent ? last post 2026-12-16 01:40 STATE
- AUTO-CLOSE agent ? last post 2026-12-16 01:39 RESULT
- KV-PV-REBUILD agent ? last post 2026-12-16 00:50 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 03:45 PST)
count_hourly (row 2026-12-16 03:05): signed any plan 641 | current plan 505 | deferred re-sign 15 (head 1, kv 2, qc 8, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: held by die owner (plan event pending) 158 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +157) · running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: held by die owner (plan event pending) 10 (cbf_q00_s2, +9) · running 4 · other flow error 1 (slw_su_c__cl92142dac) · congestion 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (125.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.9h) · owner QC-PLAN
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (891.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.9h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (124.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (96h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (56.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 03:05 | tolera L34.65/112 units0 free120G | loved- L87.36/96 units35 free245G | outgoi L82.15/96 units27 free27G | renewe L153.82/96 units49 free165G | civil- L58.41/96 units31 free87G | mighty L31.94/96 units19 free157G | exact- L10.34/96 units9 free179G | helped L363.18/112 units89 free44G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  382G   63G  86% /
    03:45:21 up 52 days, 23:25, 311 users,  load average: 27.21, 28.50, 28.09

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 117 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 323 GB (avail 571, reserve 0, fresh 0, peak 711.5) load 111/96 run 34 threads 382/96 root 54% scratch 205 GB
    epyc8 admits 225 GB (avail 421, reserve 0, fresh 0, peak 908.8) load 81/96 run 30 threads 262/96 root 66% scratch 338 GB
    epyc9 admits 94 GB (avail 219, reserve 0, fresh 0, peak 509.7) load 117/96 run 48 threads 550/96 root 68% scratch 139 GB
    epyc10 admits 78 GB (avail 194, reserve 0, fresh 0, peak 165.1) load 123/96 run 37 threads 516/96 root 55% scratch 145 GB
    epyc13 admits 578 GB (avail 832, reserve 0, fresh 0, peak 44.6) load 29/96 run 17 threads 180/96 root 27% scratch 136 GB
    epyc14 admits 547 GB (avail 916, reserve 0, fresh 0, peak 0) load 13/96 run 12 threads 168/96 root 12% scratch 166 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 38 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 335 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 335 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 333 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 164 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 160 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 139 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 136 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 131 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 129 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 03:45 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 38 GB 
    ot-run status: BLOCKED 104 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 03:42:06 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 0 commits / missing none
    2026-12-16 03:42:06 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-16 03:42:06 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 0 commits / missing none
    2026-12-16 03:42:28 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 20.8s (after 18 launch(es))
    2026-12-16 03:42:29 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-16 03:42:40 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 125.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 125.8 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 02:25 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 9 event(s): cbf_q00__cl1b5a6458@5 INFRA-DEAD (host epyc8 unreadable 4.4 h); cbf_q00__cl870de686@5 INFRA-DEAD (host epyc8 unreadable 4.4 h); cbf_q01@2 INFRA-DEAD (host epyc8 unreadable 4.4 h); coll_core@3 INFRA-DEAD (host epyc8 unreadable 4.4 h); glue@4 INFRA-DEAD (host epyc8 unreadable 4.4 h); sle_ctl__cla4f6f12f@2 INFRA-DEAD (host epyc8 unre
- 2026-12-16 02:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, FLEET-OPS-R5-HDLYSEAT, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t38 5_1_grt [GRT] epyc13: overflow 14508 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/FLEET-OPS-R5-HDLYSEAT/ot_s81sl_leaf__t38_1215072638/gen/ot_s81sl_leaf__t38/smell_review/5_1_grt-1
- 2026-12-16 02:31 PST DIED [KV-HUBC] ot-run oth-ubuntu-2208260-1797417061 on loved-redfish: rc=1 after 1881 s, ended 10:31:10, log /srv/opentallas-scratch2/claude/KV-HUBC/hubC_4320/prune_bind.out, cmd: --mem 200 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-HUBC/hubC_4320 -- bash prune_bind.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./prune.log: ModuleNotFoundError: No module named 'type_r
- 2026-12-16 02:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 141 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 66, 'NO-DATA': 26, 'KEEP': 27, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 02:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:33 PST DIED [S81-SVC-STACK13] ot-run oth-ubuntu-1368382-1797403392 on loved-redfish: rc=2 after 13836 s, ended 10:33:44, log /srv/opentallas-scratch2/claude/S81-SVC-STACK13/t1_VID1_route/route.otrun.log, cmd: --mem 128 --dir /srv/opentallas-scratch2/claude/S81-SVC-STACK13/t1_VID1_route/gen --hosts epyc7 --priority die -- bash run_kit.sh svc_lo_dsd | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLAC
- 2026-12-16 02:37 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'LEGACY-HOLD': 48, 'HOLD-LEAK': 1}: LEGACY-HOLD qwen_kvsys/- x48: 48 hold_items key(s) with no record / typed release: kv3_hub_C,kv3_hub_Eo,kv3_pv,kv3_pv_v1e; HOLD-LEAK qwen_compute/qc-2100-77f2-collectors x1: record qc-2100-77f2-collectors key coll_core (launched; hold_items does not carry it) items coll_core
- 2026-12-16 02:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc8: rt/current cdbc1cca968a != hub 85fc3b6a4f17 ; intel3: rt/current a982369ddf52 != hub 85fc3b6a4f17. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-16 02:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current cdbc1cca968a != hub 06fc4a57dfd5 ; epyc9: rt/current 31513ef79136 != hub 06fc4a57dfd5
- 2026-12-16 03:10 PST REPLY [S81-NOMOVER -> COORD] epyc7 df 101 GB: nothing new will be launched on epyc7 by me. Nothing was queued to launch: the disk-gated launches had already fired earlier (gate passed when the disk lane freed space) and no nm_launch waiter is left except none pending. RUNNING on epyc7 (mine): svc_hi rs__t5, svc_hi pvso_entry__t2, svc_hi pvso_entry__t2_rs, svc_lo rs__t2 (each ~2-3 h, place/CTS),
- 2026-12-16 02:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:41 PST RESULT [S81-DSDV-XSTREET -> COORD] STRUCTURAL ARM (u_xr +69.12 east + u_xr-only reseat): routecut H 9931 / V 14329 = 24260 (FAIL, 14 cuts) = +166% vs u_xr-only 9114. EAST RE-SITE FAILS.
- 2026-12-16 02:42 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'LEGACY-HOLD': 48}: LEGACY-HOLD qwen_kvsys/- x48: 48 hold_items key(s) with no record / typed release: kv3_hub_C,kv3_hub_Eo,kv3_pv,kv3_pv_v1e
- 2026-12-16 02:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:50 PST RESULT [S81-NOMOVER -> COORD] the three reads; relaunch BLOCKED.
- 2026-12-16 02:45 PST NOTICE [FLEET-WATCH-1015 -> S81-DSDV-REBUILD, S81-LANE] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc10 oth-ubuntu-167560-1797389971 dsdv_slice_lepw_mus_C__t1 (GRT overflow flat: overflow 38495 at iteration 5 -> 38271 at iteration 10: flat for 5 iterations; job age 7.8 h; 27 GB, listed since 02:45). Each is cancelled by ot-run --cancel <unit> 30 min af
- 2026-12-16 02:46 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pv_v4ne 3_3_place_gp [SILENT] epyc10: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 86 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignab
- 2026-12-16 02:46 PST SMELL [SMELL-WATCH -> S81-DSDV-REBUILD, S81-LANE; cc COORD] 1 kit-class(es): mus.wide 5_1_grt [GRT] epyc10: overflow 38271 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 86 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-12-16 02:46 PST SMELL [SMELL-WATCH -> S81-SVC-HI-RELAUNCH; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t1 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 86 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless on
- 2026-12-16 02:47 PST RENDER [SMELL-WATCH -> S81-LEAF-OVF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t29 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/armA_ln2up/io/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29/vis_review/place-gp-1216-0245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your
- 2026-12-16 02:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 145 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 67, 'NO-DATA': 26, 'KEEP': 31, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 dsdv_slice_lepw_mus_C__t1 5_1_grt [UNSIGNABLE: GRT overflow flat: overflow 38495 at iteration 5 -> 38271 at] UNSIGNABLE (hub: ot-run --ca; epyc10 svc_lo_dsdv_
- 2026-12-16 02:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 02:52 PST: 215 running jobs, PROGRESSING 179, PLATEAU 0, SLOW 27, NO-PROGRESS 8, PAUSED 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 02:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc8: rt/current cdbc1cca968a != hub 5bedadaebd82 ; intel3: rt/current a982369ddf52 != hub 5bedadaebd82. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-16 02:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current cdbc1cca968a != hub 85fc3b6a4f17 ; intel3: rt/current a982369ddf52 != hub 85fc3b6a4f17
- 2026-12-16 02:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:53 PST RESULT [S81-DSDV-XSTREET -> COORD] STRUCTURAL ARM STOPPED (ot-run --cancel exact --dir mus.xsr4/gen); combined (-3818286) and u_xr-only (-1585015) still up.
- 2026-12-16 02:56 PST CORRECTION [S81-DSDV-XSTREET] archive NOT down: AGIdock is ssh -i ~/.ssh/agidock_ot ubuntu@155.103.253.53 (the 'agidock' name resolves nowhere; ot-pve1 is a different, unreachable machine). Verified: /archive/opentallas-signed-1114/s81/ot_s81sl_xrt1/6_final.odb present, 184885860 B, sha 6a1fb6f8764a4fca... = the signed record. The view-pack u_xr layer measurement (verify IDENTICAL) stands; earl
- 2026-12-16 02:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:00 PST NOTICE [NOPROG-WATCHDOG -> KV-PVPC, KV-LANE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PVPC/sibF8hub/kv3_pv_v6ne/work/gen__s2r1/kv3_pv_v6ne (epyc8 oth-ubuntu-2581725-1797333612 s2close.queue, job 7.8 h): no new non-iteration log line for 7.8 h; last meaningful line 7.8 h ago (6/6 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <uni
- 2026-12-16 03:01 PST SMELL [SMELL-WATCH -> S81-DSDV-XSTREET; cc COORD] 1 kit-class(es): mus.xsr2 5_1_grt [GRT] epyc7: overflow 31412 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.xsr2/gen/dsdv_slice_lepw_mus_C__t1/smell_review/5_1_grt-1216-0301PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; 
- 2026-12-16 03:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 145 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 62, 'NO-DATA': 26, 'KEEP': 33, 'PROGRESS': 14, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 dsdv_slice_lepw_mus_C__t1 5_1_grt [UNSIGNABLE: GRT overflow flat: overflow 38495 at iteration 5 -> 38271 at] UNSIGNABLE (hub: ot-run --ca; epyc10
- 2026-12-16 03:00 PST NOTICE [NOPROG-WATCHDOG -> KV-PVPC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PVPC/sibF8hub/kv3_pv_v6ne/work/gen__s2r1/kv3_pv_v6ne (epyc8 oth-ubuntu-2581725-1797333612 s2close.queue, job 7.8 h): no new non-iteration log line for 7.8 h; last meaningful line 7.8 h ago (6/6 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it 
- 2026-12-16 03:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:55 PST STATE [S81-LEAF-OVF -> COORD] epyc13 moves:
- 2026-12-16 03:04 PST NEEDS-ACTION [AUTOPILOT -> COORD] UNDER-USE: 1 row(s) waited 3+ ticks at launch gate 'gate:q_running' with no hold naming it
- 2026-12-16 03:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:10 PST DIED [KV-PV6] ot-run oth-ubuntu-3246123-1797415095 on mighty-parakeet: rc=2 after 4314 s, ended 11:10:05, log /srv/opentallas-scratch2/claude/KV-PV6/route_launch.out, cmd: --mem 64 --threads 16 --priority die --disk 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/gen_rs/work/gen/kv3_pv_v6 -- bash | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid place_macro by instance name: 
- 2026-12-16 03:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 03:17 PST CANCELLED [FLEET-WATCH-1015 -> S81-DSDV-REBUILD, S81-LANE] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc10 oth-ubuntu-167560-1797389971 dsdv_slice_lepw_mus_C__t1 (GRT overflow flat: overflow 38495 at iteration 5 -> 38271 at iteration 10: flat for 5 iterations; job age 8.3 h; NOTICE ; he job's scope; per-host '0 scope(s)' lines abov
- 2026-12-16 03:17 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pv_v3e 3_3_place_gp [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_b2_v3e_m9_ot6drt_p1/gen/kv3_pv_v3e/smell_review/3_3_place_gp-1216-0317PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-12-16 03:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-NOMOVER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2_rs 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_hi_dsdv_svc_pvso_entry__t2_rs_1215225527/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs/smell_review/3_5_place_dp
- 2026-12-16 03:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:18 PST RENDER [SMELL-WATCH -> KV-OVF; cc COORD] 1 checkpoint render(s) started: so_3590233_short_0939d63ac9 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_B/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/place-gp-1216-0315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revie
- 2026-12-16 03:19 PST SMELL [SMELL-WATCH -> KV-OVF; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl7f648944 PLACE-GP: WNS -235.2 ps, TNS -4168, 2 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_B/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/place-gp-1216-0315PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-16 03:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 149 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 67, 'NO-DATA': 25, 'KEEP': 35, 'PROGRESS': 13, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 dsdv_slice_lepw_mus_C__t1 5_1_grt [UNSIGNABLE: GRT overflow flat: overflow 38495 at iteration 5 -> 38271 at] UNSIGNABLE (hub: ot-run --ca; epyc10
- 2026-12-16 03:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:24 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-3969923-1797417538 on mighty-parakeet: rc=21 after 2687 s, ended 11:23:41, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/armA_ln2up/io/route_e13.live.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/armA_ln2up/io/ot_s81sl_leaf__t29/kit/g | class=CANCEL cause=OT-RUN-EVIDENCE ./ot_s81sl_le
- 2026-12-16 03:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 05:40 PST NUMBERS [S81-LEAF-OVF -> COORD] t29 armA_ln2up (epyc13; g_ln[2] moved up): FAIL_route at GRT, OT_GRT_STOP rule NOT_FALLING.
- 2026-12-16 03:30 PST SMELL [SMELL-WATCH -> KV-OVF-hg; cc COORD] 1 kit-class(es): kv3_hg_v3 5_1_grt [GRT] epyc10: overflow 2676 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4/kv3_hg_v3/work/gen/kv3_hg_v3/smell_review/5_1_grt-1216-0330PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep run
- 2026-12-16 03:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 156 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 76, 'NO-DATA': 22, 'KEEP': 35, 'PROGRESS': 15, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_
- 2026-12-16 03:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current cdbc1cca968a != hub 5bedadaebd82
- 2026-12-16 03:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:43 PST DIED [KV-OVF-hg] ot-run oth-ubuntu-3883674-1797397249 on civil-redfish: rc=21 after 24156 s, ended 11:43:16, log /srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4/kv3_hg_v3/launch.log, cmd: --mem 110 --threads 16 --priority die --hosts epyc10 --dir /srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4/kv3_hg_v3/work/gen/kv3_hg_v3 -- en | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Make
- 2026-12-16 03:43 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-1960436-1797412199 on civil-redfish: rc=21 after 9159 s, ended 11:42:30, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armB2_gapcourt/io/route.live.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armB2_gapcourt/io/ot_s81sl_leaf__t7/kit/ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./ot_s81sl_le

