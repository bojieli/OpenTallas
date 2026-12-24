# COORD snapshot 2026-12-24 08:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4254ea4a2525

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- FLEET-FIX agent ? last post 2026-12-24 08:29 FLEET-FIX
- DRC-TRUTH-POOL agent ? last post 2026-12-24 08:29 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 08:27 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 08:25 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 08:22 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 08:20 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 08:18 DIED
- private agent ? last post 2026-12-24 08:17 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 08:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-24 08:17 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 08:15 STATUS
- CLOSURE-SVC-LO agent ? last post 2026-12-24 08:13 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 08:11 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 08:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 08:07 STATE
- SMELL-WATCH agent ? last post 2026-12-24 08:04 RENDER
- M11-SVC-HI agent ? last post 2026-12-24 08:00 DIED
- hub-git-sync agent ? last post 2026-12-24 07:59 FLEET
- S81-COL-STAGE2 agent ? last post 2026-12-24 07:58 DIED
- SIGN-KV2 agent ? last post 2026-12-24 07:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 07:52 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-24 07:44 DIED
- SIGN-HEAD agent ? last post 2026-12-24 07:42 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 07:42 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-24 07:39 ALERT
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 07:30 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 07:29 DIED
- KIT-WAVE agent ? last post 2026-12-24 07:26 WAIT-STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-24 07:24 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 07:24 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 07:15 DIED
- hub-coord agent ? last post 2026-12-24 07:14 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 07:00 STATE
- HEAD-REBUILD agent ? last post 2026-12-24 06:57 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 06:45 DIED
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 08:30 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 1, types 7) · by owner: S81-INT-R3 8
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (322.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.6h) · owner QC-FW
- [ ] STALE.KV 65 (cores 3, types 62) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1088.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (322.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (321.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (292.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (253.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3547 commits / missing none
- TOOLS-LAG qwen_kvsys 4091 commits / missing none
- TOOLS-LAG s81 4091 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 08:05 | tolera L142.16/112 units0 free295G | loved- L79.54/96 units29 free988G | outgoi L75.63/96 units29 free528G | renewe L105.12/96 units22 free678G | civil- L113.11/96 units24 free541G | mighty L166.89/96 units36 free284G | exact- L179.56/96 units36 free462G | helped L116.51/112 units31 free176G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    08:30:28 up 61 days,  4:10, 248 users,  load average: 166.35, 164.96, 164.08

## ot-run status
    ot-run status: localhost admits 78 GB (avail 318, reserve 0, fresh 0, peak 79.6) load 166/112 waiters 1:100 GB oldest 0.0 h run 34 threads 896/112 root 91% scra
    epyc7 admits 38 GB (avail 203, reserve 70.9, fresh 0, peak 46.4) load 99/96 waiters 5:228 GB oldest 0.1 h run 29 threads 356/96 root 65% scratch 953 GB
    epyc8 admits 34 GB (avail 127, reserve 0, fresh 0, peak 394.8) load 85/96 waiters 6:306 GB oldest 0.1 h run 31 threads 398/96 root 72% scratch 506 GB
    epyc9 admits 48 GB (avail 148, reserve 0, fresh 0, peak 247.1) load 80/96 waiters 5:320 GB oldest 0.3 h run 22 threads 297/96 root 66% scratch 659 GB
    epyc10 admits 128 GB (avail 272, reserve 0, fresh 0, peak 161.8) load 143/96 waiters 6:376 GB oldest 1.4 h run 28 threads 424/96 root 64% scratch 517 GB
    epyc13 admits 13 GB (avail 221, reserve 126.7, fresh 0, peak 32.9) load 195/96 run 36 threads 473/96 root 61% scratch 338 GB
    epyc14 admits 32 GB (avail 124, reserve 0, fresh 0, peak 26.8) load 159/96 waiters 9:478 GB oldest 0.1 h run 33 threads 583/96 root 65% scratch 449 GB
    intel3 admits 154 GB (avail 311, reserve 0, fresh 0, peak 288) load 113/112 waiters 2:121 GB oldest 0.0 h run 31 threads 767/112 root 69% scratch 127 GB
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 08:24:36 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 08:24:48 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 322.5 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 322.5 h, FLAGGED
    2026-12-24 08:29:49 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-24 08:29:52 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 08:29:52 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 08:29:56 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 07:47 PST SMELL [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 kit-class(es): slw_fe_v1__clfe325744__cl08d14f0d 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render render-skipped: MemAvailable 70 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lane
- 2026-12-24 07:49 PST DIED [SIGN-KV2] ot-run oth-ubuntu-68274-1798126963 on tolerant-swine: rc=1 after 433 s, ended 07:49:50, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcf/run.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcf --hosts intel2 -- python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT 
- 2026-12-24 07:49 PST DIED [SIGN-KV2] ot-run oth-ubuntu-68705-1798126963 on tolerant-swine: rc=1 after 435 s, ended 07:49:52, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcf_h_head_p/run.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcf_h_head_p --hosts intel2 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 07:51 PST DIED [SIGN-KV2] ot-run oth-ubuntu-68894-1798126963 on tolerant-swine: rc=1 after 543 s, ended 07:51:40, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_astk_ex_s/run.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_astk_ex_s --hosts intel2 -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NO
- 2026-12-24 07:51 PST DIED [SIGN-KV2] ot-run oth-ubuntu-67559-1798126963 on tolerant-swine: rc=1 after 554 s, ended 07:51:51, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_rx/run.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_rx --hosts intel2 -- python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: N
- 2026-12-24 07:51 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3586700-1798126111 on tolerant-swine: rc=1 after 1410 s, ended 07:51:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l0/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l0 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 07:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 07:52 PST: 223 running jobs, PROGRESSING 206, PLATEAU 0, SLOW 11, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-24 07:52 PST DIED [private] ot-run oth-ubuntu-3641684-1798120484 on outgoing-giraffe: rc=1 after 7081 s, ended 15:52:40 env=wave+4, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_su_c_goldenTT_DO_NOT_COUNT/so.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_su_c_goldenTT_DO_NOT_COUNT --mem  | class=DESIGN-FAIL 
- 2026-12-24 07:53 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3708941-1798126229 on tolerant-swine: rc=1 after 1364 s, ended 07:53:08, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l1a/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l1a -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 07:55 PST FLEET-FIX [FLEET-FIX -> COORD] 15:55Z epyc9 scratch2 free 689.4 GB (+30.4 GB/h since watch start); epyc8 scratch2 free 539 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 07:56 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-187171-1798127084 on civil-redfish: rc=12 after 687 s, ended 15:56:05 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst1_spread_r24b_gen3/gen/place_ot10b.log, cmd: --mem 40 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst1_spread_r24b_gen3/gen | class=NO-PATTERN cause=OT
- 2026-12-24 07:56 PST DIED [SIGN-KV2] ot-run oth-ubuntu-68801-1798126963 on tolerant-swine: rc=1 after 819 s, ended 07:56:16, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_pv_fin_s8_pin/run.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_pv_fin_s8_pin --hosts intel2 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc
- 2026-12-24 07:57 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3896869-1798126495 on tolerant-swine: rc=1 after 1364 s, ended 07:57:34, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l2/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l2 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 07:58 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 15:58Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 07:58 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-1681145-1798127456 on renewed-glider: rc=127 after 435 s, ended 15:58:07, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/hand11b/diff/otrun2.log, cmd: --mem 25 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/hand11b/diff -- bash /srv/opentallas-s | class=SETUP cause=OT-RUN-EVIDENCE ./b.log: docker: Error re
- 2026-12-24 07:59 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1357): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1
- 2026-12-24 07:59 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 8748 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md PLACE-MEM.tsv autopilot/kit_wave.json autopilot/kit_wave_blocked.tsv bin/near_close.py bin/stand-down.sh lanes/.tal
- 2026-12-24 07:59 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3986209-1798126613 on tolerant-swine: rc=1 after 1363 s, ended 07:59:30, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l3/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l3 -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:00 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-320770-1798119954 on ubuntu: rc=2 after 8072 s, ended 08:00:09, log none, cmd: --mem 48 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_pvt1_wide_v2b_gen3/gen -- | class=DESIGN-FAIL cause=./svc_hi_dsdv_svc_pvso_entry__t1/run_place.log: OT_CLAND BAND FAIL u_cland_hbm_i0 (ring:hbm_i0+ff): 25187 cell
- 2026-12-24 08:00 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): slice_station__t49-305256a8ff57 run [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:01 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-2605145-1798127945 on outgoing-giraffe: rc=1 after 749 s, ended 16:01:18, log none, cmd: --mem 14 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsfd_node_LLd-932488f00d60/ctl3 -- bash -c python3 - | class=NO-LOG cause=rc 1 after 749 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 08:01 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2373526-1798116875 on renewed-glider: rc=2 after 11249 s, ended 16:01:56 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t6w/place_moved_epyc9.out, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t6w/kit/gen/svc_lo_dsdv_svc_rs__t6 --stage /srv/ope | class=ROUTE-FAIL cause=OT-RUN-E
- 2026-12-24 08:02 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1634-1798126652 on civil-redfish: rc=1 after 1486 s, ended 16:02:00, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_b2t1d/bind.log, cmd: --mem 70 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_b2t1d -- sg ubuntu -c env PYTHOND | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: 
- 2026-12-24 08:03 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t3 gen_lint_yosys [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:03 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_pvt2rs_shift_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/vis_review/place-gp-1224-0800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). L
- 2026-12-24 08:04 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t3 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/armb_t3/gen/dsdv_slice_c1x_C__t3/vis_review/place-gp-1224-0800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revie
- 2026-12-24 08:04 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG4/glue/vis_review/place-gp-1224-0800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-24 08:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 08:08 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-779163-1798128510 on civil-redfish: rc=127 after 31 s, ended 16:08:37, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4/bind_v3.log, cmd: --mem 48 --threads 4 --hosts epyc10 -- bash bind_inner_v3.sh | class=SETUP cause=bash: bind_inner_v3.sh: No such file or directory | evidence=./.local/state/ot-deaths.log: 1798128462 mem 261 ./.local/state/ot-death
- 2026-12-24 08:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 08:10 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1307537-1798128618 on tolerant-swine: rc=1 after 26 s, ended 08:10:40, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_rstg/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_rstg --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIG | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_sca
- 2026-12-24 08:10 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1302663-1798128615 on tolerant-swine: rc=1 after 47 s, ended 08:10:58, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_qbank_S/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_qbank_S --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_
- 2026-12-24 08:11 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-228288-1798127151 on civil-redfish: rc=1 after 1553 s, ended 16:11:23, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK/log2.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opentall
- 2026-12-24 08:13 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2079950-1798128805 on renewed-glider: rc=127 after 9 s, ended 16:13:29, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/bandprobe_t6w.log, cmd: --mem 12 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222 -- docker run --rm -v /srv/opentallas-scrat | class=SETUP cause=OT-RUN-EVIDENCE ./bandprobe_t6w.log: bas
- 2026-12-24 08:13 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-476153-1798127483 on tolerant-swine: rc=1 after 1341 s, ended 08:13:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l1R/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l1R -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:14 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-746424-1798128454 on civil-redfish: rc=1 after 397 s, ended 16:14:04, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.
- 2026-12-24 08:15 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 08:15 PST FLEET-FIX [FLEET-FIX -> COORD] 16:15Z epyc9 scratch2 free 680.8 GB (+29.5 GB/h since watch start); epyc8 scratch2 free 518 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 08:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-24 08:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 08:17 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1442512-1798128767 on tolerant-swine: rc=1 after 306 s, ended 08:17:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_h18bt3/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_h18bt3 -- env OT_AUTO_EXPORT=0 pytho | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN |
- 2026-12-24 08:17 PST DIED [private] ot-run oth-ubuntu-565074-1798118230 on civil-redfish: rc=3 after 10846 s, ended 16:17:52, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/W69rb10/rb.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/W69rb10 --mem 80 --threads 8 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED ob
- 2026-12-24 08:18 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1648839-1798129040 on tolerant-swine: rc=1 after 84 s, ended 08:18:38, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w2_e_200/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w2_e_200 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc
- 2026-12-24 08:18 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-830063-1798128643 on civil-redfish: rc=2 after 492 s, ended 16:18:43, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4/bind_v3.log, cmd: --mem 48 --threads 4 --hosts epyc10 -- bash /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb4/bind_inner_v3.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot-deaths.log: 1798129116 mem 203; job log tai
- 2026-12-24 08:19 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1670723-1798129065 on tolerant-swine: rc=1 after 119 s, ended 08:19:39, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w515_s_200/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w515_s_200 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:19 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1688793-1798129084 on tolerant-swine: rc=1 after 109 s, ended 08:19:47, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w515_s_201/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w515_s_201 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:20 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 16:20Z: MemAvailable 223 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 08:20 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-3849200-1798120924 on outgoing-giraffe: rc=3 after 8337 s, ended 16:20:58 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__clf32cde8d__pvd9381c1d/s2close_r60/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__clf32cde8d__pvd93 | class
- 2026-12-24 08:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1732858-1798129130 on tolerant-swine: rc=1 after 152 s, ended 08:21:15, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w765_e_200/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w765_e_200 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 08:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1710632-1798129108 on tolerant-swine: rc=1 after 207 s, ended 08:21:45, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w517_n_200/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w517_n_200 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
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

