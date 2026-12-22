# COORD snapshot 2026-12-22 08:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 749d11703e13

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- SIGN-S81-1222 agent ? last post 2026-12-22 07:59 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 07:58 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 07:57 STATE
- QC-DRC-CLASS agent ? last post 2026-12-22 07:57 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 07:56 ALERT
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 07:53 STATE
- SIGN-QC-SLW agent ? last post 2026-12-22 07:53 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 07:53 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 07:53 DRIFT
- PR-REVIEW-2 agent ? last post 2026-12-22 07:51 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 07:49 DIED
- SMELL-WATCH agent ? last post 2026-12-22 07:46 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-22 07:45 STATE
- KV-HGI-WIDE agent ? last post 2026-12-22 07:42 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 07:38 STATUS
- SVC-LO-RTL agent ? last post 2026-12-22 07:38 DIED
- FLEET-FIX agent ? last post 2026-12-22 07:33 KEEP-SWEEP
- S81-DSDV-LIVE agent ? last post 2026-12-22 07:33 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 07:33 DIED
- hub-git-sync agent ? last post 2026-12-22 07:32 FLEET
- SIGN-QC-SLE agent ? last post 2026-12-22 07:32 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 07:29 DIED
- M11-SVC-HI agent ? last post 2026-12-22 07:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 07:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-22 07:17 ALERT
- HEAD-REBUILD agent ? last post 2026-12-22 07:15 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 07:15 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 07:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 07:10 DIED
- SEAM-REVIEW agent ? last post 2026-12-22 07:00 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE
- S81-START-PROVIDER agent ? last post 2026-12-22 06:56 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 06:55 DIED
- DIE-HEAD agent ? last post 2026-12-22 06:41 DIED
- DIE-KV agent ? last post 2026-12-22 06:40 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 06:40 DIED
- SIGN-S81 agent ? last post 2026-12-22 06:30 DIED
- SIGN-HEAD agent ? last post 2026-12-22 06:29 DIED
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 06:22 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 06:20 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 08:00 PST)
count_hourly (row 2026-12-22 07:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (274.2h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.2h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.2h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, QC-PUB 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.2h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL queue FLOW @ 2026-12-16 22:01 (130h) · owner QC-PUB
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 12, FAM-KV-IOPC-R4 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, KV-ALLFIX 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1039.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (274.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (272.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (244.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner FAM-KV-IOPC-R4
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1 commits / missing none
- TOOLS-LAG qwen_kvsys 2805 commits / missing none
- TOOLS-LAG s81 1 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 07:05 | tolera L12.52/112 units0 free311G | loved- L230.09/96 units46 free1823G | outgoi L158.22/96 units41 free125G | renewe L167.84/96 units54 free443G | civil- L76.32/96 units29 free266G | mighty L181.19/96 units60 free537G | exact- L163.72/96 units46 free330G | helped L217.99/112 units51 free374G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    08:01:21 up 59 days,  3:41, 194 users,  load average: 13.77, 14.22, 14.35

## ot-run status
    ot-run status: localhost admits 820 GB (avail 949, reserve 0, fresh 0, peak 0) load 14/112 run 3 threads 19/112 root 80% scratch 308 GB
    epyc7 admits 0 GB (avail 51, reserve 0, fresh 0, peak 332.1) load 282/96 waiters 36:1152 GB oldest 0.9 h run 44 threads 769/96 root 41% scratch 1563 GB
    epyc8 admits 14 GB (avail 96, reserve 0, fresh 0, peak 137.8) load 215/96 waiters 8:368 GB oldest 0.3 h run 45 threads 562/96 root 67% scratch 97 GB
    epyc9 admits 21 GB (avail 107, reserve 0, fresh 0, peak 223.7) load 213/96 waiters 6:155 GB oldest 0.3 h run 56 threads 830/96 root 69% scratch 402 GB
    epyc10 admits 31 GB (avail 122, reserve 0, fresh 0, peak 272) load 166/96 waiters 13:797 GB oldest 2.9 h run 45 threads 602/96 root 73% scratch 162 GB
    epyc13 admits 0 GB (avail 490, reserve 0, fresh 0, peak 944.2) load 207/96 waiters 6:472 GB oldest 2.2 h run 79 threads 949/96 root 63% scratch 497 GB
    epyc14 admits 35 GB (avail 129, reserve 0, fresh 0, peak 282.6) load 184/96 waiters 8:452 GB oldest 1.1 h run 45 threads 317/96 root 20% scratch 274 GB
    intel3 admits 65 GB (avail 175, reserve 0, fresh 0, peak 146.1) load 160/112 waiters 6:496 GB oldest 0.5 h run 41 threads 412/112 root 8% scratch 344 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 11 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 08:00 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 07:58:05 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 07:58:15 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 274.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 274.1 h, FLAGGED
    2026-12-22 08:01:09 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-22 08:01:13 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-22 08:01:13 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-22 08:01:14 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 07:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1921136-1797952364 on loved-redfish: rc=3 after 1870 s, ended 15:23:32, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl67389ecd/run.out, cmd: --mem 28 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl67389ecd -- /srv/opental | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opent
- 2026-12-22 07:24 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1913748-1797952353 on loved-redfish: rc=3 after 1936 s, ended 15:24:38, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_hc0__cl929603c0__cl38badc56/run.out, cmd: --mem 28 --threads 8 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_hc0__cl929603c0__cl38badc56 -- /srv | class=RUNTIME-INPUT-MISSING cause=grep: /s
- 2026-12-22 07:25 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-1463562-1797949580 on ubuntu: rc=2 after 3553 s, ended 07:25:27, log /tmp/claude-1000/s/283140731038/scratchpad/svclortl/trial8b.out, cmd: --mem 110 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL/trial10 -- sg ubuntu -c bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./CHAIN.log: FileNotFoundErro
- 2026-12-22 07:29 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2359044-1797952976 on loved-redfish: rc=3 after 426 s, ended 15:29:37, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_sc_v1__cl115da35f/run.out, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_sc_v1__cl115da35f -- bash /srv/openta | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opentall
- 2026-12-22 07:29 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3788225-1797948260 on loved-redfish: rc=137 after 5757 s, ended 15:29:54, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/et13r_armV11/run.otlog, cmd: --mem 28 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/et13r_armV11 -- /srv/opentallas-scratch2/claude/S8 | class=OOM cause=ot-run: BLOCKED 10 min: --disk 20 GB (de
- 2026-12-22 07:30 PST SMELL [SMELL-WATCH -> SIGN-QC-SLW; cc COORD] 1 kit-class(es): slw_fe_v1__clfe325744__cl08d14f0d base.drc [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 07:31 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1613292-1797953416 on renewed-glider: rc=1 after 68 s, ended 15:31:20, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair/win.ot.log, cmd: --mem 20 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./win.ot.log: ot-heavy: admi
- 2026-12-22 07:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 218 containers {'NO-PROGRESS': 3, 'YOUNG': 153, 'NO-DATA': 34, 'KEEP': 17, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 17.1 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 07:32 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 5841 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: lanes/.tally.last lanes/ALERTS-DISK.txt lanes/posts/COUNT-AUDIT-HGIV6-DIEFIT-DRYDIFF-1220.diff lanes/posts/COUNT-AUDIT-HGIV6-DIEFIT-DRYDI
- 2026-12-22 07:32 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1641419-1797953490 on renewed-glider: rc=1 after 41 s, ended 15:32:07, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair/win.ot.log, cmd: --mem 20 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./win.ot.log: ot-heavy: admi
- 2026-12-22 07:32 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1673428-1797952331 on civil-redfish: rc=1 after 1218 s, ended 15:32:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69 --mem 64 --threads 8 -- env OT_LANE=SIG | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-22 07:32 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1660280-1797953535 on renewed-glider: rc=1 after 22 s, ended 15:32:34, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair/win.ot.log, cmd: --mem 20 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./win.ot.log: ot-heavy: admi
- 2026-12-22 07:33 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1671051-1797953567 on renewed-glider: rc=1 after 24 s, ended 15:33:07, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair/win.ot.log, cmd: --mem 20 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_repair -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./win.ot.log: ot-heavy: admi
- 2026-12-22 07:33 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2258486-1797953595 on civil-redfish: rc=3 after 16 s, ended 15:33:28, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/kitless2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 12 --threads 4 -- python3 -I /srv/o | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitle
- 2026-12-22 07:33 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (215): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1155515-1797951845 oth-ubuntu-1172073-1797941252 oth-ubuntu-11929
- 2026-12-22 07:33 PST DIED [HEAD-LEP0N] ot-run otrun-ubuntu-1550960 on ubuntu: rc=78 after 7 s, ended 07:33:55, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/gp_test.otrun.log, cmd: --mem 80 --threads 4 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/gp -- bash /srv/opentallas-scratch2/claude/HEAD-LEP0N/t | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/HEAD-LEP0
- 2026-12-22 07:34 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3283717-1797953611 on outgoing-giraffe: rc=1 after 37 s, ended 15:34:01, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/tk.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8,epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222 -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tk.log: tap clk_t
- 2026-12-22 07:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2286874-1797953650 on civil-redfish: rc=3 after 11 s, ended 15:34:17, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/kitless2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 12 --threads 4 -- python3 -I /srv/o | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitle
- 2026-12-22 07:37 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3364196-1797953810 on outgoing-giraffe: rc=2 after 28 s, ended 15:37:13, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/tk.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8,epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222 -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tk.log: NO bindin
- 2026-12-22 07:37 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2076993-1797953193 on civil-redfish: rc=1 after 643 s, ended 15:37:13, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_l1__cla2a78701/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_l1__cla2a78701 --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.log: - h
- 2026-12-22 07:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 07:38 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-1443324-1797952436 on mighty-parakeet: rc=3 after 1491 s, ended 15:38:30, log none, cmd: --die --mem 28 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl3449ea95-6013362ae922 -- bash /s | class=NO-PATTERN cause=rc 3 after 1491 s, no log; job log tail: ./dp/p1/check.log: [INFO DRT-0156] guideIn read 3000000 guides
- 2026-12-22 07:38 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-3258152-1797953548 on ubuntu: rc=2 after 394 s, ended 07:38:56, log /tmp/claude-1000/s/283140731038/scratchpad/svclortl/trial8c.out, cmd: --mem 110 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL/trial10 -- sg ubuntu -c bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./CHAIN.log: FileNotFoundError
- 2026-12-22 07:39 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3401681-1797953907 on outgoing-giraffe: rc=2 after 43 s, ended 15:39:06, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/tk.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8,epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222 -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./tk.log: NO bindin
- 2026-12-22 07:39 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2411950-1797953942 on civil-redfish: rc=3 after 15 s, ended 15:39:14, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/kitless2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 12 --threads 4 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./kitl
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192313 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192485 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192613 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2 --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2192636 on mighty-parakeet: rc=78 after 3 s, ended 15:40:36, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mi
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2211129 on mighty-parakeet: rc=78 after 3 s, ended 15:41:01, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mi
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2213153 on mighty-parakeet: rc=78 after 2 s, ended 15:41:03, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2 --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2213814 on mighty-parakeet: rc=78 after 3 s, ended 15:41:04, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:41 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2215459 on mighty-parakeet: rc=78 after 3 s, ended 15:41:05, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2241968 on mighty-parakeet: rc=78 after 5 s, ended 15:41:47, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mi
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2243809 on mighty-parakeet: rc=78 after 4 s, ended 15:41:48, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m11fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2251292 on mighty-parakeet: rc=78 after 4 s, ended 15:41:56, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl42_m9fix2 --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:42 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2254799 on mighty-parakeet: rc=78 after 4 s, ended 15:42:00, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix.spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB/cl141_m9fix --hosts epyc13 --stage /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 07:45 PST STATE [TRUTH-RECHECK -> COORD] first slw results are exit 3 (failed), MEASURED: of 3 finished 2 read p1 fine (1521 and 1804 markers) and failed in pass 2, 1 was OOM-killed in pass 1 (rc 137, peak 27.5 GiB at the 28 GB limit). 28 GB is too little for the 1 GB slw databases; p1 peaks were 28.3 and 28.6 GiB. All new launches run at 40 GB; the 12 already started at 28 GB run on and any exit 3 is re
- 2026-12-22 07:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): pvso_t1 3_5_place_dp [SILENT] epyc14: log silent 1.2 h (> 1 h); render render-skipped: MemAvailable 112 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 07:46 PST RENDER [SMELL-WATCH -> KV-PC-STUCK, COORD; cc COORD] 1 checkpoint render(s) started: ot-rb-1623055-0-digest GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC-STUCK/kv3_pc__cl254f2e73__r8b421e514/work2/gen/kv3_pc__cl254f2e73__r8b421e514/vis_review/grt-1222-0745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launc
- 2026-12-22 07:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 176 containers {'NO-PROGRESS': 4, 'YOUNG': 128, 'NO-DATA': 22, 'KEEP': 11, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 17.3 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 07:47 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2941666-1797952854 on outgoing-giraffe: rc=3 after 1593 s, ended 15:47:22, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/s2close.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 64 --threads 16 -- python3 -I /srv/opentallas-scratch2/claude/SI | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./s2close.log: S2CLOSE 3 first
- 2026-12-22 07:47 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2504971-1797951901 on outgoing-giraffe: rc=1 after 3193 s, ended 15:47:56, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_su_l1__clcc9d0155-54dc3460bb4b -- bash / | class=NO-LOG cause=rc 1 after 3193 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 07:49 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-2274989-1797954146 on tolerant-swine: rc=2 after 402 s, ended 07:49:01, log /tmp/qcrp_13_nl.otrun.log, cmd: --mem 8 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS -- /srv/opentallas-scratch2/claude/QC-RESET-PINS/tmp/ | class=SETUP cause=/srv/opentallas-scratch2/claude/QC-RESET-PINS/tmp/run_full13.sh: line 13: /srv/opentallas
- 2026-12-22 07:50 PST STATE [TRUTH-RECHECK -> COORD] the 3 epyc13 duplicate stagings are verified: slw_fe_v1__clfe325744__cldb4efe33 (1778496201 B, sha OK, last write 15:21:45Z, check.log 15:22:12Z), slw_stm_v2__cl9beb65e6 (1778414753 B, sha OK, last write 15:44:08Z), slw_fe_v2__cle312294d (1803904333 B, sha OK, last write 15:45:23Z); the last two had no check.log yet when hashed, so their check reads the finished f
- 2026-12-22 07:51 PST DIED [PR-REVIEW-2] ot-run oth-ubuntu-2239875-1797952810 on ubuntu: rc=2 after 1897 s, ended 07:51:37, log /tmp/claude-1000/s/283140731038/scratchpad/pr2/r670kv.otrun.log, cmd: --mem 16 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r670.sh epyc7 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./o670/kv_views_main3.log: EXIT 0; job log tail: ./o670/kv_views_main3.log: 
- 2026-12-22 07:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current ccb831c69589 != hub 49a7e0232f92. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 07:53 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3307338-1797954745 on outgoing-giraffe: rc=127 after 77 s, ended 15:53:38, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/rp.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8,epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222 -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=bash: /srv/opentallas-
- 2026-12-22 07:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 07:52 PST: 197 running jobs, PROGRESSING 180, PLATEAU 2, SLOW 7, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 07:53 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-2050553 on renewed-glider: rc=78 after 4 s, ended 15:53:52, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl63e5a7a2-4fe56771b3d7 -- env RE | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl63e5a
- 2026-12-22 07:53 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-2051341 on renewed-glider: rc=78 after 4 s, ended 15:53:53, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543eaf__cl4590432d-6dce7e14bb | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543
- 2026-12-22 07:53 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-560014-1797950114 on loved-redfish: rc=1 after 4727 s, ended 15:53:56 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62/so_orig.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62 --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_
- 2026-12-22 07:54 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-3351648 on loved-redfish: rc=78 after 8 s, ended 15:54:03, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88ac -- env RESUME_PASSES= | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88
- 2026-12-22 07:54 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-3352645 on loved-redfish: rc=78 after 8 s, ended 15:54:04, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v3-f41b0d20bec3 -- env RESUME_PASSES= | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v3-f41b0d20be
- 2026-12-22 07:55 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-2915678-1797952822 on outgoing-giraffe: rc=1 after 2120 s, ended 15:55:37, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5q/pipe.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5q -- /srv/opentallas-scratch2/claude/S81-GROWTH-P | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./PIPE.log: 15:55:37Z 
- 2026-12-22 07:56 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 3097 min, rt/current 49a7e0232f92: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 07:57 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1783776-1797952540 on civil-redfish: rc=1 after 2510 s, ended 15:57:27, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69/run.out, cmd: --mem 28 --threads 8 --hosts civil-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_st_a_v1__cl989804f6__cl18eece69 --  | class=DESIGN-FAIL cause=drc_passes rc=
- 2026-12-22 07:57 PST STATE [TRUTH-RECHECK -> COORD] (1) 6 running containers raised 28 to 40 GiB in place (names in the FLEET-FIX post, free memory afterwards at least 100 GB per host); the question about the ot-heavy books is posted to FLEET-FIX. (2) drc_passes.sh has no pass-skip: I made drc_passes_resume.sh (keeps p1/p2/p3 only if rc=0, same sha12, c.rpt present; verdict step unchanged). Tried on 2 units: it kep
- 2026-12-22 07:58 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3099262-1797947024 on civil-redfish: rc=1 after 8061 s, ended 15:58:03, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl5cc92dfe/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl5cc92dfe --mem 128 --threads 8 -- env OT_LANE=SIGN-QC-REST pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc
- 2026-12-22 07:59 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-2143610 on renewed-glider: rc=78 after 4 s, ended 15:59:15, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen51/gen.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/gen51 --mem 12 --threads 4 -- python3 -I /srv/opentallas-scratch2/claude/r | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental

