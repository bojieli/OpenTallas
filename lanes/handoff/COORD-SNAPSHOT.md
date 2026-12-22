# COORD snapshot 2026-12-22 12:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 2b16f2b158e0

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- M11-SVC-HI agent ? last post 2026-12-22 11:59 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 11:59 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 11:59 DIED
- PIN-GAP agent ? last post 2026-12-22 11:59 DIED
- SIGN-HEAD agent ? last post 2026-12-22 11:58 DIED
- QC-REBUILD agent ? last post 2026-12-22 11:58 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 11:57 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 11:57 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 11:57 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-22 11:57 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 11:56 RESULT
- QC-DRC-CLASS agent ? last post 2026-12-22 11:56 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 11:53 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 11:53 STATE
- QC-RESET-PINS agent ? last post 2026-12-22 11:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 11:52 STATE
- DIE-KV agent ? last post 2026-12-22 11:52 DIED
- FLEET-FIX agent ? last post 2026-12-22 11:49 KEEP-SWEEP
- S81-START-PROVIDER agent ? last post 2026-12-22 11:47 DIED
- SMELL-WATCH agent ? last post 2026-12-22 11:46 RENDER
- SIGN-S81-1222 agent ? last post 2026-12-22 11:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 11:43 STATUS
- S81-DSDV-DEAD agent ? last post 2026-12-22 11:39 DIED
- AUTO-CLEAN agent ? last post 2026-12-22 11:39 INFO
- SIGN-S81 agent ? last post 2026-12-22 11:35 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 11:18 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-22 11:15 STATE
- HEAD-LEP0N agent ? last post 2026-12-22 11:14 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 11:13 DIED
- DIE-QC2 agent ? last post 2026-12-22 11:11 DIED
- QC-START agent ? last post 2026-12-22 11:11 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 11:06 ALERT
- DIE-HEAD agent ? last post 2026-12-22 11:06 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 11:04 DIED
- PR-REVIEW-3 agent ? last post 2026-12-22 11:02 FOLLOW-UPS
- PHY-BRIDGE agent ? last post 2026-12-22 10:54 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 10:15 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-22 10:15 ALARM
- HEAD-START-SOLVE agent ? last post 2026-12-22 10:07 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 09:57 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED
- EPYC7-TREE agent ? last post 2026-12-22 09:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 12:00 PST)
count_hourly (row 2026-12-22 11:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: other flow error 14 (cbn_q00__cldbcda913, +13) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 54 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (278.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (278.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (278.1h) · owner S81-INT-R3
- [ ] STALE.KV 49 (cores 0, types 49) · by owner: OPUS-FIX-KV-PV-R7 16, OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 12, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, unowned 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1043.6h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (276.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (248.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (208.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2465 commits / missing none
- TOOLS-LAG qwen_kvsys 8 commits / missing none
- TOOLS-LAG s81 3009 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 11:05 | tolera L17.26/112 units0 free280G | loved- L163.84/96 units39 free1043G | outgoi L84.01/96 units19 free49G | renewe L151.06/96 units57 free106G | civil- L122.10/96 units28 free119G | mighty L165.39/96 units41 free356G | exact- L150.42/96 units32 free60G | helped L158.42/112 units33 free229G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    12:00:26 up 59 days,  7:40, 226 users,  load average: 13.14, 13.61, 13.73

## ot-run status
    ot-run status: localhost admits 818 GB (avail 947, reserve 0, fresh 0, peak 0) load 13/112 run 3 threads 19/112 root 80% scratch 271 GB
    epyc7 admits 150 GB (avail 266, reserve 0, fresh 0, peak 602.5) load 142/96 waiters 31:1069 GB oldest 0.2 h run 35 threads 691/96 root 41% scratch 827 GB
    epyc8 admits 601 GB (avail 696, reserve 0, fresh 0, peak 174.7) load 70/96 run 23 threads 417/96 root 68% scratch 261 GB
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 48 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 admits 349 GB (avail 505, reserve 0, fresh 0, peak 533.4) load 69/96 waiters 6:520 GB oldest 0.3 h run 24 threads 554/96 root 77% scratch 69 GB DRAINING 
    epyc13 admits 101 GB (avail 231, reserve 0, fresh 0, peak 790.1) load 128/96 run 33 threads 493/96 root 67% scratch 300 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 43 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 82 GB (avail 201, reserve 0, fresh 0, peak 232.7) load 130/112 waiters 2:56 GB oldest 0.0 h run 37 threads 411/112 root 8% scratch 181 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 71 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_b: 11:50 --disk 8 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 71 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_a: 11:20 --disk 8 GB; epyc14: scratch disk /srv/opentallas-scratch 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 11:59:37 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 88.2s (after 19 launch(es))
    2026-12-22 11:59:38 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-22 11:59:38 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-22 11:59:38 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-22 11:59:38 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 11:59:52 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 278.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 278.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 11:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 11:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: FLEET-FIX on epyc7 wrote 30 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 11:30 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3415199-1797965328 on civil-redfish: rc=1 after 2481 s, ended 19:30:05, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log:
- 2026-12-22 11:30 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_rs_t6 otrun [SILENT] epyc7: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the un
- 2026-12-22 11:31 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1321699-1797964548 on renewed-glider: rc=1 after 3317 s, ended 19:31:00 env=wave+5, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01_s2/so1.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01_s2 --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so1.log: - hold_
- 2026-12-22 11:31 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): dbkeep2 check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 11:31 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3369331-1797967830 on loved-redfish: rc=1 after 89 s, ended 19:31:42, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/pre/B5rs.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- p | class=DESIGN-FAIL cause=PRECHECK native stations / price: FAIL 1 lines
- 2026-12-22 11:31 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3369759-1797967831 on loved-redfish: rc=1 after 97 s, ended 19:31:50, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/pre/B5sr.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- p | class=DESIGN-FAIL cause=PRECHECK native stations / price: FAIL 18 lines
- 2026-12-22 11:33 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2951142-1797936879 on mighty-parakeet: rc=137 after 31115 s, ended 19:33:06 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2 | class=OOM cause=SIGKILL (rc 137), memory limi
- 2026-12-22 11:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3113693-1797955498 on civil-redfish: rc=1 after 12583 s, ended 19:34:35, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 80 --threads 16 -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so
- 2026-12-22 11:35 PST DIED [SIGN-S81] ot-run oth-ubuntu-2698211-1797967478 on renewed-glider: rc=1 after 666 s, ended 19:35:39, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf/so_U/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf --threads 8 --mem 30 -- python3 -I /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_U/drc_trut
- 2026-12-22 11:35 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1753076-1797962846 on mighty-parakeet: rc=1 after 5302 s, ended 19:35:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f_P/so_orig.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f_P --mem 40 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-22 11:35 PST DIED [SIGN-S81] ot-run oth-ubuntu-3055173-1797968149 on renewed-glider: rc=3 after 11 s, ended 19:35:53, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf/rbU/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf --threads 8 --mem 64 -- python3 -I /srv/opentallas-scrat | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rbU/check.log: ROUTE
- 2026-12-22 11:36 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2727774-1797967012 on loved-redfish: rc=1 after 13367 s, ended 19:36:10, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l0/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l0 --mem 28 --threads 8 -- /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: drc_
- 2026-12-22 11:36 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3515871-1797968047 on loved-redfish: rc=1 after 145 s, ended 19:36:14, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/pre/B5rs_oldrt.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- e | class=DESIGN-FAIL cause=PRECHECK native stations / price: FAIL 1 
- 2026-12-22 11:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current ddfb9f54584d != hub cd41fdef4fc2 ; epyc8: rt/current ddfb9f54584d != hub cd41fdef4fc2. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 11:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ddfb9f54584d != hub 48c7ee436e21 ; epyc8: rt/current ddfb9f54584d != hub 48c7ee436e21
- 2026-12-22 11:38 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3134773-1797964607 on civil-redfish: rc=1 after 3683 s, ended 19:38:06 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2/so1.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so1.log:
- 2026-12-22 11:39 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 19 GB, top writers 4 h: moved 31 GB, autopilot 1 GB, precheck-cache 0 GB, AUTO-CLOSE 0 GB, CLOSURE-SVC-LO 0 GB | epyc7 freed 0 GB, top writers 4 h: DIE-HEAD-PIPE 213 GB, FLEET-FIX 40 GB, DIE-KV 24 GB, DIE-S81 22 GB, SIGN-QC-SLE 17 GB | epyc8 freed 7 GB, top writers 4 h: SIGN-QC-REST 21 GB, CLOSURE-SVC-LO 8 GB, PHY-BRIDGE 8 GB, HEA
- 2026-12-22 11:39 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-506592-1797941255 on mighty-parakeet: rc=137 after 27127 s, ended 19:39:38, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_c3x/trial.launch.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_c3x/gen/dsdv_slice_c3x_C__t1 -- env OT_STAGE=1 bas | class=OOM cause=bash: line 2: 506592 Killed BASH_ENV=/srv/op
- 2026-12-22 11:40 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1844231-1797965619 on renewed-glider: rc=2 after 4026 s, ended 19:40:06 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1/otrun_grt.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1 -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_grt
- 2026-12-22 11:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 11:44 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-4035760-1797968488 on mighty-parakeet: rc=1 after 178 s, ended 19:44:23, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/k4b.otrun.log, cmd: --priority die --mem 58 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/k4b.otrun.l
- 2026-12-22 11:44 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-3314859 on renewed-glider: rc=78 after 4 s, ended 19:44:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ot_s81sl_vn_b/run_sigF.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ot_s81sl_vn_b --mem 32 --threads 8 -- env OT_LANE=SIGN-S81 KIT=/srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input
- 2026-12-22 11:45 PST DIED [SIGN-QC-SLW] ot-run otrun-civil-redfish-736262 on civil-redfish: rc=78 after 2 s, ended 19:45:21, log /tmp/pr_ot.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl92142dac/pr --mem 60 --threads 4 -- bash /tmp/prrun.sh | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl92142dac/pr exists on none of the
- 2026-12-22 11:45 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 kit-class(es): rec check [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 11:46 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-4136257-1797968733 on mighty-parakeet: rc=1 after 36 s, ended 19:46:04, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/k4b.otrun.log, cmd: --priority die --mem 58 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentalla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/k4b.otru
- 2026-12-22 11:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDV-DEAD, COORD; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_c1x_C__t8 sdc_lint [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 11:46 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3380363-1797968789 on renewed-glider: rc=127 after 9 s, ended 19:46:33, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/pos.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 16 --threads 2 -- docker run --rm -v /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./pos.log: docker: Error response from dae
- 2026-12-22 11:46 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-LEP0N, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: headlep0n_tapbal PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-LEP0N/hd_lep0N_1222073708_tapbal/gen/hd_lep0N/vis_review/place-gp-1222-1145PST (floorplan.png, density.png, SMELL.t
- 2026-12-22 11:47 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-4165595-1797968832 on mighty-parakeet: rc=1 after 39 s, ended 19:47:46, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/k4b.otrun.log, cmd: --priority die --mem 58 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentalla | class=SETUP cause=OT-RUN-EVIDENCE ./logs/k4b.otrun.log: py
- 2026-12-22 11:49 PST DIED [QC-REBUILD] ot-run oth-ubuntu-813309-1797968941 on civil-redfish: rc=127 after 7 s, ended 19:49:04, log /srv/opentallas-scratch2/claude/QC-REBUILD/fwr/q.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fwr --mem 24 --threads 4 -- docker run --rm -u 1000:1000 -v /srv/opentallas- | class=SETUP cause=OT-RUN-EVIDENCE ./q.log: docker: Error response from daemon: failed
- 2026-12-22 11:49 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (311): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 11:50 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-1176523-1797969017 on outgoing-giraffe: rc=1 after 8 s, ended 19:50:22, log none, cmd: --mem 40 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/cea -- python3 -I /srv/opentallas-scratch2/claude/QC- | class=SETUP cause=died after 8 s with no log: the command failed at start (rc 1)
- 2026-12-22 11:51 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1194664-1797969053 on outgoing-giraffe: rc=1 after 25 s, ended 19:51:16, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10 --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-22 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 11:52 PST: 154 running jobs, PROGRESSING 137, PLATEAU 3, SLOW 8, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 11:52 PST DIED [DIE-KV] ot-run oth-ubuntu-3246944-1797968546 on renewed-glider: rc=1 after 626 s, ended 19:52:48, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kit_c12t.run, cmd: --mem 44 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9 -- bash kit_c12t.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./c12t/kit.log: closed type without clock.view_taps: kv3_hgi_v8; the plan fi
- 2026-12-22 11:53 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3325644-1797967792 on loved-redfish: rc=1 after 1402 s, ended 19:53:07, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk/so_ctl.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk --mem 15 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - drc: 
- 2026-12-22 11:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current 46a50bb96679 != hub be3cbb03f38d. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 11:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ddfb9f54584d != hub cd41fdef4fc2 ; epyc8: rt/current ddfb9f54584d != hub cd41fdef4fc2
- 2026-12-22 11:53 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-222874-1797940662 on mighty-parakeet: rc=137 after 28543 s, ended 19:53:19 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t5/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t5/gen  | class=OOM cause=SIGKILL (rc 137), memory limit | ev
- 2026-12-22 11:53 PST DIED [QC-RESET-PINS] ot-run otrun-loved-redfish-3925624 on loved-redfish: rc=1 after 610 s, ended 19:53:18, log none, cmd: --mem 40 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/cea -- python3 -I /srv/opentallas-scratch2/claude/QC- | class=NO-LOG cause=rc 1 after 610 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 11:54 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1295192-1797969288 on outgoing-giraffe: rc=1 after 14 s, ended 19:54:59, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pa1.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pa1.log: [ERROR DRT-0511] 
- 2026-12-22 11:56 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_kv3_pc__cl254f2e73__r8b421e514: FAILED: setup: step failed: incremental route failed (ins/route.log) (558 setup ends, 2445 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -506.74, "setup_ends_below_gate": 558, "internal_hold_wns_ps": -82.96, "internal_hold_ends": 2445, "port_hold_ends_parent"
- 2026-12-22 11:56 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1327082-1797969378 on outgoing-giraffe: rc=1 after 27 s, ended 19:56:42, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10 --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-22 11:57 PST DIED [SIGN-QC-SLW] ot-run otrun-outgoing-giraffe-1349432 on outgoing-giraffe: rc=78 after 2 s, ended 19:57:08, log /tmp/c9f_dp_ot.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c9f_dp --mem 40 --threads 8 -- bash -c bash /srv/opentallas-scratch2/claude/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c9f_dp/
- 2026-12-22 11:57 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1302175-1797969307 on outgoing-giraffe: rc=1 after 134 s, ended 19:57:19, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pa1.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pa1.log: [ERROR DRT-0073]
- 2026-12-22 11:57 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1352438-1797969429 on outgoing-giraffe: rc=127 after 5 s, ended 19:57:11, log /tmp/pr8_ot.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl92142dac/pr --mem 40 --threads 4 -- bash /tmp/prrun.sh | class=SETUP cause=bash: /tmp/prrun.sh: No such file or directory
- 2026-12-22 11:57 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-4099229-1797968807 on loved-redfish: rc=1 after 668 s, ended 19:57:36, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5s3/post.otrun, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 64 --threads 4 -- b | class=NO-PATTERN cause=rc 1 after 668 s; the log holds only ot-run l
- 2026-12-22 11:57 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-KV on epyc14 wrote 60 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 11:57 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1294602-1797969288 on outgoing-giraffe: rc=1 after 182 s, ended 19:57:47, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl --mem 48 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOMCAP=0 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | ev
- 2026-12-22 11:58 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1019942-1797969475 on civil-redfish: rc=1 after 16 s, ended 19:58:07, log /srv/opentallas-scratch2/claude/QC-REBUILD/fwr/imp.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fwr --mem 24 --threads 4 -- docker run --rm -u 1000:1000 -v /srv/opentallas- | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./imp.log: [ERROR ODB-0421] DEF parser r
- 2026-12-22 11:58 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3112570-1797968261 on renewed-glider: rc=1 after 1243 s, ended 19:58:18 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_n_ctl/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_n_ctl --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT R
- 2026-12-22 11:59 PST DIED [PIN-GAP] ot-run oth-ubuntu-1401441-1797969521 on outgoing-giraffe: rc=139 after 23 s, ended 19:59:02, log none, cmd: --mem 24 --threads 1 --disk 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/PIN-GAP/q/w_rw -- docker run --rm --network none --memory  | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-22 11:59 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-112203 on loved-redfish: rc=1 after 459 s, ended 19:59:14, log none, cmd: --mem 24 --threads 1 --disk 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PIN-GAP/q/w_REAL -- docker run --rm --network none --memor | class=NO-LOG cause=rc 1 after 459 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 11:59 PST DIED [SIGN-QC-REST] ot-run otrun-outgoing-giraffe-1422281 on outgoing-giraffe: rc=78 after 2 s, ended 19:59:24, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197/pass/dp.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197 --mem 28 --threads 8 -- bash /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 11:59 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3495838 on renewed-glider: rc=78 after 612 s, ended 19:59:39, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att -- sg ubuntu -c env | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scrat
- 2026-12-22 11:59 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3495839 on renewed-glider: rc=78 after 612 s, ended 19:59:39, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3 -- sg ubuntu -c env PY | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch 
- 2026-12-22 11:59 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3495840 on renewed-glider: rc=78 after 612 s, ended 19:59:39, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1 -- sg ubuntu -c env PY | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch 
- 2026-12-22 11:59 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1362629-1797969448 on outgoing-giraffe: rc=1 after 148 s, ended 19:59:53, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pa2.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pa2.log: [ERROR DRT-0073]

