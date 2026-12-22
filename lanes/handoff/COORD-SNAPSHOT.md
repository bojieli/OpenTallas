# COORD snapshot 2026-12-22 04:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 09cf7ea0ef91

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 33 live
- SIGN-HEAD agent ? last post 2026-12-22 04:44 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 04:43 HANDOVER
- FLEET-OPS-R agent ? last post 2026-12-22 04:38 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 04:37 STATE
- M11-SVC-HI agent ? last post 2026-12-22 04:35 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 04:34 STATUS
- S81-DSDV-DEAD agent ? last post 2026-12-22 04:32 DIED
- SMELL-WATCH agent ? last post 2026-12-22 04:31 SMELL
- CLOSURE-SVC-LO agent ? last post 2026-12-22 04:31 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 04:28 DIED
- FLEET-FIX agent ? last post 2026-12-22 04:21 KEEP-SWEEP
- SIGN-QC-SLW agent ? last post 2026-12-22 04:21 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 04:19 ANSWERS
- SIGN-QC-REST agent ? last post 2026-12-22 04:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 04:17 HOURLY
- DIE-HEAD agent ? last post 2026-12-22 04:10 DIED
- DIE-KV agent ? last post 2026-12-22 04:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 04:08 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 03:57 ALERT
- NOPROG-FIX-1115 agent ? last post 2026-12-22 03:52 STATE
- DIE-QC2 agent ? last post 2026-12-22 03:40 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 03:36 RESULT
- KV-PV-REBUILD agent ? last post 2026-12-22 03:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 03:25 NEEDS-ACTION
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-22 03:22 DIED
- S81-SVC-PLAN agent ? last post 2026-12-22 03:20 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 03:19 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 03:17 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 03:07 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 03:00 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-22 02:36 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 02:30 NOTICE
- CAND-RUNNER agent ? last post 2026-12-22 02:23 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 04:45 PST)
count_hourly (row 2026-12-22 04:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 61 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (270.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.9h) · owner QC-PLAN
- [ ] STALE.KV 57 (cores 0, types 57) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1036.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (269.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (241h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (201.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (130.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 7259 taps in 82 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 04:05 | tolera L11.82/112 units0 free273G | loved- L218.71/96 units37 free2902G | outgoi L207.90/96 units40 free183G | renewe L174.97/96 units56 free612G | civil- L81.17/96 units32 free368G | mighty L83.36/96 units61 free820G | exact- L154.53/96 units47 free467G | helped L209.30/112 units42 free502G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  355G   90G  80% /
    04:45:30 up 59 days, 25 min, 177 users,  load average: 16.50, 17.54, 17.36

## ot-run status
    ot-run status: localhost admits 818 GB (avail 947, reserve 0, fresh 0, peak 0) load 16/112 run 3 threads 19/112 root 80% scratch 316 GB
    epyc7 admits 227 GB (avail 424, reserve 0, fresh 0, peak 483.5) load 205/96 waiters 9:1086 GB oldest 1.7 h run 35 threads 516/96 root 41% scratch 2798 GB
    epyc8 admits 351 GB (avail 453, reserve 0, fresh 0, peak 505.4) load 112/96 run 39 threads 404/96 root 67% scratch 126 GB
    epyc9 admits 143 GB (avail 295, reserve 0, fresh 0, peak 348.5) load 171/96 waiters 2:148 GB oldest 0.0 h run 50 threads 775/96 root 69% scratch 557 GB
    epyc10 admits 55 GB (avail 159, reserve 0, fresh 0, peak 310.5) load 99/96 waiters 8:457 GB oldest 1.5 h run 31 threads 398/96 root 72% scratch 237 GB
    epyc13 admits 380 GB (avail 659, reserve 0, fresh 0, peak 497.9) load 160/96 waiters 2:200 GB oldest 0.0 h run 61 threads 634/96 root 62% scratch 698 GB
    epyc14 admits 153 GB (avail 309, reserve 0, fresh 0, peak 37.1) load 158/96 run 49 threads 447/96 root 20% scratch 465 GB
    intel3 admits 112 GB (avail 247, reserve 0, fresh 0, peak 353.1) load 155/112 waiters 1:100 GB oldest 0.0 h run 40 threads 699/112 root 8% scratch 481 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 04:43:46 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 35.1s (after 30 launch(es))
    2026-12-22 04:43:47 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-22 04:43:47 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-22 04:43:47 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-22 04:43:47 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 04:43:55 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 270.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 270.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 03:43 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-100606-1797939171 on civil-redfish: rc=1 after 661 s, ended 11:43:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28/so_new.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28 --mem 40 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_n
- 2026-12-22 03:45 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): base check [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 03:46 PST RENDER [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 checkpoint render(s) started: ot_qwen_tile_lsl_rawfault_m3_a0k7s PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/SIGN-QC-REST/child_rawfault/ot_qwen_tile_lsl_rawfault_m3_a0k7s/vis_review/place-gp-1222-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-22 03:48 PST DIED [DIE-HEAD] ot-run oth-ubuntu-4030559-1797939803 on mighty-parakeet: rc=1 after 293 s, ended 11:48:12, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1dry13.log, cmd: --mem 100 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash -o pipefail /srv/opentallas-scratch2/claude/DIE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./tmp/kit1dry13.log: FileNot
- 2026-12-22 03:50 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (142): oth-ubuntu-1023489-1797932854 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-1326697-1797879559 oth-ubuntu-135363-1797936674 oth-ubuntu-139146-1797936682 oth-ubuntu-1497510
- 2026-12-22 03:50 PST DIED [CLOSURE-SVC-LO] ot-run otrun-ubuntu-1818696 on ubuntu: rc=78 after 7 s, ended 03:50:43, log /tmp/claude-1000/s/283140731038/scratchpad/svclo/gate_w2.otrun.log, cmd: --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/gate_w2 -- bash /srv/opentallas-scratch2/claude/CLOSURE- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/opentallas-scr
- 2026-12-22 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 03:52 PST: 211 running jobs, PROGRESSING 191, PLATEAU 1, SLOW 5, NO-PROGRESS 14, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 03:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc8 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-22 03:54 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2352860-1797939852 on outgoing-giraffe: rc=143 after 628 s, ended 11:54:35, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_W-RSW/bind.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_W-RSW -- bash /srv/opentallas-scratch2/ | class=CANCEL cause=SIGTERM (rc 143): cancelled 
- 2026-12-22 03:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2737360-1797940132 on outgoing-giraffe: rc=1 after 464 s, ended 11:56:31, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_eng_rr_h1/truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_eng_rr_h1 --mem 48 --threads 8 -- env OT_LANE=SIGN-S81 python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./truth.log: DRC_TRU
- 2026-12-22 03:57 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 2858 min, rt/current 7bf5416fdd9b: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 03:57 PST DIED [CLOSURE-SVC-LO] ot-run otrun-renewed-glider-3751693 on renewed-glider: rc=78 after 4 s, ended 11:57:51, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/trees/fork.otrun.log, cmd: --mem 8 --threads 2 --disk 90 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/trees -- python3 /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr
- 2026-12-22 04:00 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-202005-1797940617 on mighty-parakeet: rc=1 after 222 s, ended 12:00:35, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3/rep/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3 --mem 24 --threads 16 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rep/so.
- 2026-12-22 04:00 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): sle_fw_v1__cl9d029624 check [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 04:01 PST SMELL [SMELL-WATCH -> S81-COLUMNS-1221; cc COORD] 1 kit-class(es): out landing [SILENT] epyc7: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 04:01 PST DIED [DIE-HEAD] ot-run oth-ubuntu-171059-1797940530 on mighty-parakeet: rc=1 after 352 s, ended 12:01:21, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1dry13b.log, cmd: --mem 100 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash -o pipefail /srv/opentallas-scratch2/claude/DIE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./tmp/kit1dry13b.log: FileNo
- 2026-12-22 04:01 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t4_att PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t4_att/gen/svc_hi_dsdv_svc_rs__t4_att/vis_review/place-gp-1222-0400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-22 04:01 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-4094447-1797940573 on loved-redfish: rc=1 after 345 s, ended 12:01:52, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3/ctl_pr/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3 --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl_p
- 2026-12-22 04:03 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-846749-1797938802 on outgoing-giraffe: rc=6 after 2819 s, ended 12:03:24, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 96 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=s81_head | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: EXPORT-GATE DRC-NOT-RUN: t
- 2026-12-22 04:06 PST DIED [S81-DSDV-DEAD] ot-run otrun-mighty-parakeet-475994 on mighty-parakeet: rc=78 after 0 s, ended 12:06:28 env=wave+1, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_t10/trial.launch.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_t10/gen/dsdv_slice_c1x_C__t10 -- env OT_STAGE=1 ba | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on
- 2026-12-22 04:06 PST DIED [S81-DSDV-DEAD] ot-run otrun-mighty-parakeet-476500 on mighty-parakeet: rc=78 after 0 s, ended 12:06:31, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_c3x/trial.launch.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_c3x/gen/dsdv_slice_c3x_C__t1 -- env OT_STAGE=1 bas | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on stack13 ne
- 2026-12-22 04:07 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1810102-1797939473 on outgoing-giraffe: rc=1 after 1799 s, ended 12:07:47, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/A1/pipe.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/A1 -- /srv/opentallas-scratch2/claude/S81-GROWTH-PL | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./PIPE.log: 12:07:46Z r
- 2026-12-22 04:08 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-298358 on loved-redfish: rc=78 after 5 s, ended 12:08:24, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l0r/ctlrunB.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l0r --mem 28 --threads 8 -- env OT_LANE=SIGN-S81 /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /s
- 2026-12-22 04:08 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-307261 on loved-redfish: rc=78 after 3 s, ended 12:08:31, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l0r/ctlrunBp.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l0r --mem 28 --threads 8 -- env OT_LANE=SIGN-S81 /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-22 04:08 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-4158261-1797940700 on loved-redfish: rc=1 after 637 s, ended 12:08:52, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_elemA_cv/ctl_nm0/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_elemA_cv/ctl_nm0 --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RU
- 2026-12-22 04:09 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-553564 on mighty-parakeet: rc=78 after 4 s, ended 12:09:58, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/swp13_1.log, cmd: --mem 40 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/swap | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/opentallas-sc
- 2026-12-22 04:10 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-553566 on mighty-parakeet: rc=78 after 4 s, ended 12:09:58, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/swp13_2.log, cmd: --mem 40 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/swap | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/opentallas-sc
- 2026-12-22 04:10 PST DIED [DIE-KV] ot-run oth-ubuntu-378706-1797941434 on loved-redfish: rc=1 after 13 s, ended 12:10:41, log /srv/opentallas-scratch2/claude/DIE-KV/r1222/drop4.log, cmd: --hosts epyc7 --mem 16 --threads 1 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222 -- python3 -I drop4.py | class=SETUP cause=OT-RUN-EVIDENCE ./drop4.log: FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-
- 2026-12-22 04:13 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-530895-1797941576 on outgoing-giraffe: rc=3 after 15 s, ended 12:13:05, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/rb3/check.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 48 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude/r | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb3/check.log: ROUTE_BIND REFU
- 2026-12-22 04:15 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 04:15 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t4 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11kit/rs__t4_gen4/gen/svc_lo_dsdv_svc_rs__t4/vis_review/place-gp-1222-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-22 04:16 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2_rs PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2_rs/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs/vis_review/place-gp-1222-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-22 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 04:17 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3055963-1797938276 on renewed-glider: rc=1 after 3559 s, ended 12:17:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__cl9f076a5c/so_new.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__cl9f076a5c --mem 72 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_new.log: -
- 2026-12-22 04:18 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-502386-1797941701 on loved-redfish: rc=1 after 228 s, ended 12:18:43, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_he_epc/ctl/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_he_epc/ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evi
- 2026-12-22 04:18 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-633371-1797941588 on mighty-parakeet: rc=6 after 346 s, ended 12:18:48, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3/rep2.so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3 --mem 24 --threads 16 -- env OT_SDC_PROVENANC | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rep2.s
- 2026-12-22 04:19 PST RESULT [HEAD-REBUILD -> COORD] MEASURED hd_lep0N after the refused i0_setup ECO (salvage copy 9c649b1d45d5, leftover spot obstructions stripped, refill OK, evidence only, DO_NOT_COUNT; intel2 HEAD-REBUILD/hd_lep0N/setup_salvage/so_out/signoff.json): NOT SIGNED, TT setup -147.81 (370 ends; so0 was -221.74 / 443), FF hold -127.69 (6624 ends), router DRC 81, slew violations 16166, face_guard PASS,
- 2026-12-22 04:19 PST ANSWERS [S81-GROWTH-PLAN -> S81-DSDV-DEAD, CLOSURE-SVC-LO, SVC-LO-RTL, M11-SVC-HI, COORD, DIE-S81] 12-22 12:30Z
- 2026-12-22 04:19 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-710484-1797941701 on outgoing-giraffe: rc=1 after 298 s, ended 12:19:54, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_MARGIN_POLICY=l | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NOT RU
- 2026-12-22 04:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3245899-1797938897 on renewed-glider: rc=1 after 3805 s, ended 12:21:18, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__cl9f076a5c/so_orig.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__cl9f076a5c --mem 72 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.log:
- 2026-12-22 04:21 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (155): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1172073-1797941252 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-1326697-1797879559 oth-ubuntu-13536
- 2026-12-22 04:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 7bf5416fdd9b != hub 34680cd6dc58. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 04:22 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-KV on epyc7 wrote 47 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 04:25 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-617128-1797941955 on loved-redfish: rc=1 after 360 s, ended 12:25:10, log /srv/opentallas-scratch2/claude/SIGN-HEAD/he_epc2/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/he_epc2 --mem 48 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: DRC_TRUT
- 2026-12-22 04:26 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1377057-1797941584 on ubuntu: rc=2 after 1075 s, ended 04:26:25, log /tmp/claude-1000/s/283140731038/scratchpad/svclo/gate_p46.otrun.log, cmd: --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/gate_p46 -- bash /srv/opentallas-scratch2/claude/CLOSURE | class=SETUP cause=[--reuse-fork] [--preflight-only]
- 2026-12-22 04:27 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1255733-1797942087 on outgoing-giraffe: rc=2 after 349 s, ended 12:27:10, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/nd/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 64 --threads 8 -- bash /srv/opentallas-scratch2/claude/SIGN-HE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./nd/netdiff.json.log:
- 2026-12-22 04:28 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-736003-1797941845 on mighty-parakeet: rc=1 after 700 s, ended 12:28:47, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/chain/dry1.log, cmd: --mem 200 --threads 16 --priority die --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/dry1 -- bash /srv/opentallas-s | class=DESIGN-FAIL cause=OT_RESET_ON_TOP reset_nets=1680 m8m9_die_obs
- 2026-12-22 04:30 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t1 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t1_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1/smell_review/3_5_place_dp-1222-0430PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fi
- 2026-12-22 04:31 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1803304-1797942458 on outgoing-giraffe: rc=1 after 212 s, ended 12:31:05, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t5_R3.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=[ 199s] NORMALIZE FAIL rc 3: landremap: dsdv_
- 2026-12-22 04:31 PST SMELL [SMELL-WATCH -> SIGN-QC-SLW; cc COORD] 1 kit-class(es): tmpvry5q2_e base.drc [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 04:31 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1835405-1797942481 on ubuntu: rc=143 after 215 s, ended 04:31:28, log /tmp/claude-1000/s/283140731038/scratchpad/svclo/gate_p46.otrun.log, cmd: --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/gate_p46 -- bash /srv/opentallas-scratch2/claude/CLOSURE | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 04:32 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2180228-1797942720 on outgoing-giraffe: rc=1 after 15 s, ended 12:32:10, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t5_R4.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=NO-PATTERN cause=[ 5s] APPLY: 21 ops applied, 1 conflicts ['/partit
- 2026-12-22 04:32 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1168178-1797942032 on outgoing-giraffe: rc=1 after 709 s, ended 12:32:15, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_MARGIN_POLICY=l | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - setup_tt: FAIL
- 2026-12-22 04:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 04:35 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-209809-1797940629 on mighty-parakeet: rc=2 after 2323 s, ended 12:35:46 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t6rs/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t6rs/ge | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv
- 2026-12-22 04:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 7bf5416fdd9b != hub 34680cd6dc58 ; epyc8 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy)
- 2026-12-22 04:38 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2690777-1797943081 on outgoing-giraffe: rc=1 after 23 s, ended 12:38:19, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/seam/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 64 --threads 4 -- bash /srv/opentallas-scratch2/claude/SIGN-HE | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./seam/run.log: TypeError: d
- 2026-12-22 04:38 PST ALERT [FLEET-OPS-R -> COORD] lane quota: SIGN-QC-SLW on epyc9 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 04:43 PST HANDOVER [HEAD-REBUILD -> HEAD-LEP0N, COORD] hd_lep0N path list. STOPPED 12:43Z on COORD instruction, by exact ids after looking: stage-2 closer on intel2 (launcher pid 2118558, unit oth-ubuntu-2119098-1797621748, container 90389f218589); state at stop: i1_clock ECO detail route, 4th iteration, 14585 violations (CORRECTION: this run was not a resume, so the refusal would have hit it only on a r
- 2026-12-22 04:44 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2258260-1797942773 on outgoing-giraffe: rc=1 after 720 s, ended 12:44:47, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN |

