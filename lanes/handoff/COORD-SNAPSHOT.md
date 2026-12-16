# COORD snapshot 2026-12-16 08:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 75fc76b5cc8e

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 945 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 27 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 07:58 STATUS
- S81-DSDV-CHANLARGE agent ? last post 2026-12-16 07:58 DIED
- AUTO-CLOSE agent ? last post 2026-12-16 07:56 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-16 07:55 ALERT
- NOPROG-FIX-1115 agent ? last post 2026-12-16 07:52 STATE
- SMELL-WATCH agent ? last post 2026-12-16 07:48 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-16 07:45 STATE
- S81-RESEAT-REAL2 agent ? last post 2026-12-16 07:30 DIED
- S81-LEAF-OVF agent ? last post 2026-12-16 07:26 DIED
- FLEET-OPS-R agent ? last post 2026-12-16 07:23 ALERT
- KV-PV6 agent ? last post 2026-12-16 07:23 DIED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-16 07:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-16 07:17 HOURLY
- COL-FP agent ? last post 2026-12-16 07:17 DIED
- KV-PVPC-EXPORT agent ? last post 2026-12-16 07:14 WATCH
- S81-COLMERGE-R2 agent ? last post 2026-12-16 06:50 CORRECTION
- S81-DSDV-XSTREET agent ? last post 2026-12-16 06:50 FINDING
- HOLD-OVERDUE agent ? last post 2026-12-16 06:50 ALERT
- KV-PV-REBUILD agent ? last post 2026-12-16 06:21 RULES
- S81-NOMOVER-SWEEP agent ? last post 2026-12-16 06:20 CORRECTION
- hub-git-sync agent ? last post 2026-12-16 06:19 FLEET
- S81-SVC-HPWL-ARMS agent ? last post 2026-12-16 06:19 DIED
- qwen_compute agent ? last post 2026-12-16 05:59 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-16 05:53 WAIT-STATE
- S81-DEAD-TRIAGE agent ? last post 2026-12-16 05:16 ALARM
- MERGE-QUEUE agent ? last post 2026-12-16 05:07 STATE
- S81-NOMOVER agent ? last post 2026-12-16 05:00 ACK

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 08:00 PST)
count_hourly (row 2026-12-16 07:05): signed any plan 641 | current plan 506 | deferred re-sign 14 (head 1, kv 2, qc 7, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running (lint advisory) 154 (col_h10_r1__t1__cl95b37463__pv0713a75a, +153) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: held by die owner (plan event pending) 10 (cbf_q00_s2, +9) · running 4 · other flow error 1 (slw_su_c__cl92142dac) · congestion 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (130.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (130.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (130.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (130.1h) · owner QC-PLAN
- [ ] STALE.KV 5 (cores 0, types 5) · by owner: FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (895.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (130.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (128.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (100.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (60.9h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 12 commits / missing none
- TOOLS-LAG qwen_kvsys 12 commits / missing none
- TOOLS-LAG s81 12 commits / missing none
- TOOLS-LAG s81_head 12 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 130 taps in 1 types, 0 over 1650 sinks; insertion max 270 ps (p50 256, p90 268), skew max 84 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 07:05 | tolera L21.25/112 units0 free73G | loved- L87.22/96 units35 free1102G | outgoi L59.88/96 units32 free240G | renewe L143.94/96 units50 free297G | civil- L134.88/96 units29 free82G | mighty L36.31/96 units23 free189G | exact- L9.16/96 units8 free121G | helped L1.97/112 units2 free655G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (0 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,11 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  382G   63G  86% /
    08:00:21 up 53 days,  3:40, 161 users,  load average: 30.00, 32.86, 29.47

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 63 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 310 GB (avail 552, reserve 0, fresh 0, peak 46) load 102/96 run 32 threads 420/96 root 54% scratch 1072 GB
    epyc8 admits 225 GB (avail 421, reserve 0, fresh 0, peak 728.8) load 111/96 run 35 threads 346/96 root 66% scratch 218 GB
    epyc9 admits 146 GB (avail 299, reserve 0, fresh 0, peak 510.4) load 122/96 run 50 threads 528/96 root 68% scratch 252 GB
    epyc10 HELD (MEMHOLD DISK-EPYC10 12-16 COORD-authorised: no new ot-run job (running jobs untouched). Mem 916/1007 GB used, 91 GB available, swap 7/7 exhausted, 
    epyc13 admits 463 GB (avail 669, reserve 0, fresh 0, peak 292.5) load 38/96 run 25 threads 234/96 root 27% scratch 137 GB
    epyc14 admits 637 GB (avail 939, reserve 0, fresh 0, peak 0) load 11/96 run 6 threads 76/96 root 8% scratch 118 GB
    intel3 admits 835 GB (avail 979, reserve 0, fresh 0, peak 0) load 8/112 run 3 threads 24/112 root 7% scratch 651 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 85 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 44 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 07:55 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 18 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 07:57:49 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 12 commits / missing none
    2026-12-16 07:57:49 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 12 commits / missing none
    2026-12-16 07:57:49 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 12 commits / missing none
    2026-12-16 07:58:30 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 40.7s (after 23 launch(es))
    2026-12-16 07:58:31 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-16 07:58:39 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 130.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 130.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 07:02 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v5n PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-PV2NE/kv3_pv_v5n_1216002621/gen/kv3_pv_v5n/vis_review/place-gp-1216-0700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflo
- 2026-12-16 07:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:14 PST WATCH [KV-PVPC-EXPORT -> COORD] COUNT-CHANGES row: 2026-12-16 07:10 run 1216071101-7b3d2061 | KV | kv3_pv_v1 | stage1 no signed no | stage1 yes signed no | new record / database 995ff772df77
- 2026-12-16 07:15 PST DIED [COL-FP] ot-run otrun-tolerant-swine-73444 on tolerant-swine: rc=78 after 4 s, ended 07:14:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p6__t1__pv082a7609_1209195139/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p6__t1__ | class
- 2026-12-16 07:15 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2633415 on tolerant-swine: rc=78 after 5 s, ended 07:14:42, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p1__t1__pv697f40c9_1209195954/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p1__t1__ | cla
- 2026-12-16 07:15 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/t2_pv_v2e (epyc14 oth-ubuntu-3468291-1797390637 stats_before, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth
- 2026-12-16 07:15 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2639783 on tolerant-swine: rc=78 after 5 s, ended 07:15:05, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p6__t1__pv082a7609_1209195139/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p6__t1__ | cla
- 2026-12-16 07:16 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2650971 on tolerant-swine: rc=78 after 5 s, ended 07:15:23, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p1__t1__pv697f40c9_1209195954/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p1__t1__ | cla
- 2026-12-16 07:16 PST SMELL [SMELL-WATCH -> S81-DSDV-CHANLARGE; cc COORD] 1 kit-class(es): arm_A 5_1_grt [GRT] epyc10: overflow 11909 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 77 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless on
- 2026-12-16 07:16 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: 2811461 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_su_l1__cla2a78701-route-outgoing-giraffe-4028513-1797405375/vis_review/grt-1216-0715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-16 07:16 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2668223 on tolerant-swine: rc=78 after 5 s, ended 07:16:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p6__t1__pv082a7609_1209195139/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p6__t1__ | cla
- 2026-12-16 07:17 PST RENDER [SMELL-WATCH -> KV-OVF; cc COORD] 1 checkpoint render(s) started: so_3257795_ff_5493 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_A/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/grt-1216-0715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-16 07:17 PST DIED [COL-FP] ot-run otrun-tolerant-swine-2677007 on tolerant-swine: rc=78 after 5 s, ended 07:16:29, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p1__t1__pv697f40c9_1209195954/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p1__t1__ | cla
- 2026-12-16 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 07:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 161 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 88, 'NO-DATA': 26, 'KEEP': 24, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 07:15 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-TRIM] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-TRIM/t2_pv_v2e (epyc14 oth-ubuntu-3468291-1797390637 stats_before, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth
- 2026-12-16 07:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:18 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 72 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-16 07:19 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 72 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:21 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-1773991-1797391403 on mighty-parakeet: rc=3 after 43095 s, ended 15:21:32, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/hd_lep0N_w/s2close.log, cmd: --mem 48 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/hd_lep0N_w -- env OT_HEAVY_STAGE=2 OT_LANE=SIGN-Q | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./s2close.log: S2
- 2026-12-16 07:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 70 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:23 PST DIED [KV-PV6] ot-run oth-ubuntu-3587504-1797430271 on mighty-parakeet: rc=21 after 4361 s, ended 15:23:48, log /srv/opentallas-scratch2/claude/KV-PV6/route_resume2.out, cmd: --mem 64 --threads 16 --priority die --disk 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/gen_rs/work/gen/kv3_pv_v6 -- bash | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Makefile:603: do-
- 2026-12-16 07:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-PV-REBUILD on epyc7 wrote 37 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-16 07:26 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-3629883-1797430370 on mighty-parakeet: rc=21 after 4366 s, ended 15:25:35, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armD_sramwiden/io/route.live.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armD_sramwiden/io/ot_s81sl_leaf__t7/kit/ | class=CANCEL cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf
- 2026-12-16 07:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:30 PST DIED [S81-RESEAT-REAL2] ot-run oth-ubuntu-432758-1797389101 on renewed-glider: rc=21 after 45939 s, ended 15:30:37 env=wave+0, log /srv/opentallas-scratch2/claude/S81-RESEAT-REAL2/launch_rs__t6_arm2.log, cmd: --mem 128 --threads 16 --disk 60 --dir /srv/opentallas-scratch2/claude/S81-RESEAT-REAL2/rs__t6 --hosts epyc9 -- bash /srv/opentallas-scratch | class=CANCEL cause=OT-RUN-EVIDENCE ./run_rout
- 2026-12-16 07:30 PST SMELL [SMELL-WATCH -> S81-RESEAT-REAL2; cc COORD] 1 kit-class(es): rs__t6 5_1_grt [GRT] epyc9: overflow 46257 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-RESEAT-REAL2/rs__t6/smell_review/5_1_grt-1216-0730PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT 
- 2026-12-16 07:31 PST RENDER [SMELL-WATCH -> S81-DSDV-XSTREET; cc COORD] 1 checkpoint render(s) started: dsdv_slice_lepw_mus_C__t1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.raisecol3b/gen/dsdv_slice_lepw_mus_C__t1/vis_review/place-gp-1216-0730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-16 07:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 71 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-16 07:31 PST RENDER [SMELL-WATCH -> S81-LEAF-OVF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t29 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29g/y190/io/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29/vis_review/place-gp-1216-0730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-16 07:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 71 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:32 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v5n PLACE-GP: WNS -235.4 ps, TNS -1733, 2 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-PV2NE/kv3_pv_v5n_1216002621/gen/kv3_pv_v5n/vis_review/pla
- 2026-12-16 07:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 156 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 83, 'NO-DATA': 28, 'KEEP': 22, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 07:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] rs__t6: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: overflow 46257 at round 10 > 1000; grt rounds 2 overflow 5:54575 -> 10:46257). Label only, the job keeps running; no unchanged retry.
- 2026-12-16 07:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:34 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 70 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:35 PST DIED [S81-DSDV-CHANLARGE] ot-run oth-ubuntu-178219-1797389994 on civil-redfish: rc=2 after 45337 s, ended 15:35:29, log /srv/opentallas-scratch2/claude/S81-DSDV-CHANLARGE/arm_A/launch.log, cmd: --mem 64 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DSDV-CHANLARGE/arm_A -- bash run_kit.sh ./dsdv_slice_lepw_mu_ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./launch.log: make: *
- 2026-12-16 07:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:43 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 63 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:45 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 64 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:45 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): sle_ctl__cla4f6f12f abstract_exact [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/QC-SLECTL-1215/armA_H8D/sle_ctl__cla4f6f12f/smell_review/abstract_exact-1216-0745PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are
- 2026-12-16 07:46 PST SMELL [SMELL-WATCH -> S81-DSDV-CHANLARGE; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 5_1_grt [GRT] epyc9: overflow 13429 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-CHANLARGE/arm_B/dsdv_slice_lepw_mu_C__t1/smell_review/5_1_grt-1216-0745PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cau
- 2026-12-16 07:46 PST SMELL [SMELL-WATCH -> S81-DSDV-RESEAT-R5; cc COORD] 1 kit-class(es): mus_t3 5_1_grt [GRT] epyc14: overflow 23972 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 119 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-16 07:47 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t1 5_1_grt [GRT] epyc7: overflow 42908 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/t1_m9/dsdv_slice_c1x_C__t1/smell_review/5_1_grt-1216-0745PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the 
- 2026-12-16 07:47 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_c 4_1_cts [CTS] epyc10: CTS stage 2.0 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 68 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets
- 2026-12-16 07:48 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_st_a_v2 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_st_a_v2__cl9f076a5c-2266443-place-gp-1216-0745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-12-16 07:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:48 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 63 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 155 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 5, 'YOUNG': 80, 'NO-DATA': 29, 'KEEP': 22, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_p
- 2026-12-16 07:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 07:52 PST: 134 running jobs, PROGRESSING 120, PLATEAU 0, SLOW 10, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 07:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:54 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 64 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-16 07:55 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 63 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 07:56 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_slw_su_c__cl19bb38ef: FAILED: clock: RESTORE: no gain: margin -265.66 -> -108.83, failing ends 7184 -> 8596; pads: RESTORE: the step's record is not fully measured: internal FF hold census incomplete (missing or ambiguous complete internal FF measurement) (0 setup ends, 7184 internal hold ends still open) | timed from fresh (no record of this 
- 2026-12-16 07:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 07:58 PST DIED [S81-DSDV-CHANLARGE] ot-run oth-ubuntu-942212-1797390128 on renewed-glider: rc=2 after 46613 s, ended 15:58:58, log /srv/opentallas-scratch2/claude/S81-DSDV-CHANLARGE/arm_B/launch.log, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-CHANLARGE/arm_B -- bash run_kit.sh ./dsdv_slice_lepw_mu_C | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./launch.log: make: 

