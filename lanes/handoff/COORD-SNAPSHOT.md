# COORD snapshot 2026-12-24 03:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5abe1e8ea838

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- QC-REBUILD agent ? last post 2026-12-24 03:13 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 03:13 DIED
- private agent ? last post 2026-12-24 03:12 DIED
- FLEET-FIX agent ? last post 2026-12-24 03:11 KEEP-SWEEP
- S81-OUTLINE-FIT agent ? last post 2026-12-24 03:11 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 03:09 STATUS
- CLOSURE-SVC-LO agent ? last post 2026-12-24 03:09 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 03:09 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 03:09 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 03:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 03:07 STATE
- M11-SVC-HI agent ? last post 2026-12-24 03:07 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 03:07 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-24 03:03 ALERT
- SMELL-WATCH agent ? last post 2026-12-24 03:01 RENDER
- S81-WIDE-A4 agent ? last post 2026-12-24 03:01 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 03:00 ALERT
- SIGN-QC-SLW agent ? last post 2026-12-24 02:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 02:52 STATE
- SIGN-QC-SLE agent ? last post 2026-12-24 02:50 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 02:48 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 02:41 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 02:35 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 02:35 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 02:30 NOTICE
- S81-COL-STAGE2 agent ? last post 2026-12-24 02:26 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 02:26 ALERT
- QC-RESET-PINS agent ? last post 2026-12-24 02:26 DIED
- SIGN-HEAD agent ? last post 2026-12-24 02:22 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-24 02:21 DIED
- KV-WIDE agent ? last post 2026-12-24 02:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 02:17 HOURLY
- HEAD-REBUILD agent ? last post 2026-12-24 02:15 DIED
- WS-DISK agent ? last post 2026-12-24 02:12 FLEET-FIX
- hub-git-sync agent ? last post 2026-12-24 01:58 FLEET
- QC-IDLE-5 agent ? last post 2026-12-24 01:48 DIED
- SIGN-KV2 agent ? last post 2026-12-24 01:46 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 01:26 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 01:21 DIED
- KIT-WAVE agent ? last post 2026-12-24 01:18 WAIT-STATE
- VIEW-CANARY agent ? last post 2026-12-24 01:17 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 01:11 DIED
- DIE-QC2 agent ? last post 2026-12-24 01:06 DIED
- PIN-GAP agent ? last post 2026-12-24 00:54 DIED
- SIGN-S81 agent ? last post 2026-12-24 00:35 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 00:29 DIED
- TRUTH-RECHECK agent ? last post 2026-12-24 00:21 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 03:15 PST)
count_hourly (row 2026-12-24 02:53): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 19 (cbn_q00__cldbcda913, +18) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 73 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (317.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.4h) · owner QC-FW
- [ ] STALE.KV 70 (cores 3, types 67) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1082.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (316h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (287.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (248.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3388 commits / missing none
- TOOLS-LAG qwen_kvsys 3932 commits / missing none
- TOOLS-LAG s81 3932 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 03:05 | tolera L110.07/112 units0 free201G | loved- L94.08/96 units25 free56G | outgoi L68.39/96 units27 free283G | renewe L82.85/96 units39 free354G | civil- L110.42/96 units26 free163G | mighty L108.26/96 units24 free223G | exact- L94.92/96 units33 free629G | helped L108.87/112 units20 free50G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    03:15:23 up 60 days, 22:55, 229 users,  load average: 108.44, 110.70, 107.86

## ot-run status
    ot-run status: localhost admits 224 GB (avail 392, reserve 0, fresh 0, peak 184.1) load 108/112 run 22 threads 838/112 root 98% scratch 202 GB ONLY --dir on scr
    epyc7 REFUSED (scratch disk /srv/opentallas-scratch has 44 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc8 admits 320 GB (avail 567, reserve 0, fresh 0, peak 259.5) load 76/96 run 30 threads 327/96 root 72% scratch 267 GB
    epyc9 admits 215 GB (avail 405, reserve 0, fresh 0, peak 279.2) load 62/96 run 35 threads 512/96 root 66% scratch 372 GB
    epyc10 admits 60 GB (avail 167, reserve 0, fresh 0, peak 242.6) load 112/96 waiters 5:215 GB oldest 0.4 h run 29 threads 373/96 root 68% scratch 164 GB
    epyc13 admits 96 GB (avail 369, reserve 0, fresh 96, peak 129.3) load 113/96 run 23 threads 286/96 root 60% scratch 226 GB
    epyc14 admits 262 GB (avail 478, reserve 0, fresh 0, peak 80) load 99/96 waiters 2:129 GB oldest 0.0 h run 30 threads 408/96 root 60% scratch 600 GB
    intel3 admits 58 GB (avail 164, reserve 0, fresh 0, peak 135.9) load 101/112 run 19 threads 575/112 root 69% scratch 81 GB DRAINING (81 of 90 GB, new job dirs r
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 03:10:39 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3932 commits / missing none
    2026-12-24 03:10:39 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 4 commits / missing none
    2026-12-24 03:10:39 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3388 commits / missing none
    2026-12-24 03:12:19 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 97.4s (after 25 launch(es))
    2026-12-24 03:12:20 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 03:12:36 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 317.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 317.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 02:33 PST RENDER [SMELL-WATCH -> QC-MARKS-SLW; cc COORD] 1 checkpoint render(s) started: slw_hc2 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-MARKS-SLW/inst_w5b/gen/slw_hc2__cla3497502__cl16607c7a/vis_review/place-gp-1224-0230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:
- 2026-12-24 02:33 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_fe_v2 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/sle_fe_v2_1224065057/gen/sle_fe_v2/vis_review/place-gp-1224-0230PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-24 02:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 159 containers {'NO-PROGRESS': 1, 'YOUNG': 102, 'NO-DATA': 42, 'KEEP': 6, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 svc_hi_dsdv_svc_pvso_entry__t1_rs 3_3_place_gp [NO-PROGRESS: overflow best 0.3065 vs 0.2938 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (M
- 2026-12-24 02:30 PST NOTICE [NOPROG-WATCHDOG -> M11-SVC-HI] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t1_rs_gen3/gen (epyc14 oth-ubuntu-113760-1798081991 3_3_place_gp, job 7.3 h): overflow best 0.3065 vs 0.2938 before window: < 2 % in 6 h; overflow best 0.2938 last 0.3349 rows 1313 | before-window best 0.2938, window best 0.3065. Not cancelled (lane-own kit, COORD 11-22): ca
- 2026-12-24 02:35 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-339178-1798108470 on civil-redfish: rc=143 after 78 s, ended 10:35:23, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/logs_fix12.log, cmd: --plan-job bind --mem 100 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=
- 2026-12-24 02:35 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-2785230-1798103631 on tolerant-swine: rc=137 after 4921 s, ended 02:35:49, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/m8free/run.log, cmd: --mem 60 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/m8free --hosts intel2 -- docker run --rm --name dhp_m8free --n | class=OOM cause=OT-RUN-EVIDENCE ./run2.log: ot-run: localhost ad
- 2026-12-24 02:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 423847ade573 != hub 5f42b0636031. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 02:39 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-33415-1798107819 on civil-redfish: rc=2 after 943 s, ended 10:39:14, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/trial10/arm_trial_t7_wide/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/trial10/arm_trial_t7_wide -- sg ubuntu -c  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bin
- 2026-12-24 02:39 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1284): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1798080683 oth-ubuntu-1031672-1798105295 oth-ubuntu-103406
- 2026-12-24 02:39 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-3914784-1798108729 on renewed-glider: rc=1 after 55 s, ended 10:39:41, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w/bindjob.out, cmd: --mem 64 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/clau | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or dir
- 2026-12-24 02:41 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3350733-1798103470 on mighty-parakeet: rc=3 after 5403 s, ended 10:41:07 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t27/s2.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t27 --mem 100 --threads 16 -- env OT_AUTO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./kit
- 2026-12-24 02:41 PST DIED [private] ot-run oth-ubuntu-2873801-1798108894 on outgoing-giraffe: rc=1 after 26 s, ended 10:41:53, log /home/ubuntu/coord/autopilot/private_specs/SIGN-QC-QFD-OWN/qwen_compute_cbf_q00__cl870de686_1224103343/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbfrb/w --hosts epyc8 --priority die --crit --disk 2 -- ba | class=SETUP caus
- 2026-12-24 02:43 PST DIED [QC-REBUILD] ot-run oth-ubuntu-2881386-1798108909 on outgoing-giraffe: rc=3 after 38 s, ended 10:42:18 env=wave+6, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD/qwen_compute_sle_st_b_v1__pvc5a85fd4__pv38472fb8_1224072519/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/kit11_pv38b/gen/sle_st_b_v1__pvc5a85fd4__pv38472fb8 --stage /srv
- 2026-12-24 02:43 PST FLEET-FIX [FLEET-FIX -> COORD] 10:43Z epyc9 scratch2 free 321.1 GB (+17.5 GB/h since watch start); epyc8 scratch2 free 334 GB; epyc9 root 152 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 02:44 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 10:44Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 02:45 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): deck deck_pin [SILENT] epyc8: log silent 1.9 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 02:46 PST SMELL [SMELL-WATCH -> S81-COL-STAGE2; cc COORD] 1 kit-class(es): out landing [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 02:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1377690-1798105672 on outgoing-giraffe: rc=1 after 3546 s, ended 10:46:52, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2/bind.log, cmd: --mem 96 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2 -- sg ubuntu -c env | class=BIND-FAIL cause=EMIT 1/1 types (done, 1978 s) | e
- 2026-12-24 02:46 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_trial_t7Xc sdc_lint [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 02:47 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_hgi_v2__cl2862d491 check [SILENT] intel2: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 02:48 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-4054636-1798109218 on renewed-glider: rc=2 after 66 s, ended 10:48:00, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/bind.out, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind -- sg ubuntu -c env PYTHONDO | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_
- 2026-12-24 02:48 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 2 kit-class(es): slw_su_c__cl19bb38ef 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl19bb38ef_1224055400/gen/slw_su_c__cl19bb38ef/smell_review/4_1_cts-1224-0245
- 2026-12-24 02:48 PST RENDER [SMELL-WATCH -> SVC-LO-RTL-QC; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t2 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/ib2diag/svc_lo_dsdv_svc_rs__t2/vis_review/place-gp-1224-0245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNE
- 2026-12-24 02:49 PST SMELL [SMELL-WATCH -> QC-MARKS-SLW; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_hc2 PLACE-GP: WNS -1417.4 ps, TNS -162515, 151 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/QC-MARKS-SLW/inst_w5b/gen/slw_hc2__cla3497502__cl16607c7a/vis_review/place-gp-1224-0230PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 02:50 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3327961-1798104270 on tolerant-swine: rc=1 after 5137 s, ended 02:50:04, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank7_asbuilt_DO_NOT_COUNT/run_plan/submit.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank7_asbuilt_DO_NOT_COUNT/run_plan --mem 39 --threads 8 --max-wa | class=NO-PATTERN cause=ot-run: io
- 2026-12-24 02:51 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-440325-1798106452 on mighty-parakeet: rc=1 after 3066 s, ended 10:51:54, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/dt13/fw2/drc_truth.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/dt13/fw2 --mem 47 --threads 8 -- env OT_LANE=QC-DRC-CLASS py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_TRUT
- 2026-12-24 02:51 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4128300-1798099950 on civil-redfish: rc=4 after 10336 s, ended 10:51:02 env=wave+11, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD/qwen_compute_sle_fe_v2_1224065237/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cl | class=CANCEL caus
- 2026-12-24 02:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 02:52 PST: 159 running jobs, PROGRESSING 145, PLATEAU 0, SLOW 9, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 02:53 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3929176-1798108789 on renewed-glider: rc=1 after 814 s, ended 10:53:19, log /srv/opentallas-scratch2/claude/QC-REBUILD/cnt/cl086d85ba/drc_truth.log, cmd: --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cnt/cl086d85ba --mem 47 --threads 8 -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_TRU
- 2026-12-24 02:54 PST DIED [SIGN-QC-SLW] ot-run otrun-renewed-glider-18961 on renewed-glider: rc=78 after 3 s, ended 10:54:38, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/fw1g/so.log, cmd: --mem 80 --threads 8 --disk 10 --priority die --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/fw1g -- env OT_A | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-12-24 02:57 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1852644-1798102772 on tolerant-swine: rc=1 after 7099 s, ended 02:57:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/dc7g/so.log, cmd: --mem 45 --threads 8 --disk 10 --priority die --hosts localhost --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/dc7g -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: FAIL 5 | evidence=./s
- 2026-12-24 02:59 PST DIED [private] ot-run oth-ubuntu-3903463-1798107233 on civil-redfish: rc=1 after 2726 s, ended 10:59:07, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/otrun.log, cmd: --hosts epyc10 --priority die --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2 --mem 97 --threads 8 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: - setup_tt: 
- 2026-12-24 03:00 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 10082 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-24 03:00 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T00:29:00-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 03:00 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: 4117011 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7/cl141/gen/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1224-0300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-
- 2026-12-24 03:01 PST DIED [S81-WIDE-A4] ot-run oth-ubuntu-1714834-1798106365 on outgoing-giraffe: rc=1 after 3717 s, ended 11:01:10, log /srv/opentallas-scratch2/claude/S81-WIDE-A4/bind_t5w2/bind.log, cmd: --mem 80 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-WIDE-A4/bind_t5w2 -- sg ubuntu -c env PYTHONDONTW | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/24c4bd
- 2026-12-24 03:01 PST RENDER [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 checkpoint render(s) started: glue PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptD/glue/vis_review/place-gp-1224-0300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; la
- 2026-12-24 03:03 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5685 min, rt/current 1e172938da62: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 03:04 PST FLEET-FIX [FLEET-FIX -> COORD] 11:04Z epyc9 scratch2 free 350.9 GB (+19.0 GB/h since watch start); epyc8 scratch2 free 284 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 03:05 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2128088-1798110234 on renewed-glider: rc=3 after 114 s, ended 11:05:45, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_c3xrs1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_kvrs1.log: DONE; job log tail
- 2026-12-24 03:05 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2143957-1798110304 on renewed-glider: rc=3 after 50 s, ended 11:05:50, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t8R0.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=restack: ['restack inside the 2315.52 um outline needs 2
- 2026-12-24 03:05 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 11:05Z: MemAvailable 173 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 03:06 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3513970-1798110323 on outgoing-giraffe: rc=126 after 93 s, ended 11:06:52, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/restamp.log, cmd: --mem 12 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w -- bash /srv/opentallas-scratch2/claude | class=SETUP cause=OT-RUN-EVIDENCE ./restamp.log: /srv/ope
- 2026-12-24 03:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 03:07 PST DIED [M11-SVC-HI] ot-run otrun-loved-redfish-3245688 on loved-redfish: rc=78 after 133 s, ended 11:07:21, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst5att_h2s/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst5att_h2s -- sg u | class=RAIL-KILL cause=NOT-RUN no host qualifies (ep
- 2026-12-24 03:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 423847ade573 != hub 5f42b0636031
- 2026-12-24 03:08 PST DIED [private] ot-run oth-ubuntu-3980677-1798095263 on renewed-glider: rc=1 after 15253 s, ended 11:08:32, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_mdrc3/otrun2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_mdrc3 --mem 64 --threads 8 -- env OT_AUTO_EXPORT=0 OT_CORE_G | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./otrun2.log: {"ver
- 2026-12-24 03:08 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2186446-1798110497 on renewed-glider: rc=3 after 45 s, ended 11:08:55, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t8R1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=restack: ['restack inside the 2315.52 um outline needs 2
- 2026-12-24 03:09 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-3352018 on loved-redfish: rc=78 after 10 s, ended 11:09:27, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r4/run2.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r4 -- bash -c python3 -I /sr | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch d
- 2026-12-24 03:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 03:09 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3169504-1798109511 on outgoing-giraffe: rc=4 after 1076 s, ended 11:09:39, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2rs/bind.log, cmd: --mem 96 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2rs -- sg ubuntu -c e | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bi
- 2026-12-24 03:09 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3595532-1798110515 on outgoing-giraffe: rc=2 after 78 s, ended 11:09:47, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_out/bind.log, cmd: --mem 60 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_out -- sg ubuntu -c env PYTHONDONT | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: p
- 2026-12-24 03:09 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-627724-1798106919 on mighty-parakeet: rc=1 after 3667 s, ended 11:09:40, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/dt13/ctl/drc_truth.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/dt13/ctl --mem 47 --threads 8 -- env OT_LANE=QC-DRC-CLASS py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_TRUT
- 2026-12-24 03:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1283): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-
- 2026-12-24 03:11 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-3409661 on loved-redfish: rc=78 after 13 s, ended 11:11:20, log none, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r4 -- true | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-scratch has 46 GB free < floor 50 GB (the root 
- 2026-12-24 03:12 PST DIED [private] ot-run oth-ubuntu-1096001-1798110140 on civil-redfish: rc=1 after 614 s, ended 11:12:17, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/trial/otrun.log, cmd: --hosts epyc10 --priority die --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/trial --mem 50 --threads 4 -- bash /srv/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./otrun.log: [ERR
- 2026-12-24 03:13 PST DIED [RS-T6-ROWS] ot-run otrun-loved-redfish-3477288 on loved-redfish: rc=78 after 6 s, ended 11:13:34, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft/ot_o.log, cmd: --mem 30 --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft --hosts epyc7 --strict-host -- bash /srv/opentallas-scratch2/claude/RS-T6-ROWS/ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-
- 2026-12-24 03:13 PST DIED [RS-T6-ROWS] ot-run otrun-loved-redfish-3477290 on loved-redfish: rc=78 after 7 s, ended 11:13:35, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft/ot_p.log, cmd: --mem 30 --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft --hosts epyc7 --strict-host -- bash /srv/opentallas-scratch2/claude/RS-T6-ROWS/ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-
- 2026-12-24 03:13 PST DIED [RS-T6-ROWS] ot-run otrun-loved-redfish-3477285 on loved-redfish: rc=78 after 7 s, ended 11:13:35, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft/ot_n.log, cmd: --mem 30 --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft --hosts epyc7 --strict-host -- bash /srv/opentallas-scratch2/claude/RS-T6-ROWS/ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-
- 2026-12-24 03:13 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4159916-1798109527 on renewed-glider: rc=1 after 1299 s, ended 11:13:40, log /srv/opentallas-scratch2/claude/QC-REBUILD/cnt/cl086d85ba/so_golden.log, cmd: --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cnt/cl086d85ba --mem 60 --threads 8 -- env OT_LANE=QC-REBUILD  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_golden.log: - drc:

