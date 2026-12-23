# COORD snapshot 2026-12-23 02:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4376fb79761c

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 36 live
- CLOSURE-SVC-LO agent ? last post 2026-12-23 02:12 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 02:12 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 02:12 DIED
- DIE-HEAD agent ? last post 2026-12-23 02:12 DIED
- M11-SVC-HI agent ? last post 2026-12-23 02:09 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 02:09 DIED
- QC-REBUILD agent ? last post 2026-12-23 02:09 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 02:08 INFO
- MERGE-QUEUE agent ? last post 2026-12-23 02:07 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 02:05 STATUS
- TRUTH-RECHECK agent ? last post 2026-12-23 02:04 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-23 02:04 DIED
- SIGN-HEAD agent ? last post 2026-12-23 02:03 DIED
- SMELL-WATCH agent ? last post 2026-12-23 02:00 SMELL
- QC-MARKS-SLE agent ? last post 2026-12-23 01:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 01:53 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-23 01:52 ALERT
- FLEET-FIX agent ? last post 2026-12-23 01:46 KEEP-SWEEP
- KV-WIDE agent ? last post 2026-12-23 01:44 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-23 01:43 DIED
- S81-START-PROVIDER agent ? last post 2026-12-23 01:40 DIED
- hub-git-sync agent ? last post 2026-12-23 01:35 FLEET
- HEAD-DRC-FIX agent ? last post 2026-12-23 01:32 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 01:28 DIED
- hub-coord agent ? last post 2026-12-23 01:24 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 01:24 DIED
- DIE-KV agent ? last post 2026-12-23 01:24 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 01:17 HOURLY
- SIGN-QC-SLE agent ? last post 2026-12-23 01:07 DIED
- KIT-WAVE agent ? last post 2026-12-23 01:05 WAIT-STATE
- KV-HGI-WIDE agent ? last post 2026-12-23 01:04 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 00:53 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 00:30 STATE
- QC-DRC-CLASS agent ? last post 2026-12-23 00:25 DIED
- QC-START agent ? last post 2026-12-23 00:13 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 00:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 02:15 PST)
count_hourly (row 2026-12-23 01:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: none
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 64 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 2, types 7) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (292.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (292.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (292.4h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-PV-R7 20, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1057.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (292.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (291h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (262.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (223.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2818 commits / missing none
- TOOLS-LAG qwen_kvsys 3362 commits / missing none
- TOOLS-LAG s81 3362 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 02:05 | tolera L157.06/112 units0 free147G | loved- L181.58/96 units34 free95G | outgoi L46.66/96 units19 free52G | renewe L36.21/96 units29 free39G | civil- L23.86/96 units12 free41G | mighty L43.12/96 units9 free42G | exact- L51.35/96 units17 free32G | helped L127.80/112 units27 free57G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  357G   88G  81% /
    02:15:25 up 59 days, 21:55, 250 users,  load average: 171.98, 172.14, 162.60

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 130 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 264 GB (avail 481, reserve 0, fresh 0, peak 597.3) load 114/96 waiters 26:1382 GB oldest 1.0 h run 48 threads 389/96 root 49% scratch 76 GB DRAININ
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 46 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 37 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 49 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 43 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 41 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 103 GB (avail 233, reserve 0, fresh 0, peak 607.1) load 151/112 run 26 threads 646/112 root 72% scratch 56 GB DRAINING (56 of 90 GB, new job dirs 
    next 16-thread 32 GB job: no eligible host
    ot-run status: BLOCKED 601 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 02:12:17 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 5 commits / missing none
    2026-12-23 02:12:17 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2818 commits / missing none
    2026-12-23 02:13:42 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 3, 'RESUMED': 0}
    2026-12-23 02:13:42 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 83.0s (after 6 launch(es))
    2026-12-23 02:13:44 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 02:13:57 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 292.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 292.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 01:20 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1078126-1798017502 on loved-redfish: rc=2 after 108 s, ended 09:19:59, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/bind_sy.otrun, cmd: --priority die --mem 80 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN -- bash /srv/opentallas-scratch2/cla | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No 
- 2026-12-23 01:20 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-820262 on renewed-glider: rc=78 after 3 s, ended 09:20:04, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch
- 2026-12-23 01:21 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:21 PST DIED [hub-coord] ot-run oth-ubuntu-1010933-1798015238 on tolerant-swine: rc=1 after 2461 s, ended 01:21:36, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pv39aac7a1/drc_in.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pv39aac7a1 --mem 40 --threads 8 - | class=DESIGN-FAIL cause=DRC_
- 2026-12-23 01:22 PST DIED [hub-coord] ot-run oth-ubuntu-4066238-1798013735 on tolerant-swine: rc=1 after 4020 s, ended 01:22:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cl08d14f0d/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cl08d14f0d --mem 40 --threads 8 | class=DESIGN-FAIL cause=DRC_T
- 2026-12-23 01:22 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1645932-1798016141 on tolerant-swine: rc=1 after 1619 s, ended 01:22:36, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/bind_kvt2_b5rs_i2c.log, cmd: --mem 96 --threads 8 --hosts intel2 --plan-job bind --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind_kv
- 2026-12-23 01:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 87 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:23 PST DIED [hub-coord] ot-run oth-ubuntu-4058607-1798013729 on tolerant-swine: rc=1 after 4071 s, ended 01:23:17, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cldb4efe33/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cldb4efe33 --mem 40 --threads 8 | class=DESIGN-FAIL cause=DRC_T
- 2026-12-23 01:23 PST DIED [S81-OUTLINE-FIT] ot-run otrun-mighty-parakeet-451747 on mighty-parakeet: rc=78 after 4 s, ended 09:23:30 env=wave+6, log /srv/opentallas-scratch3/claude/S81-OUTLINE-FIT/chain_t57c_m9.log, cmd: --mem 64 --threads 12 --dir /srv/opentallas-scratch3/claude/S81-OUTLINE-FIT/kit/t57c_m9/gen/ot_s81sl_leaf__t57 --stage /srv/opentallas-scrat | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13
- 2026-12-23 01:24 PST DIED [hub-coord] ot-run oth-ubuntu-993770-1798015219 on tolerant-swine: rc=1 after 2633 s, ended 01:24:07, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pvcca9ff41/drc_in.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pvcca9ff41 --mem 40 --threads 8 - | class=DESIGN-FAIL cause=DRC_T
- 2026-12-23 01:24 PST DIED [DIE-KV] ot-run otrun-outgoing-giraffe-2919089 on outgoing-giraffe: rc=78 after 2 s, ended 09:24:30, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kr_v8.run, cmd: --hosts epyc8 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x/bench -- env OT_REPO_ROOT=/srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-23 01:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:24 PST DIED [S81-OUTLINE-FIT] ot-run otrun-mighty-parakeet-489201 on mighty-parakeet: rc=78 after 4 s, ended 09:24:36 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t57c_m9.log, cmd: --mem 64 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t57c_m9/gen/ot_s81sl_leaf__t57 --stage /srv/opentallas-scrat | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13
- 2026-12-23 01:24 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 10 GB, top writers 4 h: moved 11 GB, CLOSURE-SVC-LO 11 GB, S81-OUTLINE-FIT 11 GB, DIE-HEAD-PIPE 8 GB, S81-DSDV-LIVE 6 GB | epyc7 freed 20 GB, top writers 4 h: scan did not return | epyc8 freed 0 GB, top writers 4 h: SEAM-REVIEW-DB 11 GB, DIE-KV 9 GB, QC-MARKS-SLE 8 GB, QC-MARKS-SLW 2 GB, SIGN-KV2 2 GB | epyc9 freed 0 GB, top write
- 2026-12-23 01:26 PST DIED [QC-REBUILD] ot-run oth-ubuntu-298471-1798017371 on mighty-parakeet: rc=1 after 607 s, ended 09:26:15, log /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a/dt.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a --mem 64 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude/r | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./dt.log: ot-run: DRAIN: epyc13 DRAINING
- 2026-12-23 01:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-23 01:26 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2946195-1798017950 on outgoing-giraffe: rc=1 after 50 s, ended 09:26:37, log /srv/opentallas-scratch3/claude/S81-START-PROVIDER/r360m/solve_m.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8 --dir /srv/opentallas-scratch3/claude/S81-START-PROVIDER/r360m -- bash /srv/opentallas-scratch3/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./solve_m.otr
- 2026-12-23 01:28 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-2866065-1798017777 on outgoing-giraffe: rc=1 after 340 s, ended 09:28:34, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed__r2/rep/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed__r2/rep --mem 48 --threads 8 -- docker run  | class=TOOL-TRACEBACK cause=OT-RUN-
- 2026-12-23 01:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3044147-1798018107 on tolerant-swine: rc=1 after 892 s, ended 01:29:07, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/ndpy_src.ot.log, cmd: --mem 60 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2 -- bash /srv/opentallas-scratch2/claude/S81-DSDV- | class=RAIL-KILL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default)
- 2026-12-23 01:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3044104-1798018107 on tolerant-swine: rc=1 after 895 s, ended 01:29:10, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/ndpy_land.ot.log, cmd: --mem 60 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2 -- bash /srv/opentallas-scratch2/claude/S81-DSDV- | class=RAIL-KILL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default
- 2026-12-23 01:30 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-983969 on renewed-glider: rc=78 after 2 s, ended 09:30:07, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch
- 2026-12-23 01:30 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-3335697-1798014374 on loved-redfish: rc=1 after 3866 s, ended 09:30:36, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach/solve_reg151.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach -- env TOOLS=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE .
- 2026-12-23 01:30 PST DIED [HEAD-DRC-FIX] ot-run otrun-outgoing-giraffe-3049240 on outgoing-giraffe: rc=78 after 3 s, ended 09:30:48, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hse3_m8/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hse3_m8 --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-23 01:30 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wo 5_2_route [DRT] epyc7: iteration-3 violations 4951 (> 1500); render render-skipped: MemAvailable 97 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. E
- 2026-12-23 01:30 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: exit 5 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 01:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_sys_c PLACE-GP: WNS -644.4 ps, TNS -25567, 55 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_sys_c_1222225005/gen/kv3_sys_c/vis_rev
- 2026-12-23 01:32 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3092030-1798018367 on outgoing-giraffe: rc=1 after 6 s, ended 09:32:50, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hse3_m8/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hse3_m8 --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/op | class=SETUP cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: FileNo
- 2026-12-23 01:35 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 6924 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: lanes/.tally.last lanes/ALERTS-DISK.txt lanes/posts/COUNT-AUDIT-HGIV6-DIEFIT-DRYDIFF-1220.diff lanes/posts/COUNT-AUDIT-HGIV6-DIEFIT-DRYDI
- 2026-12-23 01:36 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T00:08:30-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 01:40 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-1129318 on renewed-glider: rc=78 after 2 s, ended 09:40:09, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratc
- 2026-12-23 01:40 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-3048114-1798018243 on outgoing-giraffe: rc=1 after 577 s, ended 09:40:18, log /srv/opentallas-scratch3/claude/S81-START-PROVIDER/r360m/solve_m2.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8 --dir /srv/opentallas-scratch3/claude/S81-START-PROVIDER/r360m -- bash /srv/opentallas-scratch3/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./solve_m2.
- 2026-12-23 01:43 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-328573-1798016377 on loved-redfish: rc=2 after 2633 s, ended 09:43:19 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4s2/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4s2/gen | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLACE-
- 2026-12-23 01:43 PST DIED [S81-GROWTH-PLAN] ot-run otrun-loved-redfish-2075110 on loved-redfish: rc=78 after 5 s, ended 09:43:30, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/dierel.otrun, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN -- bash -c python3 -I dierel.py /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input dierel.
- 2026-12-23 01:43 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2013704-1797971758 on loved-redfish: rc=2 after 48471 s, ended 09:43:35 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6/otrun_grt.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6 -- bash -c docker run --rm | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_grt.l
- 2026-12-23 01:44 PST DIED [KV-WIDE] ot-run oth-ubuntu-1851255-1798018673 on loved-redfish: rc=127 after 384 s, ended 09:44:13, log none, cmd: --hosts epyc7 --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-WIDE/sta_ft/insp -- bash /srv/opentallas-scratch2/claude/KV-WIDE | class=SETUP cause=command could not start (rc 127)
- 2026-12-23 01:46 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (504): oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-11247
- 2026-12-23 01:51 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3892685-1798019295 on tolerant-swine: rc=1 after 186 s, ended 01:51:12, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c e | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-23 01:52 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 1af85f51f0e7: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 01:52 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2291676-1798019284 on loved-redfish: rc=2 after 256 s, ended 09:52:16, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB/ot-run.log, cmd: --mem 200 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB --hosts epyc7  | class=DESIGN-FAIL cause=ot-run: ADMI
- 2026-12-23 01:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (7 new): epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current 9fefb77d3402 != hub 1af85f51f0e7 ; epyc13 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc13: rt/current 9fefb77d3402 != hub 1af85
- 2026-12-23 01:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 3d792fa702db != hub 9fefb77d3402 ; epyc9: rt/current f4dd972f2d23 != hub 9fefb77d3402
- 2026-12-23 01:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 01:52 PST: 136 running jobs, PROGRESSING 127, PLATEAU 0, SLOW 3, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 01:56 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4186890-1798019687 on tolerant-swine: rc=2 after 138 s, ended 01:56:55, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c e | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERR
- 2026-12-23 01:59 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2676067-1798017356 on outgoing-giraffe: rc=1 after 2611 s, ended 09:59:24, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctl_pv38/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctl_pv38 --mem 84 --threads 16 -- en | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-23 02:00 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 kit-class(es): f5 signoff [SILENT] intel3: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 57 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h 
- 2026-12-23 02:03 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2708270-1798019872 on loved-redfish: rc=1 after 964 s, ended 10:03:37, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/dt.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 48 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dt.log: subprocess.CalledProc
- 2026-12-23 02:03 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2056297-1798018976 on loved-redfish: rc=137 after 1254 s, ended 10:03:43, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes3/r1/route.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes3 --mem 64 --threads 8 -- docker run --rm --network none --memory 64g | class=OOM cause=mory on loved-redfish: SIMPLE_PEAK: MemAvailable 94 -
- 2026-12-23 02:04 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2659652-1798019789 on loved-redfish: rc=137 after 483 s, ended 10:04:26, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-23 02:04 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3295199-1798008096 on loved-redfish: rc=137 after 12179 s, ended 10:04:32, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p6C/otrun.log, cmd: --mem 95 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p6C -- /srv/opentallas-scratch2/claude/S81-COLUMNS | class=OOM cause=OT-RUN-EVIDENCE ./otrun.log: [INFO DRT-0267] cpu
- 2026-12-23 02:05 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T00:08:30-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 02:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14: rt/current 3d792fa702db != hub 00121af1783e ; epyc7: rt/current 1af85f51f0e7 != hub 00121af1783e ; epyc9: rt/current f4dd972f2d23 != hub 00121af1783e. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 02:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current 9fefb77d3402 != hub 1af85f51f0e7 ; epyc13 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc13: rt/current 9fefb77d3402 != hub 1af85f51f0e7 ; epyc14: rt/current 3d792fa702db != hub 1af85f51f0e7 ; epy
- 2026-12-23 02:08 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 28 GB, top writers 4 h: CLOSURE-SVC-LO 18 GB, S81-OUTLINE-FIT 16 GB, QC-REBUILD 10 GB, SIGN-QC-SLW 10 GB, S81-DSDV-LIVE 9 GB | epyc7 freed 20 GB, top writers 4 h: kw43-wave-1109 58 GB, DIE-HEAD 48 GB, CLOSURE-SVC-LO 22 GB, M11-SVC-HI 20 GB, S81-OUTLINE-FIT 17 GB | epyc8 freed 0 GB, top writers 4 h: QC-MARKS-SLE 17 GB, SEAM-REVIEW-
- 2026-12-23 02:09 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2546643-1798019626 on loved-redfish: rc=2 after 955 s, ended 10:09:34, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB2/ot-run.log, cmd: --mem 200 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB2 --hosts epyc7 | class=DESIGN-FAIL cause=ot-run: ADM
- 2026-12-23 02:09 PST DIED [QC-REBUILD] ot-run oth-ubuntu-324121-1798017449 on mighty-parakeet: rc=3 after 3137 s, ended 10:09:42, log /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a/rb --mem 100 --threads 8 -- python3 -I /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./check.log: ot-run: DRAIN: epyc1
- 2026-12-23 02:09 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-541897-1798020471 on tolerant-swine: rc=2 after 140 s, ended 02:09:58, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c e | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERRO
- 2026-12-23 02:12 PST DIED [DIE-HEAD] ot-run oth-ubuntu-3169920-1798020571 on loved-redfish: rc=1 after 153 s, ended 10:11:58, log /srv/opentallas-scratch2/claude/DIE-HEAD/prof/prof3_mesh.out, cmd: --mem 90 --threads 1 --disk 1 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PYTHONDONTWRITEBYTECODE=1 p | class=TOOL-TRACEBACK cause=ValueError: hd_mesh: bay (29376, 236520) has no cle
- 2026-12-23 02:12 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3155302-1798020547 on loved-redfish: rc=139 after 2613 s, ended 10:12:06, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/repw.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 48 --threads 8 -- docker run --rm -v /srv/opentallas-scratch2/cl | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./dt.log: OT-RUN-EVIDE
- 2026-12-23 02:12 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-3521783 on tolerant-swine: rc=78 after 4 s, ended 02:11:46, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/kit --hosts epyc8 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SET
- 2026-12-23 02:12 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-380404-1798014394 on tolerant-swine: rc=1 after 6364 s, ended 02:12:36, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/dts.ot.log, cmd: --mem 70 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2 -- bash /srv/opentallas-scratch2/claude/S81-DSDV- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_src/run.log: DRC_TRUTH marke

