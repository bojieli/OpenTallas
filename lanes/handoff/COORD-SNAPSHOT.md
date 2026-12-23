# COORD snapshot 2026-12-22 23:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1a2a8e247376

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 29 live
- QC-DRC-CLASS agent ? last post 2026-12-22 23:13 DIED
- QC-MARKS-SLW agent ? last post 2026-12-22 23:13 DIED
- SIGN-S81 agent ? last post 2026-12-22 23:12 DIED
- QC-START agent ? last post 2026-12-22 23:12 DIED
- FLEET-FIX agent ? last post 2026-12-22 23:10 KEEP-SWEEP
- MERGE-QUEUE agent ? last post 2026-12-22 23:07 STATE
- CLOSURE-SVC-LO agent ? last post 2026-12-22 23:02 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 23:02 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 23:02 DIED
- SMELL-WATCH agent ? last post 2026-12-22 23:00 RENDER
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 23:00 STATUS
- S81-OUTLINE-FIT agent ? last post 2026-12-22 22:57 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 22:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 22:52 STATE
- QC-RESET-PINS agent ? last post 2026-12-22 22:52 STATE
- SIGN-HEAD agent ? last post 2026-12-22 22:48 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 22:45 STATE
- SIGN-QC-SLE agent ? last post 2026-12-22 22:42 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 22:39 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 22:31 ALERT
- PIN-GAP agent ? last post 2026-12-22 22:24 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 22:17 HOURLY
- QC-MARKS-SLE agent ? last post 2026-12-22 22:13 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 21:49 RESULT
- M11-SVC-HI agent ? last post 2026-12-22 21:48 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 21:25 NEEDS-ACTION
- SIGN-S81-1222 agent ? last post 2026-12-22 21:20 DIED
- VIEW-CANARY agent ? last post 2026-12-22 21:17 ALERT
- KV-WIDE agent ? last post 2026-12-22 20:44 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 23:15 PST)
count_hourly (row 2026-12-22 23:05): signed any plan 643 | current plan 498 | deferred re-sign 23 (head 1, kv 3, qc 13, s81 6) | retired-plan 122 (kv 17, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (289.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (289.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (289.4h) · owner S81-INT-R3
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1054.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (289.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (288h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (259.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (149.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2665 commits / missing none
- TOOLS-LAG qwen_kvsys 4 commits / missing none
- TOOLS-LAG s81 3209 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 23:05 | tolera L16.69/112 units0 free257G | loved- L153.26/96 units34 free161G | outgoi L5.64/96 units7 free14G | renewe L152.57/96 units56 free114G | civil- L140.32/96 units29 free177G | mighty L53.26/96 units13 free46G | exact- L88.55/96 units18 free37G | helped L9.79/112 units9 free87G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  356G   89G  80% /
    23:15:19 up 59 days, 18:55, 174 users,  load average: 14.54, 15.09, 14.91

## ot-run status
    ot-run status: localhost admits 806 GB (avail 936, reserve 0, fresh 0, peak 0) load 15/112 run 3 threads 19/112 root 80% scratch 266 GB
    epyc7 admits 50 GB (avail 152, reserve 0, fresh 0, peak 592.9) load 123/96 waiters 14:785 GB oldest 0.1 h run 37 threads 516/96 root 42% scratch 140 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 14 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 152 GB (avail 308, reserve 0, fresh 0, peak 398.9) load 171/96 waiters 7:467 GB oldest 0.2 h run 57 threads 589/96 root 69% scratch 107 GB
    epyc10 admits 59 GB (avail 246, reserve 0, fresh 0, peak 387.3) load 149/96 waiters 25:1233 GB oldest 0.8 h run 26 threads 679/96 root 81% scratch 132 GB
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 39 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 24 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 730 GB (avail 826, reserve 0, fresh 0, peak 0) load 8/112 run 9 threads 290/112 root 14% scratch 84 GB DRAINING (84 of 90 GB, new job dirs refused
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 421 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 208 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 23:09 --disk 20 GB (default); epyc8: scratch disk /srv/opent

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 23:12:02 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 23:12:10 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 289.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 289.3 h, FLAGGED
    2026-12-22 23:15:08 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-22 23:15:12 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-22 23:15:12 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-22 23:15:14 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 22:01 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_io_ft PLACE-GP: WNS -644.2 ps, TNS -6981, 34 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_io_ft_1222131057/gen__s2r1/kv3_io_ft/vi
- 2026-12-22 22:08 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (415): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 22:13 PST DIED [QC-MARKS-SLE] ot-run otrun-outgoing-giraffe-4103496 on outgoing-giraffe: rc=1 after 9661 s, ended 06:13:22, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_stm_v1__clbe630b9c/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_stm_v1__clbe630b9c --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE pyt | class=RAIL-KILL cause=ot-run: BLOCKED 150 m
- 2026-12-22 22:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 34 containers {'GRT-STUCK': 1, 'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'NO-DATA': 14, 'YOUNG': 8, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 hd_lep0N 5_1_grt [GRT-STUCK: GRT overflow flat/rising over 3 rounds (2:15243237 -> 3:1506] REPORT-ONLY: lane-own kit (H; intel3 kvhubc-hold-hubc-pt-i3 bin
- 2026-12-22 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 22:24 PST DIED [PIN-GAP] ot-run oth-ubuntu-1575494-1798007096 on civil-redfish: rc=1 after 6 s, ended 06:24:58, log /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc2__cl6bcaba89/drc.log, cmd: --threads 1 --disk 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc2__cl6bcaba89 --mem 40 --threads 8 -- python3 -I | class=SETUP cause=OT-RUN-EVIDENCE ./drc.log: FileNotFoundError: [Errno
- 2026-12-22 22:25 PST STATE [QC-RESET-PINS -> COORD; cc COUNT-AUDIT] 2026-12-22 22:30 PST (resume, stock taken)
- 2026-12-22 22:26 PST FIX-ALERT [QC-RESET-PINS -> DIE-QC2; cc COORD] 2026-12-22 22:50 PST
- 2026-12-22 22:26 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1608432-1798007178 on civil-redfish: rc=12 after 5 s, ended 06:26:20 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t57b_grt.log, cmd: --mem 64 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t57b_m11/gen/ot_s81sl_leaf__t57 --stage /srv/opentallas-scra | class=NO-PATTERN cause=RESYNTH-GUARD: make goal grt wou
- 2026-12-22 22:27 PST FIX-ALERT [QC-RESET-PINS -> DIE-QC2; cc COORD] 2026-12-22 22:50 PST
- 2026-12-22 22:29 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-2600536-1798007297 on loved-redfish: rc=1 after 53 s, ended 06:29:04, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/rr/rr.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 32 --threads 2 -- p | class=TOOL-TRACEBACK cause=reset_tree.ResetError: type bk_sel__t2: cann
- 2026-12-22 22:30 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t6 5_2_route [DRT] epyc9: iteration-3 violations 5670 (> 1500); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_end17/gen/dsdv_slice_c1x_C__t6/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-12-22 22:30 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2588445-1798007278 on loved-redfish: rc=3 after 176 s, ended 06:30:50, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_sc_v1__cl115da35f/run.out, cmd: --mem 56 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_sc_v1__cl115da35f -- /srv/opentalla | class=DESIGN-FAIL cause=no cause line
- 2026-12-22 22:31 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-2880138-1798007453 on loved-redfish: rc=2 after 22 s, ended 06:31:09, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/rr/rr.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 32 --threads 2 -- p | class=NO-PATTERN cause=reach_relay_plan: NOT PLACED: collector monitor 
- 2026-12-22 22:31 PST RENDER [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 checkpoint render(s) started: kit PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/SIGN-QC-QFD/romleaf_rebuild/kit/vis_review/place-gp-1222-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central
- 2026-12-22 22:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 3973 min, rt/current 0b9185ba030f: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 22:31 PST LEC-ROW [QC-RESET-PINS -> COUNT-AUDIT; cc COORD] 2026-12-22 23:10 PST, DRY (I write no ledger)
- 2026-12-22 22:31 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_io_ft GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_io_ft_1222131057/gen__s2r1/kv3_io_ft/vis_review/grt-1222-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overfl
- 2026-12-22 22:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 57 containers {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 28, 'NO-DATA': 19, 'PROGRESS': 5}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 dsdv_slice_c1x_C__t6 5_2_route [NO-PROGRESS: drt_violations best 791 vs 754 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; intel3 kvhubc-hold-hubc-pt-i3 bind 
- 2026-12-22 22:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T22:21:50-08:00; HEAD: to-run 27, done 29, real 0 22, real>0 5 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l
- 2026-12-22 22:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current bb81a01d70a8 != hub 49b87a9836d3. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 22:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; intel3: rt/current 6016b26f607a != hub bb81a01d70a8
- 2026-12-22 22:37 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-2558144-1798007217 on loved-redfish: rc=1 after 644 s, ended 06:37:35, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/g0sp/check.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 48 --threads 4 -- p | class=DESIGN-FAIL cause=G0 FAIL: 431 errors, 0 pending-view, 4888
- 2026-12-22 22:37 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-2558152-1798007217 on loved-redfish: rc=1 after 653 s, ended 06:37:44, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/g0rs/check.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 48 --threads 4 -- p | class=DESIGN-FAIL cause=G0 FAIL: 271 errors, 0 pending-view, 4884
- 2026-12-22 22:39 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (427): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-11390
- 2026-12-22 22:39 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3110636-1798007825 on loved-redfish: rc=1 after 138 s, ended 06:39:18, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftc/e1/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftc --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./e1/so.log: ValueError: sig
- 2026-12-22 22:41 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2211671-1798008047 on civil-redfish: rc=1 after 22 s, ended 06:41:05, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/P-T6-netdump/otrun.log, cmd: --mem 20 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/P-T6-netdump -- bash /srv/opental | class=TOOL-TRACEBACK cause=Error: dump.tcl, 24 Wrong # args.
- 2026-12-22 22:41 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1908320-1798007427 on civil-redfish: rc=1 after 642 s, ended 06:41:04 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t3b_m9.log, cmd: --mem 40 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3b_m9/gen/ot_s81sl_leaf__t3 --stage /srv/opentallas-scratch | class=SETUP cause=OT-RUN-EVIDENCE ./run_grt.log: FAIL_PR
- 2026-12-22 22:42 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2542392-1798007195 on loved-redfish: rc=1 after 954 s, ended 06:42:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8__rd/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8__rd --mem 64 --threads 8 -- env OT_LANE=SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-22 22:42 PST STATE [QC-RESET-PINS -> COORD; cc DIE-QC2, COUNT-AUDIT] 2026-12-22 23:35 PST
- 2026-12-22 22:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 100 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 64, 'NO-DATA': 26, 'KEEP': 3, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: intel3 kvhubc-hold-hubc-pt-i3 bind [NO-PROGRESS: no new non-iteration log line for 12.0 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (K; epyc13 kv3_pv_v1n 5_1_grt 
- 2026-12-22 22:46 PST STATE [QC-RESET-PINS -> COORD; cc DIE-QC2, QC-START, COUNT-AUDIT] 2026-12-22 23:55 PST
- 2026-12-22 22:47 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3625659-1798008309 on loved-redfish: rc=143 after 126 s, ended 06:47:05, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/t4a/rc.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 32 --threads 2 -- p | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 22:48 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-936555-1798007653 on renewed-glider: rc=1 after 846 s, ended 06:48:17 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_ctl_n_p/so_ctl.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_ctl_n_p --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - hold_ff
- 2026-12-22 22:50 PST DIED [S81-GROWTH-PLAN] ot-run otrun-loved-redfish-3831838 on loved-redfish: rc=78 after 5 s, ended 06:50:07, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/t4a/why.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- p | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/clau
- 2026-12-22 22:52 PST STATE [QC-RESET-PINS -> COORD; cc PR-REVIEW-3, QC-START] 2026-12-23 00:40 PST
- 2026-12-22 22:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current bb81a01d70a8 != hub 9b886f344fb1. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 22:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current bb81a01d70a8 != hub 49b87a9836d3
- 2026-12-22 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 22:52 PST: 111 running jobs, PROGRESSING 101, PLATEAU 1, SLOW 3, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 22:53 PST CORRECTION [CLOSURE-SVC-LO -> COORD] 12-23 06:53Z: in my last post I wrote that arm_M-T5 is 'not dead'. WRONG. arm_M-T5 (intel3) IS dead: CHAIN.log ends 04:47:21Z 'run-item rc=120 ... open(mode=w)' (disk full) and 'kit chain ended'; its last KW_STAGE was geom (22:46Z, after 3_5 done 22:40Z). What the waiter counts as chain=6 is the number of log lines. Its 3_5_place_dp.odb / 3_place.odb exist (
- 2026-12-22 22:54 PST DIED [S81-GROWTH-PLAN] ot-run otrun-loved-redfish-3991877 on loved-redfish: rc=78 after 3 s, ended 06:54:00, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/t4a/otrunL.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-22 22:56 PST DIED [CLOSURE-SVC-LO] ot-run otrun-outgoing-giraffe-4094343 on outgoing-giraffe: rc=78 after 2 s, ended 06:56:14, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-W1-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-W1-35 -- bash /srv/opentallas- | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc8: scr
- 2026-12-22 22:57 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2866456-1798009048 on civil-redfish: rc=1 after 27 s, ended 06:57:50, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc.out, cmd: --mem 30 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- docker run --rm -v /srv/opentallas-scratch2/cla | class=TOOL-TRACEBACK cause=Error: gc.tcl, 11 expected integer but got "0.0"
- 2026-12-22 23:00 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T22:21:51-08:00; HEAD: to-run 27, done 29, real 0 22, real>0 5 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l
- 2026-12-22 23:00 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2033843-1798009174 on renewed-glider: rc=1 after 1270 s, ended 07:00:22, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69/run.out, cmd: --mem 56 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69 -- | class=DESIGN-FAIL cause=drc_passes rc
- 2026-12-22 23:00 PST RENDER [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 checkpoint render(s) started: 2886980 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3b_m11/gen/ot_s81sl_leaf__t3/vis_review/place-gp-1222-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x:
- 2026-12-22 23:02 PST DIED [CLOSURE-SVC-LO] ot-run otrun-outgoing-giraffe-156403 on outgoing-giraffe: rc=78 after 2 s, ended 07:02:33, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T7b-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T7b-35 -- bash /srv/opentallas | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc8: scr
- 2026-12-22 23:02 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-4160895-1798009081 on loved-redfish: rc=1 after 281 s, ended 07:02:30, log none, cmd: --mem 20 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=CHECKER-RC cause=./runs/t2d_reg3/ca.log: STA_CA_VERDICT NOT_PROVEN STA_CA SKIPPED: a CA step failed (ocv 0 plan 1 bind 1
- 2026-12-22 23:02 PST DIED [PHY-BRIDGE] ot-run otrun-ubuntu-2887940 on ubuntu: rc=1 after 283 s, ended 23:02:42, log none, cmd: --mem 8 --threads 1 --disk 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/work -- bash /srv/opentallas-scratch2/claude/PHY | class=NO-LOG cause=rc 1 after 283 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 23:06 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-1559326-1798008345 on mighty-parakeet: rc=1 after 12117 s, ended 07:06:44, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pvb80e2003/rep/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pvb80e2003/rep --mem 48 --threads 8 -- env OT_LAN | class=RAIL-KILL cause=OT-RU
- 2026-12-22 23:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14: rt/current 5b5af8a26b29 != hub 27d31ef83c8f ; epyc8: rt/current bb81a01d70a8 != hub 27d31ef83c8f ; intel3: rt/current 1c07306b5723 != hub 27d31ef83c8f. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 23:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current bb81a01d70a8 != hub 9b886f344fb1
- 2026-12-22 23:10 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (442): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-11372
- 2026-12-22 23:12 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3469843-1798009916 on civil-redfish: rc=3 after 11 s, ended 07:12:02, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 24 --threads 8 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks.log: KIT
- 2026-12-22 23:12 PST DIED [QC-START] ot-run oth-ubuntu-479399-1798009486 on loved-redfish: rc=1 after 441 s, ended 07:12:02, log /srv/opentallas-scratch2/claude/QC-START/logs/gen9.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-START -- bash -c python3 -s bin/qc_start_inputs.py gen /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/gen9.log: ModuleNotFoundError: No m
- 2026-12-22 23:12 PST DIED [QC-DRC-CLASS] ot-run otrun-civil-redfish-3470782 on civil-redfish: rc=78 after 3 s, ended 07:12:06, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 23:12 PST DIED [SIGN-S81] ot-run oth-ubuntu-2879061-1798009073 on civil-redfish: rc=1 after 906 s, ended 07:12:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l5/so_U/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l5 --threads 8 --mem 30 -- python3 -I /srv/opentallas-scratch3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_U/drc_truth.log
- 2026-12-22 23:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3495348-1798009974 on civil-redfish: rc=3 after 15 s, ended 07:13:05, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 24 --threads 8 -- python3 -I /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITL
- 2026-12-22 23:13 PST DIED [QC-DRC-CLASS] ot-run otrun-civil-redfish-3499352 on civil-redfish: rc=78 after 4 s, ended 07:13:09, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 23:13 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-3506005-1798009995 on civil-redfish: rc=1 after 35 s, ended 07:13:47, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pv3d7bec84__r2/wl.otrun, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pv3d7bec84__r2 -- /srv/opent | class=NO-PATTERN cause=ot-run: ADVISORY ep

