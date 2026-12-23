# COORD snapshot 2026-12-22 17:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bb81a01d70a8

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 22 live
- FLEET-FIX agent ? last post 2026-12-22 17:01 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-22 17:01 RENDER
- NOPROG-FIX-1115 agent ? last post 2026-12-22 16:52 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 16:51 STATUS
- SIGN-QC-REST agent ? last post 2026-12-22 16:51 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 16:45 NOTICE
- QC-MARKS-SLW agent ? last post 2026-12-22 16:35 DIED
- M11-SVC-HI agent ? last post 2026-12-22 16:34 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 16:34 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 16:17 HOURLY
- QC-REBUILD agent ? last post 2026-12-22 15:39 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-22 15:39 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 15:22 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 15:13 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 15:08 RESULT
- FLEET-OPS-R agent ? last post 2026-12-22 15:03 ALERT
- S81-DEAD-TRIAGE agent ? last post 2026-12-22 14:52 ALARM
- QC-DRC-CLASS agent ? last post 2026-12-22 14:48 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 14:45 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 14:25 NEEDS-ACTION
- MERGE-QUEUE agent ? last post 2026-12-22 14:22 STATE
- VIEW-CANARY agent ? last post 2026-12-22 14:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 17:15 PST)
count_hourly (row 2026-12-22 17:05): signed any plan 641 | current plan 497 | deferred re-sign 23 (head 1, kv 3, qc 13, s81 6) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (283.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (283.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (283.4h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1048.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (283.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (282h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (253.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (214.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (143.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2607 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 3151 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 17:05 | tolera L7.83/112 units0 free259G | loved- L48.93/96 units25 free298G | outgoi L154.91/96 units28 free44G | renewe L72.65/96 units36 free265G | civil- L44.15/96 units15 free119G | mighty L202.12/96 units33 free21G | exact- L52.40/96 units14 free108G | helped L24.79/112 units16 free3G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    17:15:20 up 59 days, 12:55, 167 users,  load average: 12.13, 10.59, 9.80

## ot-run status
    ot-run status: localhost admits 807 GB (avail 937, reserve 0, fresh 0, peak 0) load 12/112 run 3 threads 19/112 root 80% scratch 263 GB
    epyc7 admits 154 GB (avail 312, reserve 0, fresh 0, peak 233.9) load 60/96 run 26 threads 337/96 root 41% scratch 294 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 38 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 240 GB (avail 444, reserve 0, fresh 0, peak 363.4) load 69/96 run 37 threads 449/96 root 69% scratch 263 GB
    epyc10 admits 571 GB (avail 672, reserve 0, fresh 0, peak 259.4) load 50/96 run 15 threads 550/96 root 80% scratch 148 GB
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 15 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 admits 622 GB (avail 717, reserve 0, fresh 0, peak 96.1) load 44/96 run 12 threads 508/96 root 21% scratch 105 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 3 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 61 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1
    ot-run status: BLOCKED 12 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 17:13 --disk 20 GB (default); epyc13: scratch disk /srv/opent

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 17:14:32 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 91.4s (after 28 launch(es))
    2026-12-22 17:14:32 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-22 17:14:32 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-22 17:14:32 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-22 17:14:32 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 17:14:40 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 283.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 283.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 15:01 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_io_ft PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_io_ft_1222131057/gen/kv3_io_ft/vis_review/place-gp-1222-1500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer ov
- 2026-12-22 15:03 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-PIPE-RTL on epyc14 wrote 62 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 15:04 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-655321-1797980678 on renewed-glider: rc=3 after 13 s, ended 23:04:43, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR3/r1/rb/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR3 --mem 72 --threads 8 -- python3 -I /srv/opentallas-scratch | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: 
- 2026-12-22 15:07 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3080259-1797977103 on mighty-parakeet: rc=1 after 3722 s, ended 23:06:59, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/edeb_fix/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/edeb_fix --mem 64 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.log: TypeEr
- 2026-12-22 15:08 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_sle_su_l0__cl7a55c676: NOT CLOSED: 0 setup ends, 7752 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": 116.88, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -159.64, "internal_hold_ends": 7752, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps":
- 2026-12-22 15:13 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3764821-1797977778 on renewed-glider: rc=1 after 5291 s, ended 23:13:57, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/p/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 64 --threads 8 -- env OT_LANE=SIGN-Q | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-22 15:15 PST SMELL [SMELL-WATCH -> S81-COLUMNS-1221; cc COORD] 1 kit-class(es): out landing [SILENT] intel3: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 15:16 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): lepw_sprB 5_1_grt [GRT] intel3: overflow 1801 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 21 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one 
- 2026-12-22 15:16 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): sle_fw_v1__clf58b4dfb regrid2 [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet | cbn_q11__cl49ae4555 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also me
- 2026-12-22 15:16 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 2 kit-class(es): su_c_cts_B 4_1_cts [CTS] epyc14: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 138 GB free (< 150 GB scratch floor: draining) | su_c_cts_A 4_1_cts [CTS] epyc14: CTS stage 2.1 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 138 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x
- 2026-12-22 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 15:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 168 containers {'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 109, 'NO-DATA': 38, 'KEEP': 11, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: intel3 dsdv_slice_lepw_mu_C__t1 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1801 at round 10 > 1000] 
- 2026-12-22 15:22 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-661025-1797980693 on renewed-glider: rc=1 after 1074 s, ended 23:22:41 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR3/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR3 --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DI | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - dr
- 2026-12-22 15:24 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3052181-1797937154 on mighty-parakeet: rc=21 after 44750 s, ended 23:24:57 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t5_att/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t5_a | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_
- 2026-12-22 15:26 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 15:28 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (397): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 15:30 PST NOTICE [NOPROG-WATCHDOG -> S81-OVFSTOP-10] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/t6_pinacc/gen/dsdv_slice_c1x_C__t6 (epyc9 oth-ubuntu-4022420-1797903344 5_2_route, job 21.9 h): drt_violations best 1048 vs 754 before window: < 2 % in 6 h; drt_violations best 754 last 1048 rows 20 | before-window best 754, window best 1048. Not cancelled (lane-own kit, COORD 1
- 2026-12-22 15:31 PST SMELL [SMELL-WATCH -> QC-MARKS-SLW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 15:31 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 2 kit-class(es): p3 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | cbf_q01 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-
- 2026-12-22 15:31 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_io_ft GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_io_ft_1222131057/gen/kv3_io_ft/vis_review/grt-1222-1530PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, wr
- 2026-12-22 15:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 160 containers {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 105, 'NO-DATA': 35, 'KEEP': 12, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 dsdv_slice_c1x_C__t6 5_2_route [NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; intel3 dsdv_slice_le
- 2026-12-22 15:30 PST NOTICE [NOPROG-WATCHDOG -> S81-OVFSTOP-10] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/t6_pinacc/gen/dsdv_slice_c1x_C__t6 (epyc9 oth-ubuntu-4022420-1797903344 5_2_route, job 21.9 h): drt_violations best 1048 vs 754 before window: < 2 % in 6 h; drt_violations best 754 last 1048 rows 20 | before-window best 754, window best 1048. Not cancelled (lane-own kit, COORD 1
- 2026-12-22 15:39 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3144564-1797981857 on outgoing-giraffe: rc=2 after 5876 s, ended 23:39:49, log /srv/opentallas-scratch2/claude/QC-REBUILD/fwr_kit/grt3.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fwr_kit/kit2/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 64 --threads 8 -- bash / | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile
- 2026-12-22 15:39 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3211660-1797982041 on outgoing-giraffe: rc=1 after 755 s, ended 23:39:51, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn2/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn2 --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: 
- 2026-12-22 15:41 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3357097-1797980301 on loved-redfish: rc=1 after 3223 s, ended 23:41:37, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: 
- 2026-12-22 15:45 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 kit-class(es): rec check [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 15:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 150 containers {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 105, 'NO-DATA': 29, 'KEEP': 10, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 dsdv_slice_c1x_C__t6 5_2_route [NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S
- 2026-12-22 15:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 15:52 PST: 141 running jobs, PROGRESSING 131, PLATEAU 1, SLOW 4, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 15:54 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-723687-1797983646 on loved-redfish: rc=3 after 13 s, ended 23:54:14, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40/r1/rb/check.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40 --mem 128 --threads 8 -- python3 -I /srv/opentallas-scr | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log
- 2026-12-22 15:59 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (402): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 16:00 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_io_ft_v1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_io_ft_v1_1222131209/gen/kv3_io_ft_v1/vis_review/place-gp-1222-1600PST (floorplan.png, density.png, SMELL.txt with the GRT per
- 2026-12-22 16:11 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3004232-1797984691 on civil-redfish: rc=3 after 6 s, ended 00:11:34, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2 --mem 136 --threads 8 -- python3 - | class=NO-PATTERN cause=OT-RUN-EVIDENC
- 2026-12-22 16:11 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2967421-1797979482 on loved-redfish: rc=2 after 13781 s, ended 00:11:45 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5/otrun_grt.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5 -- bash -c docker run --rm -u | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_grt.log:
- 2026-12-22 16:15 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_pvso_t2 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the 
- 2026-12-22 16:16 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 16:16 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rul
- 2026-12-22 16:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 16:21 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1474385-1797985300 on loved-redfish: rc=3 after 13 s, ended 00:21:47, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11/r1/rb/check.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11 --mem 128 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: ROUTE_BIN
- 2026-12-22 16:26 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-535381-1797983233 on loved-redfish: rc=1 after 2366 s, ended 00:26:34 env=wave+1, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/rb2.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb2.log: 
- 2026-12-22 16:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 16:30 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (404): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 16:30 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 2 kit-class(es): kv3_hub_Eo 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 11 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_hub_Eo_1222130853/gen/kv3_hub_Eo/smell_review/3_3_place_gp-1222-16
- 2026-12-22 16:31 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5_t1_gen3/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp-1222-1630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-22 16:34 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3007248-1797984699 on civil-redfish: rc=1 after 1366 s, ended 00:34:23, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2/so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2 --mem 160 --threads 16 -- env OT_A | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./s
- 2026-12-22 16:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3428428-1797937096 on civil-redfish: rc=21 after 49011 s, ended 00:34:59 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t3/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc10 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t3/g | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv_s
- 2026-12-22 16:35 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-3107694-1797984973 on civil-redfish: rc=1 after 1162 s, ended 00:35:33, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v1__cl6357f1cc__pvffd43fdc/rep/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v1__cl6357f1cc__pvffd43fdc/rep --mem 48 --threads 8 -- env OT_LAN | class=DESIGN-FAIL cause=OT-RUN
- 2026-12-22 16:43 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-735476-1797983666 on loved-redfish: rc=1 after 2919 s, ended 00:43:02 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - 
- 2026-12-22 16:45 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_pt (intel3 None bind, job 81.4 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (3565/3565 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-22 16:46 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 2.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 16:46 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N_1222073708_E1 5_1_grt [SILENT] epyc13: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 22 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT can
- 2026-12-22 16:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-DSDV-DEAD, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t8 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-DSDV-DEAD/dsdv_slice_c1x_C__t8_1222151507/gen/dsdv_slice_c1x_C__t8/vis_review/place-gp-1222-1645PST (floorplan.png, density.png, SMELL.txt with the GRT pe
- 2026-12-22 16:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 113 containers {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 68, 'NO-DATA': 30, 'KEEP': 8, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 dsdv_slice_c1x_C__t6 5_2_route [NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; intel3 kvhubc-hold-hubc-pt-i3 bind [NO
- 2026-12-22 16:45 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_pt (intel3 None bind, job 81.4 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (3565/3565 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-22 16:51 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 16:51 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1487687-1797985324 on loved-redfish: rc=1 after 1795 s, ended 00:51:55 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qwen_c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RU
- 2026-12-22 16:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 16:52 PST: 110 running jobs, PROGRESSING 98, PLATEAU 1, SLOW 6, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-ho
- 2026-12-22 17:00 PST SMELL [SMELL-WATCH -> S81-COLUMNS-1221; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc9: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 17:01 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t3 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T3/kit/gen/svc_lo_dsdv_svc_rs__t3/vis_review/place-gp-1222-1700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-22 17:01 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (408): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434

