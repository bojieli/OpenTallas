# COORD snapshot 2026-12-24 08:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4254ea4a2525

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- OT-TOOLS-SYNC agent ? last post 2026-12-24 08:44 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 08:44 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 08:43 DIED
- private agent ? last post 2026-12-24 08:37 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 08:37 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 08:37 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 08:37 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 08:37 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 08:37 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 08:37 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 08:37 DIED
- TOOLFIX agent ? last post 2026-12-24 08:37 DIED
- FLEET-FIX agent ? last post 2026-12-24 08:36 FLEET-FIX
- SIGN-QC-SLE agent ? last post 2026-12-24 08:36 DIED
- M11-SVC-HI agent ? last post 2026-12-24 08:35 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 08:35 DIED
- SMELL-WATCH agent ? last post 2026-12-24 08:32 RENDER
- S81-DSDV-LIVE agent ? last post 2026-12-24 08:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 08:30 STATE
- SIGN-HEAD agent ? last post 2026-12-24 08:30 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 08:22 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 08:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 08:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-24 08:17 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 08:15 STATUS
- MERGE-QUEUE-1 agent ? last post 2026-12-24 08:07 STATE
- hub-git-sync agent ? last post 2026-12-24 07:59 FLEET
- S81-COL-STAGE2 agent ? last post 2026-12-24 07:58 DIED
- SIGN-KV2 agent ? last post 2026-12-24 07:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 07:52 STATE
- AUTO-CLOSE agent ? last post 2026-12-24 07:42 RESULT
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 07:30 DIED
- KIT-WAVE agent ? last post 2026-12-24 07:26 WAIT-STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-24 07:24 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 07:15 DIED
- hub-coord agent ? last post 2026-12-24 07:14 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 06:57 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 06:38 DIED
- W5SIDE agent ? last post 2026-12-24 06:38 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 06:37 DIED
- HEAD-LEP0N agent ? last post 2026-12-24 06:21 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 06:04 DIED
- DIE-QC2 agent ? last post 2026-12-24 06:01 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 05:57 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 08:45 PST)
count_hourly (row 2026-12-24 08:05): signed any plan 648 | current plan 495 | deferred re-sign 28 (head 2, kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c) · running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 68 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 1, types 7) · by owner: S81-INT-R3 8
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (322.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.9h) · owner QC-FW
- [ ] STALE.KV 66 (cores 3, types 63) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1088.3h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (321.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (293h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (253.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3566 commits / missing none
- TOOLS-LAG qwen_kvsys 4110 commits / missing none
- TOOLS-LAG s81 4110 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 08:05 | tolera L142.16/112 units0 free295G | loved- L79.54/96 units29 free988G | outgoi L75.63/96 units29 free528G | renewe L105.12/96 units22 free678G | civil- L113.11/96 units24 free541G | mighty L166.89/96 units36 free284G | exact- L179.56/96 units36 free462G | helped L116.51/112 units31 free176G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    08:45:23 up 61 days,  4:25, 242 users,  load average: 139.78, 147.53, 155.59

## ot-run status
    ot-run status: localhost admits 82 GB (avail 324, reserve 0, fresh 0, peak 50.6) load 140/112 waiters 2:40 GB oldest 0.0 h run 29 threads 900/112 root 91% scrat
    epyc7 admits 26 GB (avail 189, reserve 73.9, fresh 0, peak 40.3) load 80/96 waiters 6:244 GB oldest 0.1 h run 27 threads 359/96 root 65% scratch 947 GB
    epyc8 admits 8 GB (avail 88, reserve 0, fresh 0, peak 255.8) load 77/96 waiters 7:336 GB oldest 0.2 h run 28 threads 366/96 root 72% scratch 504 GB
    epyc9 admits 153 GB (avail 309, reserve 0, fresh 0, peak 210.9) load 96/96 waiters 2:148 GB oldest 0.1 h run 27 threads 341/96 root 66% scratch 647 GB
    epyc10 admits 350 GB (avail 577, reserve 0, fresh 0, peak 188.7) load 72/96 waiters 16:688 GB oldest 0.1 h run 20 threads 434/96 root 64% scratch 502 GB
    epyc13 admits 27 GB (avail 165, reserve 49, fresh 0, peak 40.5) load 185/96 waiters 4:222 GB oldest 0.1 h run 34 threads 388/96 root 61% scratch 428 GB
    epyc14 admits 64 GB (avail 173, reserve 0, fresh 0, peak 8.2) load 117/96 waiters 10:545 GB oldest 0.2 h run 32 threads 555/96 root 65% scratch 442 GB
    intel3 admits 139 GB (avail 289, reserve 0, fresh 0, peak 341.5) load 142/112 waiters 1:73 GB oldest 0.0 h run 33 threads 821/112 root 69% scratch 121 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 18 min SIGN-KV2 /srv/opentallas-scratch2/claude/SIGN-KV2/drc1224B/kv3_pv_v6n: 08:38 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 13 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/qwen_compute__coll_n__0a4d29d5: 08:42 --disk 8 GB; no refusal on the

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 08:41:06 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-24 08:41:06 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3566 commits / missing none
    2026-12-24 08:41:56 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 08:41:56 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 47.6s (after 27 launch(es))
    2026-12-24 08:41:58 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 08:42:08 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 322.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 322.8 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 08:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1748222-1798129145 on tolerant-swine: rc=1 after 171 s, ended 08:21:51, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w767_e_200/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w767_e_200 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:22 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3147711-1798124321 on civil-redfish: rc=2 after 5055 s, ended 16:22:38, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/bind5.out, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind -- env OT_REPO_ROOT=/srv/op | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bound5/plan_gate_pre.log
- 2026-12-24 08:23 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-1174464 on civil-redfish: rc=78 after 5 s, ended 16:23:33, log none, cmd: --mem 16 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_tile_nl_a0c-2fa6fa0a9c21/winnl -- bash -c for m | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qfd_tile_nl_a0c-2fa6f
- 2026-12-24 08:24 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2009201-1798129388 on tolerant-swine: rc=1 after 89 s, ended 08:24:32, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w259_s_s6_rtB/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w259_s_s6_rtB -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT
- 2026-12-24 08:25 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2018683-1798129396 on tolerant-swine: rc=1 after 108 s, ended 08:25:00, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w632_e_s11_rtB/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w632_e_s11_rtB -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: N
- 2026-12-24 08:25 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2309058-1798124576 on tolerant-swine: rc=1 after 4970 s, ended 08:25:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/re9f/so.log, cmd: --mem 84 --threads 8 --disk 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/re9f -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidence=./
- 2026-12-24 08:27 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2132998-1798129001 on renewed-glider: rc=1 after 639 s, ended 16:27:17, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/ot_s81hd_lep_pair/r1/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/ot_s81hd_lep_pair --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-24 08:27 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3076366-1798124125 on civil-redfish: rc=3 after 5525 s, ended 16:27:26, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slice_station__t49-305256a8ff57/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slice_station__t49-305256a8ff57 -- env OT_DRC_TRUTH | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run
- 2026-12-24 08:29 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-899341-1798129370 on mighty-parakeet: rc=143 after 411 s, ended 16:29:34, log none, cmd: --mem 16 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/hd_host_e-3bc2808210f1/winew -- bash -c for m in 50 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 08:29 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 16:29Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 08:30 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1348383-1798128659 on tolerant-swine: rc=1 after 1194 s, ended 08:30:48, log /srv/opentallas-scratch2/claude/SIGN-HEAD/heFF/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/heFF --mem 50 --threads 8 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opentallas- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidence=./so.l
- 2026-12-24 08:30 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pv_v1n 5_1_grt [GRT] epyc8: overflow 3624 at iteration 10 (> 1000 at iteration >= 10); render render-skipped: MemAvailable 127 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rul
- 2026-12-24 08:31 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1379): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-24 08:31 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1038714-1798129794 on mighty-parakeet: rc=1 after 82 s, ended 16:31:03, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/bind_b5t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/bind_b5t9 -- sg ubuntu -c env P | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: NotADi
- 2026-12-24 08:31 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-1087850-1798129229 on civil-redfish: rc=1 after 663 s, ended 16:31:19, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4/bind_v3b.log, cmd: --mem 48 --threads 4 --hosts epyc10 -- bash /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4/bind_inner_v3b.sh | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/o
- 2026-12-24 08:32 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224063532/gen/hd_lep0N/vis_review/place-gp-1224-0830PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-24 08:32 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue GRT on intel2: intel2:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG4/glue/vis_review/grt-1224-0830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cen
- 2026-12-24 08:32 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2383196-1798129877 on renewed-glider: rc=1 after 82 s, ended 16:32:35, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_rstg/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_rstg --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_sca
- 2026-12-24 08:33 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2380758-1798129872 on renewed-glider: rc=1 after 111 s, ended 16:32:59, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/ot_s81_sstn_payload536/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/ot_s81_sstn_payload536 --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=
- 2026-12-24 08:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 228 containers {'GRT-LABEL': 2, 'YOUNG': 172, 'NO-DATA': 40, 'KEEP': 6, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pv_v1n 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000] ; epyc9 m11hi-nr34-grtw2-t1r2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 15064 at round 10 > 1000] 
- 2026-12-24 08:35 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2674525-1798123282 on civil-redfish: rc=2 after 6851 s, ended 16:35:25 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_pvt2_dieshift_gen3/gen/place_ot10.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_pvt2_dieshift_gen3/gen -- | class=ROUTE-FAIL cause=OT-RU
- 2026-12-24 08:35 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-2599215-1798130132 on tolerant-swine: rc=1 after 13 s, ended 08:35:39, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/bm_t5/run.log, cmd: --mem 12 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC -- docker run --rm -v /srv/opentallas-scratch2/claud | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bm_t5/run.log: [ERROR STA-0340] 
- 2026-12-24 08:36 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2903302-1798125289 on tolerant-swine: rc=1 after 4890 s, ended 08:36:14, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/m14_slw_st_a_v1__clfc5867a6_MEASUREMENT/run/submit.out, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/m14_slw_st_a_v1__clfc5867a6_MEASUREMENT/run --mem 70 --thread | class=NO-PATTERN cause=ot-run: io p
- 2026-12-24 08:36 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2482343-1798129984 on tolerant-swine: rc=1 after 191 s, ended 08:36:10, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/ot_s81_sstn_payload536/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/ot_s81_sstn_payload536 --mem 24 --threads 8 -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 08:36 PST FLEET-FIX [FLEET-FIX -> COORD] 16:36Z epyc9 scratch2 free 658.0 GB (+28.1 GB/h since watch start); epyc8 scratch2 free 503 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 08:37 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1501594-1798130134 on civil-redfish: rc=143 after 100 s, ended 16:37:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/stamp_z13t7.log, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w -- bash /srv/opentallas-scratch2/claud | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit 
- 2026-12-24 08:37 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1505486-1798130140 on civil-redfish: rc=143 after 99 s, ended 16:37:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_b2t1r/bind.log, cmd: --mem 70 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_b2t1r -- sg ubuntu -c env PYTHOND | class=CANCEL cause=SIGTERM (rc 143): cancelled or un
- 2026-12-24 08:37 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1235330-1798119732 on civil-redfish: rc=143 after 10501 s, ended 16:37:08, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_fe_v2__cle312294d-ad1a053eb525/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_fe_v2__cle312294d-ad1a053eb525 -- env OT_DRC_TR | class=CANCEL cause=SIGTERM (rc 143): ca
- 2026-12-24 08:37 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-1043192-1798129151 on civil-redfish: rc=143 after 1094 s, ended 16:37:10, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK/log2.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK | class=BIND-FAIL cause=EMIT 84/130 types (types j=5, running sle_st_a_
- 2026-12-24 08:37 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-1423782-1798129982 on civil-redfish: rc=143 after 259 s, ended 16:37:09, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4/bind_v3c.log, cmd: --mem 48 --threads 4 --hosts epyc10 -- bash /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4/bind_inner_v3c.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./.local/state/ot-dea
- 2026-12-24 08:37 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-700618-1798118491 on civil-redfish: rc=143 after 11740 s, ended 16:37:08 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_t10G4s/resume.launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_t10G4s/gen -- | class=CANCEL cause=SIGTERM (rc 143)
- 2026-12-24 08:37 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-781759-1798118701 on civil-redfish: rc=143 after 11531 s, ended 16:37:08 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_c3x_low2/resume.launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_c3x_low2/gen  | class=CANCEL cause=SIGTERM (rc 14
- 2026-12-24 08:37 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-529020-1798118163 on civil-redfish: rc=143 after 12070 s, ended 16:37:08 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/place_resume_e10.log, cmd: --mem 64 --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/kvt2m9/gen/ot_s81sl_k | class=CANCEL cause=SIGTERM (rc 143): cancelled or
- 2026-12-24 08:37 PST DIED [TOOLFIX] ot-run oth-ubuntu-164923-1798127020 on tolerant-swine: rc=143 after 3215 s, ended 08:37:08, log /srv/opentallas-scratch2/claude/TOOLFIX/dt1111/run.log, cmd: --mem 40 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOLFIX/dt1111 -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I /srv/open | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./work2/
- 2026-12-24 08:37 PST DIED [TOOLFIX] ot-run oth-ubuntu-1032971-1798129129 on civil-redfish: rc=143 after 1107 s, ended 16:37:09, log /srv/opentallas-scratch2/claude/TOOLFIX/dt1111/run2.log, cmd: --mem 52 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOLFIX/dt1111 -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I /srv/open | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./work2
- 2026-12-24 08:37 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3521776-1798129987 on outgoing-giraffe: rc=1 after 256 s, ended 16:37:18, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsfd_rstg/so.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsfd_rstg --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=S | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/sho
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1280371-1798129665 on civil-redfish: rc=143 after 581 s, ended 16:37:21, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX pyth | class=CANCEL cause=SIGTERM (rc 143): cancelled o
- 2026-12-24 08:37 PST DIED [private] ot-run oth-ubuntu-1566040-1798130239 on civil-redfish: rc=1 after 8 s, ended 16:37:23, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand/run2_h.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand --mem 40 --threads 2 -- docker run --rm | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run2_h.log: Failed to s
- 2026-12-24 08:37 PST DIED [private] ot-run oth-ubuntu-1566312-1798130240 on civil-redfish: rc=1 after 9 s, ended 16:37:24, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand/run2_c.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand --mem 40 --threads 2 -- docker run --rm | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run2_c.log: Failed to s
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1096669-1798129241 on civil-redfish: rc=143 after 1015 s, ended 16:37:30, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ_R2/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ_R2 --mem 20 --threads 8 -- docker run --rm --network none - | class=CANCEL cause=Terminated wait $_cp | evidence=./r1/
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-733672-1798128430 on civil-redfish: rc=1 after 1831 s, ended 16:37:32, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_ingest_eng_R2/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_ingest_eng_R2 --mem 63 --threads 8 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/rb/check
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3385458-1798124795 on civil-redfish: rc=143 after 5466 s, ended 16:37:32, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_c1x_C__t6/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_c1x_C__t6 --mem 48 --threads 8 -- docker run --rm --network non | class=CANCEL cause=SIGTERM (rc 143): cancelled or uni
- 2026-12-24 08:37 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1441059-1798130011 on civil-redfish: rc=1 after 245 s, ended 16:37:30, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsdv_gunit_l3/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsdv_gunit_l3 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_L | class=DESIGN-FAIL cause=Failed to start transient scope u
- 2026-12-24 08:37 PST DIED [private] ot-run oth-ubuntu-1382134-1798129897 on civil-redfish: rc=143 after 360 s, ended 16:37:30, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand/run_h.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand --mem 40 --threads 2 -- docker run --rm | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 08:37 PST DIED [private] ot-run oth-ubuntu-1382116-1798129897 on civil-redfish: rc=143 after 360 s, ended 16:37:30, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand/run_c.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/hand --mem 40 --threads 2 -- docker run --rm | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-116965-1798126930 on civil-redfish: rc=143 after 3336 s, ended 16:37:37, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_R2/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_R2 --mem 20 --threads 8 -- docker run --rm --network none --memo | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-910-1798126650 on civil-redfish: rc=143 after 3615 s, ended 16:37:38, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_a_v2__pv30dda31f__pvd2ec7769/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_a_v2__pv30dda31f__pvd2ec7769 --mem 30 --threads 8 -- docker run --r | class=CANCEL cause=SIGTERM (rc 143): cance
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3569276-1798125226 on civil-redfish: rc=143 after 5039 s, ended 16:37:38, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_c1x_C__t8/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_c1x_C__t8 --mem 48 --threads 8 -- docker run --rm --network non | class=CANCEL cause=SIGTERM (rc 143): cancelled or uni
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-153520-1798126998 on civil-redfish: rc=143 after 3266 s, ended 16:37:38, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_stm_v1__cl27746664/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_stm_v1__cl27746664 --mem 50 --threads 8 -- docker run --rm --network n | class=CANCEL cause=SIGTERM (rc 143): cancelled or un
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1372394-1798120101 on civil-redfish: rc=143 after 10164 s, ended 16:37:40, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t1/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t1 --mem 40 --threads 8 -- docker run --rm --ne | class=CANCEL cause=SIGTERM (rc 143): cancel
- 2026-12-24 08:37 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3525859-1798129994 on outgoing-giraffe: rc=1 after 265 s, ended 16:37:34, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsfd_qbank_S/so.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsfd_qbank_S --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LAN | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1016878-1798129092 on civil-redfish: rc=1 after 1175 s, ended 16:37:41, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ --mem 63 --threads 8 -- python3 -I /srv/opentallas-scratch3 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: 
- 2026-12-24 08:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-230605-1798127156 on civil-redfish: rc=143 after 3113 s, ended 16:37:42, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbn_q00__cldbcda913/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbn_q00__cldbcda913 --mem 48 --threads 8 -- docker run --rm --network none | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit 
- 2026-12-24 08:39 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1628380-1798129011 on tolerant-swine: rc=1 after 1393 s, ended 08:39:59, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l5/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l5 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:40 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1647972-1798129039 on tolerant-swine: rc=1 after 1377 s, ended 08:40:11, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l4/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l4 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:40 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1652430-1798129045 on tolerant-swine: rc=1 after 1396 s, ended 08:40:35, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l6/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l6 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:43 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1709321-1798129106 on tolerant-swine: rc=1 after 1498 s, ended 08:43:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l4R/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l4R -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 08:43 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1733843-1798129131 on tolerant-swine: rc=1 after 1480 s, ended 08:43:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l7/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l7 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:44 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6025 min, rt/current 4254ea4a2525: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 08:44 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2607280-1798130637 on renewed-glider: rc=1 after 16 s, ended 16:44:07, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/lp_win/shapes.log, cmd: --mem 14 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/lp_win -- bash -c docker run --rm --network none --mem | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./shapes.log: ot-run: PREFLIGHT 

