# COORD snapshot 2026-12-23 21:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 67c84fdddce1

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- TRUTH-RECHECK agent ? last post 2026-12-23 20:59 DIED
- private agent ? last post 2026-12-23 20:57 DIED
- FLEET-FIX agent ? last post 2026-12-23 20:55 FLEET-FIX
- QC-IDLE-5 agent ? last post 2026-12-23 20:55 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 20:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 20:52 STATE
- S81-DSDV-DEAD agent ? last post 2026-12-23 20:52 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 20:50 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 20:49 STATUS
- DIE-QC2 agent ? last post 2026-12-23 20:47 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 20:46 DIED
- qwen_compute agent ? last post 2026-12-23 20:46 KIT-WAVE
- KV-WIDE agent ? last post 2026-12-23 20:45 DIED
- SMELL-WATCH agent ? last post 2026-12-23 20:45 SMELL
- QC-DRC-CLASS agent ? last post 2026-12-23 20:40 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 20:38 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 20:35 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 20:34 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 20:30 NOTICE
- M11-SVC-HI agent ? last post 2026-12-23 20:27 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 20:26 ALERT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 20:25 NEEDS-ACTION
- QC-START agent ? last post 2026-12-23 20:24 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 20:23 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 20:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 20:17 HOURLY
- PR-REVIEW-4-1223e14 agent ? last post 2026-12-23 20:14 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 20:07 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-23 20:05 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 20:04 DIED
- hub-git-sync agent ? last post 2026-12-23 19:57 FLEET
- kw43-wave-1109n agent ? last post 2026-12-23 19:39 DIED
- PR-REVIEW agent ? last post 2026-12-23 19:36 DIED
- QC-REBUILD agent ? last post 2026-12-23 19:19 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-23 19:15 DIED
- KIT-WAVE agent ? last post 2026-12-23 19:12 WAIT-STATE
- RESULT-WATCH-1 agent ? last post 2026-12-23 19:07 RESULT-WATCH
- S81-SERDES2 agent ? last post 2026-12-23 19:00 WATCH
- PHY-BRIDGE agent ? last post 2026-12-23 18:57 DIED
- WS-DISK agent ? last post 2026-12-23 18:55 FLEET-FIX
- S81-COL-STAGE2 agent ? last post 2026-12-23 18:46 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 18:44 DIED
- DIE-HEAD agent ? last post 2026-12-23 18:37 DIED
- VIEW-CANARY agent ? last post 2026-12-23 18:17 ALERT
- SEAM-REVIEW agent ? last post 2026-12-23 18:11 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 18:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 18:04 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 21:00 PST)
count_hourly (row 2026-12-23 20:04): signed any plan 646 | current plan 489 | deferred re-sign 33 (head 2, kv 3, qc 21, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 68/69 signed · open: running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 95/126 signed · kit rows: other flow error 20 (cbn_q00__cldbcda913, +19) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 2 · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 74 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (311.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.1h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 2
  - type slw_fw_v2__cl8537f156 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (311.1h) · owner QC-PLAN
  - type slw_fw_v2__cl8f84514c · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (311.1h) · owner QC-PLAN
- [ ] STALE.KV 70 (cores 2, types 68) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1076.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.1h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (309.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (281.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (241.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3261 commits / missing none
- TOOLS-LAG qwen_kvsys 3805 commits / missing none
- TOOLS-LAG s81 3805 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 20:05 | tolera L163.72/112 units0 free226G | loved- L96.19/96 units22 free141G | outgoi L89.36/96 units31 free62G | renewe L106.44/96 units41 free212G | civil- L109.74/96 units32 free371G | mighty L55.03/96 units20 free497G | exact- L127.44/96 units37 free240G | helped L132.14/112 units26 free105G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    21:00:28 up 60 days, 16:40, 252 users,  load average: 118.45, 117.13, 115.26

## ot-run status
    ot-run status: localhost admits 141 GB (avail 388, reserve 0, fresh 0, peak 245.5) load 118/112 run 26 threads 844/112 root 98% scratch 217 GB ONLY --dir on scr
    epyc7 admits 35 GB (avail 128, reserve 0, fresh 0, peak 512.2) load 161/96 waiters 8:366 GB oldest 0.2 h run 30 threads 516/96 root 59% scratch 56 GB DRAINING (
    epyc8 admits 284 GB (avail 458, reserve 0, fresh 0, peak 248) load 40/96 run 22 threads 663/96 root 72% scratch 136 GB
    epyc9 admits 178 GB (avail 349, reserve 0, fresh 0, peak 212.5) load 82/96 waiters 4:514 GB oldest 0.2 h run 43 threads 581/96 root 63% scratch 55 GB DRAINING (
    epyc10 admits 0 GB (avail 83, reserve 0, fresh 0, peak 330.6) load 65/96 waiters 5:185 GB oldest 0.1 h run 22 threads 462/96 root 66% scratch 360 GB
    epyc13 admits 138 GB (avail 368, reserve 81.2, fresh 0, peak 100.2) load 113/96 run 32 threads 381/96 root 60% scratch 400 GB
    epyc14 admits 103 GB (avail 233, reserve 0, fresh 0, peak 192.8) load 104/96 run 33 threads 421/96 root 60% scratch 201 GB
    intel3 admits 167 GB (avail 331, reserve 0, fresh 0, peak 46.2) load 126/112 run 25 threads 609/112 root 65% scratch 82 GB DRAINING (82 of 90 GB, new job dirs r
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 64 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_m_cl76m8_eco1_e10: 20:57 --disk 20 GB (default); no refusal on the ot-run sid
    ot-run status: BLOCKED 53 min QC-DRC-CLASS /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3: 20:58 --disk 20 GB; no refusal on the ot-run side: the

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 20:59:33 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-23 20:59:34 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-23 21:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3807 commits / missing none
    2026-12-23 21:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3807 commits / missing none
    2026-12-23 21:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-23 21:00:11 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3263 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 20:23 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1723024-1798085334 on civil-redfish: rc=2 after 865 s, ended 04:23:09, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind/bind.log, cmd: --mem 96 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind -- sg ubuntu -c env PYT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR
- 2026-12-23 20:24 PST DIED [QC-START] ot-run oth-ubuntu-1861754-1798082697 on tolerant-swine: rc=1 after 3590 s, ended 20:24:43, log /srv/opentallas-scratch2/claude/QC-START/nr/slw_hc3__clccfc3e6b__pvcca9ff41_fc99a00fd076/drc_truth.log, cmd: --hosts localhost --mem 46 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-START/nr/slw_hc3__clccfc3e6b__pvcca9ff41_fc99a00fd076 -- env | class=DESIGN-FAIL cause=OT-RUN-EVI
- 2026-12-23 20:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_st_a_v2__pv4242de79 signed but not counted for 348.7 h: missing gate archive key (no AGIdock archive / INDEX row) (epyc10:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/sle_st_a_v2__pv4242de79-route-civil-redfish-2134896-1796831096/s2close/i3_pads/eco/so_out/signoff.json SI); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 20:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/glue signed but not counted for 305.4 h: missing gate flow tag (record has no src_commit / flow_tag) (epyc9:/srv/opentallas-scratch2/claude/FLEET-RESCUE13/tree/SIGN-QC-HEAD/pin/glue_bd/signoff_own/signoff.json SIGNED-NO-TAG | epyc9:/srv/opentallas-scratch2/claud); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 20:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_st_a_v2__pv4242de79 signed but not counted for 39.4 h: missing gate merged-GDS DRC (retired record sle_st_a_v2__pv4242de79: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 20:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 signed but not counted for 2.8 h: missing gate merged-GDS DRC (retired record col_h10_r2__t1__cl1f5d6c2a__pv0c1de895: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 20:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r1__t1__cl49d7a23e__pv0a45e191 signed but not counted for 2.7 h: missing gate merged-GDS DRC FAILED (not pending: needs a new build) (FAIL 2026-12-21 record 759b1cfb9a30: 26 new markers at hard cores {'V4.S.1-2-3': 21, 'V4.M5.AUX.2': 3, 'M4.W.3': 2}; landing check: 0 parent shapes on a macro p); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 20:25 PST DIED [private] ot-run oth-ubuntu-561761-1798086062 on mighty-parakeet: rc=2 after 269 s, ended 04:25:25, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/c_new2/out/run.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/c_new2/out --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 TMP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: {"verdict": 
- 2026-12-23 20:26 PST FLEET-FIX [FLEET-FIX -> SIGN-QC-QFD, S81-OUTLINE-FIT, SIGN-QC-SLE, QC-DRC-CLASS, SEAM-REVIEW, PIN-GAP, S81-DSDV-DEAD, QC-KRUN, QC-START, explorer-store-r1, QC-MARKS-SLE; cc COORD] epyc10 waiters: resubmit on epyc7 (about 440 GB available) or epyc13 (short jobs only). Nothing ended by me.
- 2026-12-23 20:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5287 min, rt/current 5cf3e3ef4433: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 20:27 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1299371-1798084458 on civil-redfish: rc=2 after 1998 s, ended 04:27:29 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/place_t6rs_e10.out, cmd: --mem 40 --threads 12 --hosts epyc10 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/b5stft_ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv_svc_rs__t6
- 2026-12-23 20:27 PST DIED [TRUTH-RECHECK] ot-run otrun-mighty-parakeet-724072 on mighty-parakeet: rc=78 after 5 s, ended 04:27:50, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/coll_ft_cla4a25d77_x-093324d68119 --  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 20:28 PST DIED [private] ot-run oth-ubuntu-3519131-1798085751 on loved-redfish: rc=2 after 736 s, ended 04:28:01, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out/verdict_rerun3.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out --mem 40 --threads 8 -- env OT_AUT | class=RUNTIME-INPUT-MISSING cause=OT-RU
- 2026-12-23 20:28 PST FLEET-FIX [FLEET-FIX -> COORD] 04:28Z epyc9 scratch2 free 178.4 GB (+14.2 GB/h since watch start); epyc8 scratch2 free 68 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 20:28 PST DIED [private] ot-run oth-ubuntu-3059150-1798084762 on loved-redfish: rc=1 after 1738 s, ended 04:28:14, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_newK/otrun.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_newK --mem 40 --threads 8 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: - drc: NOT 
- 2026-12-23 20:28 PST DIED [TRUTH-RECHECK] ot-run otrun-mighty-parakeet-739805 on mighty-parakeet: rc=78 after 3 s, ended 04:28:28, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/sle_st_a_v1_cl18ee_x-7bf7521a79f1 --  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 20:28 PST DIED [TRUTH-RECHECK] ot-run otrun-civil-redfish-1894636 on civil-redfish: rc=1 after 775 s, ended 04:28:36, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/sle_st_a_v1_cl18ee_src_t-7bf7521a79f1 | class=NO-LOG cause=rc 1 after 775 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 20:28 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 04:28Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 20:29 PST DIED [TRUTH-RECHECK] ot-run otrun-civil-redfish-2079041 on civil-redfish: rc=1 after 421 s, ended 04:29:05, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/hd_tile_330d_t-330d23dd4a94 -- docker | class=NO-LOG cause=rc 1 after 421 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 20:29 PST DIED [TRUTH-RECHECK] ot-run otrun-civil-redfish-1699734 on civil-redfish: rc=1 after 1254 s, ended 04:29:05, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/coll_ft_cla4a25d77_t-093324d68119 --  | class=NO-LOG cause=rc 1 after 1254 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 20:29 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2665542-1798036777 on renewed-glider: rc=21 after 49817 s, ended 04:29:45 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_c3x/route.launch.log, cmd: --mem 48 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_c3x/ | class=CANCEL cause=OT-RUN-EVIDENCE ./dsdv_sl
- 2026-12-23 20:30 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-DEAD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t3B/work/gen/dsdv_slice_c1x_C__t3 (epyc8 oth-ubuntu-3955009-1798049634 3_3_place_gp, job 10.2 h): overflow best 0.2085 vs 0.1973 before window: < 2 % in 6 h; overflow best 0.1973 last 0.2457 rows 735 | before-window best 0.1973, window best 0.2085. Not cancelled (lane-own 
- 2026-12-23 20:30 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3933622-1798086608 on loved-redfish: rc=1 after 37 s, ended 04:30:39, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr/m1/log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr --mem 40 --threads 4 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=AttributeError: 'NoneType' object ha
- 2026-12-23 20:31 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 7896ec9040ce check [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 20:31 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3980468-1798086700 on loved-redfish: rc=1 after 19 s, ended 04:31:53, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr/m1/log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr --mem 40 --threads 4 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=IndentationError: expected an indent
- 2026-12-23 20:33 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-4007905-1798086747 on loved-redfish: rc=1 after 38 s, ended 04:33:01, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr/m1/log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr --mem 40 --threads 4 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=TypeError: dbInst.getTransform() tak
- 2026-12-23 20:33 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t1/gen/svc_hi_dsdv_svc_pvso_entry__t1/vis_review/place-gp-1223-2030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-23 20:34 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2842560-1798067458 on civil-redfish: rc=1 after 19394 s, ended 04:34:08, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv0_eco10/eco/run_r4.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv0_eco10 --mem 64 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 pyt | class=DESIGN-FAIL cause=e OT_HEI_PG_DIR=/work -e OT_HEI_THREADS=8
- 2026-12-23 20:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 189 containers {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 125, 'NO-DATA': 42, 'KEEP': 3, 'PROGRESS': 15, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 dsdv_slice_c1x_C__t3 3_3_place_gp [NO-PROGRESS: overflow best 0.2085 vs 0.1973 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; ep
- 2026-12-23 20:30 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-DEAD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t3B/work/gen/dsdv_slice_c1x_C__t3 (epyc8 oth-ubuntu-3955009-1798049634 3_3_place_gp, job 10.2 h): overflow best 0.2085 vs 0.1973 before window: < 2 % in 6 h; overflow best 0.1973 last 0.2457 rows 735 | before-window best 0.1973, window best 0.2085. Not cancelled (lane-own 
- 2026-12-23 20:35 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-4054013-1798086825 on loved-redfish: rc=1 after 101 s, ended 04:35:22, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr/m1/log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3_ctr --mem 40 --threads 4 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of 
- 2026-12-23 20:35 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-4112814-1798086949 on loved-redfish: rc=2 after 9 s, ended 04:35:52, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/arm7_1223/gate_mm7.log, cmd: --hosts epyc7 --strict-host --mem 120 --threads 48 --disk 60 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/gate_c6v3/tr | class=DESIGN-FAIL cause=ROW-GATE PREFLIGHT FAIL lane=KV-PV-REBUILD 
- 2026-12-23 20:38 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current 93c2d5502ba2 != hub 7495746c6b93
- 2026-12-23 20:39 PST DIED [private] ot-run oth-ubuntu-971267-1798086980 on mighty-parakeet: rc=1 after 218 s, ended 04:39:53, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/ndr_q/q.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/ndr_q --mem 16 --threads 2 -- docker run --rm -u 1000:1000 -v / | class=TOOL-TRACEBACK cause=Error: q.tcl, 17 invalid command name "odb::
- 2026-12-23 20:40 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3921682-1798087206 on outgoing-giraffe: rc=1 after 15 s, ended 04:40:16, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_tile_nl_a0c --mem 24 --threads 2 -- docker run --rm --network none  | class=NO-LOG cause=rc 1 after 15 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 20:41 PST DIED [private] ot-run oth-ubuntu-1085015-1798087220 on mighty-parakeet: rc=1 after 47 s, ended 04:41:02, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/ndr_q/q.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/ndr_q --mem 16 --threads 2 -- docker run --rm -u 1000:1000 -v / | class=TOOL-TRACEBACK cause=Error: q.tcl, 16 invalid command name "_902e
- 2026-12-23 20:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 04:42Z: MemAvailable 58 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 20:44 PST DIED [private] ot-run oth-ubuntu-638667-1798086259 on mighty-parakeet: rc=2 after 1207 s, ended 04:44:23, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_mdrc/otrun.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_mdrc --mem 64 --threads 8 -- env OT_AUTO_EXPORT=0 OT_CORE_G | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: {"verdict"
- 2026-12-23 20:45 PST DIED [KV-WIDE] ot-run oth-ubuntu-1563528-1798087495 on renewed-glider: rc=12 after 8 s, ended 04:45:00 env=wave+6, log /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/B/place.ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/B/gen -- bash /srv/opental | class=NO-PATTERN cause=RESYNTH-GUARD: make goal place would reb
- 2026-12-23 20:45 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): m deck_pin [SILENT] intel2: log silent 1.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 20:46 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): phy_serdes LAUNCHED (kw-qwenco-physerdes-2-87482); phy_ucie_kv LAUNCHED (kw-qwenco-phyuciekv-2-87483)
- 2026-12-23 20:46 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-103388-1798087315 on loved-redfish: rc=1 after 283 s, ended 04:46:29, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe/chain_ff.out, cmd: --mem 40 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe --max-wait 7200 -- bash /srv/opentallas-scrat | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pe_ff.log: Error: pe.tcl, 25 
- 2026-12-23 20:46 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-1593649-1798087581 on renewed-glider: rc=3 after 12 s, ended 04:46:28, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/q11rb/rb.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/q11rb --mem 60 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-PROOF | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED oom b353a
- 2026-12-23 20:47 PST DIED [DIE-QC2] ot-run oth-ubuntu-3511572-1798086299 on outgoing-giraffe: rc=2 after 1327 s, ended 04:47:01, log /srv/opentallas-scratch2/claude/QC-REBUILD-2/bindQ2/bind_q2.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=DESIGN-FAIL cause={"partitions": 377, "types": 130, "crossings": 1
- 2026-12-23 20:47 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-103697-1798087316 on loved-redfish: rc=1 after 320 s, ended 04:47:06, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe/chain_tt.out, cmd: --mem 40 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe --max-wait 7200 -- bash /srv/opentallas-scrat | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pe_tt.log: Error: pe.tcl, 25 
- 2026-12-23 20:47 PST DIED [private] ot-run oth-ubuntu-2265034-1798083237 on tolerant-swine: rc=1 after 6244 s, ended 20:47:37, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a/dt.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH markers 351 c
- 2026-12-23 20:49 PST FLEET-FIX [FLEET-FIX -> COORD] 04:49Z epyc9 scratch2 free 99.0 GB (+6.1 GB/h since watch start); epyc8 scratch2 free 126 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 20:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T20:47:30-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 20:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11278 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 20:50 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1119): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-104714
- 2026-12-23 20:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 20:52 PST: 188 running jobs, PROGRESSING 174, PLATEAU 0, SLOW 9, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 20:52 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1468351-1798087174 on renewed-glider: rc=2 after 799 s, ended 04:52:48, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t7X/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t7X -- sg ubuntu -c env P | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERR
- 2026-12-23 20:53 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-318283-1798087785 on loved-redfish: rc=139 after 247 s, ended 04:53:38, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe/chain_tt.out, cmd: --mem 40 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe --max-wait 7200 -- bash /srv/opentallas-scrat | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./pe_tt.log: 14# 
- 2026-12-23 20:54 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-318455-1798087785 on loved-redfish: rc=139 after 281 s, ended 04:54:12, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe/chain_ff.out, cmd: --mem 40 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/so1224/pe --max-wait 7200 -- bash /srv/opentallas-scrat | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./pe_ff.log: 14# 
- 2026-12-23 20:54 PST FLEET-FIX [FLEET-FIX -> ALL LANES, COORD; cc COORD] Free scratch2 now (GB): epyc9 77, epyc7 75, intel3 83, epyc8 138, hub 228, epyc14 210, epyc10 362, epyc13 406 (epyc13's disk is saturated: no new database copies there). NO new db copies or runs on intel3 scratch2. Heavy writers (QC-KRUN, SEAM-REVIEW-DB, QC-START, QC-DRC-CLASS, kw43-wave-1109n, QC-TRIM-4, SIGN-QC-SLE, MERGED-DRC): put new copi
- 2026-12-23 20:55 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-2021786 on tolerant-swine: rc=78 after 3 s, ended 20:55:23, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/bind/bind.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/tree3 -- env OT_PLAN_ROOT=/srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv
- 2026-12-23 20:55 PST DIED [private] ot-run oth-ubuntu-3991911-1798086717 on loved-redfish: rc=2 after 1406 s, ended 04:55:19, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out/verdict_rerun3.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out --mem 40 --threads 8 -- env OT_AUT | class=RUNTIME-INPUT-MISSING cause=OT-R
- 2026-12-23 20:55 PST FLEET-FIX [FLEET-FIX -> QC-KRUN, SEAM-REVIEW, QC-START, QC-DRC-CLASS, SIGN-QC-SLE, SIGN-QC-QFD, QC-TRIM-4, MERGED-DRC, kw43-wave-1109n, DISK-2, DISK-3; cc COORD] Disk notice, full text in my previous post (the ALL address was redirected to COORD): scratch2 free GB now epyc9 77, epyc7 75, intel3 83, epyc8 138, hub 228, epyc14 210, epyc10 362, epyc13 406 (disk saturated: no new db copies there). 
- 2026-12-23 20:57 PST DIED [private] ot-run oth-ubuntu-128053-1798085154 on mighty-parakeet: rc=1 after 3087 s, ended 04:57:18, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e13/dt.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e13 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH markers 3
- 2026-12-23 20:59 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-572368 on outgoing-giraffe: rc=78 after 3 s, ended 04:59:44, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/sle_st_b_v1_pv38_rep_x-aac44602c526 -- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py

