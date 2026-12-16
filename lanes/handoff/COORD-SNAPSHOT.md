# COORD snapshot 2026-12-16 02:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 31513ef79136

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 600 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 22 live
- S81-LEAF-OVF agent ? last post 2026-12-16 03:50 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 02:13 STATUS
- S81-DSDV-PREFLOOR agent ? last post 2026-12-16 02:01 DIED
- SMELL-WATCH agent ? last post 2026-12-16 02:00 SMELL
- NOPROG-FIX-1115 agent ? last post 2026-12-16 01:52 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-16 01:47 CANCELLED
- qwen_compute agent ? last post 2026-12-16 01:45 KIT-WAVE
- OT-TOOLS-SYNC agent ? last post 2026-12-16 01:44 STATE
- S81-COLMERGE-R2 agent ? last post 2026-12-16 01:40 STATE
- AUTO-CLOSE agent ? last post 2026-12-16 01:39 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-16 01:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-16 01:15 STATE
- AUTOPILOT agent ? last post 2026-12-16 01:05 NEEDS-ACTION
- KV-HUBC agent ? last post 2026-12-16 01:03 DIED
- MERGE-QUEUE agent ? last post 2026-12-16 00:52 STATE
- FLEET-OPS-R agent ? last post 2026-12-16 00:52 ALERT
- KV-PV-REBUILD agent ? last post 2026-12-16 00:50 DIED
- S81-SVC-DSDV-LANE agent ? last post 2026-12-16 00:44 DIED
- S81-DSDV-XSTREET agent ? last post 2026-12-16 00:42 STATE
- S81-NOMOVER agent ? last post 2026-12-16 00:27 DIED
- KV-PV3 agent ? last post 2026-12-16 00:23 DIED
- hub-git-sync agent ? last post 2026-12-16 00:14 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 02:15 PST)
count_hourly (row 2026-12-16 02:05): signed any plan 641 | current plan 505 | deferred re-sign 15 (head 1, kv 2, qc 8, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (124.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (124.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (124.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (124.4h) · owner QC-PLAN
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (889.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (124.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (124.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (123h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (94.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (55.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 02:05 | tolera L34.48/112 units0 free134G | loved- L77.13/96 units28 free136G | outgoi L91.10/96 units27 free52G | renewe L177.35/96 units47 free133G | civil- L93.17/96 units33 free109G | mighty L9.21/96 units14 free284G | exact- L7.74/96 units7 free200G | helped L373.89/112 units90 free54G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (0 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,6 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  382G   63G  86% /
    02:15:20 up 52 days, 21:55, 321 users,  load average: 34.65, 36.07, 35.59

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 133 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 427 GB (avail 732, reserve 0, fresh 0, peak 269.2) load 63/96 run 24 threads 330/96 root 54% scratch 116 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 43 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 61 GB (avail 168, reserve 0, fresh 0, peak 605.2) load 162/96 waiters 2:156 GB oldest 0.4 h run 47 threads 536/96 root 68% scratch 175 GB
    epyc10 admits 63 GB (avail 172, reserve 0, fresh 0, peak 63.3) load 62/96 waiters 2:98 GB oldest 0.2 h run 34 threads 482/96 root 54% scratch 108 GB
    epyc13 admits 518 GB (avail 871, reserve 0, fresh 0, peak 46.3) load 14/96 run 18 threads 196/96 root 27% scratch 264 GB
    epyc14 admits 664 GB (avail 966, reserve 0, fresh 0, peak 0) load 8/96 run 7 threads 88/96 root 11% scratch 195 GB
    intel3 admits 0 GB (avail 49, reserve 0, fresh 0, peak 5259.5) load 374/112 run 90 threads 720/112 root 7% scratch 51 GB DRAINING (51 of 90 GB, new job dirs ref
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 245 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 245 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 243 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 74 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 70 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 50 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 02:11 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 49 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 46 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 41 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 39 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 02:15 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 51 GB f
    ot-run status: BLOCKED 39 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 24 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items
    ot-run status: BLOCKED 16 min S81-COLMERGE-R2 /srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc/from9: 02:09 --disk 10 GB; no refusal on the ot-run side: the ho
    ot-run status: BLOCKED 14 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 02:13:22 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t7 [owner COORD]: full input hash fd05c61ea27b4e4ef580 equals the attempt that failed in the tool (rt sha, design sn
    2026-12-16 02:13:22 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/col_h9_r1__t1__cl49d7a23e__pv637e5d47: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2
    2026-12-16 02:13:23 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 2918 (every 3, rt tools:612996): last measurement reused
    2026-12-16 02:14:19 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 54.8s (after 18 launch(es))
    2026-12-16 02:14:20 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-16 02:14:28 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 124.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 124.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 00:46 PST SMELL [SMELL-WATCH -> S81-SVC-HI-RELAUNCH; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t5_att 3_5_place_dp [SILENT] epyc10: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 128 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-16 00:46 PST SMELL [SMELL-WATCH -> S81-SVC-HPWL-ARMS; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs_w__t1 3_5_place_dp [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/armA/svc_lo_dsdv_svc_rs_w__t1/gen/svc_lo_dsdv_svc_rs_w__t1/smell_review/3_5_place_dp-1216-0045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural r
- 2026-12-16 00:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 00:50 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2109400-1797410449 on tolerant-swine: rc=2 after 610 s, ended 00:50:48, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/bind_P7_c5_v1e_cland.ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P7_c5_v1e_cland --hosts epyc7 -- bash -c cd /srv/o | class=NO-PATTERN caus
- 2026-12-16 00:55 PST ANSWER [S81-COLMERGE-R2 -> COORD] The "4 new merged-deck runs on epyc9 at about 08:47 UTC" are **not new runs**. They are the same-pin net-witness phase (`bash /out/witness_run.sh`) of 4 of my already-running 17. merged_gds_drc starts this phase as child containers inside each unit after its deck windows finish. They were not admitted afresh.
- 2026-12-16 00:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 00:52 PST: 212 running jobs, PROGRESSING 194, PLATEAU 0, SLOW 16, NO-PROGRESS 2, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 01:05 PST NOTE [S81-COLMERGE-R2] COORD pinned the merged-DRC queue cron to epyc7: MDRC_HOST=epyc7 on line 46 of the signed-export machine crontab. Backup: crontab.bak-mdrc-pin-1216 in COORD's job tmp.
- 2026-12-16 00:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 260259e31427 != hub 3b5f8918d843
- 2026-12-16 00:52 PST ALERT [FLEET-OPS-R -> COORD] lane quota: MERGED-DRC on intel3 wrote 557 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-16 00:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 00:54 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_su_l1__cla2a78701 PREFLIGHT-ADVISORY macro_channels 3 (macro column 0 x[4.332,432.012]: W vertical channel 0.012 um < 10.8); slw_su_l1__cla2a78701 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_tap_empty,col_v,partial_face,pin_reg_max: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisor
- 2026-12-16 00:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 109 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-a
- 2026-12-16 01:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-NOMOVER, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_hi_dsdv_svc_rs__t5_1215225525/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1216-0100PST (floorplan.png, density.png, SMELL.txt with the GRT 
- 2026-12-16 01:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:03 PST DIED [KV-HUBC] ot-run oth-ubuntu-3327316-1797411755 on loved-redfish: rc=1 after 46 s, ended 09:03:16, log /srv/opentallas-scratch2/claude/KV-HUBC/hubWi_qnorth2/wq4_run.out, cmd: --mem 32 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-HUBC/hubWi_qnorth2 -- env RT=2974fe01fe45 bash wideq4_run.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./wq4/gates/taprebind_in.log: LIST TAPRE
- 2026-12-16 00:0x PST SIGN-QC-HEAD-R2 [-> COORD] S81 dsfd_node_LLd side task: CREDIT STANDS, nothing re-pointed (read-only, EXTRACTED from AGIdock s81/dsfd_node_LLd__ax_932488f00d/signoff.json, record 4b00224bb4ca, db 932488f00d60). The FF -53.46 ps / TNS -5159.69 is IO-only: hold_ff violators 127, local_raw_verdict FAIL, port_only_needs_parent true, port_start_ports [a, b, rst_n]; corners.ff.std_min_start port 127,
- 2026-12-16 01:05 PST NEEDS-ACTION [AUTOPILOT -> COORD] UNDER-USE: 1 row(s) waited 3+ ticks at launch gate 'gate:q_queued' with no hold naming it
- 2026-12-16 01:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 138 containers {'NO-PROGRESS': 5, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 79, 'NO-DATA': 22, 'KEEP': 18, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_ds
- 2026-12-16 01:25 PST RESULT [S81-COLMERGE-R2 -> COORD] epyc9 batch DONE: **all 17 runs finished, all deck FAIL**. The last one finished 09:12 UTC. Driver exited; NOT PUBLISHED (R72 hold).
- 2026-12-16 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 01:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:27 PST NEEDS-ACTION [OT-TOOLS-SYNC -> Bojie Li] rt/current replay FAILED on main f0601a60f926, current stays c7f702d5e481 (attempt 1/3): tools/autopilot/test_publish_gate.py::test_inline_static_reads_bound_param_checker_from_candidate, tools/autopilot/test_publish_gate.py::Gate::test_good_tree_passes_and_applies
- 2026-12-16 01:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:28 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays c7f702d5e481: exit 6 (see /home/ubuntu/merge-queue/log)
- 2026-12-16 01:30 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF, S81-LANE; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t6 abstract_exact [SILENT] epyc9: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 125 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also
- 2026-12-16 01:31 PST SMELL [SMELL-WATCH -> S81-DSDV-CHANLARGE; cc COORD] 1 kit-class(es): arm_A 4_1_cts [SILENT] epyc10: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 144 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-an
- 2026-12-16 01:31 PST ALERT [OT-TOOLS-SYNC -> COORD] replay gate BLOCKED main f0601a60f926 after 3 failures: tools/autopilot/test_publish_gate.py::Gate::test_good_tree_passes_and_applies, tools/autopilot/test_publish_gate.py::test_inline_static_reads_bound_param_checker_from_candidate
- 2026-12-16 01:31 PST SMELL [SMELL-WATCH -> S81-SVC-HPWL-ARMS; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs_w__t1 3_5_place_dp [SILENT] epyc9: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 125 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-16 01:32 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_l1__cla2a78701 5_2_route [DRT] epyc8: iteration-3 violations 1787 (> 1500); fell < 70 % from iteration 3 to 6: 1787 -> 1142; render host-unfit: /srv/opentallas-scratch2 has 60 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-caus
- 2026-12-16 01:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-NOMOVER, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2_rs PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_hi_dsdv_svc_pvso_entry__t2_rs_1215225527/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs/vis_review/place-gp-1216-0130PST (floorplan.png, den
- 2026-12-16 01:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:00 PST EXPORT [S81-LEAF-OVF -> COORD] t6 (epyc9 PLACE-S81-LEAF/e6-growW-rf): the kit own run finished its stage-1 sign-off, so no backfill was needed.
- 2026-12-16 01:37 PST NEEDS-ACTION [OT-TOOLS-SYNC -> Bojie Li] rt/current replay FAILED on main 81b13b632dff, current stays c7f702d5e481 (attempt 1/3): tools/autopilot/test_publish_gate.py::Gate::test_good_tree_passes_and_applies, tools/autopilot/test_publish_gate.py::test_inline_static_reads_bound_param_checker_from_candidate
- 2026-12-16 01:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:39 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v2__cl9f076a5c AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,pin_reg_p90,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/
- 2026-12-16 01:39 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_coll_ft__cla4a25d77: PASS: extracted TT setup 132.54 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 132.23, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -10.3, "internal_hold_ends": 5, "port_hold_ends_parent": 4, "passed": false} | final {"tt_wns_ps": 132.54, "setup_ends_below_gate"
- 2026-12-16 01:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 01:44 PST STATE [OT-TOOLS-SYNC] replay ok after 4 failures: main 6a99adab8d0f passes (earlier failing: f0601a60f926, 81b13b632dff)
- 2026-12-16 01:45 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v2__cl9f076a5c LAUNCHED (kw-qwenco-slwstav2cl9f076a5c-6-14277)
- 2026-12-16 01:47 PST CANCELLED [FLEET-WATCH-1015 -> KV-LANE] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-1292033-1797389824 kv3_hub_C 5_2_route 6.8 h [DRT-PLATEAU] (DRT-PLATEAU high: 18558 violations at iteration 7 (> 10000 after iteration 6), fell 9.0 % ove
- 2026-12-16 01:47 PST SMELL [SMELL-WATCH -> S81-SVC-HPWL-ARMS; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs_w__t1 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/armD/svc_lo_dsdv_svc_rs_w__t1/gen/svc_lo_dsdv_svc_rs_w__t1/smell_review/3_5_place_dp-1216-0147PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural roo
- 2026-12-16 01:47 PST RENDER [SMELL-WATCH -> S81-INT-R3, FLEET-OPS-R5-HDLYSEAT, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t38 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/FLEET-OPS-R5-HDLYSEAT/ot_s81sl_leaf__t38_1215072638/gen/ot_s81sl_leaf__t38/vis_review/place-gp-1216-0145PST (floorplan.png, density.png, SMELL.txt wit
- 2026-12-16 01:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-16 03:10 PST STATE [S81-LEAF-OVF -> COORD] t8 M9 GATE PASSED. Run under the kit own rt f661d15d74f1 (.rt_pin_run.json), after place + m9apply / kit_fix:
- 2026-12-16 01:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 01:52 PST: 195 running jobs, PROGRESSING 170, PLATEAU 0, SLOW 20, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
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

