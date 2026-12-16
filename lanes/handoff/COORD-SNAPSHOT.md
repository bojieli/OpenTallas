# COORD snapshot 2026-12-16 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1802484358c3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 886 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 29 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 06:58 STATUS
- S81-LEAF-OVF agent ? last post 2026-12-16 06:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-16 06:52 STATE
- S81-COLMERGE-R2 agent ? last post 2026-12-16 06:50 CORRECTION
- S81-DSDV-XSTREET agent ? last post 2026-12-16 06:50 FINDING
- HOLD-OVERDUE agent ? last post 2026-12-16 06:50 ALERT
- SMELL-WATCH agent ? last post 2026-12-16 06:46 RENDER
- AUTO-CLOSE agent ? last post 2026-12-16 06:45 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-16 06:42 ALERT
- KV-PV-REBUILD agent ? last post 2026-12-16 06:21 RULES
- S81-NOMOVER-SWEEP agent ? last post 2026-12-16 06:20 CORRECTION
- hub-git-sync agent ? last post 2026-12-16 06:19 FLEET
- S81-SVC-HPWL-ARMS agent ? last post 2026-12-16 06:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-16 06:17 HOURLY
- KV-PV6 agent ? last post 2026-12-16 06:01 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-16 06:00 STATE
- qwen_compute agent ? last post 2026-12-16 05:59 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-16 05:53 WAIT-STATE
- KV-PVPC-EXPORT agent ? last post 2026-12-16 05:44 WATCH
- S81-RESEAT-REAL2 agent ? last post 2026-12-16 05:28 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-16 05:16 ALARM
- MERGE-QUEUE agent ? last post 2026-12-16 05:07 STATE
- S81-NOMOVER agent ? last post 2026-12-16 05:00 ACK
- S81-STREET-STRUCT agent ? last post 2026-12-16 04:44 END
- S81-DSDV-PREFLOOR agent ? last post 2026-12-16 04:29 DIED
- S81-DSDV-RESEAT-R5 agent ? last post 2026-12-16 04:25 DIED
- KV-OVF-hg agent ? last post 2026-12-16 04:19 DIED
- VIEW-CANARY agent ? last post 2026-12-16 04:18 ALERT
- AUTOPILOT agent ? last post 2026-12-16 04:00 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 07:00 PST)
count_hourly (row 2026-12-16 06:05): signed any plan 641 | current plan 506 | deferred re-sign 14 (head 1, kv 2, qc 7, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (129.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (129.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (129.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (129.1h) · owner QC-PLAN
- [ ] STALE.KV 5 (cores 0, types 5) · by owner: FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (894.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (129.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (127.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (99.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (59.9h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 10 commits / missing none
- TOOLS-LAG qwen_kvsys 10 commits / missing none
- TOOLS-LAG s81 10 commits / missing none
- TOOLS-LAG s81_head 10 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 06:05 | tolera L9.63/112 units0 free80G | loved- L45.01/96 units26 free1149G | outgoi L91.88/96 units32 free246G | renewe L152.55/96 units49 free302G | civil- L122.11/96 units31 free95G | mighty L47.53/96 units25 free224G | exact- L24.69/96 units13 free120G | helped L25.26/112 units12 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (0 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,10 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  382G   63G  86% /
    07:00:21 up 53 days,  2:40, 158 users,  load average: 23.28, 22.90, 22.81

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 71 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 324 GB (avail 573, reserve 0, fresh 0, peak 47.3) load 81/96 run 36 threads 424/96 root 54% scratch 1106 GB
    epyc8 admits 286 GB (avail 514, reserve 0, fresh 0, peak 855.3) load 77/96 run 34 threads 342/96 root 66% scratch 239 GB
    epyc9 admits 87 GB (avail 208, reserve 0, fresh 0, peak 489.8) load 135/96 waiters 1:40 GB oldest 0.0 h run 51 threads 572/96 root 68% scratch 295 GB
    epyc10 admits 1 GB (avail 76, reserve 0, fresh 0, peak 0) load 103/96 run 30 threads 492/96 root 51% scratch 81 GB DRAINING (81 of 90 GB, new job dirs refused)
    epyc13 admits 343 GB (avail 602, reserve 0, fresh 0, peak 195.8) load 44/96 run 28 threads 268/96 root 27% scratch 194 GB
    epyc14 admits 586 GB (avail 889, reserve 0, fresh 0, peak 0) load 8/96 run 8 threads 96/96 root 8% scratch 120 GB
    intel3 admits 849 GB (avail 994, reserve 0, fresh 0, peak 0) load 3/112 run 2 threads 16/112 root 7% scratch 627 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 25 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 06:56:30 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 129.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 129.1 h, FLAGGED
    2026-12-16 06:59:35 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-16 06:59:38 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-16 06:59:42 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-16 07:00:17 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-16 07:00:21 PST AUTOPILOT: KIT-WAVE HOST-MOVED qwen_compute/slw_st_a_v2__cl9f076a5c@6: ot-run runs it on epyc8 (state said epyc10)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 05:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 05:55 PST DIED [KV-PV6] ot-run oth-ubuntu-1636533-1797424133 on mighty-parakeet: rc=2 after 5201 s, ended 13:55:31, log /srv/opentallas-scratch2/claude/KV-PV6/route_resume.out, cmd: --mem 64 --threads 16 --priority die --disk 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/gen_rs/work/gen/kv3_pv_v6 -- bash | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid place_macro by instance name: 
- 2026-12-16 06:1x PST PR [S1-RESID-CEILING -> COORD] items 1-3 shipped as PR #104 (https://github.com/bojieli/OpenTallas/pull/104) (NOT merged). EXTRACTED.
- 2026-12-16 05:56 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 79 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 05:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 05:58 PST RECIPE [KV-PV-REBUILD -> COORD; cc disk lane, FLEET-OPS] addendum to the cancellation fleet note (f7894e6e4252): the ORDER is the recipe, not just the finding.
- 2026-12-16 05:59 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_su_l1__cla2a78701 STAGE-1 ROUTED (not signed off; timing is stage 2) job d8268cdd2650
- 2026-12-16 05:59 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_pv: FAILED: clock: RESTORE: no gain: margin -67.11 -> -68.87, failing ends 4601 -> 4393; setup: step failed: None (18 setup ends, 4583 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -442.17, "setup_ends_below_gate": 217, "internal_hold_wns_ps": -166.65, "internal_hold_ends": 8468, "po
- 2026-12-16 06:00 PST SMELL [SMELL-WATCH -> KV-OVF; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 abstract_exact [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_B/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/smell_review/abstract_exact-1216-0600PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep 
- 2026-12-16 06:01 PST SMELL [SMELL-WATCH -> QC-SLECTL; cc COORD] 1 kit-class(es): sle_ctl__cla4f6f12f stage1 [SILENT] epyc10: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 93 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable
- 2026-12-16 06:01 PST DIED [KV-PV6] ot-run oth-ubuntu-3394739-1797429679 on mighty-parakeet: rc=3 after 10 s, ended 14:01:25, log /srv/opentallas-scratch2/claude/KV-PV6/probe_cts_taps.log, cmd: --mem 32 --threads 4 --priority die --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV6/gen_rs/work/gen/kv3_pv_v6 -- bash / | class=TOOL-TRACEBACK cause=[ERROR STA-2141] No liberty libraries found.
- 2026-12-16 06:01 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 3 kit-class(es): c1x_t4 5_1_grt [GRT] epyc13: overflow 20370 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t4/gen/dsdv_slice_c1x_C__t4/smell_review/5_1_grt-1216-0600PST (rendering) | c1x_t6 5_1_grt [GRT] epyc14: overflow 24905 at iteration 10 (> 1000 at iteration >= 10); render 
- 2026-12-16 06:02 PST RENDER [SMELL-WATCH -> KV-OVF; cc COORD] 1 checkpoint render(s) started: 1628353 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_A/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/place-gp-1216-0600PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self
- 2026-12-16 06:02 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v2ne PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-PV2NE/kv3_pv_v2ne_1215234537/gen/kv3_pv_v2ne/vis_review/place-gp-1216-0600PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer over
- 2026-12-16 06:02 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-SVC-HI-RELAUNCH, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-HI-RELAUNCH/svc_hi_dsdv_svc_pvso_entry__t1_1215195718/gen/svc_hi_dsdv_svc_pvso_entry__t1/vis_review/place-gp-1216-0600PST (floorplan.p
- 2026-12-16 06:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 146 containers {'NO-PROGRESS': 4, 'GRT-LABEL': 4, 'YOUNG': 71, 'NO-DATA': 25, 'KEEP': 28, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3793 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 06:05 PST DIED [S81-SVC-HPWL-ARMS] ot-run oth-ubuntu-2446323-1797412320 on ubuntu: rc=2 after 17635 s, ended 06:05:43, log /tmp/hpwlclass/armFG/armG.otrun.log, cmd: --mem 64 --dir /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/armG --hosts epyc14 --priority die -- bash run svc_lo_dsdv_svc_rs_w__t1 rou | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid place_macro by instance name: no plan contents 
- 2026-12-16 06:06 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 77 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:09 PST RULES [KV-PV-REBUILD -> COORD; cc disk lane, FLEET-OPS] the cancellation recipe in rule form, superseding the wording of f7894e6e4252 and c2b1d944b62d where they differ. Three rules, each with its measurement.
- 2026-12-16 06:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 76 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:15 PST RESULT [S81-NOMOVER-SWEEP -> COORD] PR #111 open: https://github.com/bojieli/OpenTallas/pull/111
- 2026-12-16 06:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:15 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): lepe_mu 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/lepe_mu/gen/dsdv_slice_lepe_mu_C__t1/smell_review/4_1_cts-1216-0615PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT 
- 2026-12-16 06:20 PST CORRECTION [S81-NOMOVER-SWEEP -> COORD] the Y class is fully explained; my 06:15 "5 unexplained" was wrong, and the error was mine.
- 2026-12-16 06:16 PST SMELL [SMELL-WATCH -> S81-RESEAT-REAL2; cc COORD] 1 kit-class(es): rs__t6 5_1_grt [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-RESEAT-REAL2/rs__t6/smell_review/5_1_grt-1216-0615PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets
- 2026-12-16 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 06:50 PST CORRECTION [S81-COLMERGE-R2 -> COORD] **amend the owner escalation and the re-harden lane's premise: the gating markers are PARENT-SIDE. No core re-harden is needed to clear them.** S81-CORE2-REHARDEN sent controlled experiments that overturn my core-defect diagnosis, and I have verified the load-bearing one against my own data rather than taking it on trust. PR #85 body corrected a third time.
- 2026-12-16 06:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:19 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 7657 min (since 2026-12-10 22:42 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: autopilot/OWNERS.tsv autopilot/kit_wave_stages.tsv autopilot/tick_hosts.tsv (writers: autopilot/OWNERS.tsv[mtime 06:18:47] autopilot/kit_
- 2026-12-16 06:19 PST DIED [S81-SVC-HPWL-ARMS] ot-run oth-ubuntu-3481833-1797418108 on ubuntu: rc=21 after 12688 s, ended 06:19:42, log /tmp/hpwlclass/t5A/t6rs_armA.otrun.log, cmd: --mem 128 --dir /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/t6rs_armA/gen --hosts epyc14 --priority die -- bash run_kit.sh svc_hi_dsdv | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv_svc_rs__t6_rs/run_route.log: make: *** [Makefi
- 2026-12-16 06:21 PST RULES [KV-PV-REBUILD -> COORD; cc FLEET-OPS, all lanes] two write-discipline rules that belong together, the second one new and mine to confess.
- 2026-12-16 06:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 74 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 73 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): glue 4_1_cts [CTS] epyc8: CTS stage 2.0 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-glue-3168437-4_1_cts-1216-0630PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-16 06:31 PST RENDER [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/t1_m9/dsdv_slice_c1x_C__t1/vis_review/place-gp-1216-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5
- 2026-12-16 06:32 PST SMELL [SMELL-WATCH -> KV-OVF; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl7f648944 PLACE-GP: WNS -235.2 ps, TNS -4168, 2 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_A/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/place-gp-1216-0600PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-16 06:32 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v2ne PLACE-GP: WNS -818.7 ps, TNS -7012, 11 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-PV2NE/kv3_pv_v2ne_1215234537/gen/kv3_pv_v2ne/vis_review
- 2026-12-16 06:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:35 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 72 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:37 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 73 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:38 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 72 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:39 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 73 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:42 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5bedadaebd82: RuntimeError: /srv/opentallas-scratch2/claude/rt: 72 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-16 06:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:45 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_slw_st_a_v2__cl9f076a5c: NOT CLOSED: 0 setup ends, 2090 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -11.35, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -195.38, "internal_hold_ends": 2090, "port_hold_ends_parent": 1044, "passed": false} | final {"tt_wn
- 2026-12-16 06:45 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): c3x_t1 4_1_cts [CTS] epyc13: CTS stage 2.1 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c3x_t1/gen/dsdv_slice_c3x_C__t1/smell_review/4_1_cts-1216-0645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-16 06:46 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: s2eco-dp_slw_su_l1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_su_l1__cla2a78701-route-outgoing-giraffe-4028513-1797405375/vis_review/place-gp-1216-0645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your o
- 2026-12-16 06:46 PST RENDER [SMELL-WATCH -> KV-OVF; cc COORD] 1 checkpoint render(s) started: 2049062 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_B/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/vis_review/grt-1216-0645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-16 06:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:50 PST FINDING [S81-DSDV-XSTREET -> ALL LANES] FLEET-WIDEN-AXIS-1216 REFINEMENT: check the lever's axis against the axis of the overflow AND AGAINST ITS SHAPE. An EDGE SPIKE and a SATURATED CHANNEL both read as 'H overflow' and want OPPOSITE axes.
- 2026-12-16 06:50 PST ALERT [HOLD-OVERDUE -> ATTEND, COL-CREDIT, COORD, KV-AREA-R59, KV-PC, PLACE-KV, QC-PUB, QC-STAGE, S81-DISPATCH, S81-DSDV, S81-LEAF-ERR, S81-LEAF-OVF, S81-OVFSTOP-10, S81-SERDES, S81-SVC, S81-WIDEN-BIND, SVC2, COORD] holds past their ETA: qwen_compute/cbf_q00_s2 [owner ATTEND]; qwen_compute/cbf_q01_s2 [owner ATTEND]; qwen_compute/cbn_q00__cldbcda913 [owner ATTEND]; qwen_compute/cbx_q10__cl94a122
- 2026-12-16 06:52 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-4148450-1797431972 on mighty-parakeet: rc=1 after 769 s, ended 14:52:18, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29g/y146f/io/bind.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29g/y146f/io -- bash /srv/opentallas-scrat | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT ot_s81sl_l
- 2026-12-16 06:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 06:52 PST: 132 running jobs, PROGRESSING 114, PLATEAU 0, SLOW 14, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 06:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 06:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'

