# COORD snapshot 2026-12-16 10:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d53c90453385

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 1110 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 20 live
- KV-PV6 agent ? last post 2026-12-16 10:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 10:43 STATUS
- KV-PV-REBUILD agent ? last post 2026-12-16 10:42 DIED
- S81-RESEAT-LADDER agent ? last post 2026-12-16 10:40 DIED
- qwen_compute agent ? last post 2026-12-16 10:32 KIT-WAVE
- AUTO-CLOSE agent ? last post 2026-12-16 10:32 RESULT
- SMELL-WATCH agent ? last post 2026-12-16 10:31 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-16 10:30 STATE
- S81-DSDV-RESEAT-R5 agent ? last post 2026-12-16 10:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-16 10:17 HOURLY
- NOPROG-FIX-1115 agent ? last post 2026-12-16 09:52 STATE
- FLOW-HEALTH-1 agent ? last post 2026-12-16 09:48 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-16 09:44 ALERT
- SIGNOFF-S81-KV agent ? last post 2026-12-16 09:31 DIED
- REPEAT-STOP agent ? last post 2026-12-16 09:17 NEEDS-ACTION
- FLEET-WATCH-1015 agent ? last post 2026-12-16 09:16 CANCELLED
- S81-SVC-HPWL-ARMS agent ? last post 2026-12-16 08:40 DIED
- S81-LEAF-OVF agent ? last post 2026-12-16 08:37 DIED
- QC-DRC-CENSUS agent ? last post 2026-12-16 08:19 DO-NOT-DELETE
- S81-DSDV-CHANLARGE agent ? last post 2026-12-16 07:58 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 10:45 PST)
count_hourly (row 2026-12-16 10:05): signed any plan 641 | current plan 506 | deferred re-sign 14 (head 1, kv 2, qc 7, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running (lint advisory) 154 (col_h10_r1__t1__cl95b37463__pv0713a75a, +153) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: held by die owner (plan event pending) 10 (cbf_q00_s2, +9) · running 3 · other flow error 1 (slw_su_c__cl92142dac) · congestion 1 (cbn_q00__cl622f65d2) · no host 1 (sle_ctl__cla4f6f12f)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (132.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (132.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (132.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (132.9h) · owner QC-PLAN
- [ ] STALE.KV 5 (cores 0, types 5) · by owner: FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (898.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (132.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (131.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (103h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (63.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 263 taps in 2 types, 0 over 1650 sinks; insertion max 328 ps (p50 265, p90 277), skew max 84 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 10:05 | tolera L12.42/112 units0 free248G | loved- L148.47/96 units36 free1014G | outgoi L66.38/96 units34 free138G | renewe L147.10/96 units47 free185G | civil- L138.07/96 units23 free58G | mighty L20.99/96 units15 free136G | exact- L5.00/96 units5 free120G | helped L7.55/112 units3 free631G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (0 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,14 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  333G  112G  75% /
    10:45:22 up 53 days,  6:25, 153 users,  load average: 12.85, 13.88, 14.37

## ot-run status
    ot-run status: localhost admits 686 GB (avail 942, reserve 0, fresh 0, peak 0) load 13/112 run 9 threads 50/112 root 75% scratch 242 GB
    epyc7 admits 38 GB (avail 133, reserve 0, fresh 0, peak 0) load 179/96 run 32 threads 498/96 root 54% scratch 1009 GB
    epyc8 admits 219 GB (avail 412, reserve 0, fresh 0, peak 763.2) load 91/96 run 33 threads 336/96 root 66% scratch 91 GB
    epyc9 admits 152 GB (avail 309, reserve 0, fresh 0, peak 665.2) load 150/96 run 44 threads 478/96 root 68% scratch 170 GB
    epyc10 HELD (MEMHOLD DISK-EPYC10 12-16 COORD-authorised: no new ot-run job (running jobs untouched). Mem 916/1007 GB used, 91 GB available, swap 7/7 exhausted, 
    epyc13 admits 599 GB (avail 764, reserve 0, fresh 0, peak 326.7) load 15/96 run 20 threads 180/96 root 27% scratch 109 GB
    epyc14 admits 627 GB (avail 930, reserve 0, fresh 0, peak 0) load 5/96 run 5 threads 64/96 root 8% scratch 119 GB
    intel3 admits 817 GB (avail 961, reserve 0, fresh 0, peak 0) load 8/112 run 3 threads 24/112 root 7% scratch 632 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 250 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 10:44:13 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 59.0s (after 14 launch(es))
    2026-12-16 10:44:13 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 81 hold(s), 0 without owner/eta (HOLD-NO-TERM), 68 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-16 10:44:13 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-16 10:44:13 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 190 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-16 10:44:13 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-16 10:44:21 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 132.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 132.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 09:30 PST SMELL [SMELL-WATCH -> S81-DSDV-RESEAT-R5; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mus_C__t1 5_1_grt [GRT] epyc9: overflow 21185 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_b2/dsdv_slice_lepw_mus_C__t1/smell_review/5_1_grt-1216-0930PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-
- 2026-12-16 09:31 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3e PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3e_p9r2/gen/kv3_pv_v3e/vis_review/place-gp-1216-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-16 09:31 PST DIED [SIGNOFF-S81-KV] ot-run oth-ubuntu-1222990-1797438277 on loved-redfish: rc=1 after 4018 s, ended 17:31:32, log /srv/opentallas-scratch2/claude/SIGNOFF-S81-KV/gunit_t1_drc/run.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNOFF-S81-KV/gunit_t1_drc -- env OT_HEAVY_STAGE=2 python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH mar
- 2026-12-16 09:31 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_st_a_v2 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_st_a_v2__cl9f076a5c-2266443-grt-1216-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-16 09:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 135 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 63, 'NO-DATA': 26, 'KEEP': 18, 'PROGRESS': 19}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3757 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 09:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:03:48-08:00; HEAD: to-run 27, done 28, real 0 13, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cland_w259_s_s6
- 2026-12-16 09:35 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 48 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 09:36 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 49 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 09:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:03:48-08:00; HEAD: to-run 27, done 28, real 0 13, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cland_w259_s_s6
- 2026-12-16 09:38 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2385316-1797440380 on loved-redfish: rc=1 after 2366 s, ended 17:38:51, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_serdes/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_serdes -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 
- 2026-12-16 09:40 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 47 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 09:40 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 42 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 09:41 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 40 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 09:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:38:58-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 09:44 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 38 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-16 09:44 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 31 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 09:45 PST NOTICE [NOPROG-WATCHDOG -> S81-NOMOVER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_lo_dsdv_svc_rs__t2_1215225004/gen/svc_lo_dsdv_svc_rs__t2 (epyc7 oth-ubuntu-156704-1797408479 3_3_place_gp, job 9.6 h): overflow best 0.2951 vs 0.3003 before window: < 2 % in 6 h; overflow best 0.2951 last 0.4542 rows 716 | b
- 2026-12-16 09:46 PST SMELL [SMELL-WATCH -> S81-DSDV-RESEAT-R5; cc COORD] 1 kit-class(es): mus_t2 5_1_grt [GRT] epyc10: overflow 22421 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 55 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless o
- 2026-12-16 09:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 137 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 4, 'YOUNG': 58, 'NO-DATA': 33, 'KEEP': 18, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3757 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_p
- 2026-12-16 09:45 PST NOTICE [NOPROG-WATCHDOG -> S81-NOMOVER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_lo_dsdv_svc_rs__t2_1215225004/gen/svc_lo_dsdv_svc_rs__t2 (epyc7 oth-ubuntu-156704-1797408479 3_3_place_gp, job 9.6 h): overflow best 0.2951 vs 0.3003 before window: < 2 % in 6 h; overflow best 0.2951 last 0.4542 rows 716 | b
- 2026-12-16 09:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:43:20-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 09:48 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches resume: hub disk above the floor again
- 2026-12-16 09:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 09:52 PST: 120 running jobs, PROGRESSING 107, PLATEAU 1, SLOW 8, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 09:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:43:20-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 09:57 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_ctl__cla4f6f12f FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @place: NOT-RUN every requested host is held (epyc10: MEMHOLD DIS) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
- 2026-12-16 09:57 PST DIED [S81-DSDV-RESEAT-R5] ot-run oth-ubuntu-3707199-1797424718 on renewed-glider: rc=2 after 19152 s, ended 17:57:45 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_b2.grt2.log, cmd: --mem 40 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_b2 -- bash /srv/opentallas-scratch2/claude/ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./dsdv_sl
- 2026-12-16 09:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:43:20-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 10:00 PST SMELL [SMELL-WATCH -> S81-RESEAT-LADDER; cc COORD] 1 kit-class(es): t6_dx5 5_1_grt [SILENT] epyc10: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 58 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and
- 2026-12-16 10:01 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wi 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1216015129/gen/kv3_hub_Wi/smell_review/4_1_cts-1216-1000PST (rendering). Early trigger (OWNER 04
- 2026-12-16 10:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_st_a_v2__cl9f076a5c 5_2_route [DRT] epyc8: fell < 70 % from iteration 3 to 6: 1420 -> 837; render host-unfit: /srv/opentallas-scratch2 has 139 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-16 10:02 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v3e PLACE-GP: WNS -707.9 ps, TNS -1588, 2 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3e_p9r2/gen/kv3_pv_v3e/vis_review/place-gp-1216-0930PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-16 10:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 138 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 61, 'NO-DATA': 35, 'KEEP': 17, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3757 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 10:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:43:20-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 10:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:43:20-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 10:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:43:20-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 10:14 PST DIED [S81-RESEAT-LADDER] ot-run oth-ubuntu-265880-1797398212 on civil-redfish: rc=21 after 46655 s, ended 18:14:23 env=wave+0, log /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t6_dx5.launch.log, cmd: --mem 64 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t6_dx5 --hosts epyc10 -- env OT_ALLOW_RESYNTH=1 bash | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.lo
- 2026-12-16 10:15 PST SMELL [SMELL-WATCH -> PC-REBUILD; cc COORD] 1 kit-class(es): kv3_pc__cl5a95b461 s2close.queue [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc__cl5a95b461__r882954158_rb1/gen__s2r1__s2r1__s2r1__s2r1/kv3_pc__cl5a95b461__r882954158/smell_review/s2close.queue-1216-1015PST (rendering). Early trigger (OWNER 04:1x): start the visual review and t
- 2026-12-16 10:16 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): lepe_mu 5_1_grt [GRT] epyc13: overflow 61665 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 132 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-16 10:16 PST SMELL [SMELL-WATCH -> S81-DSDV-XSTREET; cc COORD] 1 kit-class(es): mus.raisecol3b 5_1_grt [GRT] epyc7: overflow 32135 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.raisecol3b/gen/dsdv_slice_lepw_mus_C__t1/smell_review/5_1_grt-1216-1015PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cau
- 2026-12-16 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 10:17 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_st_a_v2__cl9f076a5c PLACE-GP: WNS -1206.0 ps, TNS -132084, 329 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_st_a_v2__cl9f076a5c-2265352-place-gp-1216-0815PST. Early trigger: start the structu
- 2026-12-16 10:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 135 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 4, 'YOUNG': 57, 'NO-DATA': 30, 'KEEP': 21, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3757 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_p
- 2026-12-16 10:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T09:43:20-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 161, real 0 36, real>0 100 ['sta_cl
- 2026-12-16 10:20 PST DIED [S81-DSDV-RESEAT-R5] ot-run oth-ubuntu-25056-1797424769 on civil-redfish: rc=2 after 20444 s, ended 18:20:09 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_t2.grt2.log, cmd: --mem 40 --threads 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DSDV-RESEAT-R5/mus_t2 -- bash /srv/opentallas-scratch2/claude | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./dsdv_slice
- 2026-12-16 10:21 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3578723-1797442774 on loved-redfish: rc=1 after 2521 s, ended 18:21:21, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v1__clfe325744__cldb4efe33/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v1__clfe325744__cldb4efe33 -- python | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-16 10:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T10:21:28-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 10:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T10:21:28-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 10:30 PST SMELL [SMELL-WATCH -> S81-RESEAT-LADDER; cc COORD] 1 kit-class(es): t6_cap1500 5_1_grt [SILENT] epyc10: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 58 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable
- 2026-12-16 10:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wi 4_1_cts [SILENT] epyc7: log silent 1.0 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1216015129/gen/kv3_hub_Wi/smell_review/4_1_cts-1216-1030PST (rendering). Early trigger (OWNE
- 2026-12-16 10:31 PST RENDER [SMELL-WATCH -> S81-LEAF-OVF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t7 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armF_uncapped/io/ot_s81sl_leaf__t7/kit/gen/ot_s81sl_leaf__t7/vis_review/place-gp-1216-1030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own
- 2026-12-16 10:32 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_ot_s81sl_leaf__t75: FAILED: clock: RESTORE: no gain: margin -428.24 -> -174.16, failing ends 10706 -> 10755; setup: RESTORE: no gain: margin -428.24 -> -428.24, failing ends 10706 -> 10706 (400 setup ends, 303 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -121.03, "setup_ends_below_gate": 
- 2026-12-16 10:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 135 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 56, 'NO-DATA': 31, 'KEEP': 21, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3757 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 10:32 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): glue route FAIL FLOW (routed-not-signed: STAGE1 NOT-ROUTED: short_scan: FAIL shorts 1; stage 1 record: timing, LEC and merged DRC not run (stage 2 / 3)) job 786e5396c7ca; glue LAUNCHED (kw-qwenco-glue-6-45865)
- 2026-12-16 10:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T10:21:28-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 10:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T10:21:28-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 10:40 PST DIED [S81-RESEAT-LADDER] ot-run oth-ubuntu-272943-1797398221 on civil-redfish: rc=21 after 48191 s, ended 18:40:08 env=wave+0, log /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t6_cap1500.launch.log, cmd: --mem 64 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t6_cap1500 --hosts epyc10 -- env OT_ALLOW_RESYNTH=1  | class=CANCEL cause=OT-RUN-EVIDENCE ./run_rout
- 2026-12-16 10:42 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2846492-1797427991 on tolerant-swine: rc=21 after 18513 s, ended 10:41:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v4ne_1215201954/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_a2_v4ne_m9_ot6drt_p1/gen/kv3_pv_v4ne --stage /srv/opentallas-sc 
- 2026-12-16 10:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T10:21:28-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 10:43 PST DIED [KV-PV6] ot-run oth-ubuntu-516118-1797446604 on mighty-parakeet: rc=1 after 6 s, ended 18:43:27, log none, cmd: --mem 24 --threads 2 --priority die --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/probes -- bash /srv/opentallas-scra | class=SETUP cause=died after 6 s with no log: the command failed at start (rc 1)
- 2026-12-16 10:44 PST DIED [KV-PV6] ot-run oth-ubuntu-531232-1797446655 on mighty-parakeet: rc=1 after 5 s, ended 18:44:18, log none, cmd: --mem 24 --threads 2 --priority die --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/probes -- bash /srv/opentallas-scra | class=SETUP cause=died after 5 s with no log: the command failed at start (rc 1)

