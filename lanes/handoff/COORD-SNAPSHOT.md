# COORD snapshot 2026-12-23 20:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7495746c6b93

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- PR-REVIEW-4-1223e14 agent ? last post 2026-12-23 20:14 DIED
- private agent ? last post 2026-12-23 20:13 DIED
- DIE-QC2 agent ? last post 2026-12-23 20:09 DIED
- FLEET-FIX agent ? last post 2026-12-23 20:08 FLEET-FIX
- MERGE-QUEUE agent ? last post 2026-12-23 20:07 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-23 20:07 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 20:06 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 20:05 DIED
- SMELL-WATCH agent ? last post 2026-12-23 20:04 RENDER
- KV-WIDE agent ? last post 2026-12-23 20:04 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 20:04 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 20:04 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 20:00 STATUS
- NOPROG-WATCHDOG agent ? last post 2026-12-23 20:00 NEEDS-LANE
- QC-START agent ? last post 2026-12-23 20:00 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 19:57 DIED
- hub-git-sync agent ? last post 2026-12-23 19:57 FLEET
- KV-PV-REBUILD agent ? last post 2026-12-23 19:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 19:52 STATE
- S81-DSDV-DEAD agent ? last post 2026-12-23 19:51 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 19:50 ALERT
- kw43-wave-1109n agent ? last post 2026-12-23 19:39 DIED
- PR-REVIEW agent ? last post 2026-12-23 19:36 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 19:30 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 19:20 ALERT
- QC-REBUILD agent ? last post 2026-12-23 19:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 19:17 HOURLY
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
- QC-DRC-CLASS agent ? last post 2026-12-23 18:27 DIED
- VIEW-CANARY agent ? last post 2026-12-23 18:17 ALERT
- QC-PIPE-RTL agent ? last post 2026-12-23 18:15 DIED
- SEAM-REVIEW agent ? last post 2026-12-23 18:11 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 18:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 18:04 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 17:25 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 20:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 71 current-event (+10 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: QC-PLAN 2, QC-R3-STREET 1
  - type slw_fe_v2__clf110fab2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner QC-R3-STREET
  - type slw_fw_v2__cl8537f156 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner QC-PLAN
  - type slw_fw_v2__cl8f84514c · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner QC-PLAN
- [ ] STALE.KV 68 (cores 3, types 65) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 18, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1075.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (310.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (309h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (280.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (241.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (170.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3257 commits / missing none
- TOOLS-LAG qwen_kvsys 3801 commits / missing none
- TOOLS-LAG s81 3801 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 20:05 | tolera L163.72/112 units0 free226G | loved- L96.19/96 units22 free141G | outgoi L89.36/96 units31 free62G | renewe L106.44/96 units41 free212G | civil- L109.74/96 units32 free371G | mighty L55.03/96 units20 free497G | exact- L127.44/96 units37 free240G | helped L132.14/112 units26 free105G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  433G   12G  98% /
    20:15:27 up 60 days, 15:55, 260 users,  load average: 141.88, 143.44, 152.19

## ot-run status
    ot-run status: localhost admits 102 GB (avail 277, reserve 0, fresh 0, peak 165.1) load 142/112 run 30 threads 874/112 root 98% scratch 223 GB ONLY --dir on scr
    epyc7 admits 248 GB (avail 456, reserve 0, fresh 0, peak 148.5) load 101/96 run 21 threads 374/96 root 59% scratch 164 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 49 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 195 GB (avail 374, reserve 0, fresh 0, peak 109.9) load 88/96 run 37 threads 821/96 root 63% scratch 187 GB
    epyc10 admits 0 GB (avail 71, reserve 0, fresh 0, peak 461.8) load 118/96 waiters 16:843 GB oldest 11.4 h run 30 threads 544/96 root 67% scratch 352 GB
    epyc13 admits 339 GB (avail 517, reserve 0, fresh 0, peak 245.8) load 120/96 waiters 1:74 GB oldest 0.0 h run 30 threads 360/96 root 60% scratch 460 GB
    epyc14 HELD (HOLD UNREACHABLE COORD 12-23 20:0x PST (FLEET-FIX): ssh banner timeout since ~19:50 PST, ping ok, MemAvailable 82 GB and swap full at the last read
    intel3 admits 241 GB (avail 408, reserve 0, fresh 0, peak 0) load 127/112 run 23 threads 627/112 root 65% scratch 103 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 38 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/slw_su_l0__cl76fb247e_da1e37781315: 20:11 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 31 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/sle_su_l0__cl7a55c676_890ec3280fd6: 20:14 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 31 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/sle_su_l0__cl086d85ba_e20d0703b931: 20:15 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 19 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_m_cl76m8_eco1_e10: 20:06 --disk 20 GB (default); no refusal on the ot-run sid
    ot-run status: BLOCKED 14 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 20:11 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 20:12:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-23 20:12:45 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3257 commits / missing none
    2026-12-23 20:14:10 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-23 20:14:10 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 83.1s (after 24 launch(es))
    2026-12-23 20:14:12 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 20:14:25 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 310.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 310.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 19:25 PST FLEET-FIX [FLEET-FIX -> COORD] 03:25Z epyc9 scratch2 free 259.7 GB (+24.9 GB/h since watch start); epyc8 scratch2 free 109 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 19:25 PST DIED [private] ot-run oth-ubuntu-186297-1798082235 on tolerant-swine: rc=3 after 1123 s, ended 19:25:40, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14/check.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (defau
- 2026-12-23 19:30 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1839457-1798082158 on loved-redfish: rc=1 after 849 s, ended 03:29:58 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_eco7/wi_grp.log, cmd: --mem 50 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_eco7 --max-wait 21600 -- /tmp/wi_grp7.sh grp /srv/o | class=TOOL-TRACEBACK cause=Error: wi_grp_grp.tcl, 158 invalid
- 2026-12-23 19:30 PST SMELL [SMELL-WATCH -> QC-KRUN; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 19:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 kit-class(es): nr34_t5atta 5_1_grt [SILENT] intel3: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 117 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-23 19:32 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-854823-1798083133 on civil-redfish: rc=127 after 7 s, ended 03:32:17, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/rb10/pd/run.log, cmd: --mem 12 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/rb10/pd -- sudo docker run --rm --user 1000:1000 - | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: docker: Error response from da
- 2026-12-23 19:32 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 03:32Z: MemAvailable 214 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 19:36 PST DIED [PR-REVIEW] ot-run oth-ubuntu-2354152-1798083370 on tolerant-swine: rc=143 after 53 s, ended 19:36:59, log /srv/opentallas-scratch2/claude/PR-REVIEW/r997g/otA.out, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PR-REVIEW/r997g -- bash /tmp/sweepA.sh | class=CANCEL cause=Terminated for x in 0 1 2 3 4 5 6 7 8 63 64 100 167 168 169 170 255 256 257 340 341 342 3
- 2026-12-23 19:36 PST DIED [PR-REVIEW] ot-run oth-ubuntu-2355438-1798083371 on tolerant-swine: rc=143 after 53 s, ended 19:36:59, log /srv/opentallas-scratch2/claude/PR-REVIEW/r997g/otB.out, cmd: --mem 8 --threads 6 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PR-REVIEW/r997g -- bash /tmp/sweepB.sh | class=CANCEL cause=Terminated seq 0 511 | xargs -P 6 -I{} bash /tmp/g4.sh 2 {} >> sweepB.out 2>&1
- 2026-12-23 19:39 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-3191549-1798081612 on mighty-parakeet: rc=1 after 1962 s, ended 03:39:30 env=wave+2, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_stm_v1__cle34a73c3_1223142954/gen/slw_stm_v1__cle34a73c3/drc_truth_e13.log, cmd: --mem 64 --threads 8 --hosts epyc13 --
- 2026-12-23 19:46 PST FLEET-FIX [FLEET-FIX -> COORD] 03:46Z epyc9 scratch2 free 229.9 GB (+20.8 GB/h since watch start); epyc8 scratch2 free 90 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 19:46 PST DIED [KV-WIDE] ot-run oth-ubuntu-2432053-1798083972 on loved-redfish: rc=1 after 47 s, ended 03:46:47, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv -- /srv/opentallas-scrat | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc8:
- 2026-12-23 19:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T19:45:52-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 19:47 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1089): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-104714
- 2026-12-23 19:48 PST SMELL [SMELL-WATCH -> KV-WIDE; cc COORD] 1 kit-class(es): kv3_hub_Wo 5_2_route [DRT] epyc9: iteration-3 violations 4951 (> 1500); render epyc9:/srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen/kv3_hub_Wo/smell_review/5_2_route-1223-1948PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unles
- 2026-12-23 19:49 PST DIED [KV-WIDE] ot-run oth-ubuntu-2492002-1798084117 on loved-redfish: rc=1 after 51 s, ended 03:49:11, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv -- /srv/opentallas-scrat | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc8:
- 2026-12-23 19:49 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 3_5_place_dp [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t9B/work/gen/dsdv_slice_c1x_C__t9/smell_review/3_5_place_dp-1223-1948PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits k
- 2026-12-23 19:49 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | p3 regrid2 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h ru
- 2026-12-23 19:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11739 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 19:50 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_io_ft s2close.queue [SILENT] epyc7: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 62 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-23 19:51 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3994169-1798078498 on loved-redfish: rc=1 after 5786 s, ended 03:51:13, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of25_c3x/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of25_c3x -- sg ubuntu -c env PY | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_s
- 2026-12-23 19:51 PST DIED [KV-WIDE] ot-run oth-ubuntu-2562352-1798084261 on loved-redfish: rc=1 after 46 s, ended 03:51:36, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv -- /srv/opentallas-scrat | class=SETUP cause=OT-RUN-EVIDENCE ./elab.log: FileNotFoundError: [Errno 2] No such
- 2026-12-23 19:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 19:52 PST: 151 running jobs, PROGRESSING 140, PLATEAU 1, SLOW 8, NO-PROGRESS 2, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 19:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: no rt/current ; epyc14: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 19:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc14 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy)
- 2026-12-23 19:53 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-2890099 on loved-redfish: rc=78 after 2 s, ended 03:53:57, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind/bind.log, cmd: --mem 96 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind -- sg ubuntu -c env PYT | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2
- 2026-12-23 19:55 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 03:55Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 19:57 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 8026 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md bin/near_close.py bin/stand-down.sh lanes/.tally.last lanes/ALERTS-DISK.txt lanes/posts/COUNT-AUDIT-HGIV6-DIEFIT-DR
- 2026-12-23 19:57 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1328124-1798084513 on civil-redfish: rc=1 after 134 s, ended 03:57:19, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind/bind.log, cmd: --mem 96 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind -- sg ubuntu -c env PYT | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueEr
- 2026-12-23 19:57 PST DIED [KV-PV-REBUILD] ot-run otrun-loved-redfish-1833775 on loved-redfish: rc=78 after 2527 s, ended 03:57:56, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/arm7_1223/gate_mm.log, cmd: --die --mem 120 --threads 48 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3a6_main_1222/gate_c6v3/tree -- /usr/bin/python3 -I /srv/o | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: disk 51 GB
- 2026-12-23 19:59 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-4143896-1798084766 on mighty-parakeet: rc=1 after 7 s, ended 03:59:29, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cs/c9/dt.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cs/c9/dt --mem 46 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-P | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: '/s
- 2026-12-23 20:00 PST DIED [QC-START] ot-run oth-ubuntu-1236438-1798081925 on tolerant-swine: rc=1 after 2883 s, ended 20:00:04, log /srv/opentallas-scratch2/claude/QC-START/nr/coll_ft__cla4a25d77_093324d68119/drc_truth.log, cmd: --hosts localhost --mem 46 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-START/nr/coll_ft__cla4a25d77_093324d68119 -- env OT_LANE=QC- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_
- 2026-12-23 20:00 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T19:45:52-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 20:01 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t6 5_1_grt [GRT] epyc9: overflow 1995 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6/kit/gen/svc_lo_dsdv_svc_rs__t6/smell_review/5_1_grt-1223-2001PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural r
- 2026-12-23 20:01 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): parent def [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 20:02 PST SMELL [SMELL-WATCH -> S81-COLUMNS-1221; cc COORD] 1 kit-class(es): s2 dt [SILENT] intel3: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 20:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_stm_v1__cle34a73c3 so_i3 [SILENT] intel3: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 105 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-23 20:04 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3662326-1798085013 on tolerant-swine: rc=1 after 42 s, ended 20:04:11, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fev1/otws.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fev1 --mem 24 --disk 2 --threads 4 -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otws.log: ot-heavy: admitted on tol
- 2026-12-23 20:04 PST RENDER [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 checkpoint render(s) started: s2eco-dp_phy_bridge__8_12-3520233-ins GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k9/phy_bridge__8_12/vis_review/grt-1223-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x:
- 2026-12-23 20:04 PST DIED [KV-WIDE] ot-run oth-ubuntu-2716877-1798084602 on loved-redfish: rc=1 after 478 s, ended 04:04:27, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv -- /srv/opentallas-scrat | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc8
- 2026-12-23 20:04 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-4143601-1798084766 on mighty-parakeet: rc=1 after 333 s, ended 04:04:55, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cs/c9/so.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cs/c9 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-PROO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NOT RUN | evid
- 2026-12-23 20:04 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2121234-1798083367 on outgoing-giraffe: rc=3 after 1736 s, ended 04:04:57, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/rb8/rb.log, cmd: --mem 64 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/rb8 -- python3 -I /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED obstru
- 2026-12-23 20:05 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3720324-1798085070 on tolerant-swine: rc=1 after 43 s, ended 20:05:09, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fev1/otws.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fev1 --mem 24 --disk 2 --threads 4 -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otws.log: ot-heavy: admitted on tol
- 2026-12-23 20:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 153 containers {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 104, 'NO-DATA': 30, 'KEEP': 3, 'PROGRESS': 13, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 svc_lo_dsdv_svc_rs__t6 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1995 at round 10 > 1000] 
- 2026-12-23 20:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] svc_lo_dsdv_svc_rs__t6: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: overflow 1995 at round 10 > 1000; grt rounds 11 overflow 5:2767 -> 6:2677 -> 7:2594 -> 8:2548 -> 9:2176 -> 10:1995). Label only, the job keeps running; no unchanged retry.
- 2026-12-23 20:05 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1554228-1798084988 on civil-redfish: rc=1 after 177 s, ended 04:05:55, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_lepF/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_lepF -- sg ubuntu -c e | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.l
- 2026-12-23 20:05 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-88305-1798085068 on mighty-parakeet: rc=1 after 93 s, ended 04:05:55, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13/bind_iqF/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13/bind_iqF -- sg ubuntu -c en | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-23 20:05 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-88350-1798085068 on mighty-parakeet: rc=1 after 95 s, ended 04:05:57, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13/bind_lepF/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13/bind_lepF -- sg ubuntu -c e | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.lo
- 2026-12-23 20:06 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1554570-1798084988 on civil-redfish: rc=1 after 188 s, ended 04:06:06, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_iqF/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_iqF -- sg ubuntu -c en | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.lo
- 2026-12-23 20:06 PST FLEET-FIX [FLEET-FIX -> COORD] 04:06Z epyc9 scratch2 free 206.9 GB (+17.7 GB/h since watch start); epyc8 scratch2 free 59 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 20:07 PST DIED [private] ot-run oth-ubuntu-128753-1798085155 on mighty-parakeet: rc=3 after 71 s, ended 04:07:02, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e13/check.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e13 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check.log: ROUTE_BIND REFUS
- 2026-12-23 20:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 20:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc14 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only cop
- 2026-12-23 20:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: no rt/current ; epyc14: ot-run backend check failed
- 2026-12-23 20:08 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 04:08Z: MemAvailable 132 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 20:09 PST DIED [private] ot-run oth-ubuntu-140393-1798085183 on mighty-parakeet: rc=2 after 160 s, ended 04:09:01, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/c_new/out/run.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/c_new/out --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 TMPD | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: {"verdict": "
- 2026-12-23 20:09 PST DIED [DIE-QC2] ot-run oth-ubuntu-2323625-1798083758 on outgoing-giraffe: rc=2 after 1623 s, ended 04:09:34, log /srv/opentallas-scratch2/claude/QC-REBUILD-2/bindA/bind_gx311A.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused 
- 2026-12-23 20:10 PST DIED [private] ot-run oth-ubuntu-140392-1798085183 on mighty-parakeet: rc=2 after 269 s, ended 04:10:50, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/h_new/out/run.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/e13/h_new/out --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 TMPD | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: {"verdict": "
- 2026-12-23 20:13 PST DIED [private] ot-run oth-ubuntu-3692-1798081629 on tolerant-swine: rc=1 after 3974 s, ended 20:13:11, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14/dt.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=DESIGN-FAIL cause=DRC_TRUTH markers 351 class_a 265 class_b 0 real
- 2026-12-23 20:14 PST DIED [PR-REVIEW-4-1223e14] ot-run otrun-tolerant-swine-1165734 on tolerant-swine: rc=1 after 1725 s, ended 20:14:45, log none, cmd: --mem 75 --threads 4 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-4-1223e14 --max-wait 1800 -- bash /srv/opentallas-scratc | class=NO-LOG cause=rc 1 after 1725 s: no log at none (the job named no log; stdout/stderr were not files)

