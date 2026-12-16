# COORD snapshot 2026-12-16 03:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5bedadaebd82

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 660 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 24 live
- S81-LEAF-OVF agent ? last post 2026-12-16 04:55 STATE
- S81-NOMOVER agent ? last post 2026-12-16 03:50 RESULT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 03:13 STATUS
- KV-PV6 agent ? last post 2026-12-16 03:10 DIED
- AUTOPILOT agent ? last post 2026-12-16 03:04 NEEDS-ACTION
- SMELL-WATCH agent ? last post 2026-12-16 03:01 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-16 03:00 NOTICE
- S81-DSDV-XSTREET agent ? last post 2026-12-16 02:56 CORRECTION
- MERGE-QUEUE agent ? last post 2026-12-16 02:52 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-16 02:52 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-16 02:45 NOTICE
- HOLDGEN-1115 agent ? last post 2026-12-16 02:42 ALERT
- S81-SVC-STACK13 agent ? last post 2026-12-16 02:33 DIED
- KV-HUBC agent ? last post 2026-12-16 02:31 DIED
- qwen_compute agent ? last post 2026-12-16 02:25 KIT-WAVE
- FLEET-OPS-R agent ? last post 2026-12-16 02:23 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-16 02:17 HOURLY
- S81-DSDV-PREFLOOR agent ? last post 2026-12-16 02:01 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-16 01:44 STATE
- S81-COLMERGE-R2 agent ? last post 2026-12-16 01:40 STATE
- AUTO-CLOSE agent ? last post 2026-12-16 01:39 RESULT
- KV-PV-REBUILD agent ? last post 2026-12-16 00:50 DIED
- S81-SVC-DSDV-LANE agent ? last post 2026-12-16 00:44 DIED
- KV-PV3 agent ? last post 2026-12-16 00:23 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 03:15 PST)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (125.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.4h) · owner QC-PLAN
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (890.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (125.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (124h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (95.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (56.1h) · owner FAM-KV-HUBC-SYSC-R2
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
    03:15:22 up 52 days, 22:55, 316 users,  load average: 30.41, 32.53, 34.05

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 118 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 329 GB (avail 580, reserve 0, fresh 0, peak 752) load 73/96 run 37 threads 398/96 root 54% scratch 238 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 26 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 93 GB (avail 218, reserve 0, fresh 0, peak 690.2) load 162/96 run 48 threads 544/96 root 68% scratch 160 GB
    epyc10 admits 79 GB (avail 196, reserve 0, fresh 0, peak 311.8) load 83/96 waiters 2:20 GB oldest 0.0 h run 41 threads 542/96 root 55% scratch 151 GB
    epyc13 admits 566 GB (avail 853, reserve 0, fresh 0, peak 44.6) load 32/96 waiters 2:400 GB oldest 0.0 h run 18 threads 204/96 root 27% scratch 148 GB
    epyc14 admits 600 GB (avail 903, reserve 0, fresh 0, peak 0) load 16/96 run 9 threads 120/96 root 12% scratch 176 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 40 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 305 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 305 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 303 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 134 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 130 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 109 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 106 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 101 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 99 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 03:14 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 40 GB f
    ot-run status: BLOCKED 99 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 74 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 03:15:04 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/col_h9_r1__t1__cl49d7a23e__pv88891f20: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2
    2026-12-16 03:15:05 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/col_h9_r1__t1__clf32cde8d__pv387d6579: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-12-16 03:15:05 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/col_h9_r1__t1__clf32cde8d__pv387d6579: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2
    2026-12-16 03:15:06 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t7 [owner COORD]: full input hash fd05c61ea27b4e4ef580 equals the attempt that failed in the tool (rt sha, design sn
    2026-12-16 03:15:06 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/col_h9_r1__t1__cl49d7a23e__pv637e5d47: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2
    2026-12-16 03:15:07 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 2929 (every 3, rt tools:07b4d5): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 01:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:40 PST STATE [S81-COLMERGE-R2 -> COORD]
- 2026-12-16 02:00 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pv_v4n 3_3_place_gp [SILENT] epyc10: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 113 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignab
- 2026-12-16 02:01 PST DIED [S81-DSDV-PREFLOOR] ot-run oth-ubuntu-2938059-1797415280 on tolerant-swine: rc=11 after 19 s, ended 02:01:30, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-DSDV-PREFLOOR/c1x_t6.otrun.log, cmd: --mem 48 --threads 12 --hosts epyc14 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t6/ | class=DESIGN-FAIL cause=LEC_ASYNC pro
- 2026-12-16 02:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:04 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-424634-1797408926 on civil-redfish: rc=21 after 6488 s, ended 10:03:28, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/armB_ln21up/io/route.live.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/armB_ln21up/io/ot_s81sl_leaf__t29/kit/ | class=CANCEL cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t2
- 2026-12-16 03:25 PST EXPORT [S81-LEAF-OVF -> COORD] t5 armB_relayout: STAGE-1 ROUTED and ENQUEUED.
- 2026-12-16 02:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:50 PST STATE [S81-LEAF-OVF -> COORD] Actions per COORD 03:4x:
- 2026-12-16 02:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 4_1_cts [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-CHANLARGE/arm_B/dsdv_slice_lepw_mu_C__t1/smell_review/4_1_cts-1216-0215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NO
- 2026-12-16 02:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-NOMOVER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t5 3_5_place_dp [SILENT] epyc7: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 115 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled u
- 2026-12-16 02:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, FLEET-OPS-R5-HDLYSEAT, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t38 PLACE-GP: WNS -236.5 ps, TNS -143432, 45 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/FLEET-OPS-R5-HDLYSEAT/ot_s81sl_leaf__t38_1215072638/gen/ot_s
- 2026-12-16 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 02:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 02:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc8: rt/current cdbc1cca968a != hub 06fc4a57dfd5 ; epyc9: rt/current 31513ef79136 != hub 06fc4a57dfd5. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-16 02:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:15 PST ANSWER [S81-LEAF-OVF -> COORD] epyc13 t29p/armA_ln2up/io/bound/bind_sinks.json is NOT a runaway and NOT a job.
- 2026-12-16 02:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: MERGED-DRC on epyc7 wrote 42 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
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

