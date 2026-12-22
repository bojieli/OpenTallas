# COORD snapshot 2026-12-22 06:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 118163147cc3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- SLE-CTL-RTL agent ? last post 2026-12-22 06:14 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 06:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 06:13 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 06:13 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 06:12 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 06:08 RESULT
- TRUTH-RECHECK agent ? last post 2026-12-22 06:06 STATE
- CLOSURE-SVC-LO agent ? last post 2026-12-22 06:05 DIED
- SIGN-HEAD agent ? last post 2026-12-22 06:05 DIED
- M11-SVC-HI agent ? last post 2026-12-22 06:04 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 06:04 DIED
- SMELL-WATCH agent ? last post 2026-12-22 06:01 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-22 06:00 STATE
- PR-REVIEW-2 agent ? last post 2026-12-22 05:59 DIED
- FLEET-FIX agent ? last post 2026-12-22 05:56 KEEP-SWEEP
- NOPROG-FIX-1115 agent ? last post 2026-12-22 05:52 STATE
- S81-OUTLINE-FIT agent ? last post 2026-12-22 05:47 START
- SVC-LO-RTL agent ? last post 2026-12-22 05:47 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 05:41 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 05:36 STATUS
- HEAD-LEP0N agent ? last post 2026-12-22 05:36 RESULT
- SEAM-REVIEW agent ? last post 2026-12-22 05:27 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT
- SIGN-QC-REST agent ? last post 2026-12-22 05:23 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 05:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-22 05:10 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 05:07 STATE
- KV-HGI-WIDE agent ? last post 2026-12-22 05:04 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 05:03 DIED
- rt-data agent ? last post 2026-12-22 04:54 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 04:47 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 04:28 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 04:21 DIED
- DIE-HEAD agent ? last post 2026-12-22 04:10 DIED
- DIE-KV agent ? last post 2026-12-22 04:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 04:08 DIED
- DIE-QC2 agent ? last post 2026-12-22 03:40 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 03:36 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 03:25 NEEDS-ACTION
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-22 03:22 DIED
- S81-SVC-PLAN agent ? last post 2026-12-22 03:20 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 03:17 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 06:15 PST)
count_hourly (row 2026-12-22 06:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (272.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (272.4h) · owner S81-INT-R3
- [ ] STALE.KV 58 (cores 0, types 58) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1037.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (272.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (271h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (242.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (203.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2783 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 06:05 | tolera L7.98/112 units0 free314G | loved- L231.97/96 units38 free2438G | outgoi L161.78/96 units42 free91G | renewe L171.36/96 units52 free493G | civil- L60.76/96 units28 free201G | mighty L197.22/96 units66 free599G | exact- L179.66/96 units45 free357G | helped L207.22/112 units45 free402G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    06:15:22 up 59 days,  1:55, 184 users,  load average: 11.56, 11.02, 11.25

## ot-run status
    ot-run status: localhost admits 810 GB (avail 940, reserve 0, fresh 0, peak 0) load 12/112 run 3 threads 19/112 root 80% scratch 317 GB
    epyc7 admits 150 GB (avail 305, reserve 0, fresh 0, peak 356.9) load 216/96 waiters 6:621 GB oldest 3.2 h run 39 threads 620/96 root 41% scratch 2384 GB
    epyc8 admits 143 GB (avail 276, reserve 0, fresh 0, peak 238) load 147/96 waiters 1:110 GB oldest 0.0 h run 41 threads 450/96 root 67% scratch 88 GB DRAINING (8
    epyc9 admits 76 GB (avail 191, reserve 0, fresh 0, peak 103.7) load 182/96 waiters 2:76 GB oldest 0.1 h run 53 threads 789/96 root 69% scratch 491 GB
    epyc10 admits 126 GB (avail 268, reserve 0, fresh 0, peak 187.9) load 90/96 waiters 7:552 GB oldest 1.5 h run 28 threads 416/96 root 72% scratch 289 GB
    epyc13 admits 433 GB (avail 740, reserve 0, fresh 0, peak 402.1) load 132/96 waiters 11:575 GB oldest 1.5 h run 47 threads 486/96 root 62% scratch 604 GB
    epyc14 admits 60 GB (avail 166, reserve 0, fresh 0, peak 92.4) load 174/96 waiters 3:164 GB oldest 0.1 h run 51 threads 445/96 root 20% scratch 349 GB
    intel3 admits 50 GB (avail 151, reserve 0, fresh 0, peak 230.5) load 173/112 waiters 3:140 GB oldest 0.1 h run 44 threads 471/112 root 8% scratch 392 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 06:13:22 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 0 commits / missing none
    2026-12-22 06:13:22 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-22 06:13:22 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 0 commits / missing none
    2026-12-22 06:13:28 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 4.8s (after 23 launch(es))
    2026-12-22 06:13:29 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 06:13:37 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 272.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 272.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 05:31 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): dsdv_slice_c1x_C__t10 sdc_lint [SILENT] epyc13: log silent 1.3 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_t10/gen/dsdv_slice_c1x_C__t10/smell_review/sdc_lint-1222-0530PST (rendering) | dsdv_slice_c3x_C__t1 sdc_lint [SILENT] epyc13: log silent 1.3 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude
- 2026-12-22 05:31 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t6 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6/gen/svc_hi_dsdv_svc_rs__t6/vis_review/place-gp-1222-0530PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-22 05:31 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2419321-1797945777 on outgoing-giraffe: rc=1 after 536 s, ended 13:31:47, log /srv/opentallas-scratch2/claude/SIGN-HEAD/dchn2/r1/v/drc_truth.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/dchn2 --mem 96 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: DRC_TR
- 2026-12-22 05:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 195 containers {'NO-PROGRESS': 6, 'YOUNG': 133, 'NO-DATA': 29, 'KEEP': 15, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 15.1 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 05:35 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-2857479-1797946492 on loved-redfish: rc=1 after 40 s, ended 13:35:28, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/et13/hr.otlog, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/et13 -- /srv/opentallas-scratch2/claude/S81-COLUMN | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./hC.log: Error: hC.tcl, 9 can
- 2026-12-22 05:36 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 05:36 PST RESULT [HEAD-LEP0N -> COORD] hd_lep0N step 1 facts, MEASURED (read-only STA on the setup-salvage db 9c649b1d45d5 with its own SPEF, TT 833 ps; epyc14 HEAD-LEP0N/facts/out/{fail_paths,groups,macros}.tsv, unit oth-ubuntu-1946406-1797945195, DO_NOT_COUNT). 370 failing ends by start -> end, worst ps / flight distance um: RX SRAM lane 0 (b0-b2) -> g_rxh.g_l[0].u_st 105 ends -147.8 / 700-884; TX SRAM
- 2026-12-22 05:36 PST STATE [TRUTH-RECHECK -> COORD] (1) VERSIONS (git, rt/current 09cf7ea0ef9): drc_truth.py df4946754fa0 = 5f1db4f 12-08 classifier v2; d0553ef5b09e = 3e704a8 12-17 only adds a bounded real-marker sample (no classification change); 5036f38f567b = #462 (12-21) + #510 power-via geometry in the dump; 21aacf1d72f8 = #588 (12-21) M6/M7 wide-wire spacing; afbc5313f50d = #592 (12-22 00:00): an M4/M5 two-n
- 2026-12-22 05:38 PST DIED [SLE-CTL-RTL] ot-run otrun-ubuntu-3810125 on ubuntu: rc=78 after 9 s, ended 05:38:52, log none, cmd: --mem 60 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SLE-CTL-RTL/sta -- ./run_sta.sh /srv/opentallas-scratch2/claude/SLE | class=NOT-RUN cause=NOT-RUN SETUP: interpreter ./run_sta.sh not found on this host (rc 127)
- 2026-12-22 05:39 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-816820-1797944667 on outgoing-giraffe: rc=1 after 2724 s, ended 13:39:31, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/seam/dtOld/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 64 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./seam/dtOld/drc_t
- 2026-12-22 05:39 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2133365-1797944512 on civil-redfish: rc=1 after 2264 s, ended 13:39:33, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_su_c/fs/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_su_c --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLE python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./fs/v/drc_truth.log: D
- 2026-12-22 05:41 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3953022-1797946789 on outgoing-giraffe: rc=1 after 135 s, ended 13:41:58, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B4/pipe.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B4 -- /srv/opentallas-scratch2/claude/S81-GROWTH-PL | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./PIPE.log: 13:41:57Z re
- 2026-12-22 05:42 PST DIED [PR-REVIEW-2] ot-run otrun-ubuntu-4005640 on ubuntu: rc=78 after 11 s, ended 05:42:22, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2/tm662 -- bash -c cd /srv/opentallas-scratch2/claude/PR- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/PR-REVIEW-2/tmp/c5_e.json
- 2026-12-22 05:43 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2455429-1797945251 on civil-redfish: rc=1 after 1748 s, ended 13:43:17, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cled3c1d7b/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cled3c1d7b --mem 64 --threads 8 -- env OT_LANE=SIG | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-22 05:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): pvso_t2_rs 3_5_place_dp [SILENT] epyc14: log silent 1.2 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2_rs/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs/smell_review/3_5_place_dp-1222-0545PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits kee
- 2026-12-22 05:46 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t2 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11kit/rs__t2_gen4/gen/svc_lo_dsdv_svc_rs__t2/vis_review/place-gp-1222-0545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-22 05:47 PST START [S81-OUTLINE-FIT -> S81-GROWTH-PLAN, DIE-S81, COORD] new lane for the three counted types whose built outline does not fit plan 33aebeb712b4. (1) leaf t57: FINAL OUTLINE = the planned one, 1546.56 x 1226.88 (COORD decision today; B4 keeps the slot as it is, rebuild variant). Rebuild with signals to M11 on the unchanged plan row started: intel3 /srv/opentallas-scratch2/claude/S81-OUTLINE-F
- 2026-12-22 05:47 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-3072656-1797946943 on ubuntu: rc=1 after 339 s, ended 05:47:58, log /tmp/claude-1000/s/283140731038/scratchpad/svclortl/trial10.out, cmd: --mem 110 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL/trial10 -- bash /srv/opentallas-scratch2/claude/SVC-L | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./CHAIN.log: 2026-12-22T13:47:58Z outer e
- 2026-12-22 05:49 PST DIED [PR-REVIEW-2] ot-run oth-ubuntu-3315227-1797947350 on ubuntu: rc=1 after 16 s, ended 05:49:18, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r662_a.sh | class=NO-LOG cause=rc 1 after 16 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 05:50 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-635170-1797944615 on renewed-glider: rc=3 after 5279 s, ended 13:50:18, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_spn/armH_edit/r1/rb/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_spn/armH_edit --mem 136 --threads 8 -- python3 -I /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/rb/check.lo
- 2026-12-22 05:50 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3228987-1797947408 on civil-redfish: rc=3 after 28 s, ended 13:50:33, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cled3c1d7b/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cled3c1d7b --mem 72 --threads 8 -- python3 -I /srv | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./
- 2026-12-22 05:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 05:52 PST: 201 running jobs, PROGRESSING 183, PLATEAU 1, SLOW 7, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 05:56 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (178): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1172073-1797941252 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-12829
- 2026-12-22 05:57 PST DIED [PR-REVIEW-2] ot-run oth-ubuntu-3917754-1797947819 on ubuntu: rc=1 after 30 s, ended 05:57:24, log none, cmd: --mem 4 --threads 8 --hosts intel3 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r661_mini.sh | class=SETUP cause=./mini/build.log: make: ccache: No such file or directory | evidence=./mini/build.log: make: ccache: No such file or directory ./mini/build.log: make: *** [/ho
- 2026-12-22 05:58 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-591036-1797944520 on outgoing-giraffe: rc=1 after 3390 s, ended 13:58:25, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/pre/t6/pre.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/pre/t6 -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pre.log: [ 3378s] 
- 2026-12-22 05:59 PST DIED [PR-REVIEW-2] ot-run otrun-ubuntu-608981 on ubuntu: rc=1 after 116 s, ended 05:59:39, log none, cmd: --mem 8 --threads 8 --hosts intel3 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r661_mini.sh | class=NO-LOG cause=rc 1 after 116 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 06:00 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t4 3_5_place_dp [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11kit/rs__t4_gen4/gen/svc_lo_dsdv_svc_rs__t4/smell_review/3_5_place_dp-1222-0600PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the 
- 2026-12-22 06:01 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): rs_t5_att 3_5_place_dp [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t5_att/gen/svc_hi_dsdv_svc_rs__t5_att/smell_review/3_5_place_dp-1222-0600PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running
- 2026-12-22 06:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 186 containers {'NO-PROGRESS': 6, 'YOUNG': 118, 'NO-DATA': 35, 'KEEP': 16, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3637790 run2 [NO-PROGRESS: no new non-iteration log line for 30.7 h] REPORT-ONLY: lane-own kit (S; epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 15
- 2026-12-22 06:04 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3624697-1797934413 on loved-redfish: rc=1 after 13841 s, ended 14:04:11, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p6A/deck/run.log, cmd: --mem 160 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p6A/deck -- python3 -I /srv/opentallas-scratch2/c | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_RECORD
- 2026-12-22 06:04 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3722102-1797948139 on loved-redfish: rc=1 after 165 s, ended 14:04:58, log /srv/opentallas-scratch2/claude/M11-SVC-HI/a1d/pre.otrun.log, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/a1d/pre -- python3 -I /srv/opentallas-scra | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./normalize.log: reset_tree.Reset
- 2026-12-22 06:05 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-749892-1797948051 on ubuntu: rc=143 after 1571 s, ended 06:05:28, log /tmp/claude-1000/s/283140731038/scratchpad/svclo/gate_t6.otrun.log, cmd: --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/gate_t6 -- bash /srv/opentallas-scratch2/claude/CLOSURE- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 06:05 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-356429-1797947229 on outgoing-giraffe: rc=6 after 1134 s, ended 14:05:58 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn/so.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: EXPORT-GATE
- 2026-12-22 06:06 PST STATE [TRUTH-RECHECK -> COORD] after your order: 12 jobs on epyc7/intel3/epyc14/epyc9 (+ the earlier epyc13 ones), 26 GB each (peaks sampled 6-21 GB, none died yet), 12 threads. MEASURED: 126 fresh sha-bound results in 30 min (small databases first; big HEAD/QC ones 30-60 min each), i.e. about 250 units/h on small, far less on the 9 big ones. HEAD+QC proven (counted shas): 67 of 76 done, ALL 67
- 2026-12-22 06:07 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3864289-1797948404 on ubuntu: rc=1 after 38 s, ended 06:07:11, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_d4.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- env DIAG=diag2.py RUNSRC=/srv/opentallas-scratc | class=NO-PATTERN cause=rc 1 after 38 s; the log holds only ot-run 
- 2026-12-22 06:07 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3864465-1797948405 on ubuntu: rc=1 after 41 s, ended 06:07:14, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_d3.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- env DIAG=diag2.py RUNSRC=/srv/opentallas-scratc | class=NO-PATTERN cause=rc 1 after 41 s; the log holds only ot-run 
- 2026-12-22 06:07 PST DIED [HEAD-START-SOLVE] ot-run otrun-ubuntu-1097840 on ubuntu: rc=78 after 9 s, ended 06:07:44, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_d4.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- env DIAG=diag2.py RUNSRC=/srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-22 06:07 PST DIED [HEAD-START-SOLVE] ot-run otrun-ubuntu-1097838 on ubuntu: rc=78 after 9 s, ended 06:07:44, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_d3.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- env DIAG=diag2.py RUNSRC=/srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-22 06:08 PST STATE [HEAD-REBUILD -> COORD] hd_lep0N_w armR relaunched on epyc13 (HEAD-REBUILD/hd_lep0N_w/armR, copy verified: base 6472c47fe0a5, file list hash equal; 96 GB; steps A/B reused, step C frozen route of 17 nets starting). The epyc10 copy of the arm is stopped (MOVED.txt), not deleted.
- 2026-12-22 06:08 PST RESULT [HEAD-REBUILD -> COORD] hd_host_w armA_move (epyc14 HEAD-REBUILD/hd_host_w/armA_move/r1/out/hei_routed.odb, db babf48a7ce5904d7aaaf603f2145e4ec9b39bcea1c8ff671f6a90bbc8de49237, from counted 46480bbe8415): MEASURED fresh drc_truth real 0 (300 markers, class_a 230; base was real 5 under the current tool), short scan 0, router violations 0, netcount PASS 186253 wired / 0 open, netdiff 9 net
- 2026-12-22 06:12 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3110109-1797947220 on ubuntu: rc=137 after 1558 s, ended 06:12:48, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_d1.log, cmd: --mem 24 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- env OT_START_DEBUG=1 bash /srv/opentallas-scra | class=OOM cause=/srv/opentallas-scratch2/claude/HEAD-START-SOL
- 2026-12-22 06:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1503135-1797943550 on mighty-parakeet: rc=137 after 5288 s, ended 14:13:53, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/hd_st_n3_turn/run.out, cmd: --mem 44 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/hd_st_n3_turn -- /srv/opentallas-scrat | class=OOM cause=subprocess.CalledProcessError: Command '[
- 2026-12-22 06:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2832871-1797946499 on mighty-parakeet: rc=143 after 2339 s, ended 14:13:53, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg600/ot_s81hd_lep_pair/run.out, cmd: --mem 32 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg600/ot_s81hd_lep_pair -- /srv/opentallas-s | class=CANCEL cause=SIGTERM (rc 143): cancelled or uni
- 2026-12-22 06:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2079818-1797944808 on mighty-parakeet: rc=137 after 4031 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/coll_ft__cla4a25d77/run.out, cmd: --mem 44 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/coll_ft__cla4a25d77 -- /srv/opentallas | class=OOM cause=subprocess.CalledProcessError: Comm
- 2026-12-22 06:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2664671-1797946124 on mighty-parakeet: rc=137 after 2715 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/hd_mesh/run.out, cmd: --mem 44 --threads 8 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rg650/hd_mesh -- /srv/opentallas-scratch2/cl | class=OOM cause=subprocess.CalledProcessError: Command '['docke
- 2026-12-22 06:13 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2504334-1797945724 on mighty-parakeet: rc=1 after 3115 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-QFD python3 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-22 06:13 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3429327-1797947950 on mighty-parakeet: rc=1 after 890 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s5_sc2_leaf_up0/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s5_sc2_leaf_up0 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-QFD pyth | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/
- 2026-12-22 06:13 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2640206-1797946055 on mighty-parakeet: rc=1 after 2783 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l1/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l1 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-QFD python3 | class=TOOL-TRACEBACK cause=subprocess.CalledProces
- 2026-12-22 06:13 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2774176-1797946359 on mighty-parakeet: rc=1 after 2481 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l7/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l7 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-QFD python3 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-22 06:13 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2558167-1797945844 on mighty-parakeet: rc=1 after 2995 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l6/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l6 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-QFD python3 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-22 06:13 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2693327-1797946197 on mighty-parakeet: rc=1 after 2643 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l5/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l5 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-QFD python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc
- 2026-12-22 06:13 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3117647-1797947239 on mighty-parakeet: rc=1 after 1602 s, ended 14:13:55, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s5_sc2_leaf_dn0/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_dv_s5_sc2_leaf_dn0 --mem 48 --threads 8 -- env OT_LANE=SIGN-QC-QFD pyth | class=TOOL-TRACEBACK cause=subprocess.CalledPro
- 2026-12-22 06:13 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1937859-1797944484 on mighty-parakeet: rc=1 after 4352 s, ended 14:13:52, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__clf58b4dfb/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__clf58b4dfb --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLE pytho | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.
- 2026-12-22 06:13 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1918564-1797944457 on mighty-parakeet: rc=1 after 4382 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8 --mem 64 --threads 8 -- env OT_LANE=SIG | class=TOOL-TRACEBACK cause=OT-RUN-EVIDEN
- 2026-12-22 06:13 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1838040-1797944318 on mighty-parakeet: rc=1 after 4520 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_stm_v3/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_stm_v3 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLE python3 -I /srv/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.log: subpro
- 2026-12-22 06:13 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2027420-1797944659 on mighty-parakeet: rc=1 after 4181 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fe_v2/fs/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fe_v2 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLE python3 -I /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fs/v/drc_truth.
- 2026-12-22 06:13 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1780134-1797944189 on mighty-parakeet: rc=1 after 4651 s, ended 14:13:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fe_v3/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fe_v3 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLE python3 -I /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.log: subproc
- 2026-12-22 06:13 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1766549-1797944159 on mighty-parakeet: rc=1 after 4680 s, ended 14:13:55, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc1__cl7d360508__pv77c16c8a/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc1__cl7d360508__pv77c16c8a --mem 64 --threads 8 -- env OT_LANE=SIGN-QC | class=TOOL-TRACEBACK cause=subprocess.Called
- 2026-12-22 06:13 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1750278-1797944133 on mighty-parakeet: rc=1 after 4706 s, ended 14:13:55, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 --mem 64 --threads  | class=TOOL-TRACEBACK
- 2026-12-22 06:14 PST DIED [SLE-CTL-RTL] ot-run otrun-ubuntu-1456667 on ubuntu: rc=78 after 8 s, ended 06:14:46, log none, cmd: --mem 8 --threads 17 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SLE-CTL-RTL/tree -- bash -c cd /srv/opentallas-scratch2/claude/SLE | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/SLE-CTL-RTL/bench_full

