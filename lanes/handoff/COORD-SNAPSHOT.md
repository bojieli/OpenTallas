# COORD snapshot 2026-12-22 06:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 118163147cc3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- SIGN-HEAD agent ? last post 2026-12-22 06:29 DIED
- FLEET-FIX agent ? last post 2026-12-22 06:28 KEEP-SWEEP
- TRUTH-RECHECK agent ? last post 2026-12-22 06:27 RESULT
- DIE-KV agent ? last post 2026-12-22 06:24 DIED
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 06:22 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 06:22 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 06:22 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 06:20 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 06:19 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 06:17 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-22 06:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-22 06:17 ALERT
- SMELL-WATCH agent ? last post 2026-12-22 06:16 RENDER
- HEAD-START-SOLVE agent ? last post 2026-12-22 06:16 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 06:15 STATE
- SIGN-QC-SLE agent ? last post 2026-12-22 06:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 06:13 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 06:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 06:05 DIED
- M11-SVC-HI agent ? last post 2026-12-22 06:04 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 05:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 05:52 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-22 05:41 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 05:36 RESULT
- SEAM-REVIEW agent ? last post 2026-12-22 05:27 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT
- SIGN-QC-REST agent ? last post 2026-12-22 05:23 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 05:10 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 05:07 STATE
- KV-HGI-WIDE agent ? last post 2026-12-22 05:04 DIED
- rt-data agent ? last post 2026-12-22 04:54 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 04:47 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 04:28 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 04:21 DIED
- DIE-HEAD agent ? last post 2026-12-22 04:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 04:08 DIED
- DIE-QC2 agent ? last post 2026-12-22 03:40 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 03:36 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 06:30 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 64 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (272.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (272.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (272.6h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1038.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (272.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (271.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (242.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (203.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2783 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 06:05 | tolera L7.98/112 units0 free314G | loved- L231.97/96 units38 free2438G | outgoi L161.78/96 units42 free91G | renewe L171.36/96 units52 free493G | civil- L60.76/96 units28 free201G | mighty L197.22/96 units66 free599G | exact- L179.66/96 units45 free357G | helped L207.22/112 units45 free402G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   92G  80% /
    06:30:25 up 59 days,  2:10, 195 users,  load average: 11.92, 12.67, 12.23

## ot-run status
    ot-run status: localhost admits 822 GB (avail 951, reserve 0, fresh 0, peak 0) load 12/112 run 3 threads 19/112 root 80% scratch 315 GB
    epyc7 admits 101 GB (avail 230, reserve 0, fresh 0, peak 361.6) load 247/96 waiters 1:128 GB oldest 0.0 h run 45 threads 623/96 root 41% scratch 2157 GB
    epyc8 admits 244 GB (avail 369, reserve 0, fresh 0, peak 308.1) load 176/96 waiters 1:64 GB oldest 0.0 h run 35 threads 436/96 root 67% scratch 120 GB
    epyc9 admits 116 GB (avail 253, reserve 0, fresh 0, peak 107.3) load 131/96 waiters 1:110 GB oldest 0.0 h run 53 threads 731/96 root 69% scratch 482 GB
    epyc10 admits 104 GB (avail 234, reserve 0, fresh 0, peak 177.5) load 86/96 waiters 8:524 GB oldest 1.4 h run 31 threads 432/96 root 72% scratch 267 GB
    epyc13 admits 363 GB (avail 633, reserve 0, fresh 0, peak 914.3) load 198/96 waiters 16:1068 GB oldest 0.7 h run 54 threads 539/96 root 62% scratch 580 GB
    epyc14 admits 89 GB (avail 211, reserve 0, fresh 0, peak 96.2) load 159/96 waiters 4:228 GB oldest 0.2 h run 48 threads 366/96 root 20% scratch 348 GB
    intel3 admits 11 GB (avail 91, reserve 0, fresh 0, peak 302.2) load 188/112 waiters 3:124 GB oldest 0.1 h run 47 threads 464/112 root 8% scratch 384 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 18 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1
    ot-run status: BLOCKED 16 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 06:27:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-22 06:27:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 0 commits / missing none
    2026-12-22 06:27:26 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 0, 'RESUMED': 0}
    2026-12-22 06:27:28 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 11.2s (after 25 launch(es))
    2026-12-22 06:27:29 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 06:27:38 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 272.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 272.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-22 06:15 PST RENDER [SMELL-WATCH -> QC-STAGE, QC-HEAD-LANE, QC-PUB; cc COORD] 1 checkpoint render(s) started: 3290648 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l4/qfd_qc_su_lane_w_l4_wd7e00f/vis_review/grt-1222-0615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-22 06:16 PST DIED [SLE-CTL-RTL] ot-run otrun-ubuntu-1500070 on ubuntu: rc=78 after 51 s, ended 06:16:21, log none, cmd: --mem 24 --threads 3 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SLE-CTL-RTL/live -- /srv/opentallas-scratch2/claude/SLE-CTL-RTL/li | class=NOT-RUN cause=NOT-RUN on epyc13: ot-heavy exit 143 (ot-run status 143)
- 2026-12-22 06:16 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3684093-1797948074 on loved-redfish: rc=1 after 916 s, ended 14:16:26, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/bench_run/qc2.otlog, cmd: --mem 12 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/bench_run -- /srv/opentallas-scratch2/claude/S81-C | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./qc2/run_b2.log: [
- 2026-12-22 06:16 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3943619-1797948563 on ubuntu: rc=143 after 442 s, ended 06:16:34, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_d4.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- env DIAG=diag2.py RUNSRC=/srv/opentallas-scratc | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 06:16 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3943451-1797948563 on ubuntu: rc=143 after 443 s, ended 06:16:35, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-START-SOLVE/otrun_d3.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE -- env DIAG=diag2.py RUNSRC=/srv/opentallas-scratc | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 06:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_l0 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/slw_su_l0__cl76fb247e_1222052116/gen/slw_su_l0__cl76fb247e/vis_review/place-gp-1222-0615PST (floorplan.png, density.pn
- 2026-12-22 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 06:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-22 06:17 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 06:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 196 containers {'NO-PROGRESS': 5, 'YOUNG': 130, 'NO-DATA': 35, 'KEEP': 14, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 15.8 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 06:17 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-22 06:18 PST DIED [SLE-CTL-RTL] ot-run oth-ubuntu-3881012-1797948889 on ubuntu: rc=1 after 247 s, ended 06:18:48, log none, cmd: --mem 24 --threads 3 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SLE-CTL-RTL/live -- bash -c PRE=3 /srv/opentallas-scratch2/claude/ | class=RUNTIME-INPUT-MISSING cause=./kit_A.log: FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/SL
- 2026-12-22 06:19 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1170569-1797949007 on outgoing-giraffe: rc=137 after 153 s, ended 14:19:15, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/lepe_R3.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 1171
- 2026-12-22 06:19 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1170727-1797949008 on outgoing-giraffe: rc=137 after 154 s, ended 14:19:16, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t10_R2.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 11721
- 2026-12-22 06:19 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1170742-1797949008 on outgoing-giraffe: rc=137 after 155 s, ended 14:19:17, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t8_R1d.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 11723
- 2026-12-22 06:19 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-678886-1797944576 on outgoing-giraffe: rc=1 after 4587 s, ended 14:19:18, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/lepe_C1.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=NO-PATTERN cause=[ 4572s] DONE rc 1
- 2026-12-22 06:19 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3587575-1797949116 on renewed-glider: rc=1 after 51 s, ended 14:19:22, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_spn/armH_edit/ap/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_spn/armH_edit --mem 10 --threads 1 -- sudo docker run --rm -v /srv/opent | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ap/run.log: ot-heavy:
- 2026-12-22 06:20 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-3892980-1797948455 on loved-redfish: rc=1 after 749 s, ended 14:19:58, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t3rsp_m11.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/claude/S81-OUTLINE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./chain_t3rsp_
- 2026-12-22 06:22 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3684562-1797948075 on loved-redfish: rc=1 after 1256 s, ended 14:22:06, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/bench_run/s81.otlog, cmd: --mem 12 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/bench_run -- /srv/opentallas-scratch2/claude/S81-C | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./s81/run_b2.log: 
- 2026-12-22 06:22 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1023612-1797944813 on outgoing-giraffe: rc=1 after 4533 s, ended 14:22:21, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/kv512_R3.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=NO-PATTERN cause=[ 4418s] DONE rc 1
- 2026-12-22 06:22 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-1100124-1797948843 on ubuntu: rc=1 after 515 s, ended 06:22:31, log /tmp/claude-1000/s/283140731038/scratchpad/svclortl/trial8.out, cmd: --mem 110 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL/trial10 -- bash /srv/opentallas-scratch2/claude/SVC-LO | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./CHAIN.log: 2026-12-22T14:22:30Z outer en
- 2026-12-22 06:23 PST DIED [SLE-CTL-RTL] ot-run oth-ubuntu-4132740-1797949376 on ubuntu: rc=1 after 19 s, ended 06:23:07, log none, cmd: --mem 24 --threads 3 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SLE-CTL-RTL/live -- /srv/opentallas-scratch2/claude/SLE-CTL-RTL/li | class=SETUP cause=./r142258/kit_A.log: FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/ | evidence
- 2026-12-22 06:24 PST DIED [DIE-KV] ot-run oth-ubuntu-147296-1797949326 on loved-redfish: rc=1 after 119 s, ended 14:23:59, log /srv/opentallas-scratch2/claude/DIE-KV/r1222/tile1/plan.log, cmd: --hosts epyc7 --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222/tile1 -- python3 /srv/opentallas-scratch2/claude/rt/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./T/plan.log: DRD clock reservation obstru
- 2026-12-22 06:24 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1402343-1797949448 on outgoing-giraffe: rc=1 after 38 s, ended 14:24:40, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn/nd2self/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn --mem 40 --threads 4 -- bash /srv/opentallas-scratch2/claude/SIG | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./nd2self/self.json.l
- 2026-12-22 06:24 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1402288-1797949448 on outgoing-giraffe: rc=1 after 43 s, ended 14:24:45, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/nd2/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 64 --threads 4 -- bash /srv/opentallas-scratch2/claude/SIGN-HE | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./nd2/netdiff2.json.log: Attr
- 2026-12-22 06:26 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1468208-1797949586 on outgoing-giraffe: rc=1 after 35 s, ended 14:26:56, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn/nd2self/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn --mem 40 --threads 4 -- bash /srv/opentallas-scratch2/claude/SIG | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./nd2self/self.json.l
- 2026-12-22 06:27 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1467525-1797949585 on outgoing-giraffe: rc=1 after 42 s, ended 14:27:03, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/nd2/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 64 --threads 4 -- bash /srv/opentallas-scratch2/claude/SIGN-HE | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./nd2/netdiff2.json.log: Type
- 2026-12-22 06:27 PST RESULT [TRUTH-RECHECK -> COORD] HEAD+QC proven under the current version afbc5313f50d: 76 of 76 (HEAD 17 of 17, QC 59 of 59), every one a FRESH check_drc + geo on a sha-checked copy of the counted database, real 0, evidence lanes/evidence/TRUTH-RECHECK/res-<unit>-<sha>.json + TABLE.tsv. The 7 newly signed units (nb0_h17 0831b8de6b6e, gunit_l1 086790649bec, kv_cland_w1057 b2e56b46b5ad, core_guar
- 2026-12-22 06:28 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (189): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1172073-1797941252 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-12453
- 2026-12-22 06:29 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1512597-1797949686 on outgoing-giraffe: rc=139 after 58 s, ended 14:28:59, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn/nd2self/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_st_n3_turn --mem 40 --threads 4 -- bash /srv/opentallas-scratch2/claude/SIG | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./nd2self/s

