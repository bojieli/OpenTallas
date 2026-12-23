# COORD snapshot 2026-12-23 13:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: fb3366737a6d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- FLEET-FIX agent ? last post 2026-12-23 13:29 FLEET-FIX
- PHY-BRIDGE agent ? last post 2026-12-23 13:29 DIED
- QC-REBUILD-3 agent ? last post 2026-12-23 13:26 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 13:25 ALERT
- QC-MARKS-SLE agent ? last post 2026-12-23 13:24 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 13:23 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 13:23 DIED
- DIE-QC2 agent ? last post 2026-12-23 13:23 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 13:20 DIED
- SMELL-WATCH agent ? last post 2026-12-23 13:17 SMELL
- S81-DSDV-DEAD agent ? last post 2026-12-23 13:17 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 13:17 HOURLY
- AUTO-CLOSE agent ? last post 2026-12-23 13:17 RESULT
- DIE-HEAD agent ? last post 2026-12-23 13:13 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 13:13 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 13:11 DIED
- M11-SVC-HI agent ? last post 2026-12-23 13:10 DIED
- KIT-WAVE agent ? last post 2026-12-23 13:09 WAIT-STATE
- SIGN-QC-REST agent ? last post 2026-12-23 13:08 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 13:07 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-23 13:07 STATE
- QC-REBUILD agent ? last post 2026-12-23 13:06 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 13:01 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 12:53 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-23 12:52 STATE
- S81-COL-STAGE2 agent ? last post 2026-12-23 12:49 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 12:40 DIED
- SIGN-QC-QFD agent ? last post 2026-12-23 12:37 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 12:28 DIED
- hub-coord agent ? last post 2026-12-23 12:18 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 12:07 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 12:02 DIED
- KV-HGI-WIDE agent ? last post 2026-12-23 11:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 11:25 NEEDS-ACTION
- QC-TRIM-4 agent ? last post 2026-12-23 11:23 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 11:21 DIED
- VIEW-CANARY agent ? last post 2026-12-23 11:17 ALERT
- WS-DISK agent ? last post 2026-12-23 10:55 FLEET-FIX
- KV-PV-REBUILD agent ? last post 2026-12-23 10:51 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 10:44 DIED
- SIGN-S81 agent ? last post 2026-12-23 10:42 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 13:30 PST)
count_hourly (row 2026-12-23 13:05): signed any plan 646 | current plan 495 | deferred re-sign 27 (head 2, kv 3, qc 15, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (303.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (303.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (303.6h) · owner S81-INT-R3
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1069.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (303.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (302.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (273.7h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (163.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3169 commits / missing none
- TOOLS-LAG qwen_kvsys 3713 commits / missing none
- TOOLS-LAG s81 3713 commits / missing none
- TOOLS-LAG s81_head 15 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 13:05 | tolera L65.49/112 units0 free66G | loved- L147.28/96 units32 free157G | outgoi L110.84/96 units36 free66G | renewe L90.73/96 units44 free84G | civil- L100.62/96 units31 free37G | mighty L120.43/96 units29 free62G | exact- L44.43/96 units19 free31G | helped L167.91/112 units22 free75G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    13:30:22 up 60 days,  9:10, 249 users,  load average: 50.20, 50.56, 57.72

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 127 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 31 GB (avail 123, reserve 0, fresh 0, peak 290.1) load 160/96 waiters 20:941 GB oldest 4.4 h run 35 threads 475/96 root 69% scratch 102 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 46 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 106 GB (avail 237, reserve 0, fresh 0, peak 364.1) load 115/96 waiters 9:783 GB oldest 0.2 h run 48 threads 682/96 root 73% scratch 88 GB DRAINING 
    epyc10 admits 34 GB (avail 206, reserve 0, fresh 0, peak 391.8) load 92/96 waiters 5:348 GB oldest 4.7 h run 31 threads 454/96 root 76% scratch 133 GB
    epyc13 admits 234 GB (avail 434, reserve 0, fresh 0, peak 305.1) load 124/96 run 25 threads 873/96 root 52% scratch 61 GB DRAINING (61 of 90 GB, new job dirs re
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 48 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 9 GB (avail 88, reserve 0, fresh 0, peak 91.4) load 177/112 waiters 2:108 GB oldest 0.0 h run 22 threads 547/112 root 83% scratch 73 GB DRAINING (
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 303 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 11:16 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 246 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:45 --disk 20 GB; no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 226 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 12:01 --disk 20 GB (default); epyc14: scratch disk /srv/openta
    ot-run status: BLOCKED 223 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 12:04 --disk 3 GB; epyc14: scrat
    ot-run status: BLOCKED 215 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 11:57 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 181 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 181 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 171 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa: 10:49 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 170 min M11-SVC-HI /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a: 10:50 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 155 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/vd_stm_v2_cl7b3062fa: 11:54 --disk 20 GB (default); no refusal on the o
    ot-run status: BLOCKED 101 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/timing/slw_hc3__clccfc3e6b__pv39aac7a1/diff: 12:00 --disk 2 GB; no refu
    ot-run status: BLOCKED 82 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 13:28 --disk 20 GB (default); localhost: scratch disk /srv/op
    ot-run status: BLOCKED 76 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/coll_ftc: 13:28 --disk 20 GB; no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 70 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v2__cl69f5e854: 13:28 --disk 20 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 57 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/native59: 13:24 --disk 20 GB; no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 32 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fe_v2: 13:18 --disk 1 GB; localhost: scratch disk /srv/opentallas-scratc
    ot-run status: BLOCKED 32 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v3: 13:18 --disk 1 GB; localhost: scratch disk /srv/opentallas-scratc
    ot-run status: BLOCKED 31 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/slw_fw_v1__clf51c11d8__cl592e3d37: 13:30 --disk 20 GB; no refusal on the ot-
    ot-run status: BLOCKED 16 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/so/fe2: 13:25 --disk 20 GB (default); no refusal on the ot-run side: the host 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 13:30:07 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/svc_lo_dsdv_svc_rs__t1: CAUSE-CAP [owner COORD]: attempt 4 failed on FLOW|place|Error: global_place.tcl, N OT_CLAND no legal nonoverlapping 
    2026-12-23 13:30:07 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc10 -> epyc7 (most free memory)
    2026-12-23 13:30:07 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 13:30:07 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 13:30:07 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 13:30:08 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4651 (every 3, rt tools:986859): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 13:07 PST DIED [DIE-HEAD] ot-run otrun-loved-redfish-2353676 on loved-redfish: rc=78 after 5 s, ended 21:07:05, log /srv/opentallas-scratch2/claude/DIE-HEAD/swapmaps/bm_hd_spn.runlog, cmd: --mem 45 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD/swapmaps -- bash /srv/opentallas-scratch2/claude/DIE-HEAD/swapmaps/bm_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-23 13:07 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3480248 on mighty-parakeet: rc=80 after 5 s, ended 21:07:19, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_spn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-sc
- 2026-12-23 13:07 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3480321 on mighty-parakeet: rc=80 after 5 s, ended 21:07:19, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_st_n3_turn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/openta
- 2026-12-23 13:07 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3480894 on mighty-parakeet: rc=80 after 5 s, ended 21:07:20, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_host_n.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas
- 2026-12-23 13:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 13:07 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 21:07Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 13:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current ff5b98021f43 != hub 716f8e39f69a. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 13:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ff5b98021f43 != hub 008a7c9b946e
- 2026-12-23 13:08 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-679230-1798060052 on outgoing-giraffe: rc=1 after 44 s, ended 21:08:10, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w/dec4.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w --mem 30 --threads 8 -- docker run --rm --ne | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dec4
- 2026-12-23 13:08 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-23 13:09 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-23 13:09 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3541295 on mighty-parakeet: rc=80 after 4 s, ended 21:09:27, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_spn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-sc
- 2026-12-23 13:09 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3541313 on mighty-parakeet: rc=80 after 4 s, ended 21:09:27, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_st_n3_turn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/openta
- 2026-12-23 13:09 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3541810 on mighty-parakeet: rc=80 after 5 s, ended 21:09:28, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_host_n.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas
- 2026-12-23 13:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 64 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:10 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-328519-1798052373 on mighty-parakeet: rc=143 after 7874 s, ended 21:10:44 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2rsa/otrun_rr.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2rsa -- bash -c docker ru | class=CANCEL cause=SIGTERM (rc 143): cancelled
- 2026-12-23 13:11 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 61 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:11 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1551643-1798059220 on renewed-glider: rc=143 after 5339 s, ended 21:11:04, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/pgnew_otrun_e9.out, cmd: --mem 60 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/pgnew -- bash /srv/opentallas-scratch2/claude/DIE-HEA | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-23 13:11 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3599554 on mighty-parakeet: rc=80 after 4 s, ended 21:11:35, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_spn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-sc
- 2026-12-23 13:11 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3599888 on mighty-parakeet: rc=80 after 4 s, ended 21:11:35, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_st_n3_turn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/openta
- 2026-12-23 13:11 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3600511 on mighty-parakeet: rc=80 after 4 s, ended 21:11:36, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_host_n.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas
- 2026-12-23 13:11 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 21:11Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 13:12 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2650465-1798058282 on civil-redfish: rc=1 after 2066 s, ended 21:12:24, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t30__cl1653104c/so_ctl.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t30__cl1653104c --mem 48 --threads 8 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=- drc: NOT RUN | evid
- 2026-12-23 13:12 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 60 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:13 PST FLEET-FIX [FLEET-FIX -> COORD] 21:13Z epyc9 scratch2 free 94.9 GB (+21.2 GB/h since watch start); epyc8 scratch2 free 59 GB; epyc9 root 121 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 13:13 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 59 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:13 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3658194 on mighty-parakeet: rc=80 after 4 s, ended 21:13:44, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_host_n.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas
- 2026-12-23 13:13 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3657573 on mighty-parakeet: rc=80 after 5 s, ended 21:13:44, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_spn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-sc
- 2026-12-23 13:13 PST DIED [DIE-HEAD] ot-run otrun-mighty-parakeet-3657732 on mighty-parakeet: rc=80 after 5 s, ended 21:13:44, log /srv/opentallas-scratch3/claude/DIE-HEAD/real10/swap/bm_hd_st_n3_turn.runlog, cmd: --mem 45 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/DIE-HEAD/real10 -- bash /srv/opentallas-scratch3/claude/DIE-HEAD/real10/bm_one | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/openta
- 2026-12-23 13:13 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1215543-1798058281 on renewed-glider: rc=1 after 2159 s, ended 21:13:56, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t28/so_ctl.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t28 --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so_c
- 2026-12-23 13:14 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 57 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 21:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:272GB/oomkill+0/earlyoom+0 epyc10:176GB/oomkill+2/earlyoom+0 epyc13:343GB/oomkill+0/earlyoom+0 epyc14:502GB/oomkill+0/earlyoom+0 intel3:128GB/oomkill+0/earlyoom+0 epyc7:166GB/oomkill+2/earlyoom+0
- 2026-12-23 13:15 PST DIED [DIE-QC2] ot-run oth-ubuntu-210264-1798059067 on outgoing-giraffe: rc=1 after 1485 s, ended 21:15:46, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_att6_m11.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind_att6_m11.log: bind: plan_
- 2026-12-23 13:15 PST SMELL [SMELL-WATCH -> DIE-HEAD-PIPE; cc COORD] 1 kit-class(es): pg pg [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 13:15 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 56 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:16 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit 5_1_grt [SILENT] epyc13: log silent 1.0 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k9/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-23 13:17 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_kv3_hgi_v8: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log); register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v8_m11_1222/kv3_hgi_v8/s2close/i1_register_guard.log); setup: step failed: incremental route failed
- 2026-12-23 13:17 PST DIED [S81-DSDV-DEAD] ot-run otrun-civil-redfish-3704533 on civil-redfish: rc=78 after 4 s, ended 21:17:00, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of20_hi4/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of20_hi4 -- sg ubuntu -c env P | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch 
- 2026-12-23 13:17 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t4 1_1_yosys_canonicalize [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 13:17 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 55 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 13:18 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 52 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:19 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 51 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:20 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-958186-1798060648 on outgoing-giraffe: rc=1 after 172 s, ended 21:20:13, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp/logQ.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp --mem 24 --threads 4 -- docker run --rm --name cmp_Q --net | class=TOOL-TRACEBACK cause=Error: cmp.tcl, 189 STA-2204
- 2026-12-23 13:21 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 57 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:22 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 53 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:23 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2952425-1798059013 on mighty-parakeet: rc=2 after 1971 s, ended 21:23:00 env=wave+0, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/run_armL1d.log, cmd: --mem 18 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/kit -- bash /srv/opentallas-scratc | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./cbf_q00_s2/run_gr
- 2026-12-23 13:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1751904-1798056189 on mighty-parakeet: rc=1 after 4797 s, ended 21:23:03, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctl/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctl --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.log: - hold_ff: FAIL
- 2026-12-23 13:23 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-3114056-1798059357 on mighty-parakeet: rc=2 after 1655 s, ended 21:23:26 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L3/run_L3.log, cmd: --mem 18 --threads 16 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L3/kit -- bash  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./cbf_q00_
- 2026-12-23 13:23 PST DIED [DIE-QC2] ot-run oth-ubuntu-3895617-1798061008 on civil-redfish: rc=127 after 12 s, ended 21:23:33, log none, cmd: --mem 16 --threads 2 --hosts civil-redfish,epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/ctlm_pincheck --disk 1 -- docker run --rm -i | class=SETUP cause=command could not start (rc 127)
- 2026-12-23 13:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1751940-1798056189 on mighty-parakeet: rc=1 after 4852 s, ended 21:23:58, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctlns/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctlns --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.log: - hold_ff: FA
- 2026-12-23 13:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 55 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:24 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3033861-1798061038 on tolerant-swine: rc=139 after 40 s, ended 13:24:25, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/cl1_trim/w/rep2.json.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/cl1_trim --mem 40 --threads 2 -- docker run --rm --network none --memory 40 | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 13:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 94 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:26 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 21:26Z [intel2: NO NEW FOLDERS until it is back at 100 GB (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 13:26 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-3113900-1798059357 on mighty-parakeet: rc=2 after 1847 s, ended 21:26:38 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L2/run_L2.log, cmd: --mem 18 --threads 16 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L2/kit -- bash  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./cbf_q00_
- 2026-12-23 13:29 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (954): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 13:29 PST FLEET-FIX [FLEET-FIX -> COORD] ALERT 21:29Z epyc8 scratch2 free 46 GB < 50 GB (QC kit 10 about to start)
- 2026-12-23 13:29 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-829024-1798061348 on ubuntu: rc=1 after 26 s, ended 13:29:29, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/work/eco -- bash /srv/opentallas-scratch2/clau | class=NO-LOG cause=rc 1 after 26 s: no log at none (the job named no log; stdout/stderr were not files)

