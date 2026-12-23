# COORD snapshot 2026-12-23 09:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 513c3c57526f

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- S81-DSDV-DEAD agent ? last post 2026-12-23 09:44 DIED
- FLEET-FIX agent ? last post 2026-12-23 09:42 FLEET-FIX
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 09:42 ALARM
- SIGN-QC-QFD agent ? last post 2026-12-23 09:42 DIED
- M11-SVC-HI agent ? last post 2026-12-23 09:41 DIED
- WS-DISK agent ? last post 2026-12-23 09:40 FLEET-FIX
- MERGE-QUEUE agent ? last post 2026-12-23 09:37 STATE
- DIE-HEAD agent ? last post 2026-12-23 09:36 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 09:35 DIED
- KIT-WAVE agent ? last post 2026-12-23 09:35 ALERT
- AUTO-CLEAN agent ? last post 2026-12-23 09:35 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-23 09:32 DIED
- SMELL-WATCH agent ? last post 2026-12-23 09:31 RENDER
- QC-DRC-CLASS agent ? last post 2026-12-23 09:31 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 09:30 DIED
- hub-coord agent ? last post 2026-12-23 09:28 DIED
- KV-WIDE9 agent ? last post 2026-12-23 09:28 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 09:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 09:25 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-12-23 09:24 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 09:20 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-23 09:17 HOURLY
- SIGN-QC-SLE agent ? last post 2026-12-23 09:15 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 09:12 ALERT
- S81-DSDV-LIVE agent ? last post 2026-12-23 09:10 DIED
- DIE-KV agent ? last post 2026-12-23 09:09 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 09:09 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 09:06 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 09:04 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 09:03 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 09:03 ALERT
- S81-START-PROVIDER agent ? last post 2026-12-23 08:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 08:53 STATE
- KV-WIDE agent ? last post 2026-12-23 08:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 08:53 DIED
- private agent ? last post 2026-12-23 08:46 DIED
- SIGN-HEAD agent ? last post 2026-12-23 08:43 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 08:23 DIED
- PIN-GAP agent ? last post 2026-12-23 07:49 DIED
- hub-git-sync agent ? last post 2026-12-23 07:45 FLEET
- S81-COLUMNS-1221 agent ? last post 2026-12-23 07:17 DIED
- DIE-QC2 agent ? last post 2026-12-23 07:06 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 07:03 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 07:02 DIED
- QC-REBUILD agent ? last post 2026-12-23 07:00 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 07:00 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 06:45 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 09:45 PST)
count_hourly (row 2026-12-23 09:05): signed any plan 645 | current plan 496 | deferred re-sign 26 (head 1, kv 3, qc 15, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 59 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (299.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (299.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (299.9h) · owner S81-INT-R3
- [ ] STALE.KV 53 (cores 0, types 53) · by owner: OPUS-FIX-KV-HGI-R6 22, KV-WAITBIND-R1 13, OPUS-FIX-KV-PV-R7 10, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1065.3h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (298.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (270h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (230.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3059 commits / missing none
- TOOLS-LAG qwen_kvsys 3603 commits / missing none
- TOOLS-LAG s81 3603 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 09:05 | tolera L141.76/112 units0 free479G | loved- L147.87/96 units34 free328G | outgoi L91.87/96 units36 free147G | renewe L110.61/96 units46 free99G | civil- L105.43/96 units26 free184G | mighty L129.32/96 units35 free149G | exact- L152.34/96 units45 free188G | helped L226.17/112 units36 free157G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  406G   39G  92% /
    09:45:27 up 60 days,  5:25, 292 users,  load average: 144.67, 143.58, 142.52

## ot-run status
    ot-run status: localhost admits 189 GB (avail 391, reserve 0, fresh 0, peak 238.5) load 145/112 waiters 8:524 GB oldest 0.2 h run 31 threads 710/112 root 92% sc
    epyc7 admits 124 GB (avail 265, reserve 0, fresh 0, peak 397.7) load 176/96 waiters 3:235 GB oldest 0.7 h run 39 threads 663/96 root 67% scratch 261 GB
    epyc8 admits 136 GB (avail 284, reserve 0, fresh 0, peak 406) load 117/96 waiters 1:128 GB oldest 1.7 h run 38 threads 365/96 root 70% scratch 127 GB
    epyc9 admits 290 GB (avail 520, reserve 0, fresh 0, peak 314) load 82/96 run 46 threads 583/96 root 71% scratch 63 GB DRAINING (63 of 90 GB, new job dirs refuse
    epyc10 admits 41 GB (avail 218, reserve 0, fresh 0, peak 524.8) load 162/96 waiters 19:843 GB oldest 2.2 h run 32 threads 423/96 root 70% scratch 128 GB
    epyc13 admits 452 GB (avail 603, reserve 0, fresh 0, peak 305) load 113/96 run 24 threads 689/96 root 58% scratch 128 GB
    epyc14 admits 83 GB (avail 203, reserve 0, fresh 0, peak 273.8) load 188/96 waiters 13:808 GB oldest 0.9 h run 47 threads 540/96 root 80% scratch 127 GB
    intel3 admits 0 GB (avail 56, reserve 0, fresh 0, peak 128.6) load 184/112 waiters 13:666 GB oldest 1.2 h run 33 threads 693/112 root 80% scratch 136 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 143 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 90 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pinsw_epyc8: 08:26 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 78 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 08:57 --disk 20 GB (default); no refu
    ot-run status: BLOCKED 62 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v1__cl989804f6__cl18eece69: 09:37 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 62 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: 09:37 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 36 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_su_l1__clc6d66f5b: 09:29 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 29 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v2__pv30dda31f__pv88773f93: 09:37 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 21 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 09:44 --disk 20 GB; no refusal on the ot-run side: the host queue (o
    ot-run status: BLOCKED 20 min DIE-QC2 /srv/opentallas-scratch2/claude/DIE-QC2/k10: 09:35 --disk 20 GB (default); no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 16 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 09:40 --disk 3 GB; no refusal on the ot-run s
    ot-run status: BLOCKED 15 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 09:40 --disk 3 GB; no refusal on 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 09:41:27 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 09:41:37 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 299.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 299.8 h, FLAGGED
    2026-12-23 09:45:09 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-23 09:45:13 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-23 09:45:13 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-23 09:45:17 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 09:16 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 kit-class(es): deck_cbf deck_pin [SILENT] epyc13: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 09:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 335 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 09:17 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 304 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 09:17 PST FLEET-FIX [FLEET-FIX -> COORD] 17:40Z answers to your four corrections.
- 2026-12-23 09:17 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 284 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 09:17 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 328 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 09:18 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 17:18Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 09:18 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for 307 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on intel3
- 2026-12-23 09:20 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (23 GB) at 2026-12-23T17:20:01Z.
- 2026-12-23 09:20 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 09:21 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-3207261-1798045821 on loved-redfish: rc=1 after 656 s, ended 17:21:13, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/so1.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore --mem 48 --threads 8 -- env OT_TOOLSTALE_RT=/srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -34.31 ps < 0 | evidence=./so1/sh
- 2026-12-23 09:21 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-727096 on tolerant-swine: rc=78 after 7 s, ended 09:21:46, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scra
- 2026-12-23 09:24 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches nothing: hub disk low: / 39 GB free < 64 GB (a hub ENOSPC killed 28 units on 11-15; running units untouched; free the hub disk, the next tick resumes)
- 2026-12-23 09:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/slw_su_l1__clcc9d0155 signed but not counted for 278.9 h: missing gate merged-GDS DRC (retired record slw_su_l1__clcc9d0155: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 09:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_kvsys owner] qwen_kvsys/kv_cland_w525_ns_4e51a signed but not counted for 3.6 h: missing gate export (set aside: not exported after one retry (spool age 3.1 h): /srv/opentallas-scratch2/claude/SIGN-KV2/units/kv_cland_w525_ns_4e51a/so_exp/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 09:25 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (23 GB) at 2026-12-23T17:25:01Z.
- 2026-12-23 09:26 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-933185-1798046778 on tolerant-swine: rc=1 after 18 s, ended 09:26:24, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/real9test.out, cmd: --mem 100 --threads 16 --priority die --hosts intel2 --disk 150 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/real9test -- env PI | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./chain/combo.log: tap_terminals
- 2026-12-23 09:26 PST DIED [TRUTH-RECHECK] ot-run otrun-tolerant-swine-964775 on tolerant-swine: rc=78 after 4 s, ended 09:26:55, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/hd_ctl_e-a350408a6122 -- docker run - | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 09:27 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: manifest check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 09:27 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current b52d3ad3599d != hub 6b4604adfe26 ; epyc7: rt/current b52d3ad3599d != hub 6b4604adfe26
- 2026-12-23 09:27 PST DIED [KV-WIDE9] ot-run oth-ubuntu-1641388-1798046851 on renewed-glider: rc=2 after 28 s, ended 17:27:56, log /srv/opentallas-scratch2/claude/KV-WIDE9/bind_ioft1/ot_run.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE9/bind_ioft1/launch --hosts epyc9 -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_slab_struc
- 2026-12-23 09:27 PST DIED [KV-WIDE9] ot-run oth-ubuntu-1641707-1798046851 on renewed-glider: rc=2 after 30 s, ended 17:27:58, log /srv/opentallas-scratch2/claude/KV-WIDE9/bind_eo/ot_run.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE9/bind_eo/launch --hosts epyc9 -- bash /srv/opentallas-scratch2/claude/KV- | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_slab_structur
- 2026-12-23 09:28 PST DIED [KV-WIDE9] ot-run oth-ubuntu-1641566-1798046851 on renewed-glider: rc=2 after 32 s, ended 17:28:00, log /srv/opentallas-scratch2/claude/KV-WIDE9/bind_ioft/ot_run.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE9/bind_ioft/launch --hosts epyc9 -- bash /srv/opentallas-scratch2/claude/K | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_slab_struct
- 2026-12-23 09:28 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-1030324-1798046893 on tolerant-swine: rc=2 after 30 s, ended 09:28:38, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a3/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a3 --mem 22 --threads 8 -- python3 -I /srv/opentallas-scratch2/claud | class=SETUP cause=usage: signoff.py [-h]
- 2026-12-23 09:28 PST DIED [hub-coord] ot-run oth-ubuntu-2868862-1798042705 on tolerant-swine: rc=1 after 4220 s, ended 09:28:41, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-MARKS-SLW/mv/drc3.log, cmd: --threads 1 --disk 3 --hosts intel3 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/viaq2 --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SL | class=DESIGN-FAIL cause=DRC_TRUTH markers 1108 class_a 880
- 2026-12-23 09:29 PST DIED [TRUTH-RECHECK] ot-run otrun-tolerant-swine-1080503 on tolerant-swine: rc=78 after 7 s, ended 09:29:43, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/qc_cland_w515_n_d8_rsf_codex-214a7e3e | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 09:29 PST DIED [TRUTH-RECHECK] ot-run otrun-tolerant-swine-1091466 on tolerant-swine: rc=78 after 4 s, ended 09:29:54, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/qc_cland_w517_s_d4_bci10_codex-adefc7 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 09:30 PST DIED [TRUTH-RECHECK] ot-run otrun-tolerant-swine-1100265 on tolerant-swine: rc=78 after 3 s, ended 09:30:02, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/sle_cland_w457_s_s9-30dbd2e88292 -- d | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 09:30 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (23 GB) at 2026-12-23T17:30:01Z.
- 2026-12-23 09:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 339 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 09:31 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t10 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10/gen/dsdv_slice_c1x_C__t10/vis_review/place-gp-1223-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-23 09:31 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1195550-1798042922 on mighty-parakeet: rc=1 after 4162 s, ended 17:31:21, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_ctl/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_ctl --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.log: - drc: NOT RUN 
- 2026-12-23 09:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 352 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 09:31 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-1190254 on tolerant-swine: rc=78 after 7 s, ended 09:31:53, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 09:32 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-678299-1798042416 on outgoing-giraffe: rc=1 after 4721 s, ended 17:32:09, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-XW3/bind.otrun.log, cmd: --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-XW3 -- bash /srv/opentallas-scratch2/claude/CLOSU | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE
- 2026-12-23 09:32 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-678714-1798042417 on outgoing-giraffe: rc=1 after 4735 s, ended 17:32:23, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-X6/bind.otrun.log, cmd: --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-X6 -- bash /srv/opentallas-scratch2/claude/CLOSUR | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE 
- 2026-12-23 09:32 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 351 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 09:33 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 320 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 09:33 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 301 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 09:33 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-1638469-1798046849 on renewed-glider: rc=1 after 346 s, ended 17:33:12, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a2/run.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a2 --mem 22 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -34.31 ps < 0 | evidence=./ou
- 2026-12-23 09:34 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1596224-1798038028 on tolerant-swine: rc=1 after 9219 s, ended 09:34:02, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctlm/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctlm --mem 50 --threads 16 -- env O | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-23 09:34 PST FLEET-FIX [FLEET-FIX -> COORD, DISK-3] epyc13 scratch2 lane folders, top level, 62 measured, 1203 GB, PARTIAL (du still running) 17:34Z; last write = newest file within 3 levels. Biggest first:
- 2026-12-23 09:34 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 345 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 09:35 PST ALERT [KIT-WAVE -> COORD, FLEET-OPS-R] hub disk floor held 2 ticks: hub disk low: / 38 GB free < 64 GB. Hub writers only are held (launches whose gen host is the hub); build-host launches continue. Top hub writers: unknown
- 2026-12-23 09:35 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (22 GB) at 2026-12-23T17:35:01Z.
- 2026-12-23 09:35 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for 324 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on intel3
- 2026-12-23 09:35 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2379190-1798041596 on tolerant-swine: rc=1 after 5743 s, ended 09:35:35, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv48_so_repm3/so.log, cmd: --hosts intel3 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv48_so_repm3 --mem 84 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EX | class=DESIGN-FAIL cause=SIGNOFF repm_pv48: NOT SIGNED [minimal prof
- 2026-12-23 09:36 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 17:36Z: MemAvailable 257 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 42.6 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 09:36 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1512794-1798046430 on renewed-glider: rc=1 after 972 s, ended 17:36:38, log /srv/opentallas-scratch2/claude/DIE-HEAD/real9/ot_run_2g.log, cmd: --mem 70 --threads 16 --disk 30 --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD/real9 -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit2g/kit.log: ValueError: add_o
- 2026-12-23 09:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: manifest check failed
- 2026-12-23 09:40 PST FLEET-FIX [FLEET-FIX -> COORD] 18:05Z DISKS epyc10/epyc9 + worktrees + PR #934.
- 2026-12-23 09:40 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (22 GB) at 2026-12-23T17:40:01Z.
- 2026-12-23 09:41 PST FLEET-FIX [FLEET-FIX -> COORD] 18:15Z epyc10 DISK TABLE, run folders of running jobs (du + files modified in the last 2 h; epyc10 free 118 GB now, 111 at 17:55Z):
- 2026-12-23 09:41 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-1667207 on tolerant-swine: rc=78 after 6 s, ended 09:41:59, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 09:42 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 137 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_C__t1-4055141  MB-upper;dpkit-dsdv_slice_lepe_mu_C__t1-4039616  MB-upper;
- 2026-12-23 09:42 PST FLEET-FIX [FLEET-FIX -> COORD] 18:25Z epyc9 DISK TABLE (run folders of running jobs; free 70.9 GB now, 73.6 at 17:55Z, 78.2 at 17:31Z: about 7-10 GB/h):
- 2026-12-23 09:42 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-1101666-1798047000 on tolerant-swine: rc=1 after 776 s, ended 09:42:51, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a3/run2.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a3 --mem 22 --threads 8 -- python3 -I /srv/opentallas-scratch2/claud | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./out/short_scan/scan.
- 2026-12-23 09:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1934919-1798047820 on renewed-glider: rc=2 after 83 s, ended 17:44:54, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X -- sg ubuntu -c en | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_s
- 2026-12-23 09:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1935228-1798047820 on renewed-glider: rc=2 after 85 s, ended 17:44:56, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X -- sg ubuntu -c en | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_s

