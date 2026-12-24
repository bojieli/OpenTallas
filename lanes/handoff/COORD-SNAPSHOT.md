# COORD snapshot 2026-12-23 20:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 94188f3bc8c0

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- private agent ? last post 2026-12-23 20:44 DIED
- FLEET-FIX agent ? last post 2026-12-23 20:42 FLEET-FIX
- QC-DRC-CLASS agent ? last post 2026-12-23 20:40 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 20:38 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 20:35 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 20:34 DIED
- SMELL-WATCH agent ? last post 2026-12-23 20:33 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-23 20:30 NOTICE
- TRUTH-RECHECK agent ? last post 2026-12-23 20:29 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 20:29 DIED
- M11-SVC-HI agent ? last post 2026-12-23 20:27 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 20:26 ALERT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 20:25 NEEDS-ACTION
- QC-START agent ? last post 2026-12-23 20:24 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 20:23 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 20:21 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 20:20 ALERT
- KV-WIDE agent ? last post 2026-12-23 20:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 20:17 HOURLY
- PR-REVIEW-4-1223e14 agent ? last post 2026-12-23 20:14 DIED
- DIE-QC2 agent ? last post 2026-12-23 20:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 20:07 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-23 20:05 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 20:04 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 20:04 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 20:00 STATUS
- hub-git-sync agent ? last post 2026-12-23 19:57 FLEET
- NOPROG-FIX-1115 agent ? last post 2026-12-23 19:52 STATE
- kw43-wave-1109n agent ? last post 2026-12-23 19:39 DIED
- PR-REVIEW agent ? last post 2026-12-23 19:36 DIED
- QC-REBUILD agent ? last post 2026-12-23 19:19 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-23 19:15 DIED
- KIT-WAVE agent ? last post 2026-12-23 19:12 WAIT-STATE
- QC-IDLE-5 agent ? last post 2026-12-23 19:07 DIED
- RESULT-WATCH-1 agent ? last post 2026-12-23 19:07 RESULT-WATCH
- S81-SERDES2 agent ? last post 2026-12-23 19:00 WATCH
- PHY-BRIDGE agent ? last post 2026-12-23 18:57 DIED
- WS-DISK agent ? last post 2026-12-23 18:55 FLEET-FIX
- S81-COL-STAGE2 agent ? last post 2026-12-23 18:46 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 18:44 DIED
- DIE-HEAD agent ? last post 2026-12-23 18:37 DIED
- VIEW-CANARY agent ? last post 2026-12-23 18:17 ALERT
- QC-PIPE-RTL agent ? last post 2026-12-23 18:15 DIED
- SEAM-REVIEW agent ? last post 2026-12-23 18:11 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 18:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 18:04 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 20:45 PST)
count_hourly (row 2026-12-23 20:04): signed any plan 646 | current plan 489 | deferred re-sign 33 (head 2, kv 3, qc 21, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 68/69 signed · open: running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 95/126 signed · kit rows: other flow error 22 (cbn_q00__cldbcda913, +21) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (310.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.9h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 2
  - type slw_fw_v2__cl8537f156 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (310.9h) · owner QC-PLAN
  - type slw_fw_v2__cl8f84514c · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (310.9h) · owner QC-PLAN
- [ ] STALE.KV 70 (cores 3, types 67) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1076.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.9h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (309.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (281h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (241.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3261 commits / missing none
- TOOLS-LAG qwen_kvsys 3805 commits / missing none
- TOOLS-LAG s81 3805 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 20:05 | tolera L163.72/112 units0 free226G | loved- L96.19/96 units22 free141G | outgoi L89.36/96 units31 free62G | renewe L106.44/96 units41 free212G | civil- L109.74/96 units32 free371G | mighty L55.03/96 units20 free497G | exact- L127.44/96 units37 free240G | helped L132.14/112 units26 free105G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   12G  98% /
    20:45:29 up 60 days, 16:25, 257 users,  load average: 106.44, 105.82, 115.70

## ot-run status
    ot-run status: localhost admits 225 GB (avail 445, reserve 0, fresh 0, peak 235.5) load 106/112 run 25 threads 860/112 root 98% scratch 238 GB ONLY --dir on scr
    epyc7 admits 200 GB (avail 382, reserve 0, fresh 0, peak 635.3) load 156/96 waiters 8:355 GB oldest 0.1 h run 28 threads 504/96 root 59% scratch 81 GB DRAINING 
    epyc8 admits 179 GB (avail 351, reserve 0, fresh 0, peak 226) load 68/96 run 27 threads 785/96 root 72% scratch 107 GB
    epyc9 admits 262 GB (avail 477, reserve 0, fresh 0, peak 192.9) load 82/96 run 36 threads 792/96 root 63% scratch 120 GB
    epyc10 admits 0 GB (avail 75, reserve 0, fresh 0, peak 179.3) load 87/96 waiters 10:406 GB oldest 1.8 h run 21 threads 465/96 root 66% scratch 368 GB
    epyc13 admits 290 GB (avail 580, reserve 123.5, fresh 0, peak 117.5) load 84/96 run 35 threads 413/96 root 60% scratch 419 GB
    epyc14 admits 37 GB (avail 131, reserve 0, fresh 0, peak 207.8) load 133/96 run 36 threads 433/96 root 60% scratch 211 GB
    intel3 admits 236 GB (avail 373, reserve 0, fresh 0, peak 0) load 126/112 run 22 threads 583/112 root 65% scratch 86 GB DRAINING (86 of 90 GB, new job dirs refu
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 69 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/slw_su_l0__cl1a1c1f8f_54aa9491e363: 20:42 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 68 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/slw_su_l0__cl76fb247e_da1e37781315: 20:42 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 61 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/sle_su_l0__cl7a55c676_890ec3280fd6: 20:42 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 61 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/sle_su_l0__cl086d85ba_e20d0703b931: 20:25 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 49 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_m_cl76m8_eco1_e10: 20:37 --disk 20 GB (default); no refusal on the ot-run sid
    ot-run status: BLOCKED 38 min QC-DRC-CLASS /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3: 20:37 --disk 20 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 21 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/pd/sle_fw_v3_ee006cb4: 20:45 --disk 2 GB; no refusal on the ot-run side: the h

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 20:44:42 PST AUTOPILOT: KIT-WAVE GEN-HOST-TREE qwen_compute/phy_serdes: epyc10 lacks tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_cland23_1209; lau
    2026-12-23 20:44:42 PST AUTOPILOT: KIT-WAVE LAUNCH qwen_compute/phy_serdes (type, 2 replicas) event-key qwen_compute_qc_r002t_cland23_1209 plan plan_roll_qwen_compute_r002t.json@7180415f8a94 src qwen_
    2026-12-23 20:44:43 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/phy_ucie_kv: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for phy_ucie_kv: not held
    2026-12-23 20:44:43 PST AUTOPILOT: KIT-WAVE REPEAT qwen_compute/phy_ucie_kv [owner QC-INT-R3]: relaunch with an unchanged fail key (INPUT-MISSING /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/q
    2026-12-23 20:44:43 PST AUTOPILOT: KIT-WAVE LAUNCH qwen_compute/phy_ucie_kv (type, 1 replicas) event-key qwen_compute_qc_r002t_cland23_1209 plan plan_roll_qwen_compute_r002t.json@7180415f8a94 src qwen
    2026-12-23 20:44:44 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4708 (every 3, rt tools:68ffb8): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 20:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc14 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only cop
- 2026-12-23 20:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: no rt/current ; epyc14: ot-run backend check failed
- 2026-12-23 20:08 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 04:08Z: MemAvailable 132 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 20:09 PST DIED [private] ot-run oth-ubuntu-140393-1798085183 on mighty-parakeet: rc=2 after 160 s, ended 04:09:01, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/c_new/out/run.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/c_new/out --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 TMPD | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: {"verdict": "
- 2026-12-23 20:09 PST DIED [DIE-QC2] ot-run oth-ubuntu-2323625-1798083758 on outgoing-giraffe: rc=2 after 1623 s, ended 04:09:34, log /srv/opentallas-scratch2/claude/QC-REBUILD-2/bindA/bind_gx311A.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused 
- 2026-12-23 20:10 PST DIED [private] ot-run oth-ubuntu-140392-1798085183 on mighty-parakeet: rc=2 after 269 s, ended 04:10:50, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/h_new/out/run.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/h_new/out --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 TMPD | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: {"verdict": "
- 2026-12-23 20:13 PST DIED [private] ot-run oth-ubuntu-3692-1798081629 on tolerant-swine: rc=1 after 3974 s, ended 20:13:11, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14/dt.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=DESIGN-FAIL cause=DRC_TRUTH markers 351 class_a 265 class_b 0 real
- 2026-12-23 20:14 PST DIED [PR-REVIEW-4-1223e14] ot-run otrun-tolerant-swine-1165734 on tolerant-swine: rc=1 after 1725 s, ended 20:14:45, log none, cmd: --mem 75 --threads 4 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-4-1223e14 --max-wait 1800 -- bash /srv/opentallas-scratc | class=NO-LOG cause=rc 1 after 1725 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 20:14 PST DIED [PR-REVIEW-4-1223e14] ot-run otrun-tolerant-swine-1165735 on tolerant-swine: rc=1 after 1728 s, ended 20:14:56, log none, cmd: --mem 75 --threads 4 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-4-1223e14 --max-wait 1800 -- bash /srv/opentallas-scratc | class=NO-LOG cause=rc 1 after 1728 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 20:15 PST SMELL [SMELL-WATCH -> S81-COL-STAGE2; cc COORD] 1 kit-class(es): base check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 20:16 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 kit-class(es): out_v2 deck_pin [SILENT] epyc14: log silent 4.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 20:17 PST FLEET-FIX [FLEET-FIX -> COORD] ALERT 04:17Z epyc8 scratch2 free 48 GB < 50 GB (QC kit 10 about to start)
- 2026-12-23 20:17 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v1n PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB9_1223/gen/kv3_pv_v1n/vis_review/place-gp-1223-2015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-23 20:18 PST SMELL [SMELL-WATCH -> KV-WIDE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_io_ft PLACE-GP: WNS -212.3 ps, TNS -5775, 30 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/KV-WIDE/kits/ioft/gen/kv3_io_ft/vis_review/place-gp-1223-1830PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-23 20:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 201 containers {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 137, 'NO-DATA': 44, 'KEEP': 1, 'PROGRESS': 16, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 svc_lo_dsdv_svc_rs__t6 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2176 at round 10 > 1000] 
- 2026-12-23 20:19 PST DIED [KV-WIDE] ot-run otrun-loved-redfish-3346613 on loved-redfish: rc=78 after 616 s, ended 04:19:11, log /srv/opentallas-scratch2/claude/KV-WIDE/gate_pv.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv -- /srv/opentallas-scrat | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc8: scratch disk /srv/opentall
- 2026-12-23 20:19 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1105): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-104714
- 2026-12-23 20:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11512 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 20:21 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-348161-1798067648 on renewed-glider: rc=2 after 18444 s, ended 04:21:27, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_spread/gen__s2r1/dsdv_slice_c1x_C__t6.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_spread/gen__s2r1/dsdv_slice_c1x_C__t6 -- bash -c  | class=ROUTE-FAIL cause=OT-R
- 2026-12-23 20:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current 93c2d5502ba2 != hub 7495746c6b93. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 20:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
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

