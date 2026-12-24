# COORD snapshot 2026-12-24 11:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b49c400d3c82

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- SIGN-S81-1222 agent ? last post 2026-12-24 11:14 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 11:14 DIED
- SIGN-HEAD agent ? last post 2026-12-24 11:13 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 11:12 STATUS
- WS-DISK agent ? last post 2026-12-24 11:12 FLEET-FIX
- CLOSURE-SVC-LO agent ? last post 2026-12-24 11:12 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 11:12 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 11:10 DIED
- FLEET-FIX agent ? last post 2026-12-24 11:07 FLEET-FIX
- MERGE-QUEUE-1 agent ? last post 2026-12-24 11:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 11:07 STATE
- SMELL-WATCH agent ? last post 2026-12-24 11:05 SMELL
- qwen_compute agent ? last post 2026-12-24 11:03 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-24 10:58 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-24 10:53 STATE
- SIGN-QC-SLE agent ? last post 2026-12-24 10:52 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 10:51 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 10:51 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 10:47 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 10:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 10:45 STATE
- QC-SLW-PROOF agent ? last post 2026-12-24 10:44 DIED
- M11-SVC-HI agent ? last post 2026-12-24 10:42 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 10:42 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 10:41 DIED
- SIGN-KV2 agent ? last post 2026-12-24 10:39 DIED
- private agent ? last post 2026-12-24 10:37 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 10:34 RESOLVED
- S81-DSDV-LIVE agent ? last post 2026-12-24 10:29 DIED
- hub-coord agent ? last post 2026-12-24 10:26 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 10:25 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 10:17 HOURLY
- S81-LEAF-SIGN agent ? last post 2026-12-24 10:11 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 10:07 ALERT
- DIE-QC2 agent ? last post 2026-12-24 09:54 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 09:50 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 09:39 RESULT
- HEAD-REBUILD agent ? last post 2026-12-24 09:38 DIED
- TOOLFIX agent ? last post 2026-12-24 09:38 DIED
- SPREAD-TOOL-V agent ? last post 2026-12-24 09:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 09:25 NEEDS-ACTION
- DRC-TRUTH-POOL agent ? last post 2026-12-24 09:20 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 09:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 09:06 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 08:37 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 08:35 DIED
- VIEW-CANARY agent ? last post 2026-12-24 08:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 11:15 PST)
count_hourly (row 2026-12-24 11:02): signed any plan 648 | current plan 497 | deferred re-sign 26 (kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 67/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c) · running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 74 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (325.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (325.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (325.4h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 2, types 1) · by owner: QC-PLAN 2, QC-FW 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - core qfd_tile_nl_a0c · no kit-wave row · owner QC-PLAN
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (325.4h) · owner QC-FW
- [ ] STALE.KV 68 (cores 3, types 65) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1090.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (325.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (325.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (324h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (295.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (256.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3620 commits / missing none
- TOOLS-LAG qwen_kvsys 3620 commits / missing none
- TOOLS-LAG s81 3620 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 11:05 | tolera L142.26/112 units0 free188G | loved- L112.07/96 units22 free754G | outgoi L107.33/96 units29 free376G | renewe L78.32/96 units24 free411G | civil- L96.82/96 units31 free673G | mighty L97.83/96 units27 free444G | exact- L127.37/96 units24 free447G | helped L218.18/112 units38 free125G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    11:15:25 up 61 days,  6:55, 243 users,  load average: 150.62, 153.09, 160.26

## ot-run status
    ot-run status: localhost admits 85 GB (avail 329, reserve 0, fresh 0, peak 62.2) load 151/112 run 24 threads 969/112 root 91% scratch 207 GB
    epyc7 admits 71 GB (avail 257, reserve 73.8, fresh 0, peak 64.3) load 110/96 run 19 threads 269/96 root 65% scratch 737 GB
    epyc8 admits 158 GB (avail 318, reserve 0, fresh 0, peak 186.9) load 80/96 run 28 threads 421/96 root 73% scratch 361 GB
    epyc9 admits 68 GB (avail 292, reserve 0, fresh 0, peak 321.2) load 108/96 waiters 2:80 GB oldest 0.0 h run 26 threads 427/96 root 66% scratch 401 GB
    epyc10 admits 69 GB (avail 181, reserve 0, fresh 0, peak 41.7) load 109/96 run 32 threads 390/96 root 66% scratch 667 GB
    epyc13 admits 93 GB (avail 367, reserve 149.1, fresh 0, peak 76.4) load 97/96 run 29 threads 424/96 root 61% scratch 439 GB
    epyc14 admits 140 GB (avail 291, reserve 0, fresh 0, peak 172.2) load 178/96 waiters 1:64 GB oldest 0.1 h run 31 threads 680/96 root 66% scratch 425 GB
    intel3 admits 87 GB (avail 209, reserve 0, fresh 0, peak 93) load 241/112 waiters 1:110 GB oldest 0.1 h run 42 threads 874/112 root 69% scratch 204 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 11:10:42 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-24 11:10:42 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3620 commits / missing none
    2026-12-24 11:11:49 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 1, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 11:11:49 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 64.5s (after 18 launch(es))
    2026-12-24 11:11:51 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 11:12:01 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 325.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 325.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 10:45 PST SMELL [SMELL-WATCH -> S81-WIDE-A4; cc COORD] 1 kit-class(es): arm_leperfs sdc_lint [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:46 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v4n run [SILENT] intel3: log silent 2.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:47 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-677805-1798137899 on tolerant-swine: rc=1 after 130 s, ended 10:47:03, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8_crh_rp1/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8_crh_rp1 -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc:
- 2026-12-24 10:47 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): phy_serdes LAUNCHED (kw-qwenco-physerdes-3-37920); phy_ucie_kv LAUNCHED (kw-qwenco-phyuciekv-3-37922)
- 2026-12-24 10:47 PST RENDER [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] 1 checkpoint render(s) started: slw_st_a_v2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4run4/gen/slw_st_a_v2__clf4365a62/vis_review/place-gp-1224-1045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-24 10:47 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3232390-1798127644 on loved-redfish: rc=137 after 10428 s, ended 18:47:32 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3n/place.live.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3n/c5_v3n_pvwd/gen/kv3_pv_v3n --hosts intel3 --s | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-24 10:47 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3227781-1798127616 on loved-redfish: rc=137 after 10473 s, ended 18:47:46 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v12/place.live.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v12/c5_v12_pvwd/gen/kv3_pv_v12 --hosts intel3 --s | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-24 10:47 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-2324715-1798116690 on renewed-glider: rc=3 after 21394 s, ended 18:47:57 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__cl49d7a23e__pv4ef1b59c/s2close_r1/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__cl49d7a23e__pv4ef1b59c/s2close_ | class=D
- 2026-12-24 10:48 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-667577-1798137887 on tolerant-swine: rc=1 after 199 s, ended 10:48:01, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_su8_rst3/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_su8_rst3 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc
- 2026-12-24 10:48 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t30 PLACE-GP: WNS -3573.8 ps, TNS -2475373, 1665 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t30/vis_review/place-gp-1224-1030PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 10:48 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-668809-1798137888 on tolerant-swine: rc=1 after 214 s, ended 10:48:17, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8x_prog/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8x_prog -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: N
- 2026-12-24 10:48 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3883044-1798135867 on loved-redfish: rc=1 after 2267 s, ended 18:48:47, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_st_a_v2_4242d_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_st_a_v2_4242d_GOLDEN_SIGNOFF_PENDING/run --mem 38 --threads | class=NO-PATTERN cause=ot-run: io pr
- 2026-12-24 10:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 228 containers {'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 161, 'NO-DATA': 46, 'KEEP': 10, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: intel3 dsdv_slice_c1x_C__t3 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000] ; intel3 dsdv_slice_c1x_C__t3 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2844 at round
- 2026-12-24 10:51 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2673760-1798138283 on outgoing-giraffe: rc=12 after 8 s, ended 18:51:26 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C3/launch.log, cmd: --mem 48 --threads 8 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C3/gen -- bash /sr | class=NO-PATTERN cause=RESYNTH-GUARD: make goal pla
- 2026-12-24 10:51 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-855688-1798138125 on tolerant-swine: rc=1 after 171 s, ended 10:51:31, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8x_btab/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8x_btab -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: N
- 2026-12-24 10:51 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1096725-1798138256 on civil-redfish: rc=1 after 61 s, ended 18:51:47, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/pgp_g3s.out, cmd: --mem 12 --threads 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b -- python3 -I /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=PLAN-GATE-PRE FAIL tree=/srv/opentallas-scratch2/claude/R
- 2026-12-24 10:52 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2524625-1798133713 on mighty-parakeet: rc=1 after 4634 s, ended 18:52:21, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_st_a_v1_67389_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_st_a_v1_67389_GOLDEN_SIGNOFF_PENDING/run --mem 38 --thread | class=NO-PATTERN cause=ot-run: io 
- 2026-12-24 10:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (4 new): epyc10: rt/current 5cf53099a693 != hub 6605b25e6fd7 ; epyc8: rt/current 5cf53099a693 != hub 6605b25e6fd7 ; epyc9: rt/current 5cf53099a693 != hub 6605b25e6fd7 ; intel3: rt/current 5cf53099a693 != hub 6605b25e6fd7. Any live fix must land as a branch + COORD APPROVED; the merge queue land
- 2026-12-24 10:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current 6605b25e6fd7 != hub ad762ea5556b ; epyc8: rt/current 6605b25e6fd7 != hub ad762ea5556b ; epyc9: rt/current 6605b25e6fd7 != hub ad762ea5556b ; intel3: rt/current 6605b25e6fd7 != hub ad762ea5556b
- 2026-12-24 10:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 10:52 PST: 220 running jobs, PROGRESSING 209, PLATEAU 1, SLOW 7, NO-PROGRESS 3, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 10:53 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1500162-1798133657 on tolerant-swine: rc=3 after 4778 s, ended 10:53:50, log /srv/opentallas-scratch2/claude/SIGN-HEAD/heFF/rb.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/heFF/base --mem 49 --threads 4 -- python3 -I /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./route_binding.3bc2808210f1f521.check/che
- 2026-12-24 10:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1275035-1798138519 on renewed-glider: rc=3 after 69 s, ended 18:56:24, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf/dsdv_gunit_l4r/rb.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf/dsdv_gunit_l4r/rb --mem 16 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 85fe04f1d36d re-c
- 2026-12-24 10:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1292527-1798138576 on renewed-glider: rc=3 after 32 s, ended 18:56:44, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/iqf__t1/rb.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/iqf__t1/rb --mem 64 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 36c61bad9f9c re-c
- 2026-12-24 10:57 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 9 GB free (step 10 GB: at 0 every lane stops) at 2026-12-24T18:55:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubu
- 2026-12-24 10:58 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_serdes BLOCKED-REPEAT: 3 identical fingerprints in a row; fingerprint stack13_postgen|FLOW|FLOW: INPUT-MISSING: an input is on no host; no retry until the inputs change @<id>: INPUT-MISSING <; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock phy_ser
- 2026-12-24 10:58 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_ucie_kv BLOCKED-REPEAT: 3 identical fingerprints in a row; fingerprint stack13_postgen|FLOW|FLOW: INPUT-MISSING: an input is on no host; no retry until the inputs change @<id>: INPUT-MISSING <; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock phy_uc
- 2026-12-24 11:01 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): a0ab054fff37 check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | cbc1bc130d33 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-24 11:01 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 kit-class(es): route_binding.c3b6bbacc3eca9fc.check check [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet | t5ak abstract_exact [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch3/claude/M11-SVC-HI/m11arm/t5ak/gen/svc_hi_dsdv_svc_rs__t5_att/smell_review/abstract_exact-1224-1101PST (rendering). Early trigger
- 2026-12-24 11:02 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-767869-1798138012 on tolerant-swine: rc=1 after 917 s, ended 11:02:04, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_red2_leaf/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_red2_leaf -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 11:02 PST FLEET-FIX [FLEET-FIX -> COORD] 19:02Z epyc9 scratch2 free 423.1 GB (+15.7 GB/h since watch start); epyc8 scratch2 free 375 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 11:02 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] intel3: log silent 3.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 11:03 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): phy_serdes FAIL FLOW (INPUT-MISSING: an input is on no host; no retry until the inputs change @stack13_postgen: INPUT-MISSING /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwe) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/phy_ser
- 2026-12-24 11:03 PST SMELL [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 kit-class(es): slw_fe_v1__clfe325744__cl08d14f0d 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild_cl08d_tap/gen/slw_fe_v1__clfe325744__cl08d14f0d/smell_review/4_1_cts-1224-1101PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kit
- 2026-12-24 11:03 PST RENDER [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 checkpoint render(s) started: coll_core PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_cc7/gen/coll_core/vis_review/place-gp-1224-1100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self
- 2026-12-24 11:04 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-110703-1798138375 on mighty-parakeet: rc=1 after 695 s, ended 19:04:26, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_trut
- 2026-12-24 11:04 PST RENDER [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 checkpoint render(s) started: sle_fe_v2 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-REBUILD/fe2r/sle_fe_v2/vis_review/grt-1224-1100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lan
- 2026-12-24 11:05 PST SMELL [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_st_a_v2__clf4365a62 PLACE-GP: WNS -630.2 ps, TNS -55918, 192 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4run4/gen/slw_st_a_v2__clf4365a62/vis_review/place-gp-1224-1045PST. Early trigger: start the structural fix now; the kit keeps r
- 2026-12-24 11:06 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2991583-1798139121 on outgoing-giraffe: rc=3 after 98 s, ended 19:06:53, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_fw_v3_C/r1/rb/check.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_fw_v3_C --mem 63 --threads 8 -- python3 -I /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: RO
- 2026-12-24 11:07 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 19:07Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 11:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 11:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current 5cf53099a693 != hub 6605b25e6fd7 ; epyc8: rt/current 5cf53099a693 != hub 6605b25e6fd7 ; epyc9: rt/current 5cf53099a693 != hub 6605b25e6fd7 ; intel3: rt/current 5cf53099a693 != hub 6605b25e6fd7
- 2026-12-24 11:08 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2445460-1798134873 on tolerant-swine: rc=1 after 4442 s, ended 11:08:30, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t26/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t26 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=
- 2026-12-24 11:09 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1722586-1798139322 on tolerant-swine: rc=1 after 47 s, ended 11:09:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w120_s_s3/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w120_s_s3 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 11:10 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1762308-1798139365 on tolerant-swine: rc=1 after 63 s, ended 11:10:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w269_w_s6/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w269_w_s6 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 11:10 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1771338-1798139373 on tolerant-swine: rc=1 after 62 s, ended 11:10:31, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w257_e_s6/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w257_e_s6 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 11:10 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1763474-1798139366 on tolerant-swine: rc=1 after 88 s, ended 11:10:50, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w457_e_s9/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w457_e_s9 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 11:10 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-735543-1798137263 on renewed-glider: rc=1 after 2196 s, ended 19:10:55, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit4n_v2e/chain_pgcut.log, cmd: --mem 110 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit4n_v2e -- env PIPE_RT=/srv/opentallas-scratch2/claude/rt/94f87d1af061  | class=DESIGN-FAIL cause=PIPE 2026-12-24T18:59:05Z overfl
- 2026-12-24 11:11 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1880572-1798139501 on tolerant-swine: rc=3 after 9 s, ended 11:11:44, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf/ot_s81sl_vn_b/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf/ot_s81sl_vn_b/rb --mem 34 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 6f5aa3e40382 re-che
- 2026-12-24 11:12 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1847641-1798139454 on tolerant-swine: rc=1 after 85 s, ended 11:12:15, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w457_s_s9/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w457_s_s9 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 11:12 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (12 GB) at 2026-12-24T19:10:01Z.
- 2026-12-24 11:12 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1950440-1798136525 on outgoing-giraffe: rc=124 after 3031 s, ended 19:12:32, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6gapA/run.log, cmd: --mem 36 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6gapA -- timeout 3000 docker run --r | class=TIMEOUT cause=timeout (rc 124) | evidence=./
- 2026-12-24 11:12 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-550601-1798139550 on mighty-parakeet: rc=3 after 6 s, ended 19:12:33, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK/r1/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK --mem 63 --threads 8 -- python3 -I /srv/opentallas-scratch3 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: RO
- 2026-12-24 11:12 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1857046-1798139467 on tolerant-swine: rc=1 after 92 s, ended 11:12:34, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w517_n_s10_1/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w517_n_s10_1 -- env OT_AUT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 11:12 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1864078-1798139476 on tolerant-swine: rc=1 after 97 s, ended 11:12:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w517_n_s10_2/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w517_n_s10_2 -- env OT_AUT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 11:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 11:13 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-721717-1798137242 on renewed-glider: rc=1 after 2340 s, ended 19:12:59, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t42__cl4bd1432c/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t42__cl4bd1432c --mem 32 --threads 8 -- env OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN 
- 2026-12-24 11:13 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-557261-1798139566 on mighty-parakeet: rc=1 after 36 s, ended 19:13:19, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/eco2/gates/proof/inj/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/eco2/gates/proof/inj --mem 20 --threads 2 -- docker run --rm --network non | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: AttributeE
- 2026-12-24 11:14 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1928770-1798139566 on tolerant-swine: rc=1 after 98 s, ended 11:14:19, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w537_e_s10/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w537_e_s10 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - d
- 2026-12-24 11:14 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1937394-1798139576 on tolerant-swine: rc=1 after 104 s, ended 11:14:35, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w537_s_s10/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w537_s_s10 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 11:14 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1993306-1798139647 on tolerant-swine: rc=3 after 18 s, ended 11:14:20, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t38/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t38/rb --mem 64 --threads 8 -- python3 -I /srv/o | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom cc1075

