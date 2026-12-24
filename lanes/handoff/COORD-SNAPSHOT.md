# COORD snapshot 2026-12-24 09:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4254ea4a2525

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- DIE-HEAD-PIPE agent ? last post 2026-12-24 08:59 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 08:59 DIED
- FLEET-FIX agent ? last post 2026-12-24 08:57 FLEET-FIX
- HEAD-DRC-FIX agent ? last post 2026-12-24 08:57 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 08:57 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 08:56 DIED
- TOOLFIX agent ? last post 2026-12-24 08:55 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 08:55 DIED
- M11-SVC-HI agent ? last post 2026-12-24 08:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 08:52 STATE
- SMELL-WATCH agent ? last post 2026-12-24 08:49 SMELL
- private agent ? last post 2026-12-24 08:49 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 08:45 STATE
- RS-T6-ROWS agent ? last post 2026-12-24 08:45 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 08:44 ALERT
- SIGN-QC-SLW agent ? last post 2026-12-24 08:43 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 08:37 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 08:37 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 08:37 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 08:37 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 08:37 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 08:36 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 08:35 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 08:31 DIED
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
- AUTO-CLOSE agent ? last post 2026-12-24 07:42 RESULT
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 09:00 PST)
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
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (323.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.1h) · owner QC-FW
- [ ] STALE.KV 65 (cores 3, types 62) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1088.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (321.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (293.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (253.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (182.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3566 commits / missing none
- TOOLS-LAG qwen_kvsys 4110 commits / missing none
- TOOLS-LAG s81 4110 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 08:05 | tolera L142.16/112 units0 free295G | loved- L79.54/96 units29 free988G | outgoi L75.63/96 units29 free528G | renewe L105.12/96 units22 free678G | civil- L113.11/96 units24 free541G | mighty L166.89/96 units36 free284G | exact- L179.56/96 units36 free462G | helped L116.51/112 units31 free176G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    09:00:29 up 61 days,  4:40, 262 users,  load average: 163.32, 152.95, 152.53

## ot-run status
    ot-run status: localhost admits 70 GB (avail 305, reserve 0, fresh 0, peak 148.8) load 163/112 run 34 threads 916/112 root 91% scratch 215 GB
    epyc7 admits 0 GB (avail 184, reserve 110.8, fresh 0, peak 25.8) load 102/96 waiters 5:128 GB oldest 0.1 h run 30 threads 324/96 root 65% scratch 927 GB
    epyc8 admits 25 GB (avail 113, reserve 0, fresh 0, peak 192.1) load 92/96 waiters 7:324 GB oldest 0.1 h run 26 threads 346/96 root 72% scratch 500 GB
    epyc9 admits 158 GB (avail 318, reserve 0, fresh 0, peak 206.7) load 111/96 run 25 threads 340/96 root 66% scratch 621 GB
    epyc10 admits 236 GB (avail 438, reserve 0, fresh 0, peak 219.5) load 97/96 waiters 10:502 GB oldest 0.3 h run 23 threads 378/96 root 64% scratch 472 GB
    epyc13 admits 37 GB (avail 131, reserve 0, fresh 0, peak 45.9) load 166/96 waiters 2:114 GB oldest 0.3 h run 31 threads 378/96 root 61% scratch 516 GB
    epyc14 admits 97 GB (avail 223, reserve 0, fresh 0, peak 8.2) load 109/96 waiters 8:453 GB oldest 0.2 h run 31 threads 561/96 root 65% scratch 426 GB
    intel3 admits 157 GB (avail 317, reserve 0, fresh 0, peak 350.8) load 158/112 run 38 threads 823/112 root 69% scratch 141 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 28 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/qwen_compute__coll_n__0a4d29d5: 08:52 --disk 8 GB; no refusal on the

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 08:58:25 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 110.2s (after 27 launch(es))
    2026-12-24 08:58:26 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-24 08:58:26 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-24 08:58:26 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-24 08:58:26 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 08:58:38 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 323.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 323.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-24 08:45 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2625895-1798130701 on renewed-glider: rc=1 after 14 s, ended 16:45:11, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/lp_win/shapes.log, cmd: --mem 14 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/lp_win -- bash -c docker run --rm --network none --mem | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./shapes.log: ot-run: PREFLIGHT 
- 2026-12-24 08:45 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1164006-1798130642 on loved-redfish: rc=1 after 98 s, ended 16:45:30, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/mk14.out, cmd: --mem 8 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b -- python3 -I mk14.py tree/physical/die_p | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or direc
- 2026-12-24 08:45 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2430671-1798130044 on renewed-glider: rc=1 after 695 s, ended 16:45:35, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t46/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t46 --mem 64 --threads 8 -- env OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=.
- 2026-12-24 08:45 PST DIED [RS-T6-ROWS] ot-run otrun-loved-redfish-1212335 on loved-redfish: rc=78 after 5 s, ended 16:45:52, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/mk14.out, cmd: --mem 8 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b -- python3 -I mk14.py /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch
- 2026-12-24 08:46 PST SMELL [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 kit-class(es): A_exp 4_1_cts [CTS] epyc14: CTS stage 2.1 h (> 2 h); render epyc14:/srv/opentallas-scratch2/claude/HEAD-REBUILD/A_exp/gen/hd_lep0N/smell_review/4_1_cts-1224-0845PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-24 08:47 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t3 s2close.queue [SILENT] epyc7: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t3o3/gen/svc_hi_dsdv_svc_rs__t3/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and ar
- 2026-12-24 08:47 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc14: log silent 6.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:48 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2419602-1798129909 on tolerant-swine: rc=1 after 978 s, ended 08:48:02, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_bksel_c/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_bksel_c --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short
- 2026-12-24 08:48 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t4 5_2_route [DRT] epyc14: iteration-3 violations 7032 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4/gen/dsdv_slice_c1x_C__t4/smell_review/5_2_route-1224-0846PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-12-24 08:48 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): tmphf_ds2t4 check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:49 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2697827-1798130922 on renewed-glider: rc=1 after 32 s, ended 16:49:09, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_qbank_S/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_qbank_S --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/sh
- 2026-12-24 08:49 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2698125-1798130922 on renewed-glider: rc=1 after 41 s, ended 16:49:19, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_rstg/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_rstg --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short
- 2026-12-24 08:49 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_hg check [SILENT] intel2: log silent 2.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:49 PST DIED [private] ot-run oth-ubuntu-3641975-1798120484 on outgoing-giraffe: rc=1 after 10482 s, ended 16:49:21 env=wave+0, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_ctl_recordSDC_DO_NOT_COUNT/so.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_ctl_recordSDC_DO_NOT_COUNT --mem  | class=DESIGN-FAIL
- 2026-12-24 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 222 containers {'GRT-LABEL': 1, 'YOUNG': 161, 'NO-DATA': 46, 'KEEP': 7, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pv_v1n 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000] 
- 2026-12-24 08:50 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3749072-1798130498 on outgoing-giraffe: rc=1 after 1160 s, ended 16:50:51, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_gunit_l3/so.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_gunit_l3 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/s
- 2026-12-24 08:52 PST DIED [M11-SVC-HI] ot-run otrun-loved-redfish-1400469 on loved-redfish: rc=78 after 4 s, ended 16:51:58, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst1_t5/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst1_t5 -- sg ubunt | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-
- 2026-12-24 08:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 08:52 PST: 228 running jobs, PROGRESSING 213, PLATEAU 0, SLOW 10, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-24 08:52 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-1937955-1798130895 on civil-redfish: rc=1 after 277 s, ended 16:52:46, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/dsdv_gunit_l4/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/dsdv_gunit_l4 --mem 24 --threads 8 -- env OT_LANE=S81-LEAF-SIGN python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-24 08:53 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1632240 on mighty-parakeet: rc=78 after 7 s, ended 16:53:34, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_B.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I spread_type_b.py /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/clau
- 2026-12-24 08:53 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1632238 on mighty-parakeet: rc=78 after 7 s, ended 16:53:34, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_A.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I spread_type_b.py /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/clau
- 2026-12-24 08:54 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1647897 on mighty-parakeet: rc=78 after 5 s, ended 16:54:21, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_B.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-24 08:54 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1647896 on mighty-parakeet: rc=78 after 5 s, ended 16:54:21, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_A.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-24 08:54 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3569249-1798131267 on tolerant-swine: rc=2 after 136 s, ended 08:54:31, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3/tilecheck.out, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3 -- bash /srv/opentallas-scratch2/claude/rt/94f87d1a | class=DESIGN-FAIL cause=TILECHECK_ERROR t4_10 standalone 
- 2026-12-24 08:54 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 16:54Z: MemAvailable 490 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 08:55 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2506888-1798130009 on tolerant-swine: rc=1 after 1297 s, ended 08:55:01, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsdv_bksel_c/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsdv_bksel_c --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/s
- 2026-12-24 08:55 PST DIED [TOOLFIX] ot-run oth-ubuntu-2743800-1798131037 on renewed-glider: rc=1 after 287 s, ended 16:55:19 env=wave+5, log none, cmd: --mem 12 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOLFIX/dt1111/gate -- python3 -I /srv/opentallas-scratch2/claude/T | class=NO-LOG cause=rc 1 after 287 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 08:55 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1670713-1798131313 on mighty-parakeet: rc=1 after 50 s, ended 16:55:56, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_A.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run_B.log: TypeError: band
- 2026-12-24 08:55 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1670704-1798131313 on mighty-parakeet: rc=1 after 52 s, ended 16:55:58, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_B.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run_A.log: OT-RUN-EVIDENCE
- 2026-12-24 08:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2860768-1798131373 on renewed-glider: rc=1 after 39 s, ended 16:56:45, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp3/dsfd_qbank_S/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp3/dsfd_qbank_S --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/sh
- 2026-12-24 08:57 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2146083-1798131326 on civil-redfish: rc=1 after 106 s, ended 16:57:04, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX pyth | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-24 08:57 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-1603714-1798130304 on civil-redfish: rc=1 after 1133 s, ended 16:57:13, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK/log4.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opental
- 2026-12-24 08:57 PST FLEET-FIX [FLEET-FIX -> COORD] 16:57Z epyc9 scratch2 free 633.2 GB (+26.5 GB/h since watch start); epyc8 scratch2 free 499 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 08:59 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-2151159-1798131333 on civil-redfish: rc=1 after 216 s, ended 16:59:02, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/ot_s81sl_vsw/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/ot_s81sl_vsw --mem 24 --threads 8 -- env OT_LANE=S81-LEAF-SIGN python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_tr
- 2026-12-24 08:59 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3733142-1798131463 on tolerant-swine: rc=2 after 224 s, ended 08:59:09, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3/tilecheck.out, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3 -- env TILE_CHECK_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=TILECHECK_ERROR t4_10 standalone 

