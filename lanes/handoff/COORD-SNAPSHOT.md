# COORD snapshot 2026-12-23 18:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8dac83133b03

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 33 live
- QC-DRC-CLASS agent ? last post 2026-12-23 18:27 DIED
- FLEET-FIX agent ? last post 2026-12-23 18:24 FLEET-FIX
- CLOSURE-SVC-LO agent ? last post 2026-12-23 18:20 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 18:20 ALERT
- S81-DSDV-DEAD agent ? last post 2026-12-23 18:18 DIED
- SMELL-WATCH agent ? last post 2026-12-23 18:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-23 18:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-23 18:17 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-23 18:16 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-23 18:15 STATE
- QC-PIPE-RTL agent ? last post 2026-12-23 18:15 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 18:15 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 18:11 DIED
- SEAM-REVIEW agent ? last post 2026-12-23 18:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 18:07 STATE
- S81-COL-STAGE2 agent ? last post 2026-12-23 18:06 DIED
- kw43-wave-1109n agent ? last post 2026-12-23 18:06 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 18:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 18:04 RESULT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 17:58 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-23 17:52 STATE
- private agent ? last post 2026-12-23 17:31 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 17:25 NEEDS-ACTION
- M11-SVC-HI agent ? last post 2026-12-23 16:55 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 16:48 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 16:47 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 16:12 DIED
- PIN-GAP agent ? last post 2026-12-23 15:43 DIED
- QC-REBUILD-3 agent ? last post 2026-12-23 15:39 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 15:38 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-23 15:38 NEEDS-LANE
- PLATEAU-ACT agent ? last post 2026-12-23 15:34 PLATEAU-ACT
- TRUTH-RECHECK agent ? last post 2026-12-23 15:32 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 18:30 PST)
count_hourly (row 2026-12-23 18:05): signed any plan 647 | current plan 494 | deferred re-sign 29 (head 2, kv 3, qc 17, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: other flow error 21 (cbn_q00__cldbcda913, +20) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 74 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (308.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (308.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (308.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (308.6h) · owner QC-FW
- [ ] STALE.KV 70 (cores 3, types 67) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1074.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (308.6h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (308.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (308.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (307.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (278.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (239.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (168.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3225 commits / missing none
- TOOLS-LAG qwen_kvsys 3769 commits / missing none
- TOOLS-LAG s81 3769 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 18:05 | tolera L18.89/112 units0 free208G | loved- L126.05/96 units21 free187G | outgoi L29.18/96 units15 free176G | renewe L44.05/96 units33 free218G | civil- L76.92/96 units21 free616G | mighty L12.63/96 units7 free34G | exact- L84.27/96 units22 free486G | helped L17.19/112 units8 free140G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  441G  3.5G 100% /
    18:30:28 up 60 days, 14:10, 220 users,  load average: 56.24, 48.82, 40.22

## ot-run status
    ot-run status: localhost admits 430 GB (avail 625, reserve 0, fresh 0, peak 47.3) load 56/112 run 13 threads 677/112 root 100% scratch 197 GB ONLY --dir on scra
    epyc7 admits 84 GB (avail 203, reserve 0, fresh 0, peak 159.5) load 163/96 waiters 2:22 GB oldest 0.0 h run 26 threads 388/96 root 59% scratch 169 GB
    epyc8 admits 208 GB (avail 395, reserve 0, fresh 0, peak 439.8) load 144/96 waiters 2:84 GB oldest 0.1 h run 35 threads 845/96 root 72% scratch 145 GB
    epyc9 admits 191 GB (avail 369, reserve 0, fresh 0, peak 189) load 101/96 waiters 16:774 GB oldest 0.2 h run 47 threads 888/96 root 63% scratch 350 GB
    epyc10 admits 24 GB (avail 192, reserve 0, fresh 0, peak 263.4) load 112/96 waiters 14:817 GB oldest 9.7 h run 27 threads 515/96 root 67% scratch 541 GB
    epyc13 admits 823 GB (avail 887, reserve 0, fresh 0, peak 0) load 6/96 run 6 threads 156/96 root 60% scratch 77 GB DRAINING (77 of 90 GB, new job dirs refused)
    epyc14 admits 197 GB (avail 378, reserve 0, fresh 0, peak 329) load 107/96 waiters 3:180 GB oldest 0.1 h run 33 threads 373/96 root 60% scratch 407 GB
    intel3 admits 368 GB (avail 560, reserve 0, fresh 0, peak 0) load 71/112 run 22 threads 565/112 root 65% scratch 180 GB
    next 16-thread 32 GB job -> intel3
    with --dir on scratch2 -> localhost
    ot-run status: BLOCKED 604 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 15:37 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 267 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fe1cb_so14: 17:59 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 18:30:09 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-23 18:30:09 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 5 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 6 would-b
    2026-12-23 18:30:09 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-23 18:30:09 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-23 18:30:12 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/dsdv_slice_c1x_C__t8: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row dsdv_slice_c1x_C__t8 is DRAFT: no relaunch / first attempt until its family row
    2026-12-23 18:30:13 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t8: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 17:20 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 01:20Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 17:21 PST FLEET-FIX [FLEET-FIX -> COORD] 01:21Z epyc9 scratch2 free 226.3 GB (+27.5 GB/h since watch start); epyc8 scratch2 free 189 GB; epyc9 root 165 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 17:22 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-706444-1798053919 on civil-redfish: rc=2 after 21470 s, ended 01:22:57 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t9B/route.launch.log, cmd: --mem 48 --threads 12 --hosts civil-redfish --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/a | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5
- 2026-12-23 17:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69 signed but not counted for 2.0 h: missing gate flow tag (record has no src_commit / flow_tag) (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002l_1201/items/sle_st_a_v1__cl989804f6__cl18eece); table lanes/UNCOUNTED-SIGNED
- 2026-12-23 17:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 kit-class(es): coll_core s2close.queue [SILENT] epyc7: log silent 1.0 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/coll_core_1223085818/gen/coll_core/smell_review/s2close.queue-1223-1730PST (rendering). Earl
- 2026-12-23 17:31 PST DIED [private] ot-run oth-ubuntu-3573995-1798046490 on loved-redfish: rc=2 after 30013 s, ended 01:31:22, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 48 --threads 8 -- env OT_AUTO_ | class=TOOL-TRACEBACK cause=no cause line | evi
- 2026-12-23 17:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 17:40 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1037): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 17:42 PST FLEET-FIX [FLEET-FIX -> COORD] 01:42Z epyc9 scratch2 free 228.1 GB (+26.4 GB/h since watch start); epyc8 scratch2 free 177 GB; epyc9 root 165 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 17:44 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_coll_core: NOT CLOSED: 0 setup ends, 4143 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -22.34, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -321.47, "internal_hold_ends": 4143, "port_hold_ends_parent": 11, "passed": false} | final {"tt_wns_ps": -22.34, "set
- 2026-12-23 17:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 01:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:377GB/oomkill+0/earlyoom+0 epyc10:253GB/oomkill+2/earlyoom+0 epyc13:849GB/oomkill+0/earlyoom+0 epyc14:383GB/oomkill+0/earlyoom+0 intel3:758GB/oomkill+0/earlyoom+0 epyc7:347GB/oomkill+2/earlyoom+0
- 2026-12-23 17:45 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t5 3_5_place_dp [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t5B/work/gen/dsdv_slice_c1x_C__t5/smell_review/3_5_place_dp-1223-1745PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits kee
- 2026-12-23 17:46 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: so_2116823_pg_71962 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/a1dk2/gen/svc_hi_dsdv_svc_pvso_entry__t1_rs/vis_review/place-gp-1223-1730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-23 17:46 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 checkpoint render(s) started: dsdv_slice_c3x_C__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_c3x/gen/dsdv_slice_c3x_C__t1/vis_review/place-gp-1223-1745PST | dsdv_slice_lepe_mu_C__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_lepe/gen/dsdv_slice_lepe_mu_C__t1/vis_review/pl
- 2026-12-23 17:47 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: glue PLACE-GP: WNS -418.0 ps, TNS -440, 1 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1223222835/gen/glue/vis_review/
- 2026-12-23 17:47 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl19bb38ef PLACE-GP: WNS -457.6 ps, TNS -303878, 546 endpoints < -150; epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl
- 2026-12-23 17:49 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 01:49Z: MemAvailable 250 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 17:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 12661 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 17:50 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 01:50Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 17:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 17:52 PST: 112 running jobs, PROGRESSING 97, PLATEAU 0, SLOW 8, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-ho
- 2026-12-23 17:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 18:00 PST NOTICE [NOPROG-WATCHDOG -> QC-MARKS-SLE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv38_so/pws38r (intel2 oth-ubuntu-2547307-1798034240 pws, job 12.0 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (10/10 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP o
- 2026-12-23 18:01 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Eo 3_3_place_gp [PLACE] intel2: timing-driven repair looping: 11 timing-driven passes (> 8); render host-unfit: root 97 % full (> 95 %). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable
- 2026-12-23 18:01 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1223222835/gen/glue/vis_review/grt-1223-1800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, wri
- 2026-12-23 18:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 110 containers {'NO-PROGRESS': 1, 'YOUNG': 73, 'NO-DATA': 15, 'KEEP': 5, 'PROGRESS': 15, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: intel2 2549406 pws [NO-PROGRESS: no new non-iteration log line for 12.0 h] REPORT-ONLY: lane-own kit (Q
- 2026-12-23 18:00 PST NOTICE [NOPROG-WATCHDOG -> QC-MARKS-SLE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv38_so/pws38r (intel2 oth-ubuntu-2547307-1798034240 pws, job 12.0 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (10/10 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP o
- 2026-12-23 18:02 PST FLEET-FIX [FLEET-FIX -> COORD] 02:02Z epyc9 scratch2 free 218.5 GB (+24.0 GB/h since watch start); epyc8 scratch2 free 175 GB; epyc9 root 165 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 18:04 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_io_ft_v1: FAILED: clock: RESTORE: internal hold passed before and fails now (-228.64); setup: RESTORE: no gain: margin -447.72 -> -460.59, failing ends 29 -> 29 (10 setup ends, 0 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -510.85, "setup_ends_below_gate": 10, "internal_hold_wns_ps": 
- 2026-12-23 18:05 PST DIED [HEAD-LEP0N] ot-run otrun-renewed-glider-2907887 on renewed-glider: rc=78 after 2 s, ended 02:05:53, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/so327/chain2/run.log, cmd: --hosts epyc9 --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/so327/chain2 -- bash /srv/opentallas-scratch2/claude/HEA | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-23 18:06 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-1902225-1798077957 on tolerant-swine: rc=1 after 22 s, ended 18:06:16, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 40 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attribute 'db
- 2026-12-23 18:06 PST DIED [kw43-wave-1109n] ot-run otrun-loved-redfish-3702003 on loved-redfish: rc=78 after 17 s, ended 02:06:33 env=wave+6, log /tmp/qr2_pack_A.out, cmd: --mem 24 --threads 1 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT-RUN SETUP: interpreter openroad not found on this host (rc 127)
- 2026-12-23 18:06 PST DIED [kw43-wave-1109n] ot-run otrun-loved-redfish-3702002 on loved-redfish: rc=78 after 17 s, ended 02:06:33 env=wave+5, log /tmp/qr2_pack_B3.out, cmd: --mem 24 --threads 1 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT-RUN SETUP: interpreter openroad not found on this host (rc 127)
- 2026-12-23 18:06 PST DIED [S81-COL-STAGE2] ot-run otrun-civil-redfish-2967250 on civil-redfish: rc=78 after 3 s, ended 02:06:52, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/cmp/pv0c1de895/run.log, cmd: --mem 14 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/cmp/pv0c1de895 -- bash /tmp/cmp_run.sh /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr
- 2026-12-23 18:06 PST DIED [S81-COL-STAGE2] ot-run otrun-outgoing-giraffe-3822244 on outgoing-giraffe: rc=78 after 3 s, ended 02:06:52, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/cmp/pv4cfde03b/run.log, cmd: --mem 14 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/cmp/pv4cfde03b -- bash /tmp/cmp_run.sh /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-23 18:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 18:09 PST DIED [SEAM-REVIEW] ot-run otrun-tolerant-swine-2120040 on tolerant-swine: rc=78 after 2 s, ended 18:09:25, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 40 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input geom_win4.py (
- 2026-12-23 18:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1047): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 18:11 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-2221221-1798078278 on tolerant-swine: rc=1 after 23 s, ended 18:11:38, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 40 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=TOOL-TRACEBACK cause=TypeError: dbShape_getViaBoxes() missing 1 requir
- 2026-12-23 18:11 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3041286-1798078117 on civil-redfish: rc=3 after 194 s, ended 02:11:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2_eco/eco/chain.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2_eco/eco --mem 64 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 b | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=3; job log tail:
- 2026-12-23 18:13 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-2366990 on tolerant-swine: rc=78 after 4 s, ended 18:13:58, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/fork.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp --mem 4 --threads 2 -- python3 -I /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-23 18:14 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3860511-1798078066 on outgoing-giraffe: rc=1 after 397 s, ended 02:14:20, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep5/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep5 --mem 48 --threads 8 -- env OT_LANE=QC-DRC-CLASS python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/d
- 2026-12-23 18:14 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-2385239 on tolerant-swine: rc=78 after 4 s, ended 18:14:22, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/fork.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp --mem 4 --threads 2 -- bash /srv/opentallas-scratch2/claude/QC- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/open
- 2026-12-23 18:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 02:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:337GB/oomkill+0/earlyoom+0 epyc10:310GB/oomkill+2/earlyoom+0 epyc13:887GB/oomkill+0/earlyoom+0 epyc14:423GB/oomkill+0/earlyoom+0 intel3:615GB/oomkill+0/earlyoom+0 epyc7:287GB/oomkill+2/earlyoom+0
- 2026-12-23 18:15 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-4079559-1798078492 on outgoing-giraffe: rc=5 after 15 s, ended 02:15:04, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/fork.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp --mem 4 --threads 2 -- bash /srv/opentallas-scratch2/claude/QC- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fork.log: TREE-FORK NOT-RUN o
- 2026-12-23 18:15 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-3225477-1798078485 on civil-redfish: rc=2 after 35 s, ended 02:15:16, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relk/rel3.log, cmd: --plan-job bind --mem 36 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relk/glue_rrr -- env OT_PLAN_GATE_BASELINE=/srv/op | class=DESIGN-FAIL cause=bind: REFUSED before the elab: FAIL PRE-INPUT-STOP 1 mi
- 2026-12-23 18:15 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit2 sta [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 18:16 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5157 min, rt/current 8be6a3210ac1: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 18:16 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4/gen/dsdv_slice_c1x_C__t4/vis_review/place-gp-1223-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-23 18:16 PST RENDER [SMELL-WATCH -> private; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W69D/kit/cbf_q00_s2/vis_review/place-gp-1223-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-23 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 18:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-23 18:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: coll_core PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/coll_core_1223085818/gen__s2aff/coll_core/vis_review/place-gp-1223-1800PST (floorplan.png, density.png, SMELL.txt with t
- 2026-12-23 18:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 145 containers {'UNSIGNABLE': 1, 'YOUNG': 108, 'NO-DATA': 19, 'KEEP': 3, 'PROGRESS': 13, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: intel2 kv3_pv_v3 5_1_grt [UNSIGNABLE: GRT overflow flat: overflow 4442359 at iteration 0 -> 472682] UNSIGNABLE (hub: ot-run --ca
- 2026-12-23 18:18 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1766411-1798025212 on loved-redfish: rc=137 after 53638 s, ended 02:18:22 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10/ | class=OOM cause=SIGKILL (rc 137), memory lim
- 2026-12-23 18:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 7824 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 18:20 PST DIED [CLOSURE-SVC-LO] ot-run otrun-renewed-glider-3294592 on renewed-glider: rc=78 after 4 s, ended 02:20:18 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6g2/grt.out, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6g2/kit/gen/svc_lo_dsdv_svc_rs__t6 --hosts epyc9  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP
- 2026-12-23 18:22 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:21Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 18:23 PST FLEET-FIX [FLEET-FIX -> COORD] 02:23Z epyc9 scratch2 free 360.0 GB (+40.7 GB/h since watch start); epyc8 scratch2 free 160 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 18:24 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 02:24Z: MemAvailable 237 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 18:27 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-13772-1798078761 on outgoing-giraffe: rc=1 after 514 s, ended 02:27:51, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep6/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep6 --mem 48 --threads 8 -- env OT_LANE=QC-DRC-CLASS python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc

