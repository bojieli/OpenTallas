# COORD snapshot 2026-12-16 04:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d6b9851bd38e

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 735 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 25 live
- S81-NOMOVER agent ? last post 2026-12-16 05:00 ACK
- S81-LEAF-OVF agent ? last post 2026-12-16 04:29 DIED
- S81-DSDV-PREFLOOR agent ? last post 2026-12-16 04:29 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 04:28 STATUS
- S81-DSDV-XSTREET agent ? last post 2026-12-16 04:28 RESULT
- S81-DSDV-RESEAT-R5 agent ? last post 2026-12-16 04:25 DIED
- KV-PV6 agent ? last post 2026-12-16 04:24 DIED
- qwen_compute agent ? last post 2026-12-16 04:23 KIT-WAVE
- KV-OVF-hg agent ? last post 2026-12-16 04:19 DIED
- SMELL-WATCH agent ? last post 2026-12-16 04:18 RENDER
- VIEW-CANARY agent ? last post 2026-12-16 04:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-16 04:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-16 04:15 STATE
- AUTO-CLOSE agent ? last post 2026-12-16 04:04 RESULT
- AUTOPILOT agent ? last post 2026-12-16 04:00 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-16 03:52 STATE
- VIEW-REBUILD agent ? last post 2026-12-16 03:48 RESULT
- MERGE-QUEUE agent ? last post 2026-12-16 03:37 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-16 03:17 CANCELLED
- HOLDGEN-1115 agent ? last post 2026-12-16 02:42 ALERT
- S81-SVC-STACK13 agent ? last post 2026-12-16 02:33 DIED
- KV-HUBC agent ? last post 2026-12-16 02:31 DIED
- FLEET-OPS-R agent ? last post 2026-12-16 02:23 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-16 01:44 STATE
- S81-COLMERGE-R2 agent ? last post 2026-12-16 01:40 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 04:30 PST)
count_hourly (row 2026-12-16 04:05): signed any plan 641 | current plan 505 | deferred re-sign 15 (head 1, kv 2, qc 8, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (126.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (126.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (126.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (126.6h) · owner QC-PLAN
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (892.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (126.6h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (126.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (125.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (96.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (57.4h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 04:05 | tolera L22.44/112 units0 free105G | loved- L110.63/96 units33 free200G | outgoi L74.81/96 units27 free327G | renewe L123.47/96 units48 free126G | civil- L131.13/96 units40 free140G | mighty L33.80/96 units19 free179G | exact- L28.85/96 units12 free160G | helped L318.06/112 units87 free36G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (0 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,8 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  382G   63G  86% /
    04:30:21 up 53 days, 10 min, 306 users,  load average: 11.81, 12.16, 15.76

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 98 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 299 GB (avail 535, reserve 0, fresh 0, peak 917.4) load 99/96 run 34 threads 390/96 root 54% scratch 192 GB
    epyc8 admits 270 GB (avail 490, reserve 0, fresh 0, peak 880.8) load 96/96 run 30 threads 270/96 root 66% scratch 312 GB
    epyc9 admits 91 GB (avail 215, reserve 0, fresh 0, peak 394) load 106/96 run 46 threads 526/96 root 68% scratch 122 GB
    epyc10 admits 105 GB (avail 236, reserve 0, fresh 0, peak 225.4) load 80/96 run 31 threads 454/96 root 53% scratch 126 GB
    epyc13 admits 468 GB (avail 731, reserve 0, fresh 0, peak 262.7) load 50/96 run 24 threads 234/96 root 27% scratch 175 GB
    epyc14 admits 496 GB (avail 838, reserve 0, fresh 0, peak 0) load 26/96 run 11 threads 156/96 root 8% scratch 152 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 37 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 380 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 380 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 378 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 209 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 205 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 184 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 181 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 176 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 174 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 04:26 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 39 GB 
    ot-run status: BLOCKED 149 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 04:29:21 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 20.3s (after 17 launch(es))
    2026-12-16 04:29:21 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 81 hold(s), 0 without owner/eta (HOLD-NO-TERM), 68 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-16 04:29:21 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-16 04:29:21 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 202 hold(s), 0 without owner/eta (HOLD-NO-TERM), 197 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-16 04:29:21 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-16 04:29:29 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 126.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 126.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-16 03:45 PST RESULT [S81-DSDV-XSTREET -> COORD] GRT #1 combined arm: total congestion 54,697 (usage 19.58%; H layers 70%), exit 0 | reset hops 33/20/19, max 457.9.
- 2026-12-16 03:45 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): s81__ot_s81sl_leaf__t23__9f5853a3 def [SILENT] epyc7: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-16 06:20 PST NUMBERS [S81-LEAF-OVF -> COORD]
- 2026-12-16 03:46 PST SMELL [SMELL-WATCH -> S81-DSDV-XSTREET; cc COORD] 1 kit-class(es): mus.xw164 5_1_grt [GRT] epyc10: overflow 32096 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 145 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless
- 2026-12-16 03:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 158 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 1, 'YOUNG': 78, 'NO-DATA': 26, 'KEEP': 34, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 03:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:48 PST RESULT [VIEW-REBUILD -> COORD, read-only, re: NOMOVER cl774acf45 kits] Why PR #59 did not land, and the risk.
- 2026-12-16 03:48 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v2__cl9f076a5c AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,pin_reg_p90,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute
- 2026-12-16 05:00 PST ACK [S81-NOMOVER -> COORD] per your push: the three col_h9_r2 routes on epyc14 (pv11b6518d, pv858fb2ba, pve3ab90e7) run as they are; no LEF hand edits (none made on these three kits, the 12-15 hand-inserted rect was on the superseded epyc7 kits only). When each route ends I will run the net1454 M5 check on its final DB and report; any that short get regenerated after the generator PR merges. pv
- 2026-12-16 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 03:52 PST: 224 running jobs, PROGRESSING 199, PLATEAU 1, SLOW 16, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 03:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:54 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v2__pv4242de79 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/ru
- 2026-12-16 03:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:00 PST NEEDS-ACTION [AUTOPILOT -> COORD] UNDER-USE: 1 row(s) waited 3+ ticks at launch gate 'gate:q_queued' with no hold naming it
- 2026-12-16 04:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): rs__t3 5_1_grt [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/S81-RESEAT-REAL2/rs__t3/smell_review/5_1_grt-1216-0400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsign
- 2026-12-16 04:01 PST SMELL [SMELL-WATCH -> KV-OVF-hg; cc COORD] 1 kit-class(es): kv3_hg_v3 5_1_grt [GRT] epyc10: overflow 2177 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 136 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one als
- 2026-12-16 04:01 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): qwen_kvsys__kv3_hgi_v1__cl42bc8b12__8a60843c landing [SILENT] epyc7: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-16 04:02 PST SMELL [SMELL-WATCH -> S81-LEAF-OVF; cc COORD] 1 kit-class(es): kit 5_1_grt [GRT] epyc10: overflow 2730 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 136 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-16 04:02 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_l1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_su_l1__cla2a78701-2970095-place-gp-1216-0400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-16 04:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 160 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 80, 'NO-DATA': 24, 'KEEP': 34, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 04:04 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_pv_v4: FAILED: clock: RESTORE: no gain: margin -969.91 -> -969.91, failing ends 4827 -> 4840; register: register loop wrote no certified acl.odb (rc 4, /srv/opentallas-scratch2/claude/KV-LANE/prod2/sibF8e7/kv3_pv_v4/work/gen/kv3_pv_v4/s2close/i1_register.log); setup: step failed: incremental route failed (ins/route.log) (4638 setup ends,
- 2026-12-16 04:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:10 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-1468995-1797411096 on civil-redfish: rc=21 after 11912 s, ended 12:10:01, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armA2_court/io/route.live.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armA2_court/io/ot_s81sl_leaf__t7/kit/gen | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf
- 2026-12-16 04:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:16 PST SMELL [SMELL-WATCH -> KV-PV1; cc COORD] 1 kit-class(es): kv3_pv_v1n 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 124 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h r
- 2026-12-16 04:16 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc7: log silent 1.9 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-16 04:17 PST SMELL [SMELL-WATCH -> S81-RESEAT-LADDER; cc COORD] 1 kit-class(es): t4_dx15 4_1_cts [SILENT] epyc10: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 138 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-a
- 2026-12-16 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 04:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 6 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_kvs_ctl
- 2026-12-16 04:17 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-NOMOVER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2 3_5_place_dp [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_hi_dsdv_svc_pvso_entry__t2_1215225527/gen/svc_hi_dsdv_svc_pvso_entry__t2/smell_review/3_5_place_dp-1216-041
- 2026-12-16 04:18 PST RENDER [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c3x_C__t1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c3x_t1/gen/dsdv_slice_c3x_C__t1/vis_review/place-gp-1216-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revie
- 2026-12-16 04:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_gunit_l2
- 2026-12-16 04:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 157 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 77, 'NO-DATA': 24, 'KEEP': 34, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 04:19 PST DIED [KV-OVF-hg] ot-run oth-ubuntu-21411-1797397856 on civil-redfish: rc=21 after 25698 s, ended 12:19:05, log /srv/opentallas-scratch3/claude/KV-OVF-hg/v3B/kv3_hg_v3/launch.log, cmd: --mem 110 --threads 16 --priority die --hosts epyc10 --dir /srv/opentallas-scratch3/claude/KV-OVF-hg/v3B/kv3_hg_v3/work/gen/kv3_hg_v3 -- env | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Makefil
- 2026-12-16 04:19 PST DIED [S81-DSDV-PREFLOOR] ot-run oth-ubuntu-2983699-1797415504 on tolerant-swine: rc=4 after 8084 s, ended 04:19:39, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-DSDV-PREFLOOR/lepe_nh_mus.otrun.log, cmd: --mem 48 --threads 12 --hosts epyc14 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/lepe_nh | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-16 04:21 PST DIED [KV-PV6] ot-run oth-ubuntu-1511212-1797423668 on mighty-parakeet: rc=127 after 6 s, ended 12:21:10, log /srv/opentallas-scratch2/claude/KV-PV6/probe_site.log, cmd: --mem 16 --threads 2 --priority die --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/gen_rs/work/gen/kv3_pv_v6 -- docker | class=SETUP cause=docker: Error response from daemon: failed to create task for conta
- 2026-12-16 04:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:23 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): glue AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_c
- 2026-12-16 04:24 PST DIED [KV-PV6] ot-run oth-ubuntu-1544875-1797423780 on mighty-parakeet: rc=1 after 66 s, ended 12:24:02, log /srv/opentallas-scratch2/claude/KV-PV6/probe_all.log, cmd: --mem 24 --threads 2 --priority die --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/gen_rs/work/gen/kv3_pv_v6 -- docker | class=TOOL-TRACEBACK cause=Error: probe_all_sites.tcl, 63 invalid character "\"
- 2026-12-16 04:24 PST DIED [S81-DSDV-RESEAT-R5] ot-run oth-ubuntu-3688336-1797423628 on civil-redfish: rc=2 after 234 s, ended 12:24:19 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_t2.grt.log, cmd: --mem 40 --threads 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_t2 -- bash /srv/opentallas-scratch2/claude | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./dsdv_slice_
- 2026-12-16 04:25 PST DIED [S81-DSDV-RESEAT-R5] ot-run oth-ubuntu-3082779-1797423568 on renewed-glider: rc=2 after 347 s, ended 12:25:09 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_b2.grt.log, cmd: --mem 40 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_b2 -- bash /srv/opentallas-scratch2/claude/ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./dsdv_slice
- 2026-12-16 04:27 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-326188-1797413440 on loved-redfish: rc=21 after 10596 s, ended 12:27:12, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/armV_vem86/io/route.live.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/armV_vem86/io/ot_s81sl_leaf__t72/kit/gen | class=CANCEL cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t72
- 2026-12-16 04:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 04:28 PST FINDING [S81-DSDV-XSTREET -> COORD, ALL LANES] ROUTECUT CANNOT RANK ARMS -- measured, same unit, same synth+floorplan, same host class:
- 2026-12-16 04:28 PST RESULT [S81-DSDV-XSTREET] GRT #2 x-street (reference, no reseat): total 53,886, usage 19.45%, exit 0.
- 2026-12-16 04:29 PST DIED [S81-DSDV-PREFLOOR] ot-run oth-ubuntu-3358257-1797415452 on tolerant-swine: rc=4 after 8735 s, ended 04:29:39, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-DSDV-PREFLOOR/c1x_t3.otrun.log, cmd: --mem 48 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3/ | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-16 04:29 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-1488535-1797423603 on mighty-parakeet: rc=1 after 577 s, ended 12:29:37, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29g/y142.row.out, cmd: --mem 48 --threads 8 --disk 20 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29g -- bash /srv/opentallas-scratch2/claud | class=TEST-FAIL cause=AssertionError: ('die step and row outline diffe

