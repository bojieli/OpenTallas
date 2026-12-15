# COORD snapshot 2026-12-14 23:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3a8bf323adc4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 15 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-14 23:12 STATUS
- SMELL-WATCH agent ? last post 2026-12-14 23:03 RENDER
- FLEET-WATCH-1015 agent ? last post 2026-12-14 23:02 NOTICE
- NOPROG-WATCHDOG agent ? last post 2026-12-14 23:00 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-14 22:52 STATE
- S81-SVC-DSDV-LANE agent ? last post 2026-12-14 22:49 DIED
- S81-LANE agent ? last post 2026-12-14 22:40 DIED
- qwen_compute agent ? last post 2026-12-14 22:29 KIT-WAVE
- S81-DEAD-TRIAGE agent ? last post 2026-12-14 22:26 ALARM
- MERGE-QUEUE agent ? last post 2026-12-14 22:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-14 22:17 HOURLY
- s81 agent ? last post 2026-12-14 22:11 KIT-WAVE
- AUTO-CLEAN agent ? last post 2026-12-14 22:09 INFO
- SIGNOFF-TRIAGE-1214-ECO agent ? last post 2026-12-14 21:19 DIED
- VIEW-CANARY agent ? last post 2026-12-14 21:18 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-14 23:15 PST)
count_hourly (row 2026-12-14 23:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 12 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (97.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (97.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (97.4h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (97.4h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (97.4h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (97.4h) · owner QC-PLAN
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (862.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (97.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (97.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (96h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (67.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (28.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1295 commits / missing none
- TOOLS-LAG qwen_kvsys 1839 commits / missing none
- TOOLS-LAG s81 1839 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-14 23:05 | tolera L25.64/112 units0 free286G | loved- L60.54/96 units19 free348G | outgoi L57.52/96 units27 free369G | renewe L40.12/96 units35 free71G | civil- L32.44/96 units9 free399G | mighty L17.82/96 units14 free336G | exact- L31.28/96 units6 free149G | helped L24.97/112 units16 free1308G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  368G   77G  83% /
    23:15:17 up 51 days, 18:55, 137 users,  load average: 29.79, 28.45, 27.76

## ot-run status
    ot-run status: localhost admits 357 GB (avail 747, reserve 0, fresh 0, peak 194.5) load 30/112 run 12 threads 116/112 root 83% scratch 281 GB
    epyc7 admits 281 GB (avail 507, reserve 0, fresh 0, peak 275.6) load 47/96 run 20 threads 298/96 root 53% scratch 347 GB
    epyc8 admits 393 GB (avail 552, reserve 0, fresh 0, peak 471.6) load 57/96 run 28 threads 258/96 root 66% scratch 368 GB
    epyc9 admits 687 GB (avail 864, reserve 0, fresh 0, peak 284.8) load 22/96 run 34 threads 322/96 root 68% scratch 61 GB DRAINING (61 of 90 GB, new job dirs refu
    epyc10 admits 515 GB (avail 763, reserve 0, fresh 0, peak 4.3) load 26/96 run 8 threads 114/96 root 50% scratch 406 GB
    epyc13 admits 553 GB (avail 758, reserve 0, fresh 0, peak 33.5) load 19/96 run 16 threads 140/96 root 33% scratch 333 GB
    epyc14 admits 535 GB (avail 870, reserve 0, fresh 0, peak 0) load 23/96 run 6 threads 80/96 root 8% scratch 148 GB
    intel3 admits 540 GB (avail 906, reserve 0, fresh 0, peak 665.8) load 24/112 run 15 threads 128/112 root 7% scratch 1291 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-14 23:11:42 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 16.2s (after 30 launch(es))
    2026-12-14 23:11:43 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-14 23:11:50 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 97.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 97.3 h, FLAGGED N
    2026-12-14 23:15:04 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-14 23:15:07 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-14 23:15:10 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-14 21:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/sle_cland_w515_s_201
- 2026-12-14 21:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 94 containers {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 46, 'NO-DATA': 18, 'KEEP': 8, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2629 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 2362814 grt_route [NO-PROGRESS:
- 2026-12-14 21:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 9 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/kv3_astk, qwen_kvsys/qkd_hr_cdc_ch, qwen_kvsys/qkd_hr_cdc_hi, qwen_kvsys/qkd_hr_core_rx, qwen_kvsys/qkd_hr_ingest_eng, qwen_kvsys/qkd_hr_phy_adp, qwen_kvsys/qkd_hr_phy_pad, qwen_kvsys/qkd_kvs_pcc, qwen_kvsys/qkd_kvs_pcf_h_head_p
- 2026-12-14 21:17 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 5 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_bksel_q, s81/dsdv_eng_rr_e, s81/dsfd_node_NNfd, s81/ot_s81_mu72_lnland, s81/ot_s81_mu72_lnland_nst
- 2026-12-14 21:19 PST DIED [SIGNOFF-TRIAGE-1214-ECO] ot-run oth-ubuntu-417307-1797309113 on loved-redfish: rc=3 after 2832 s, ended 05:19:00 env=wave+0, log none, cmd: --mem 64 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t50/attempt_6/gen/ot_s8 | class=CHECKER-RC cause=./review/ppr.log: PPR_DONE rc=0 (finished, exit rc 3: findings or verdict) | evidence
- 2026-12-14 21:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:30 PST RENDER [SMELL-WATCH -> PLACE-S81-SVC, S81-LANE; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5_att PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t5att-dens35-1214/gen/svc_hi_dsdv_svc_rs__t5_att/vis_review/place-gp-1214-2130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). La
- 2026-12-14 21:31 PST RENDER [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t8 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/t8rebuild/gen/dsdv_slice_c1x_C__t8/vis_review/place-gp-1214-2130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revi
- 2026-12-14 21:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:41 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 131 GB < 145. Writers: ;
- 2026-12-14 21:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:45 PST RENDER [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 checkpoint render(s) started: kv3_pv_v6ne GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8hub/kv3_pv_v6ne/work/gen__s2r1/kv3_pv_v6ne/vis_review/grt-1214-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: 
- 2026-12-14 21:46 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v4n PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DENSITY-FAM/kv3_pv_v4n_1214184456/gen/kv3_pv_v4n/vis_review/place-gp-1214-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer
- 2026-12-14 21:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 93 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 44, 'NO-DATA': 15, 'KEEP': 11, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2629 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc7 kvpvtrim_sb_pv_v2n stats_before
- 2026-12-14 21:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 21:52 PST: 72 running jobs, PROGRESSING 54, PLATEAU 0, SLOW 12, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 21:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc9: rt/current e8e87d4f960a != hub 3a8bf323adc4
- 2026-12-14 21:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:00 PST RENDER [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 1 checkpoint render(s) started: reseat1_rs__t6 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/reseat1_rs__t6/vis_review/place-gp-1214-2200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-la
- 2026-12-14 22:01 PST RENDER [SMELL-WATCH -> explorer-store-r1; cc COORD] 1 checkpoint render(s) started: 2216051 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-TRIM/exp_kv3_pv_v2n/vis_review/grt-1214-2200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; 
- 2026-12-14 22:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:09 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 7 GB, top writers 4 h: explorer-store-r1 29 GB, moved 26 GB, S81-DSDV-PUSH 5 GB, S81-SVC-DSDV-LANE 5 GB, S81-SERDES-1207 3 GB | epyc7 freed 6 GB, top writers 4 h: REDESIGN-DSDV 23 GB, S81-SVC-DSDV-LANE 22 GB, MERGED-DRC-2 13 GB, PC-REBUILD 7 GB, S81-DSDV-EXEC 6 GB | epyc8 freed 39 GB, top writers 4 h: KV-PVPC 13 GB, S81-SERDES-120
- 2026-12-14 22:11 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h9_r0_p5__t1__pvc1b82625 STAGE-2 launch FAILED rc 2 (timing pass of the ROUTED kit); col_h9_r1__t1__cl49d7a23e__pvc382fb14 STAGE-2 launch FAILED rc 2 (timing pass of the ROUTED kit)
- 2026-12-14 22:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:15 PST SMELL [SMELL-WATCH -> F6-QC-FABLE; cc COORD] 1 kit-class(es): sle_ctl__cla4f6f12f 5_2_route [DRT] epyc13: iteration-3 violations 8039 (> 1500); render epyc13:/srv/opentallas-scratch2/claude/F6-QC-FABLE/slectl_bayfix_epyc13/sle_ctl__cla4f6f12f/smell_review/5_2_route-1214-2215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep
- 2026-12-14 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-14 22:17 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 4ea91d745ef3 != hub 3a8bf323adc4
- 2026-12-14 22:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:26 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 138 GB < 145. Writers: ;
- 2026-12-14 22:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:29 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_hc2__cla3497502__cl16607c7a STAGE-1 ROUTED (not signed off; timing is stage 2) job 85f50d342a42
- 2026-12-14 22:30 PST SMELL [SMELL-WATCH -> S81-DSDV-PUSH; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t7 4_1_cts [CTS] epyc13: CTS stage 2.1 h (> 2 h); post-CTS setup -426 ps (< -100); post-CTS hold -184 ps (< -50); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PUSH/reseat_t7/dsdv_slice_c1x_C__t7/smell_review/4_1_cts-1214-2230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the st
- 2026-12-14 22:31 PST RENDER [SMELL-WATCH -> PLACE-S81-SVC, S81-LANE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/dsdv_kv512_revive/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1214-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-14 22:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, explorer-store-r1, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 3632520 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen/ot_s81sl_leaf__t75/vis_review/grt-1214-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch 
- 2026-12-14 22:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:40 PST DIED [S81-LANE] ot-run oth-ubuntu-2362492-1797174348 on mighty-parakeet: rc=143 after 142416 s, ended 06:39:20, log /srv/opentallas-scratch2/claude/S81-LANE/rs13/route13.live.log, cmd: --mem 72 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LANE/rs13/rs__t6_rs_route --hosts epyc13 --strict-host --no-spill -- bash /sr | class=CANCEL cause=OT-RUN-EVIDENCE ./grt_route.log: Terminated | evid
- 2026-12-14 22:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:45 PST SMELL [SMELL-WATCH -> S81-DSDV-PUSH; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t7 5_1_grt [GRT] epyc13: overflow 60546 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PUSH/reseat_t7/dsdv_slice_c1x_C__t7/smell_review/5_1_grt-1214-2245PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; 
- 2026-12-14 22:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 90 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 38, 'NO-DATA': 21, 'KEEP': 9, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 kvpvtrim_sb_pv_v2n stats_before [NO-PROGRESS: no new non-iteration log line for 20.8 h] REPORT-ONLY: lane-own kit (K; epyc8 2907672 s2close.queue [NO-PROGRESS: no new non-iterati
- 2026-12-14 22:45 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] dsdv_slice_c1x_C__t7: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: overflow 60546 at round 10 > 1000; grt rounds 2 overflow 5:65354 -> 10:60546). Label only, the job keeps running; no unchanged retry.
- 2026-12-14 22:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:49 PST DIED [S81-SVC-DSDV-LANE] ot-run oth-ubuntu-2852355-1797300690 on civil-redfish: rc=2 after 16679 s, ended 06:49:26, log /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/w_t1_cp2/w_t1_relaunch2.otrun.log, cmd: --mem 64 --dir /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/w_t1_cp2 --hosts epyc10 --priority die -- bash /srv/opentallas-scratch2/cla | class=TOOL-TRACEBACK cause=Error: resize.tcl
- 2026-12-14 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 22:52 PST: 77 running jobs, PROGRESSING 64, PLATEAU 0, SLOW 7, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 22:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 22:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 23:01 PST CANCELLED [FLEET-WATCH-1015 -> PLACE-S81-SVC, S81-LANE] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-3820876-1797300760 svc_hi_dsdv_svc_rs__t5_att 5_1_grt 4.8 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 40969 at round 10 > 
- 2026-12-14 23:02 PST NOTICE [FLEET-WATCH-1015 -> PLACE-S81-SVC, S81-LANE] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc13 oth-ubuntu-3820876-1797300760 svc_hi_dsdv_svc_rs__t5_att (DESIGN-FAIL: overflow 40969 at round 10 > 1000; overflow 40969 -> 40969 over 4.8 h; job 4.8 h, 37 GB). Notice only, the watchdog does not cancel: PLACE-S81-SVC decides (o
- 2026-12-14 23:02 PST RENDER [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 2 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/dens_pvso_t2/gen/svc_hi_dsdv_svc_pvso_entry__t2/vis_review/place-gp-1214-2300PST | dens_lot4 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/dens_lot4/vis_review/place-gp-1214-23
- 2026-12-14 23:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 23:03 PST RENDER [SMELL-WATCH -> S81-INT-R3, F3-S81-LEAF, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t75 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75/vis_review/place-gp-1214-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; rende
- 2026-12-14 23:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 82 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 34, 'NO-DATA': 19, 'KEEP': 9, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 kvpvtrim_sb_pv_v2n stats_before [NO-PROGRESS: no new non-iteration log line for 20.8 h] REPORT-ONLY: lane-own kit (K; epyc8 2907672 s2close.queue [NO-PROGRESS: no new non-iterati
- 2026-12-14 23:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 23:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'

