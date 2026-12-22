# COORD snapshot 2026-12-22 07:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 49a7e0232f92

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- KV-HGI-WIDE agent ? last post 2026-12-22 07:42 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 07:39 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 07:39 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 07:38 STATUS
- TRUTH-RECHECK agent ? last post 2026-12-22 07:38 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 07:38 DIED
- FLEET-FIX agent ? last post 2026-12-22 07:33 KEEP-SWEEP
- S81-DSDV-LIVE agent ? last post 2026-12-22 07:33 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 07:33 DIED
- hub-git-sync agent ? last post 2026-12-22 07:32 FLEET
- SIGN-QC-SLE agent ? last post 2026-12-22 07:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 07:30 STATE
- SMELL-WATCH agent ? last post 2026-12-22 07:30 SMELL
- S81-COLUMNS-1221 agent ? last post 2026-12-22 07:29 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 07:29 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 07:23 DIED
- M11-SVC-HI agent ? last post 2026-12-22 07:21 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 07:21 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 07:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 07:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-22 07:17 ALERT
- HEAD-REBUILD agent ? last post 2026-12-22 07:15 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 07:15 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 07:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-22 07:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 07:10 DIED
- SEAM-REVIEW agent ? last post 2026-12-22 07:00 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE
- S81-START-PROVIDER agent ? last post 2026-12-22 06:56 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 06:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 06:53 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-22 06:45 ALERT
- DIE-HEAD agent ? last post 2026-12-22 06:41 DIED
- DIE-KV agent ? last post 2026-12-22 06:40 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 06:40 DIED
- SIGN-S81 agent ? last post 2026-12-22 06:30 DIED
- SIGN-HEAD agent ? last post 2026-12-22 06:29 DIED
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 06:22 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 06:20 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 05:07 STATE
- rt-data agent ? last post 2026-12-22 04:54 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 07:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.9h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, QC-PUB 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.9h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL queue FLOW @ 2026-12-16 22:01 (129.8h) · owner QC-PUB
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 3, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1039.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (272.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (244h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (204.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner FAM-KV-IOPC-R4
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (133.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2798 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 07:05 | tolera L12.52/112 units0 free311G | loved- L230.09/96 units46 free1823G | outgoi L158.22/96 units41 free125G | renewe L167.84/96 units54 free443G | civil- L76.32/96 units29 free266G | mighty L181.19/96 units60 free537G | exact- L163.72/96 units46 free330G | helped L217.99/112 units51 free374G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    07:46:20 up 59 days,  3:26, 197 users,  load average: 13.86, 13.46, 13.91

## ot-run status
    ot-run status: localhost admits 821 GB (avail 951, reserve 0, fresh 0, peak 0) load 14/112 run 3 threads 19/112 root 80% scratch 305 GB
    epyc7 admits 43 GB (avail 140, reserve 0, fresh 0, peak 448.1) load 242/96 waiters 29:982 GB oldest 1.0 h run 49 threads 783/96 root 41% scratch 1619 GB
    epyc8 admits 64 GB (avail 173, reserve 0, fresh 0, peak 277.2) load 190/96 waiters 4:244 GB oldest 0.1 h run 43 threads 520/96 root 67% scratch 112 GB
    epyc9 admits 52 GB (avail 155, reserve 0, fresh 0, peak 263.5) load 193/96 waiters 3:88 GB oldest 0.1 h run 54 threads 799/96 root 69% scratch 416 GB
    epyc10 admits 148 GB (avail 302, reserve 0, fresh 0, peak 497.9) load 101/96 waiters 7:541 GB oldest 2.7 h run 37 threads 533/96 root 73% scratch 190 GB
    epyc13 admits 0 GB (avail 341, reserve 0, fresh 0, peak 852) load 220/96 waiters 8:724 GB oldest 2.0 h run 82 threads 889/96 root 63% scratch 505 GB
    epyc14 admits 15 GB (avail 98, reserve 0, fresh 0, peak 80.7) load 176/96 waiters 9:430 GB oldest 0.9 h run 45 threads 301/96 root 20% scratch 286 GB
    intel3 admits 11 GB (avail 92, reserve 0, fresh 0, peak 250) load 209/112 waiters 10:568 GB oldest 0.2 h run 44 threads 414/112 root 8% scratch 348 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 07:46:15 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_kv512_C__t1: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-22 07:46:16 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t5: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-22 07:46:17 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-22 07:46:17 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/svc_hi_dsdv_svc_rs__t4_att: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-12-22 07:46:17 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-22 07:46:17 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2071729 on loved-redfish: rc=78 after 6 s, ended 15:16:29, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5bfb-7231ee658391 -- bash | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2071767 on loved-redfish: rc=78 after 7 s, ended 15:16:30, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f1cc__pvffd43fdc-a90cb327 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1355252 on renewed-glider: rc=78 after 4 s, ended 15:16:40, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d0f22__pv3d7bec84-59698bb4 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66
- 2026-12-22 07:16 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1355584 on renewed-glider: rc=78 after 4 s, ended 15:16:40, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d0f22__pvb80e2003-e31e5a64 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66
- 2026-12-22 07:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 216 containers {'NO-PROGRESS': 4, 'YOUNG': 150, 'NO-DATA': 31, 'KEEP': 19, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 16.8 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iter
- 2026-12-22 07:16 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2041733-1797952534 on loved-redfish: rc=2 after 76 s, ended 15:16:42 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dia160/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dia160 -- bash -c docker run --r | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun.log: make:
- 2026-12-22 07:16 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2042304-1797952535 on loved-redfish: rc=2 after 79 s, ended 15:16:45 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_diawin/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_diawin -- bash -c docker run --r | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun.log: make:
- 2026-12-22 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 07:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-22 07:17 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2041447-1797952534 on loved-redfish: rc=2 after 108 s, ended 15:17:14 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dflt/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att_dflt -- bash -c docker run --rm  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun.log: make: 
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1369077 on renewed-glider: rc=78 after 7 s, ended 15:17:17, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v3-fbd13170f11e -- bash /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v3-fbd13170
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2106030 on loved-redfish: rc=78 after 7 s, ended 15:17:27, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88ac -- bash /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-1373173 on renewed-glider: rc=78 after 4 s, ended 15:17:29, log none, cmd: --die --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v2__cl8537f156-42825e5bb61c -- bash / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fw_v2__cl8537f
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2107680 on loved-redfish: rc=78 after 5 s, ended 15:17:29, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fe_v1__clfe325744__cl08d14f0d-bbef4a64f1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fe_v1__clfe32574
- 2026-12-22 07:17 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-2114144 on loved-redfish: rc=78 after 6 s, ended 15:17:37, log none, cmd: --die --mem 40 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543eaf__cl4590432d-6dce7e14bb | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl64543ea
- 2026-12-22 07:18 PST DIED [PR-REVIEW-2] ot-run oth-ubuntu-1965426-1797952424 on ubuntu: rc=2 after 277 s, ended 07:18:12, log /tmp/claude-1000/s/283140731038/scratchpad/pr2/r670kv.otrun.log, cmd: --mem 16 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-2 -- ./r670.sh epyc7 | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./o670/kv_views_tm670b.log: FileNotFoundError: [Errno 2] No such f
- 2026-12-22 07:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 07:20 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1871626-1797952795 on civil-redfish: rc=2 after 46 s, ended 15:20:35 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dia160/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dia160 -- bash -c docker run  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: mak
- 2026-12-22 07:20 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1870915-1797952794 on civil-redfish: rc=2 after 68 s, ended 15:20:55 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_dflt -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: make:
- 2026-12-22 07:21 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1872611-1797952797 on civil-redfish: rc=2 after 68 s, ended 15:20:59 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_diawin/otrun.log, cmd: --mem 24 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/t4att10_diawin -- bash -c docker run  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: mak
- 2026-12-22 07:21 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1749842-1797952462 on civil-redfish: rc=2 after 454 s, ended 15:21:53, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/child_romleaf/run_finish.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/child_romleaf --mem 32 --threads 16 -- bash /srv/opentallas-scratch2/claud | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./kits/ot_qwen_tile_ro
- 2026-12-22 07:23 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1962901-1797950761 on outgoing-giraffe: rc=1 after 2235 s, ended 15:23:10, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5p/pipe.otrun.log, cmd: --mem 32 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5p -- /srv/opentallas-scratch2/claude/S81-GROWTH-P | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./PIPE.log: 15:23:09Z 
- 2026-12-22 07:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1838132-1797952221 on loved-redfish: rc=137 after 2621 s, ended 15:23:24, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/spot/slw_hc1__cl3449ea95/run.out, cmd: --mem 28 --threads 4 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/spot/slw_hc1__cl3449ea95 -- /srv/opentallas-sc | class=OOM cause=ot-run: BLOCKED 30 min: --disk 20 GB (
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

