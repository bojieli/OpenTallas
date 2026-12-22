# COORD snapshot 2026-12-22 10:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e7dfd37f28cd

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- AUTO-CLOSE agent ? last post 2026-12-22 10:14 RESULT
- FLEET-FIX agent ? last post 2026-12-22 10:13 KEEP-SWEEP
- SIGN-QC-SLW agent ? last post 2026-12-22 10:13 DIED
- M11-SVC-HI agent ? last post 2026-12-22 10:11 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 10:11 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 10:08 STATE
- HEAD-START-SOLVE agent ? last post 2026-12-22 10:07 DIED
- PIN-GAP agent ? last post 2026-12-22 10:07 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 10:06 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 10:06 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 10:06 DIED
- DIE-QC2 agent ? last post 2026-12-22 10:06 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 10:04 ALERT
- DIE-KV agent ? last post 2026-12-22 10:04 DIED
- SMELL-WATCH agent ? last post 2026-12-22 10:01 RENDER
- HEAD-REBUILD agent ? last post 2026-12-22 09:57 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 09:57 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 09:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 09:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-22 09:45 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 09:40 STATUS
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 09:38 HOURLY
- DIE-HEAD-PIPE agent ? last post 2026-12-22 09:36 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 09:17 HOURLY
- DIE-HEAD agent ? last post 2026-12-22 09:17 DIED
- EPYC7-TREE agent ? last post 2026-12-22 09:01 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 08:59 DIED
- QC-REBUILD agent ? last post 2026-12-22 08:56 STATUS
- SIGN-QC-SLE agent ? last post 2026-12-22 08:45 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 08:38 HOURLY
- SIGN-HEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 08:33 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 08:28 ALERT
- TRUTH-RECHECK agent ? last post 2026-12-22 08:19 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:55 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 07:53 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 07:49 DIED
- KV-HGI-WIDE agent ? last post 2026-12-22 07:42 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 07:38 DIED
- hub-git-sync agent ? last post 2026-12-22 07:32 FLEET
- S81-COLUMNS-1221 agent ? last post 2026-12-22 07:29 DIED
- VIEW-CANARY agent ? last post 2026-12-22 07:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 10:15 PST)
count_hourly (row 2026-12-22 10:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (276.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (276.4h) · owner S81-INT-R3
- [ ] STALE.KV 58 (cores 0, types 58) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1041.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (276.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (275h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (246.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (207.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2347 commits / missing none
- TOOLS-LAG qwen_kvsys 6 commits / missing none
- TOOLS-LAG s81 2891 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 10:05 | tolera L11.02/112 units0 free292G | loved- L152.80/96 units35 free1229G | outgoi L80.26/96 units23 free51G | renewe L190.28/96 units61 free245G | civil- L140.70/96 units34 free143G | mighty L227.42/96 units60 free390G | exact- L136.12/96 units38 free159G | helped L151.79/112 units32 free255G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    10:15:24 up 59 days,  5:55, 197 users,  load average: 18.19, 16.99, 15.08

## ot-run status
    ot-run status: localhost admits 809 GB (avail 938, reserve 0, fresh 0, peak 0) load 18/112 run 3 threads 19/112 root 80% scratch 293 GB
    epyc7 admits 194 GB (avail 296, reserve 0, fresh 0, peak 563.2) load 160/96 waiters 20:649 GB oldest 2.4 h run 35 threads 767/96 root 41% scratch 1196 GB
    epyc8 admits 609 GB (avail 734, reserve 0, fresh 0, peak 124.8) load 85/96 run 21 threads 382/96 root 67% scratch 52 GB DRAINING (52 of 90 GB, new job dirs refu
    epyc9 admits 100 GB (avail 228, reserve 0, fresh 0, peak 642.5) load 192/96 waiters 6:144 GB oldest 0.0 h run 56 threads 940/96 root 69% scratch 206 GB
    epyc10 admits 95 GB (avail 221, reserve 0, fresh 0, peak 149.4) load 155/96 waiters 5:403 GB oldest 3.1 h run 33 threads 592/96 root 75% scratch 135 GB
    epyc13 admits 30 GB (avail 121, reserve 0, fresh 0, peak 696.4) load 213/96 waiters 6:344 GB oldest 4.0 h run 55 threads 674/96 root 65% scratch 383 GB
    epyc14 admits 239 GB (avail 413, reserve 0, fresh 0, peak 238.3) load 150/96 waiters 6:385 GB oldest 0.1 h run 39 threads 392/96 root 20% scratch 141 GB
    intel3 admits 64 GB (avail 173, reserve 0, fresh 0, peak 127.4) load 152/112 waiters 1:16 GB oldest 0.0 h run 35 threads 397/112 root 8% scratch 248 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 10:11:44 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 8 commits / missing none
    2026-12-22 10:11:44 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2347 commits / missing none
    2026-12-22 10:12:26 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 2, 'RESUMED': 0}
    2026-12-22 10:12:26 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 41.3s (after 25 launch(es))
    2026-12-22 10:12:27 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 10:12:35 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 276.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 276.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 09:40 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-4032797-1797961154 on renewed-glider: rc=1 after 96 s, ended 17:40:46, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab/ctl4.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s8x_btab --mem 24 --threads 16 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl4.log: - drc: NOT RUN 
- 2026-12-22 09:42 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (253): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 09:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): t4att10_gp01 3_5_place_dp [SILENT] epyc10: log silent 1.0 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_gp01/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also 
- 2026-12-22 09:46 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t6 sdc_lint [SILENT] epyc9: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_spread/gen/dsdv_slice_c1x_C__t6/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT
- 2026-12-22 09:46 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-876024-1797960748 on mighty-parakeet: rc=1 after 850 s, ended 17:46:32, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR --mem 40 --threads 8 -- env OT_LANE=HEAD-REBUILD python3 - | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/v/drc_
- 2026-12-22 09:47 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-723967-1797951067 on mighty-parakeet: rc=1 after 10558 s, ended 17:47:02, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f/so_orig.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f --mem 40 --threads 16 -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./s
- 2026-12-22 09:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 193 containers {'NO-PROGRESS': 4, 'YOUNG': 139, 'NO-DATA': 21, 'KEEP': 18, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 19.3 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 09:49 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4148512-1797961410 on renewed-glider: rc=2 after 351 s, ended 17:49:12 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3/otrun_grt.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3 -- bash -c docker run --rm | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./otrun_gr
- 2026-12-22 09:49 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-504896-1797941252 on mighty-parakeet: rc=137 after 20541 s, ended 17:49:49 env=wave+1, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_t10/trial.launch.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_t10/gen/dsdv_slice_c1x_C__t10 -- env OT_STAGE=1 ba | class=OOM cause=bash: line 2: 504896 Killed BASH_
- 2026-12-22 09:51 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3262676-1797956326 on mighty-parakeet: rc=3 after 5545 s, ended 17:51:05, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/cbx_q10__cl89936551_h/run.out, cmd: --mem 40 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/cbx_q10__cl89936551_h -- /srv/opental | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opent
- 2026-12-22 09:52 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1832767-1797954122 on mighty-parakeet: rc=137 after 8069 s, ended 17:51:58, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t5_R4_cow.launch.log, cmd: --priority die --mem 128 --threads 8 --hosts epyc13,epyc9 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1 | class=OOM cause=bash: line 2: 1832767 Killed BASH_ENV=/sr
- 2026-12-22 09:52 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3140762-1797961306 on loved-redfish: rc=137 after 640 s, ended 17:52:12, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_kv512_D2_cow7.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3140762 Killed BASH_ENV=/s
- 2026-12-22 09:52 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3149657-1797961315 on loved-redfish: rc=137 after 632 s, ended 17:52:13, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t10_R2_cow7.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3149657 Killed BASH_ENV=/srv
- 2026-12-22 09:52 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3110600-1797936220 on civil-redfish: rc=21 after 25736 s, ended 17:52:30 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t4_att/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc10 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t4_a | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_ds
- 2026-12-22 09:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 09:52 PST: 197 running jobs, PROGRESSING 175, PLATEAU 2, SLOW 9, NO-PROGRESS 11, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 09:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current 99f9e89154e9 != hub eac842b3990b. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 09:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc10 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc8: rt/current 99f9e89154e9 != hub 6a993403d9bc
- 2026-12-22 09:52 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3377300-1797961719 on loved-redfish: rc=4 after 273 s, ended 17:52:55, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/runs/k1vt2b.client.log, cmd: --mem 50 --threads 6 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=rc 4 after 273 s; the log holds only
- 2026-12-22 09:53 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3269082-1797956336 on mighty-parakeet: rc=3 after 5676 s, ended 17:53:27, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/cbn_q11__cl49ae4555/run.out, cmd: --mem 40 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/cbn_q11__cl49ae4555 -- /srv/opentalla | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opental
- 2026-12-22 09:53 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-292370-1797950142 on mighty-parakeet: rc=137 after 11883 s, ended 17:53:24, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_kv512_D2_cow.launch.log, cmd: --priority die --mem 128 --threads 8 --hosts epyc13,epyc9 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1 | class=OOM cause=bash: line 2: 292370 Killed BASH_ENV=/
- 2026-12-22 09:53 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-984089-1797951532 on mighty-parakeet: rc=137 after 10493 s, ended 17:53:25, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t10_R2_cow.launch.log, cmd: --priority die --mem 128 --threads 8 --hosts epyc13,epyc9 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1 | class=OOM cause=bash: line 2: 984089 Killed BASH_ENV=/sr
- 2026-12-22 09:53 PST DIED [DIE-KV] ot-run oth-ubuntu-37168-1797961623 on renewed-glider: rc=1 after 417 s, ended 17:53:55, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11.run, cmd: --mem 110 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9 -- bash combo_c11.sh | class=RUNTIME-INPUT-MISSING cause=combo_c11.sh: line 5: /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/bin/lib.sh:
- 2026-12-22 09:54 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3396898-1797956575 on mighty-parakeet: rc=3 after 5529 s, ended 17:54:58, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/hd_serdes/run.out, cmd: --mem 40 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/hd_serdes -- /srv/opentallas-scratch2 | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opentallas-scratc
- 2026-12-22 09:56 PST DIED [DIE-QC2] ot-run oth-ubuntu-3411056-1797961767 on loved-redfish: rc=1 after 437 s, ended 17:56:29, log /srv/opentallas-scratch2/claude/DIE-QC2/kit2/otrun.log, cmd: --mem 150 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- bash /srv/opentallas-scratch2/claude/DI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit2/kit.log: ValueError: reset bound re
- 2026-12-22 09:57 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-186913-1797959108 on mighty-parakeet: rc=1 after 3118 s, ended 17:57:00, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/k3kit.otrun.log, cmd: --priority die --mem 58 --threads 8 --disk 60 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentalla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/k3kit
- 2026-12-22 09:57 PST DIED [PR-REVIEW-2] ot-run oth-ubuntu-180869-1797961963 on loved-redfish: rc=1 after 1288 s, ended 17:57:46, log /srv/opentallas-scratch2/claude/PR-REVIEW-2/o704.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r704.sh | class=TEST-FAIL cause=RED flush skipped 1 failed in 0.74s | evidence=./o704.otrun.log: OT-RUN-EVIDENCE ./o704.otru
- 2026-12-22 09:57 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-350689 on renewed-glider: rc=78 after 4 s, ended 17:57:52, log none, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/dchn --mem 12 --threads 2 -- bash -c docker run --rm --network none --memor | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad looks like an emp
- 2026-12-22 09:57 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-346955-1797962263 on loved-redfish: rc=2 after 293 s, ended 17:57:49, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t10_R2_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_120 | class=DESIGN-FAIL cause=ROW-GATE PREFLIGHT FAIL lane=S81-DSDV-D
- 2026-12-22 09:57 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-346956-1797962263 on loved-redfish: rc=2 after 289 s, ended 17:57:50, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_kv512_D2_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_120 | class=DESIGN-FAIL cause=ROW-GATE PREFLIGHT FAIL lane=S81-DSDV
- 2026-12-22 09:57 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-346964-1797962263 on loved-redfish: rc=2 after 304 s, ended 17:57:51, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t4_C1_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_120 | class=DESIGN-FAIL cause=ROW-GATE PREFLIGHT FAIL lane=S81-DSDV-DE
- 2026-12-22 09:57 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-348126-1797962264 on loved-redfish: rc=2 after 300 s, ended 17:57:52, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t5_R4_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_120 | class=DESIGN-FAIL cause=ROW-GATE PREFLIGHT FAIL lane=S81-DSDV-DE
- 2026-12-22 09:58 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3489329-1797961868 on loved-redfish: rc=1 after 451 s, ended 17:58:25, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/runs/emit_ref.client.log, cmd: --mem 24 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./runs/
- 2026-12-22 09:58 PST DIED [DIE-KV] ot-run otrun-loved-redfish-3779672 on loved-redfish: rc=78 after 4 s, ended 17:58:29, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11.run2, cmd: --mem 170 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc7 -- bash combo_c11.sh | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11.sh exists on non
- 2026-12-22 10:00 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3825308-1797962380 on loved-redfish: rc=1 after 58 s, ended 18:00:23, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/runs/emit_ref.client.log, cmd: --mem 24 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./runs/emit_ref.client.l
- 2026-12-22 10:00 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): p2 regrid2 [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 10:01 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t3 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t3m11/gen/dsdv_slice_c1x_C__t3/vis_review/place-gp-1222-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-22 10:01 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-LEP0N, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: headlep0n_tapbal PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-LEP0N/hd_lep0N_1222073708_tapbal/gen/hd_lep0N/vis_review/place-gp-1222-1000PST (floorplan.png, density.png, SMELL
- 2026-12-22 10:04 PST DIED [DIE-KV] ot-run oth-ubuntu-1971469-1797962636 on renewed-glider: rc=1 after 62 s, ended 18:04:24, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11b.run, cmd: --mem 30 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9,epyc14,epyc7 -- bash combo_c11b.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./c11/chain/combo.log: tap_terminals.MissingTerminal: 13 di
- 2026-12-22 10:04 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 3226 min, rt/current d943f5afc6e4: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 10:04 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3354087-1797961684 on loved-redfish: rc=139 after 1016 s, ended 18:04:51, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q00_s2/est/est.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q00_s2/est --mem 32 --threads 8 -- docker run --rm --network none --mem | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./est.log: 13
- 2026-12-22 10:05 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2867730-1797957548 on renewed-glider: rc=1 after 5199 s, ended 18:05:43 env=wave+5, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/so1.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so1.log: - hold_ff: FA
- 2026-12-22 10:06 PST DIED [DIE-QC2] ot-run oth-ubuntu-3760425-1797962269 on loved-redfish: rc=1 after 513 s, ended 18:06:10, log /srv/opentallas-scratch2/claude/DIE-QC2/kit2/otrun.log, cmd: --mem 150 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- bash /srv/opentallas-scratch2/claude/DI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit2/kit.log: ValueError: landing route 
- 2026-12-22 10:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1505126-1797959019 on outgoing-giraffe: rc=1 after 5590 s, ended 18:06:13, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl49ae4555/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl49ae4555 --mem 128 --threads 8 -- env OT_LANE=SIGN-QC-REST pytho | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-22 10:06 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-4076221-1797962752 on loved-redfish: rc=1 after 37 s, ended 18:06:15, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/runs/emit_ref2.client.log, cmd: --mem 24 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./runs/emit_ref2.client
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3943213-1797962546 on loved-redfish: rc=137 after 259 s, ended 18:06:33, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t4_C1_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3943213 Killed BASH_ENV=/srv/op
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3949226-1797962549 on loved-redfish: rc=137 after 258 s, ended 18:06:36, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t5_R4_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3949226 Killed BASH_ENV=/srv/op
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3954125-1797962554 on loved-redfish: rc=137 after 258 s, ended 18:06:39, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t10_R2_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3954125 Killed BASH_ENV=/srv/o
- 2026-12-22 10:06 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1612105-1797952222 on civil-redfish: rc=1 after 10582 s, ended 18:06:40, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-22 10:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3956648-1797962557 on loved-redfish: rc=137 after 258 s, ended 18:06:43, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_kv512_D2_b5.launch.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- s | class=OOM cause=bash: line 2: 3956648 Killed BASH_ENV=/srv
- 2026-12-22 10:07 PST DIED [PIN-GAP] ot-run oth-ubuntu-3850965-1797962409 on loved-redfish: rc=1 after 453 s, ended 18:07:36, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3 -- docker run --rm --network none --memory 16g  | class=NO-LOG cause=rc 1 after 453 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:07 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-4121890-1797962817 on loved-redfish: rc=1 after 60 s, ended 18:07:43, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/runs/emit_ref3.client.log, cmd: --mem 24 --threads 4 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./runs/emit_ref3.client
- 2026-12-22 10:08 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current 99f9e89154e9 != hub d943f5afc6e4. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 10:08 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current 99f9e89154e9 != hub eac842b3990b
- 2026-12-22 10:10 PST DIED [S81-START-PROVIDER] ot-run otrun-mighty-parakeet-1811311 on mighty-parakeet: rc=78 after 4 s, ended 18:10:14, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a3s/solve3.join.otrun.log, cmd: --mem 6 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- -- bash /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: interpreter -- n
- 2026-12-22 10:11 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1981772-1797952988 on civil-redfish: rc=2 after 10085 s, ended 18:11:09 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: ma
- 2026-12-22 10:11 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-1841219-1797963087 on mighty-parakeet: rc=1 after 29 s, ended 18:11:51, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a3s/solve3.join.otrun.log, cmd: --mem 6 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./a3s/solve3
- 2026-12-22 10:11 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-1675257-1797962637 on mighty-parakeet: rc=1 after 483 s, ended 18:11:55, log none, cmd: --mem 4 --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2/claude | class=NO-LOG cause=rc 1 after 483 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./
- 2026-12-22 10:13 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2180466-1797963179 on loved-redfish: rc=1 after 384 s, ended 18:13:42 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62/so_orig.log, cmd: --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62 --mem 60 --threads 16 -- env OT_AUTO_EX | class=RUNTIME-INPUT-MISSING cause=SIGNOFF WAR
- 2026-12-22 10:13 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (272): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 10:14 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_dsdv_slice_lepe_nh_mus_C__t1: FAILED: setup: RESTORE: no gain: margin -787.34 -> -664.19, failing ends 17018 -> 17023 (5881 setup ends, 11137 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -829.34, "setup_ends_below_gate": 5881, "internal_hold_wns_ps": -375.78, "internal_hold_ends": 11137, 

