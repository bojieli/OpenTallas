# COORD snapshot 2026-12-14 21:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3a8bf323adc4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 17 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-14 21:42 STATUS
- S81-DEAD-TRIAGE agent ? last post 2026-12-14 21:41 ALARM
- SMELL-WATCH agent ? last post 2026-12-14 21:31 RENDER
- SIGNOFF-TRIAGE-1214-ECO agent ? last post 2026-12-14 21:19 DIED
- VIEW-CANARY agent ? last post 2026-12-14 21:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-14 21:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-14 21:15 STATE
- MERGE-QUEUE agent ? last post 2026-12-14 21:07 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-14 20:52 STATE
- S81-SVC-DSDV-LANE agent ? last post 2026-12-14 20:36 DIED
- S81-COLMERGE agent ? last post 2026-12-14 20:13 DIED
- SIGN-HQ-F060b agent ? last post 2026-12-14 20:04 DIED
- KV-LANE-V4E agent ? last post 2026-12-14 19:44 DIED
- AUTO-CLEAN agent ? last post 2026-12-14 19:39 INFO
- S81-DSDV-PUSH-B agent ? last post 2026-12-14 19:28 STATE
- AUTO-CLOSE agent ? last post 2026-12-14 19:01 RESULT
- FLEET-OPS-R5 agent ? last post 2026-12-14 19:01 FINDING

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-14 21:45 PST)
count_hourly (row 2026-12-14 21:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (95.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (95.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (95.9h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (95.9h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (95.9h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (95.9h) · owner QC-PLAN
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (861.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (95.9h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (95.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (94.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (66h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (26.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1295 commits / missing none
- TOOLS-LAG qwen_kvsys 1839 commits / missing none
- TOOLS-LAG s81 1839 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11458 taps in 131 types, 150 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-14 21:05 | tolera L38.96/112 units0 free277G | loved- L33.89/96 units20 free377G | outgoi L91.08/96 units27 free389G | renewe L42.57/96 units32 free40G | civil- L34.21/96 units12 free402G | mighty L31.42/96 units26 free415G | exact- L22.47/96 units9 free161G | helped L11.31/112 units4 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  368G   77G  83% /
    21:45:18 up 51 days, 17:25, 148 users,  load average: 30.39, 31.69, 35.68

## ot-run status
    ot-run status: localhost admits 284 GB (avail 634, reserve 0, fresh 0, peak 194.5) load 30/112 run 14 threads 124/112 root 83% scratch 274 GB
    epyc7 admits 413 GB (avail 710, reserve 0, fresh 0, peak 386.9) load 22/96 run 21 threads 290/96 root 53% scratch 335 GB
    epyc8 admits 359 GB (avail 517, reserve 0, fresh 0, peak 280.3) load 64/96 run 28 threads 250/96 root 66% scratch 384 GB
    epyc9 admits 623 GB (avail 800, reserve 0, fresh 0, peak 170) load 32/96 run 34 threads 310/96 root 68% scratch 54 GB DRAINING (54 of 90 GB, new job dirs refuse
    epyc10 admits 459 GB (avail 754, reserve 0, fresh 0, peak 93.3) load 41/96 run 11 threads 132/96 root 50% scratch 401 GB
    epyc13 admits 425 GB (avail 645, reserve 0, fresh 0, peak 0) load 28/96 run 26 threads 246/96 root 32% scratch 346 GB
    epyc14 admits 555 GB (avail 900, reserve 0, fresh 0, peak 148) load 21/96 run 8 threads 104/96 root 8% scratch 142 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 163 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 21:44 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 0 GB f

## KIT-WAVE (autopilot log, last 6)
    2026-12-14 21:44:37 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-14 21:44:37 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-14 21:44:42 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 2578 (every 3, rt tools:737ec1): last measurement reused
    2026-12-14 21:45:00 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 16.8s (after 30 launch(es))
    2026-12-14 21:45:01 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-14 21:45:08 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 95.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 95.9 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-14 19:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 19:52 PST: 73 running jobs, PROGRESSING 60, PLATEAU 0, SLOW 7, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 19:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 19:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:00 PST SMELL [SMELL-WATCH -> KV-PV-TRIM; cc COORD] 1 kit-class(es): t2_pv_v5ne stats_before [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-14 20:01 PST SMELL [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2 3_5_place_dp [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/dens_pvso_t2/gen/svc_hi_dsdv_svc_pvso_entry__t2/smell_review/3_5_place_dp-1214-2000PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-c
- 2026-12-14 20:01 PST RENDER [SMELL-WATCH -> KV-LANE; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wo GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-LANE/hubWo_route/work/gen/kv3_hub_Wo/vis_review/grt-1214-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no centra
- 2026-12-14 20:01 PST RENDER [SMELL-WATCH -> S81-SVC-EXEC; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t6 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-SVC-EXEC/lo_rs__t6_td0/gen/svc_lo_dsdv_svc_rs__t6/vis_review/place-gp-1214-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-14 20:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 86 containers {'NO-PROGRESS': 8, 'GRT-LABEL': 2, 'YOUNG': 45, 'NO-DATA': 10, 'KEEP': 7, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2629 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 3491616 s2close.queue [NO-PROG
- 2026-12-14 20:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:04 PST DIED [SIGN-HQ-F060b] ot-run oth-ubuntu-762535-1797305302 on mighty-parakeet: rc=1 after 2184 s, ended 04:04:42, log none, cmd: --mem 96 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060b -- env OT_AUTO_EXPORT=0 python3 /srv/opentallas-scra | class=NO-LOG cause=rc 1 after 2184 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-14 20:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:13 PST DIED [S81-COLMERGE] ot-run oth-ubuntu-2566469-1797299894 on tolerant-swine: rc=1 after 8114 s, ended 20:13:26, log /tmp/armK_otrun_launch.log, cmd: --mem 140 --threads 32 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/seam/armK --disk 30 -- bash /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./out/route.log: [ERROR GRT-0116] Global routing finished with 
- 2026-12-14 20:15 PST SMELL [SMELL-WATCH -> S81-SVC-EXEC; cc COORD] 1 kit-class(es): lo_rs__t6_td0 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/S81-SVC-EXEC/lo_rs__t6_td0/gen/svc_lo_dsdv_svc_rs__t6/smell_review/4_1_cts-1214-2015PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-14 20:16 PST RENDER [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 checkpoint render(s) started: kv3_pv_v5e GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e8/kv3_pv_v5e/work/gen__s2r1/kv3_pv_v5e/vis_review/grt-1214-2015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self
- 2026-12-14 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-14 20:17 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:24 PST DIED [SIGNOFF-TRIAGE-1214-ECO] ot-run oth-ubuntu-222412-1797308674 on loved-redfish: rc=4 after 5 s, ended 04:24:36 env=wave+0, log none, cmd: --mem 64 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t50/attempt_6/gen/ot_s8 | class=NO-PATTERN cause=rc 4 after 5 s, no log; job log tail: ./SIGNOFF-BACKLOG-1214/eco1/plan.log: {"endpoints"
- 2026-12-14 20:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:28 PST DIED [SIGNOFF-TRIAGE-1214-ECO] ot-run oth-ubuntu-312774-1797308923 on loved-redfish: rc=1 after 6 s, ended 04:28:45 env=wave+0, log none, cmd: --mem 64 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t50/attempt_6/gen/ot_s8 | class=SETUP cause=died after 6 s with no log: the command failed at start (rc 1)
- 2026-12-14 20:30 PST DIED [SIGNOFF-TRIAGE-1214-ECO] ot-run oth-ubuntu-347433-1797308998 on loved-redfish: rc=4 after 6 s, ended 04:30:00 env=wave+0, log none, cmd: --mem 64 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t50/attempt_6/gen/ot_s8 | class=NO-PATTERN cause=rc 4 after 6 s, no log
- 2026-12-14 20:30 PST SMELL [SMELL-WATCH -> PLACE-S81-SVC, S81-LANE; cc COORD] 1 kit-class(es): dsdv_slice_kv512_C__t1 3_5_place_dp [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/dsdv_kv512_revive/gen/dsdv_slice_kv512_C__t1/smell_review/3_5_place_dp-1214-2030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix no
- 2026-12-14 20:31 PST RENDER [SMELL-WATCH -> S81-DSDV-PUSH; cc COORD] 2 checkpoint render(s) started: dsdv_slice_c1x_C__t5 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-PUSH/reseat_t5/dsdv_slice_c1x_C__t5/vis_review/place-gp-1214-2030PST | dsdv_slice_c1x_C__t7 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PUSH/reseat_t7/dsdv_slice_c1x_C__t7/vis_review/place-gp-1214-2030PST
- 2026-12-14 20:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:36 PST DIED [S81-SVC-DSDV-LANE] ot-run oth-ubuntu-503282-1797301262 on loved-redfish: rc=2 after 8135 s, ended 04:36:30, log none, cmd: --mem 96 --dir /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/dens_lot3c/gen/svc_lo_dsdv_svc_rs__t3 --hosts epyc7 --priority die -- env O | class=DESIGN-FAIL cause=./run_route.log: Error: resize.tcl, 5 PLACE-HPWL: global placement left at HPWL 8.2565e+07 um = 1.31 
- 2026-12-14 20:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:45 PST RENDER [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/t9row2/dsdv_slice_c1x_C__t9/vis_review/place-gp-1214-2045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-14 20:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, SIGNOFF-TRIAGE-1214-ECO, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: s2eco-ot_s81sl_leaf__t50_holdeco1214_r4 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t50/attempt_6/gen/ot_s81sl_leaf__t50/vis_review/grt-1214-2045PST (floorplan.png, density.png, SMELL.txt with the GRT per-
- 2026-12-14 20:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 85 containers {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 45, 'NO-DATA': 10, 'KEEP': 7, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2629 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 3491616 s2close.queue [NO-PROGR
- 2026-12-14 20:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 20:52 PST: 78 running jobs, PROGRESSING 61, PLATEAU 0, SLOW 11, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 20:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 20:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:00 PST RENDER [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 2 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/dens_rs_t5/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1214-2100PST | svc_hi_dsdv_svc_rs__t6 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/dens_t6_wide/gen/svc_hi_dsdv_svc_rs__t6/
- 2026-12-14 21:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc9: rt/current e8e87d4f960a != hub 3a8bf323adc4 ; intel3: rt/current 4ea91d745ef3 != hub 3a8bf323adc4. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-14 21:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 4ea91d745ef3 != hub e8e87d4f960a
- 2026-12-14 21:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 21:15 PST SMELL [SMELL-WATCH -> PC-REBUILD; cc COORD] 1 kit-class(es): kv3_pc__cl5a95b461 s2close.queue [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc__cl5a95b461__r85c02c25c_rb1/gen__s2r1/kv3_pc__cl5a95b461__r85c02c25c/smell_review/s2close.queue-1214-2115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root
- 2026-12-14 21:16 PST SMELL [SMELL-WATCH -> S81-DSDV-PUSH; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t5 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-PUSH/reseat_t5/dsdv_slice_c1x_C__t5/smell_review/3_5_place_dp-1214-2115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running
- 2026-12-14 21:16 PST RENDER [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 checkpoint render(s) started: kv3_pv_v6ne PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8hub/kv3_pv_v6ne/work/gen__s2r1/kv3_pv_v6ne/vis_review/place-gp-1214-2115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-14 21:16 PST SMELL [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v6ne PLACE-GP: WNS -1222.7 ps, TNS -198275, 283 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8hub/kv3_pv_v6ne/work/gen__s2r1/kv3_pv_v6ne/vis_review/place-gp-1214-2115PST. Early trigger: start the structural fix now; the kit keeps run
- 2026-12-14 21:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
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

