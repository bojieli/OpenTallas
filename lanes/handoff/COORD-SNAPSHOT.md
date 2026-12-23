# COORD snapshot 2026-12-23 04:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 04ccc165481a

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- QC-PIPE-RTL agent ? last post 2026-12-23 04:28 DIED
- FLEET-FIX agent ? last post 2026-12-23 04:27 FLEET-FIX
- DIE-QC2 agent ? last post 2026-12-23 04:27 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 04:23 DRIFT
- SMELL-WATCH agent ? last post 2026-12-23 04:21 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-23 04:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-23 04:17 ALERT
- KV-HGI-WIDE agent ? last post 2026-12-23 04:16 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 04:11 STATUS
- private agent ? last post 2026-12-23 04:05 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 03:57 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 03:54 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 03:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 03:52 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 03:49 DIED
- SIGN-S81 agent ? last post 2026-12-23 03:48 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 03:46 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 03:37 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 03:34 ALERT
- DIE-KV agent ? last post 2026-12-23 03:32 DIED
- QC-REBUILD agent ? last post 2026-12-23 03:32 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 03:31 DIED
- KV-WIDE agent ? last post 2026-12-23 03:29 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 03:29 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 03:26 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-23 03:23 DIED
- DIE-HEAD agent ? last post 2026-12-23 03:14 DIED
- hub-coord agent ? last post 2026-12-23 03:13 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 03:12 ALARM
- M11-SVC-HI agent ? last post 2026-12-23 03:04 DIED
- SIGN-HEAD agent ? last post 2026-12-23 02:54 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 02:50 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 02:49 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 02:47 DIED
- S81-START-PROVIDER agent ? last post 2026-12-23 02:37 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 02:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 02:25 NEEDS-ACTION
- AUTO-CLEAN agent ? last post 2026-12-23 02:08 INFO
- TRUTH-RECHECK agent ? last post 2026-12-23 02:04 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-23 02:04 DIED
- hub-git-sync agent ? last post 2026-12-23 01:35 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 04:30 PST)
count_hourly (row 2026-12-23 04:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (294.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (294.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (294.6h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: UNCOUNTED-SIGNED 1
  - type hd_tile · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (294.6h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 64 (cores 0, types 64) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 20, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1060.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (294.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (293.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (264.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (225.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (154.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2912 commits / missing none
- TOOLS-LAG qwen_kvsys 3456 commits / missing none
- TOOLS-LAG s81 3456 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 04:05 | tolera L122.70/112 units0 free154G | loved- L134.69/96 units43 free135G | outgoi L204.45/96 units45 free281G | renewe L106.93/96 units43 free438G | civil- L96.61/96 units28 free410G | mighty L133.16/96 units30 free84G | exact- L150.05/96 units33 free309G | helped L91.29/112 units17 free91G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    04:30:25 up 60 days, 10 min, 214 users,  load average: 100.55, 104.88, 117.70

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 139 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 139 GB (avail 288, reserve 0, fresh 0, peak 451.1) load 129/96 waiters 1:200 GB oldest 0.0 h run 36 threads 525/96 root 60% scratch 135 GB
    epyc8 admits 125 GB (avail 266, reserve 0, fresh 0, peak 408.8) load 200/96 waiters 5:296 GB oldest 1.1 h run 48 threads 1202/96 root 70% scratch 339 GB
    epyc9 admits 192 GB (avail 371, reserve 0, fresh 0, peak 549.7) load 135/96 waiters 3:157 GB oldest 0.2 h run 51 threads 568/96 root 71% scratch 445 GB
    epyc10 admits 194 GB (avail 453, reserve 0, fresh 0, peak 326.1) load 81/96 run 32 threads 746/96 root 73% scratch 387 GB
    epyc13 admits 101 GB (avail 230, reserve 0, fresh 0, peak 356.8) load 175/96 waiters 5:429 GB oldest 0.3 h run 35 threads 587/96 root 56% scratch 97 GB
    epyc14 admits 33 GB (avail 126, reserve 0, fresh 0, peak 188.8) load 146/96 waiters 11:627 GB oldest 1.2 h run 34 threads 353/96 root 78% scratch 318 GB
    intel3 admits 154 GB (avail 312, reserve 0, fresh 0, peak 236.4) load 86/112 run 16 threads 551/112 root 76% scratch 110 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 133 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 02:37 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 15 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/qwen_compute__sle_st_a_v2__pv4242de79__1687fab8: 04:25 --disk 8 GB; 
    ot-run status: BLOCKED 15 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/qwen_compute__slw_su_l1__cla2a78701__3e309b19: 04:25 --disk 8 GB; no

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 04:29:02 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 04:29:02 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 04:29:41 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3456 commits / missing none
    2026-12-23 04:29:41 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3456 commits / missing none
    2026-12-23 04:29:41 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-23 04:29:41 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2912 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 03:31 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2805589-1798024821 on renewed-glider: rc=6 after 658 s, ended 11:31:15 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR5/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR5 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_D | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: EXPO
- 2026-12-23 03:31 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): dsdv_slice_c1x_C__t3 gen_lint_yosys [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_c1x_C__t9 gen_lint_yosys [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-23 03:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1914694-1798025472 on loved-redfish: rc=1 after 69 s, ended 11:32:17, log /srv/opentallas-scratch3/claude/DIE-KV/v4n/sv2.run, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch3/claude/DIE-KV/v4n -- bash /srv/opentallas-scratch3/claude/DIE-KV/v4n/sv2.s | class=NO-PATTERN cause=ot-run: WARNING: epyc7: --dir /srv/opentallas-scratch3/claude/DIE-KV
- 2026-12-23 03:32 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1737658-1798025290 on outgoing-giraffe: rc=1 after 1498 s, ended 11:32:55, log /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1 --mem 100 --threads 16 -- env OT_AUTO_EXPORT=0 OT_HEAVY_STAGE=2 pyth | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: ValueError: need a 
- 2026-12-23 03:32 PST DIED [private] ot-run oth-ubuntu-1170200-1798024207 on loved-redfish: rc=2 after 1339 s, ended 11:32:22, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b6e_cbx_q10__cl89936551.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch/cc_fork3@6ecf2b69a0cd -- env OT_PLA | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNA
- 2026-12-23 03:33 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-697672-1798023062 on outgoing-giraffe: rc=1 after 2547 s, ended 11:33:25, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9 --mem 64 --threads 8 -- env OT_ | class=DESIGN-FAIL cause=
- 2026-12-23 03:34 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 03a48a5b90c0: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 03:36 PST DIED [private] ot-run oth-ubuntu-1501545-1798024791 on loved-redfish: rc=143 after 1028 s, ended 11:36:52, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/p6p2/b2.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_PLA | class=BIND-FAIL cause=EMIT 2/2 types (done, 104 s)
- 2026-12-23 03:37 PST DIED [S81-DSDV-DEAD] ot-run otrun-loved-redfish-2121123 on loved-redfish: rc=78 after 6 s, ended 11:37:55 env=wave+4, log /srv/opentallas-scratch3/claude/S81-DSDV-DEAD/armb_t3/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch3/claude/S81-DSDV-DEAD/armb_t3/gen  | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7:
- 2026-12-23 03:38 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc9: rt/current 1352d35a966d != hub 03a48a5b90c0. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 03:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T03:06:53-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 03:44 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3345482-1798026262 on renewed-glider: rc=3 after 7 s, ended 11:44:26, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cl55/rb/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cl55 --mem 128 --threads 8 -- env OT_LANE=QC-MARKS-SLE OT_RESET_POOL_MA | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb/check.log: ROUTE_BIND REF
- 2026-12-23 03:44 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2207836-1798026240 on outgoing-giraffe: rc=1 after 38 s, ended 11:44:32, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_orig/out.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_orig --mem 24 --threads 2 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attrib
- 2026-12-23 03:44 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2207863-1798026240 on outgoing-giraffe: rc=1 after 40 s, ended 11:44:34, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_rep/out.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_rep --mem 24 --threads 2 -- docker run --rm --network none --memory 2 | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attribu
- 2026-12-23 03:45 PST SMELL [SMELL-WATCH -> QC-MARKS-SLW; cc COORD] 1 kit-class(es): sle_ctl__cla4f6f12f base.drc [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 03:46 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2264759-1798026345 on outgoing-giraffe: rc=1 after 44 s, ended 11:46:22, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_rep/out.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_rep --mem 24 --threads 2 -- docker run --rm --network none --memory 2 | class=TOOL-TRACEBACK cause=AttributeError: 'NoneType' object has no at
- 2026-12-23 03:46 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2264788-1798026345 on outgoing-giraffe: rc=1 after 45 s, ended 11:46:23, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_orig/out.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/probe_orig --mem 24 --threads 2 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=AttributeError: 'NoneType' object has no a
- 2026-12-23 03:46 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2238586-1798026089 on loved-redfish: rc=143 after 304 s, ended 11:46:27, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-23 03:47 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs_w__t1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-W1/kit/gen/svc_lo_dsdv_svc_rs_w__t1/vis_review/place-gp-1223-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-23 03:48 PST DIED [SIGN-S81] ot-run oth-ubuntu-3466659-1798025823 on mighty-parakeet: rc=1 after 690 s, ended 11:48:28, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsdv_eng_rr_h1fz3 --mem 64 --threads 8 -- env OT_LANE=SIGN-S81 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc
- 2026-12-23 03:49 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2437269-1798022815 on mighty-parakeet: rc=1 after 3771 s, ended 11:49:43, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lepmu_lp_t2/dt.ot.log, cmd: --mem 70 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lepmu_lp_t2 -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt/run.log: DRC_TRUTH
- 2026-12-23 03:50 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2303988-1798026428 on outgoing-giraffe: rc=1 after 238 s, ended 11:50:53, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local/run.log, cmd: --hosts epyc8 --die --mem 24 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local -- sg ubuntu -c python3 -I /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./run.log: ERROR [input
- 2026-12-23 03:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc9: rt/current 1352d35a966d != hub 03a48a5b90c0
- 2026-12-23 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 03:52 PST: 203 running jobs, PROGRESSING 192, PLATEAU 0, SLOW 6, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 03:52 PST DIED [private] ot-run oth-ubuntu-2133056-1798025881 on loved-redfish: rc=1 after 895 s, ended 11:52:52, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6t_slw_su_c__cl92142dac.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE
- 2026-12-23 03:53 PST DIED [private] ot-run oth-ubuntu-2133026-1798025881 on loved-redfish: rc=1 after 900 s, ended 11:52:57, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6t_slw_sc_v1__cl64543eaf__cl5e017c6f.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=NO-PATTERN cause=bind: plan_gate_pre LI
- 2026-12-23 03:53 PST DIED [private] ot-run oth-ubuntu-2132954-1798025881 on loved-redfish: rc=1 after 902 s, ended 11:52:59, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/b6t_slw_su_c__cl19bb38ef.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_RES | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE
- 2026-12-23 03:53 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3567107-1798026809 on renewed-glider: rc=3 after 7 s, ended 11:53:32, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl94a12200_h/ks.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl94a12200_h --mem 24 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILE
- 2026-12-23 03:53 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (584): oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-11032
- 2026-12-23 03:53 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3576174-1798026831 on renewed-glider: rc=3 after 9 s, ended 11:53:58, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl94a12200_h/ks2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl94a12200_h --mem 24 --threads 8 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks2.log: KITLESS FA
- 2026-12-23 03:54 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1158506-1798021363 on tolerant-swine: rc=1 after 5511 s, ended 03:54:20, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_base/g0.log, cmd: --mem 24 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_base -- python3 -I -B /srv/opentallas-s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./g0.log: G0 FAIL: 2
- 2026-12-23 03:55 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2391605-1798026403 on loved-redfish: rc=2 after 537 s, ended 11:55:33, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind4.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2; t
- 2026-12-23 03:57 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2452287-1798026764 on outgoing-giraffe: rc=1 after 282 s, ended 11:57:15, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local/run2.log, cmd: --hosts epyc8 --die --mem 24 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local -- sg ubuntu -c python3 -I /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./run2.log: ERROR [inp
- 2026-12-23 03:57 PST DIED [private] ot-run oth-ubuntu-2067884-1798025770 on loved-redfish: rc=1 after 1275 s, ended 11:57:20, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/p6p2/b3.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/launch/cc_fork3@6ecf2b69a0cd -- env OT_PLA | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opentallas-scratch2
- 2026-12-23 03:57 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-871521-1798023503 on outgoing-giraffe: rc=1 after 3559 s, ended 11:57:38, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hse4_8/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hse4_8 --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log:
- 2026-12-23 03:59 PST DIED [DIE-QC2] ot-run oth-ubuntu-3668446-1798027140 on renewed-glider: rc=2 after 31 s, ended 11:59:27, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_s4.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_BASELINE=/srv/opentallas-s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind_s4.log: bind: TREE-PRECHECK FAIL 
- 2026-12-23 04:00 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2781336-1798027175 on loved-redfish: rc=2 after 51 s, ended 12:00:19, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind4b.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=NO-PATTERN cause=bind: ERROR /srv/opentallas-scratch2/claude/QC-PIPE-R
- 2026-12-23 04:00 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t3 3_5_place_dp [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T3s/kit/gen/svc_lo_dsdv_svc_rs__t3/smell_review/3_5_place_dp-1223-0400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now
- 2026-12-23 04:01 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2589485-1798027071 on outgoing-giraffe: rc=1 after 205 s, ended 12:01:03, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local/run3.log, cmd: --hosts epyc8 --die --mem 24 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local -- sg ubuntu -c python3 -I /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./run3.log: ERROR [inp
- 2026-12-23 04:01 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 2 kit-class(es): pws_pv41o pws [SILENT] epyc8: log silent 2.9 h (> 1 h); render no-odb-yet | qpass_pv48r passes [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-23 04:05 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2702871-1798027314 on outgoing-giraffe: rc=1 after 242 s, ended 12:05:43, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local/run4.log, cmd: --hosts epyc8 --die --mem 24 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local -- sg ubuntu -c python3 -I /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./run4.log: ERROR [inp
- 2026-12-23 04:05 PST DIED [private] ot-run oth-ubuntu-2793107-1798027506 on outgoing-giraffe: rc=2 after 40 s, ended 12:05:41, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b8_cbx_q10__cl89936551.log, cmd: --plan-job bind --mem 24 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch8/cc_fork3@6ecf2b69a0cd -- env OT_PL | class=DESIGN-FAIL cause=bind: REFUSED before the elab: FAI
- 2026-12-23 04:05 PST DIED [private] ot-run oth-ubuntu-2792940-1798027506 on outgoing-giraffe: rc=2 after 40 s, ended 12:05:41, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/b8_cbn_q00__cldbcda913.log, cmd: --plan-job bind --mem 24 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/launch8/cc_fork3@6ecf2b69a0cd -- env OT_PL | class=DESIGN-FAIL cause=bind: REFUSED before the elab: FAI
- 2026-12-23 04:08 PST DIED [DIE-QC2] ot-run oth-ubuntu-3726350-1798027297 on renewed-glider: rc=2 after 413 s, ended 12:08:26, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_s4.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_BASELINE=/srv/opentallas-s | class=TOOL-TRACEBACK cause=bind: plan_gate_pre FAIL DERIVEDNAME-UNCHECKED tt_ct
- 2026-12-23 04:11 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 04:15 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): t5ak 5_1_grt [SILENT] epyc14: log silent 1.2 h (> 1 h); render render-skipped: MemAvailable 130 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 04:16 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2841386-1798027614 on outgoing-giraffe: rc=1 after 602 s, ended 12:16:44, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local/run5.log, cmd: --hosts epyc8 --die --mem 24 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/g0local -- sg ubuntu -c python3 -I /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run5.log: G0 FAIL: 2 errors, 0
- 2026-12-23 04:16 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pws_pv38r pws [SILENT] epyc8: log silent 2.9 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 04:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-23 04:18 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t5 sdc_lint [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 04:19 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t7 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T7b/kit/gen/svc_lo_dsdv_svc_rs__t7/vis_review/place-gp-1223-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-12-23 04:20 PST RENDER [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t3 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3b_m9/gen/ot_s81sl_leaf__t3/vis_review/place-gp-1223-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-23 04:20 PST DIED [DIE-QC2] ot-run oth-ubuntu-3993182-1798028105 on renewed-glider: rc=1 after 357 s, ended 12:20:50, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/pgp_alone.log, cmd: --mem 60 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_BASELINE=/srv/opentallas-scratch2/claude/DI | class=DESIGN-FAIL cause=WARN DERIVEDNAME slw_hc0__cl4f54b7a3__pvde134a90: 4 r
- 2026-12-23 04:21 PST RENDER [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 checkpoint render(s) started: 3431922 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/SIGN-QC-QFD/f6g/vis_review/place-gp-1223-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/
- 2026-12-23 04:23 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc10 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc8 /usr/local/bin/ot-heavy-reconcile differs from main tools/flee
- 2026-12-23 04:26 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (619): oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-11032
- 2026-12-23 04:27 PST DIED [DIE-QC2] ot-run oth-ubuntu-4123480-1798028496 on renewed-glider: rc=1 after 350 s, ended 12:27:15, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/pgp_alone2.log, cmd: --mem 60 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_BASELINE=/srv/opentallas-scratch2/claude/DI | class=DESIGN-FAIL cause=WARN DERIVEDNAME slw_hc0__cl4f54b7a3__pvde134a90: 4 
- 2026-12-23 04:27 PST FLEET-FIX [FLEET-FIX -> DIE-S81; KV-WIDE; KV-PV-REBUILD; KV-HUBC] COORD asks us to lower over-reserved memory when the peak is over. Questions, each with the numbers: DIE-S81: qviewA epyc14 (250 GB declared, 6 workers all waiting for 6_final.odb.ok pulls): will the DB pull deliver, and is 6 x 40g docker the real peak? KV-WIDE: stage2_close kv3_io_ft_v1 on epyc7 (143 GB declared, ECO docker hold
- 2026-12-23 04:28 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2883012-1798027332 on loved-redfish: rc=1 after 1599 s, ended 12:28:44, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind4b.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=BIND-FAIL cause=bind: 18 WARN-OUT-OF-SCOPE finding(s) on types the p

