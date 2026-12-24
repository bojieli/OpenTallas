# COORD snapshot 2026-12-24 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c343b6843b42

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- HEAD-DRC-FIX agent ? last post 2026-12-24 06:58 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 06:57 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 06:57 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 06:57 DIED
- FLEET-FIX agent ? last post 2026-12-24 06:54 KEEP-SWEEP
- MERGE-QUEUE agent ? last post 2026-12-24 06:53 DRIFT
- NOPROG-FIX-1115 agent ? last post 2026-12-24 06:52 STATE
- M11-SVC-HI agent ? last post 2026-12-24 06:48 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 06:48 DIED
- SMELL-WATCH agent ? last post 2026-12-24 06:47 RENDER
- SIGN-S81-1222 agent ? last post 2026-12-24 06:46 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 06:45 DIED
- private agent ? last post 2026-12-24 06:40 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 06:38 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 06:38 DIED
- W5SIDE agent ? last post 2026-12-24 06:38 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 06:37 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 06:30 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-24 06:30 STATE
- HEAD-LEP0N agent ? last post 2026-12-24 06:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 06:17 HOURLY
- QC-IDLE-5 agent ? last post 2026-12-24 06:15 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 06:13 STATUS
- MERGE-QUEUE-1 agent ? last post 2026-12-24 06:07 STATE
- SPREAD-TOOL agent ? last post 2026-12-24 06:04 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 06:04 DIED
- DIE-QC2 agent ? last post 2026-12-24 06:01 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 05:57 DIED
- SIGN-KV2 agent ? last post 2026-12-24 05:46 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 05:18 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 05:17 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 05:16 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 05:03 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 05:00 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 04:56 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 04:52 DIED
- KV-WIDE agent ? last post 2026-12-24 04:48 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 04:47 ALERT
- SIGN-HEAD agent ? last post 2026-12-24 04:38 DIED
- QC-REBUILD agent ? last post 2026-12-24 04:38 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 04:24 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 04:18 PLATEAU-ACT
- QC-RESET-PINS agent ? last post 2026-12-24 04:05 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 07:00 PST)
count_hourly (row 2026-12-24 06:18): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 72 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (321.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.1h) · owner QC-FW
- [ ] STALE.KV 69 (cores 3, types 66) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 18, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1086.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (319.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (291.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (251.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (180.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3520 commits / missing none
- TOOLS-LAG qwen_kvsys 4064 commits / missing none
- TOOLS-LAG s81 4064 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 06:05 | tolera L170.25/112 units0 free359G | loved- L142.95/96 units29 free611G | outgoi L86.18/96 units36 free617G | renewe L88.54/96 units24 free464G | civil- L167.76/96 units27 free379G | mighty L90.96/96 units24 free263G | exact- L100.14/96 units31 free577G | helped L83.78/112 units20 free237G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    07:00:28 up 61 days,  2:40, 253 users,  load average: 138.35, 139.87, 152.25

## ot-run status
    ot-run status: localhost admits 101 GB (avail 352, reserve 0, fresh 0, peak 95.6) load 138/112 run 24 threads 885/112 root 91% scratch 338 GB
    epyc7 admits 90 GB (avail 304, reserve 91.9, fresh 0, peak 74.4) load 116/96 run 32 threads 381/96 root 65% scratch 942 GB
    epyc8 admits 19 GB (avail 104, reserve 0, fresh 0, peak 379.1) load 87/96 run 34 threads 490/96 root 72% scratch 588 GB
    epyc9 admits 172 GB (avail 340, reserve 0, fresh 0, peak 233.9) load 68/96 run 23 threads 281/96 root 66% scratch 616 GB
    epyc10 admits 177 GB (avail 347, reserve 0, fresh 0, peak 412.8) load 111/96 waiters 7:248 GB oldest 0.1 h run 28 threads 412/96 root 65% scratch 475 GB
    epyc13 admits 7 GB (avail 246, reserve 161.6, fresh 0, peak 29.7) load 117/96 run 35 threads 445/96 root 61% scratch 235 GB
    epyc14 admits 86 GB (avail 207, reserve 0, fresh 0, peak 191.3) load 189/96 waiters 8:466 GB oldest 0.1 h run 40 threads 591/96 root 64% scratch 527 GB
    intel3 admits 108 GB (avail 240, reserve 0, fresh 0, peak 115.6) load 107/112 waiters 4:234 GB oldest 0.1 h run 25 threads 651/112 root 69% scratch 201 GB
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 06:59:05 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 06:59:05 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 06:59:08 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 06:59:43 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 06:59:43 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 07:00:32 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc8: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 06:21 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-3234955-1798118177 on ubuntu: rc=1 after 3915 s, ended 06:21:13, log /tmp/g_drc.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/g_end --mem 64 --threads 8 -- env OT_LANE=HEAD-LEP0N python3 -I /srv/opentall | class=DESIGN-FAIL cause=DRC_TRUTH markers 1829 class_a 1495 class_b 0 real 27 odb 638014d495dd
- 2026-12-24 06:21 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 14:21Z: nobody waits more than 15 min.
- 2026-12-24 06:21 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1337): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1798080683 oth-ubuntu-1031672-
- 2026-12-24 06:21 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3465598-1798120126 on outgoing-giraffe: rc=137 after 1993 s, ended 14:21:57, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_fw_v3_C/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_fw_v3_C --mem 20 --threads 8 -- docker run --rm --network none --memory | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: [INFO DRT-0
- 2026-12-24 06:22 PST DIED [CLOSURE-SVC-LO] ot-run otrun-outgoing-giraffe-198684 on outgoing-giraffe: rc=78 after 3 s, ended 14:21:59, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/stamp_v9a.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w -- env RT=f9b70b2f1705 bash /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 06:22 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3987888-1798121258 on outgoing-giraffe: rc=137 after 866 s, ended 14:22:00, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbf_q00_A1/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbf_q00_A1 --mem 20 --threads 8 -- docker run --rm --network none --memory  | class=OOM cause=[INFO DRT-0267] cpu time = 01:27:03, elapsed 
- 2026-12-24 06:22 PST DIED [CLOSURE-SVC-LO] ot-run otrun-outgoing-giraffe-207014 on outgoing-giraffe: rc=78 after 3 s, ended 14:22:09, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/stamp_v9a.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w -- bash -c RT=f9b70b2f1705 bash /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 06:24 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3827268-1798120869 on outgoing-giraffe: rc=137 after 1381 s, ended 14:24:06, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbn_q11__cl49ae4555/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbn_q11__cl49ae4555 --mem 20 --threads 8 -- docker run --rm --network none  | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: [IN
- 2026-12-24 06:24 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-226704-1798122145 on outgoing-giraffe: rc=1 after 155 s, ended 14:24:56, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/stamp_v9a.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w -- bash /srv/opentallas-scratch2/claude | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./stamp_v9a.lo
- 2026-12-24 06:28 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3587357-1798120855 on renewed-glider: rc=137 after 1638 s, ended 14:28:07, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbn_q00__cl622f65d2/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/cbn_q00__cl622f65d2 --mem 20 --threads 8 -- docker run --rm --network none  | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: [INFO
- 2026-12-24 06:28 PST DIED [private] ot-run otrun-outgoing-giraffe-419133 on outgoing-giraffe: rc=78 after 2 s, ended 14:28:36 env=wave+12, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/sle_paths/pp.ot.log, cmd: --mem 30 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/sle_paths -- bash /tmp/qr2_pp.sh /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP miss
- 2026-12-24 06:28 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2004345-1798121802 on mighty-parakeet: rc=1 after 732 s, ended 14:28:47, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_ingest_eng/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_ingest_eng --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_
- 2026-12-24 06:30 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5891 min, rt/current 8ae7e784e995: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 06:31 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t8W2 sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 06:31 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 2 kit-class(es): kv3_hgi_v6 run [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet | kv3_pve scan [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h
- 2026-12-24 06:31 PST FLEET-FIX [FLEET-FIX -> COORD] 14:31Z epyc9 scratch2 free 691.0 GB (+32.6 GB/h since watch start); epyc8 scratch2 free 584 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 06:32 PST RENDER [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 checkpoint render(s) started: qp-r2G GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG/glue/vis_review/grt-1224-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-QU
- 2026-12-24 06:33 PST RENDER [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 checkpoint render(s) started: 4139109 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W69/kit/cbf_q00_s2/vis_review/place-gp-1224-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-l
- 2026-12-24 06:33 PST DIED [private] ot-run otrun-loved-redfish-1417577 on loved-redfish: rc=78 after 6 s, ended 14:33:48, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/inst/submit_epyc7.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/inst --mem 16 --threads 2 --max-wait 21600  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing i
- 2026-12-24 06:33 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptE/glue/vis_review/place-gp-1224-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launche
- 2026-12-24 06:33 PST DIED [private] ot-run otrun-renewed-glider-123089 on renewed-glider: rc=78 after 7 s, ended 14:33:58, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/inst/submit_epyc9.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/inst --mem 16 --threads 2 --max-wait 21600  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 06:34 PST DIED [private] ot-run otrun-civil-redfish-2485747 on civil-redfish: rc=78 after 4 s, ended 14:34:05, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/inst/submit_epyc10.out, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/inst --mem 16 --threads 2 --max-wait 21600 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 06:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 227 containers {'NO-PROGRESS': 2, 'NO-DATA': 49, 'YOUNG': 157, 'KEEP': 10, 'PROGRESS': 9}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 svc_hi_dsdv_svc_pvso_entry__t1_rs 3_3_place_gp [NO-PROGRESS: overflow best 0.2973 vs 0.2938 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (M; epyc9 1675373 s2close.queue [NO-PROGRESS
- 2026-12-24 06:35 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 14:35Z: MemAvailable 239 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 06:37 PST DIED [S81-WIDE-A4] ot-run otrun-outgoing-giraffe-649117 on outgoing-giraffe: rc=78 after 4 s, ended 14:37:18, log /srv/opentallas-scratch2/claude/S81-WIDE-A4/fsfix_leper2.log, cmd: --mem 64 --threads 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-WIDE-A4 -- sg ubuntu -c env PYTHONDONTWRITEBYTECO | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-24 06:37 PST DIED [HEAD-DRC-FIX] ot-run otrun-mighty-parakeet-2570636 on mighty-parakeet: rc=78 after 7 s, ended 14:37:35, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_ingest_eng/dtb/drc_truth.log, cmd: --hosts epyc13 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /tools/die_plan/drc_truth.py --odb /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path
- 2026-12-24 06:38 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-2061004-1798121848 on civil-redfish: rc=1 after 1256 s, ended 14:38:15, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindR/log4.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind_ | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opental
- 2026-12-24 06:38 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-418271-1798117089 on tolerant-swine: rc=1 after 6039 s, ended 06:38:42 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cl622_r6/i2/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cl622_r6/i2 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_ROUTE_BIND_BU | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NO
- 2026-12-24 06:38 PST DIED [W5SIDE] ot-run oth-ubuntu-3996059-1798122057 on renewed-glider: rc=1 after 1068 s, ended 14:38:41, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/w5side/t3r3/bind_j2t/bind.log, cmd: --mem 80 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/w5side/t3r3/bind_j2t -- sg ubuntu -c env PYTHONDON | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: Value
- 2026-12-24 06:40 PST DIED [private] ot-run oth-ubuntu-1154752-1798123246 on tolerant-swine: rc=127 after 9 s, ended 06:40:49, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_final_2fa6fa0a9c21_selftest/pin.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_final_2fa6fa0a9c21_selftest/pin --mem 16 --thr | class=SETUP cause=docker: Error response fro
- 2026-12-24 06:43 PST DIED [SIGN-S81-1222] ot-run otrun-outgoing-giraffe-801668 on outgoing-giraffe: rc=78 after 3 s, ended 14:43:11, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq/so7.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq --mem 84 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN-S | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-24 06:43 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1164915-1798123255 on tolerant-swine: rc=1 after 159 s, ended 06:43:30, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1081/run.log, cmd: --mem 24 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1081 -- env OT_AUTO_EXPORT=0 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN | 
- 2026-12-24 06:45 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3983666-1798122027 on renewed-glider: rc=1 after 1487 s, ended 14:45:08, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10sp4g/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10sp4g -- sg ubuntu -c env PYT | class=BIND-FAIL cause=EMIT OT_BIND_ONLY_TYPES: ['c1x_C__t10']
- 2026-12-24 06:46 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): chk check [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rul
- 2026-12-24 06:46 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1773587-1798123568 on loved-redfish: rc=3 after 38 s, ended 14:46:16, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_eng_rr_h1-fb5089a9f370/run.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_eng_rr_h1-fb5089a9f370 -- env OT_DRC_TRUTH_LOAD | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-24 06:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl92142dac 4_1_cts [CTS] epyc8: CTS stage 2.0 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl92142dac_1224094531/gen/slw_su_c__cl92142dac/smell_review/4_1_cts-1224-0646
- 2026-12-24 06:46 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2768690-1798123458 on civil-redfish: rc=1 after 166 s, ended 14:46:57, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq/so7.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq --mem 84 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN- | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so7/short_sca
- 2026-12-24 06:47 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst5_ftfix_gen3/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1224-0645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-24 06:48 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2868444-1798123690 on civil-redfish: rc=2 after 14 s, ended 14:48:12, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_b2t1/bind.log, cmd: --mem 60 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_b2t1 -- sg ubuntu -c env PYTHONDO | class=SETUP cause=usage: bind.py bind [-h] --out OUT [-
- 2026-12-24 06:48 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1186636-1798123631 on ubuntu: rc=127 after 69 s, ended 06:48:02, log none, cmd: --mem 12 --threads 2 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2_rs -- docker run --rm -e | class=SETUP cause=command could not start (rc 127)
- 2026-12-24 06:48 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-938040-1798122994 on tolerant-swine: rc=1 after 740 s, ended 06:48:49, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order/r1/v/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order --mem 32 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_tr
- 2026-12-24 06:51 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1238476-1798123330 on tolerant-swine: rc=1 after 549 s, ended 06:51:14, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1574_e_s26/run.log, cmd: --mem 84 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1574_e_s26 -- env OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT 
- 2026-12-24 06:51 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2595527-1798123107 on mighty-parakeet: rc=1 after 813 s, ended 14:51:55, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_ingest_eng/dtb/drc_truth.log, cmd: --hosts epyc13 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/opentallas-scratch3/claude/rt-data/08130f8b9366/tools/die_pl | class=DESIGN-FAIL cause=DRC_TRUTH markers 625 class_
- 2026-12-24 06:52 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1173395-1798123261 on tolerant-swine: rc=1 after 682 s, ended 06:52:17, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc/r1/v/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc --mem 32 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.l
- 2026-12-24 06:52 PST FLEET-FIX [FLEET-FIX -> COORD] 14:52Z epyc9 scratch2 free 641.3 GB (+29.6 GB/h since watch start); epyc8 scratch2 free 593 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 06:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 06:52 PST: 230 running jobs, PROGRESSING 210, PLATEAU 0, SLOW 13, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-24 06:52 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1204352-1798123291 on tolerant-swine: rc=1 after 688 s, ended 06:52:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w632_e_s11/run.log, cmd: --mem 84 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w632_e_s11 -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT R
- 2026-12-24 06:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current b3488cea4b35 != hub 837e4a5d3dc1. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 06:53 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 14:53Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 06:54 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1346): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1
- 2026-12-24 06:56 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1888872-1798124078 on tolerant-swine: rc=1 after 92 s, ended 06:56:06, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_2/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_2 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT 
- 2026-12-24 06:56 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1918727-1798124114 on tolerant-swine: rc=1 after 66 s, ended 06:56:15, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w259_s_s6/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w259_s_s6 -- env OT_AUTO_EXPORT=0 py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN
- 2026-12-24 06:56 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1896588-1798124089 on tolerant-swine: rc=1 after 92 s, ended 06:56:18, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_3/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_3 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT 
- 2026-12-24 06:56 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1904991-1798124101 on tolerant-swine: rc=1 after 92 s, ended 06:56:29, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w537_s_s10_1/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w537_s_s10_1 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT 
- 2026-12-24 06:56 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1927426-1798124124 on tolerant-swine: rc=1 after 93 s, ended 06:56:52, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_1/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_1 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT 
- 2026-12-24 06:57 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1311964-1798124150 on tolerant-swine: rc=3 after 69 s, ended 06:56:20, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-REBUILD/s81_head_hd_lep0N_1224052031/chain_a1.live.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/p | class=RES
- 2026-12-24 06:57 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1937009-1798124135 on tolerant-swine: rc=1 after 92 s, ended 06:57:02, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w537_s_s10/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w537_s_s10 -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RU
- 2026-12-24 06:57 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1946125-1798124145 on tolerant-swine: rc=1 after 95 s, ended 06:57:16, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10 -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RU
- 2026-12-24 06:57 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1849200-1798123738 on loved-redfish: rc=3 after 524 s, ended 14:57:32, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_eng_rr_h1-fb5089a9f370/run.log, cmd: --mem 65 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_eng_rr_h1-fb5089a9f370 -- env OT_DRC_TRUTH_LOAD | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-24 06:58 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3072012-1798124158 on mighty-parakeet: rc=1 after 129 s, ended 14:58:00, log none, cmd: --hosts epyc13 --mem 8 --threads 2 -- docker run --rm --network none --user 1000:1000 -v /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr | class=NO-LOG cause=rc 1 after 129 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./.local

