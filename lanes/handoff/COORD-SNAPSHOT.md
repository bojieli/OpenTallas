# COORD snapshot 2026-12-23 15:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 94f87d1af061

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- SIGN-QC-REST agent ? last post 2026-12-23 15:29 DIED
- M11-SVC-HI agent ? last post 2026-12-23 15:26 DIED
- hub-coord agent ? last post 2026-12-23 15:25 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 15:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 15:25 NEEDS-ACTION
- SIGN-S81-1222 agent ? last post 2026-12-23 15:24 DIED
- SIGN-HEAD agent ? last post 2026-12-23 15:22 DIED
- FLEET-FIX agent ? last post 2026-12-23 15:18 FLEET-FIX
- SMELL-WATCH agent ? last post 2026-12-23 15:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-23 15:17 HOURLY
- private agent ? last post 2026-12-23 15:17 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 15:14 RESULT
- QC-MARKS-SLE agent ? last post 2026-12-23 15:13 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 15:07 STATE
- DIE-HEAD-PIPE agent ? last post 2026-12-23 15:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 15:07 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 14:59 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-23 14:58 NEEDS-ACTION
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 14:55 STATUS
- HEAD-DRC-FIX agent ? last post 2026-12-23 14:55 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-23 14:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 14:52 STATE
- qwen_compute agent ? last post 2026-12-23 14:52 KIT-WAVE
- S81-DSDV-DEAD agent ? last post 2026-12-23 14:35 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 14:32 ALERT
- QC-IDLE-5 agent ? last post 2026-12-23 14:31 DIED
- QC-REBUILD-3 agent ? last post 2026-12-23 14:24 DIED
- QC-REBUILD agent ? last post 2026-12-23 14:23 DIED
- DIE-HEAD agent ? last post 2026-12-23 14:23 DIED
- DIE-QC2 agent ? last post 2026-12-23 14:16 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 14:12 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 13:51 DIED
- hub-git-sync agent ? last post 2026-12-23 13:49 FLEET
- S81-OUTLINE-FIT agent ? last post 2026-12-23 13:46 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 13:40 DIED
- PHY-BRIDGE agent ? last post 2026-12-23 13:29 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 13:20 DIED
- KIT-WAVE agent ? last post 2026-12-23 13:09 WAIT-STATE
- SIGN-QC-QFD agent ? last post 2026-12-23 12:37 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 15:30 PST)
count_hourly (row 2026-12-23 15:15): signed any plan 647 | current plan 494 | deferred re-sign 29 (head 2, kv 3, qc 17, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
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
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (305.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (305.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (305.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (305.6h) · owner QC-FW
- [ ] STALE.KV 71 (cores 3, types 68) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1071.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (305.6h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (305.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (305.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (304.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (275.7h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (165.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3207 commits / missing none
- TOOLS-LAG qwen_kvsys 3751 commits / missing none
- TOOLS-LAG s81 3751 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 15:05 | tolera L98.70/112 units0 free260G | loved- L151.64/96 units26 free73G | outgoi L137.22/96 units29 free136G | renewe L94.17/96 units39 free138G | civil- L100.41/96 units28 free424G | mighty L83.78/96 units31 free58G | exact- L107.61/96 units39 free674G | helped L60.81/112 units15 free71G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  427G   18G  97% /
    15:30:26 up 60 days, 11:10, 282 users,  load average: 83.30, 84.47, 87.87

## ot-run status
    ot-run status: localhost admits 131 GB (avail 383, reserve 0, fresh 0, peak 239.5) load 83/112 waiters 1:49 GB oldest 0.0 h run 28 threads 863/112 root 97% scra
    epyc7 admits 163 GB (avail 326, reserve 0, fresh 0, peak 113.2) load 132/96 waiters 9:638 GB oldest 6.4 h run 31 threads 475/96 root 70% scratch 228 GB
    epyc8 admits 77 GB (avail 192, reserve 0, fresh 0, peak 160.8) load 114/96 waiters 2:128 GB oldest 0.1 h run 30 threads 693/96 root 72% scratch 210 GB
    epyc9 admits 139 GB (avail 288, reserve 0, fresh 0, peak 275.6) load 133/96 waiters 9:561 GB oldest 0.1 h run 46 threads 754/96 root 55% scratch 280 GB
    epyc10 admits 53 GB (avail 236, reserve 0, fresh 0, peak 211.9) load 96/96 waiters 13:958 GB oldest 6.7 h run 27 threads 503/96 root 69% scratch 402 GB
    epyc13 admits 491 GB (avail 604, reserve 0, fresh 0, peak 355.8) load 59/96 run 21 threads 845/96 root 60% scratch 50 GB DRAINING (50 of 90 GB, new job dirs ref
    epyc14 admits 102 GB (avail 231, reserve 0, fresh 0, peak 348.2) load 104/96 waiters 12:870 GB oldest 0.2 h run 36 threads 425/96 root 60% scratch 619 GB
    intel3 admits 534 GB (avail 668, reserve 0, fresh 0, peak 174.5) load 49/112 run 12 threads 401/112 root 70% scratch 120 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 424 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 15:27 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 301 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 301 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 191 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v2__cl69f5e854: 15:20 --disk 6 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 128 min QC-SLW-PROOF /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cla2: 13:43 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 105 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/hhK: 14:15 --disk 20 GB (default); no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 105 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v3: 13:55 --disk 1 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 101 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB7_1223/gen/kv3_pv_v1n: 14:50 --disk 25 GB; no refusal on t
    ot-run status: BLOCKED 91 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/so/fe1: 14:30 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-h
    ot-run status: BLOCKED 87 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fe1cb_so14: 15:26 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 87 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cbn_so14: 14:23 --disk 20 GB (default); no refusal on the ot-run side: the
    ot-run status: BLOCKED 87 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so14: 15:25 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 73 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fwtrim_so14: 15:25 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 72 min QC-DRC-CLASS /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3: 15:30 --disk 20 GB; no refusal on the ot-run side: the
    ot-run status: BLOCKED 65 min QC-SLW-PROOF /srv/opentallas-scratch3/claude/QC-SLW-PROOF/l0: 14:36 --disk 20 GB (default); no refusal on the ot-run side: the hos
    ot-run status: BLOCKED 60 min QC-SLW-PROOF /srv/opentallas-scratch2/claude/QC-SLW-PROOF/l0: 15:00 --disk 20 GB (default); no refusal on the ot-run side: the hos
    ot-run status: BLOCKED 50 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so10: 15:22 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 21 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_m_1c4c884634: 15:30 --disk 20 GB (default); no refusal on the ot-run side: th

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 15:30:29 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 15:30:29 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-23 15:30:29 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 15:30:30 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-23 15:30:30 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc7 -> epyc8 (most free memory)
    2026-12-23 15:30:31 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4666 (every 3, rt tools:b1b2e4): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 14:31 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (991): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 14:32 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: s81dsdvlive-iqcont2 GRT on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/iq_end13/gen/dsdv_slice_iq_C__t1/vis_review/grt-1223-1430PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: se
- 2026-12-23 14:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4934 min, rt/current b46f56bfcfd8: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 14:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 14:35 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1161492-1798024199 on loved-redfish: rc=21 after 41141 s, ended 22:35:24 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5/g | class=CANCEL cause=OT-RUN-EVIDENCE ./dsdv_slic
- 2026-12-23 14:37 PST FLEET-FIX [FLEET-FIX -> COORD] 22:37Z epyc9 scratch2 free 84.9 GB (+11.8 GB/h since watch start); epyc8 scratch2 free 157 GB; epyc9 root 206 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 14:38 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-567887-1798059796 on tolerant-swine: rc=1 after 5738 s, ended 14:38:48, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g38b_ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g38b_ctl --mem 84 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -52.38 ps < 0 | evidence=./ou
- 2026-12-23 14:42 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 22:42Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 14:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 22:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:279GB/oomkill+0/earlyoom+0 epyc10:229GB/oomkill+2/earlyoom+0 epyc13:214GB/oomkill+0/earlyoom+0 epyc14:237GB/oomkill+0/earlyoom+0 intel3:487GB/oomkill+0/earlyoom+0 epyc7:155GB/oomkill+2/earlyoom+0
- 2026-12-23 14:45 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit 5_2_route [SILENT] intel2: log silent 1.0 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k5/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets
- 2026-12-23 14:47 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v8 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit8/v8/gen/kv3_hgi_v8/vis_review/place-gp-1223-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no
- 2026-12-23 14:52 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): phy_serdes FAIL FLOW (INPUT-MISSING: an input is on no host; no retry until the inputs change @stack13_postgen: INPUT-MISSING /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwe) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/phy_serd
- 2026-12-23 14:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current a895f67921ae != hub 9045270ca959. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 14:52 PST: 207 running jobs, PROGRESSING 193, PLATEAU 1, SLOW 7, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 14:53 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4023594-1798066309 on renewed-glider: rc=1 after 1311 s, ended 22:53:16, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv0_eco9/eco/run_r1.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv0_eco9 --mem 90 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 pytho | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco/run_r1.log: ot-heavy
- 2026-12-23 14:54 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-3529742-1798066097 on outgoing-giraffe: rc=3 after 377 s, ended 22:54:29 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e/col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b.eco.log, cmd: --mem 60 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e/col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b -- bas | class=NO-PATTERN ca
- 2026-12-23 14:54 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 22:54Z: MemAvailable 237 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 14:55 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-617713-1798062852 on mighty-parakeet: rc=1 after 3656 s, ended 22:55:03 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pgx/spn_so/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pgx/spn_so --mem 110 --disk 4 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NO
- 2026-12-23 14:55 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 14:55 PST DIED [hub-coord] ot-run oth-ubuntu-3593877-1798066261 on tolerant-swine: rc=90 after 1530 s, ended 14:55:49, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-KRUN/slw_st_a_v1__clfc5867a6__pvf82a6c28_otrun.log, cmd: --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-KRUN/slw_st_a_v1__clfc5867a6__pvf82a6c28 -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=ot-r
- 2026-12-23 14:57 PST FLEET-FIX [FLEET-FIX -> COORD] 22:57Z epyc9 scratch2 free 97.0 GB (+13.6 GB/h since watch start); epyc8 scratch2 free 140 GB; epyc9 root 206 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 14:58 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS ab8a512e02 owner COORD qwen_compute/stack13_postgen/FLOW INPUT-MISSING: an input is on no host; no retry until the in: 2 item(s) failed and not answered: phy_ucie_kv, phy_serdes. Owner: post RESULT or ACK naming ab8a512e02 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-12-23 14:59 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2622244-1798066779 on mighty-parakeet: rc=1 after 6 s, ended 22:59:41, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt1_parents/dsdv_slice_c1x_C__t1/chk.ot.log, cmd: --hosts epyc13 --strict-host --priority die --mem 80 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt1_parents/d | class=SETUP cause=OT-RUN-EVIDENCE ./chk.ot.
- 2026-12-23 15:00 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_kv512d2c 3_5_place_dp [SILENT] epyc14: log silent 1.2 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512d2c/gen/dsdv_slice_kv512_C__t1/smell_review/3_5_place_dp-1223-1500PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-23 15:01 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 kit-class(es): deck deck_pin [SILENT] epyc10: log silent 2.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 15:03 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3426763-1798064671 on renewed-glider: rc=1 after 2314 s, ended 23:03:01, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t28/so_ctl2.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t28 --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so_
- 2026-12-23 15:03 PST DIED [private] ot-run oth-ubuntu-1112726-1798045037 on renewed-glider: rc=2 after 21961 s, ended 23:03:12, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q00__cld7bf7197/out/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q00__cld7bf7197/out --mem 48 --threads 8 -- env OT_AUTO_EX | class=TOOL-TRACEBACK cause=no cause line | evid
- 2026-12-23 15:03 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1000): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 15:04 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1592516-1798066973 on tolerant-swine: rc=2 after 92 s, ended 15:04:21, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/pgdom/pgdom_otrun.out, cmd: --mem 60 --threads 8 --hosts intel2 --disk 40 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/pgnew -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./wires2/wires2.log: [INFO 
- 2026-12-23 15:05 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-143048-1798067080 on renewed-glider: rc=4 after 69 s, ended 23:05:46, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv0_eco9/eco/run_r3.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv0_eco9 --mem 64 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 pytho | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco/run_r3.log: RESULT 4 REF
- 2026-12-23 15:06 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1548896-1798046510 on renewed-glider: rc=2 after 20684 s, ended 23:06:28 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a1/otrun_grt_a1.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a1 -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun
- 2026-12-23 15:07 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-257602-1798066657 on tolerant-swine: rc=1 after 577 s, ended 15:07:03, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h/grt1_otrun.out, cmd: --mem 34 --threads 16 --priority die --hosts epyc14 --disk 60 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h -- env PIPE_RT= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./chain/combo/grt.l
- 2026-12-23 15:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 15:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current a895f67921ae != hub 9045270ca959
- 2026-12-23 15:11 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2998906-1798063799 on tolerant-swine: rc=1 after 3691 s, ended 15:11:26, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2/dt.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2 --mem 40 --threads 8 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log:
- 2026-12-23 15:13 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1523824-1798064607 on civil-redfish: rc=1 after 2997 s, ended 23:13:19, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/cl9_trim/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/cl9_trim --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./v/drc_truth.log: DRC_T
- 2026-12-23 15:14 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_dsdv_slice_c1x_C__t6: FAILED: setup: step failed: incremental route failed (ins/route.log) (6459 setup ends, 15122 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -1703.95, "setup_ends_below_gate": 6459, "internal_hold_wns_ps": -334.09, "internal_hold_ends": 15122, "port_hold_ends_parent": 3
- 2026-12-23 15:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 23:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:348GB/oomkill+0/earlyoom+0 epyc10:272GB/oomkill+2/earlyoom+0 epyc13:475GB/oomkill+0/earlyoom+0 epyc14:256GB/oomkill+0/earlyoom+0 intel3:629GB/oomkill+0/earlyoom+0 epyc7:203GB/oomkill+2/earlyoom+0
- 2026-12-23 15:15 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-784141-1798063197 on mighty-parakeet: rc=143 after 4521 s, ended 23:15:13 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a2/otrun_rr.log, cmd: --mem 64 --threads 12 --disk 5 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a2 -- bash -c doc | class=CANCEL cause=SIGTERM (rc 143): cancelled or
- 2026-12-23 15:15 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 23:15Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 15:15 PST SMELL [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 kit-class(es): kv3_hgi_v8 5_2_route [DRT] epyc8: iteration-0 violations 339788 (> 300000); render render-skipped: MemAvailable 121 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes
- 2026-12-23 15:16 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t8 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8g/gen/dsdv_slice_c1x_C__t8/vis_review/place-gp-1223-1515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-23 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 15:17 PST DIED [SIGN-QC-SLE] ot-run otrun-renewed-glider-405020 on renewed-glider: rc=78 after 3 s, ended 23:17:09 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so9/wi/a.log, cmd: --mem 40 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so9 --max-wait 21600 -- /tmp/wi_suc.sh a /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr
- 2026-12-23 15:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_stm_v1 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_stm_v1__cle34a73c3_1223142954/gen/slw_stm_v1__cle34a73c3/vis_review/grt-1223-1515PST (floorplan.png, density.png, 
- 2026-12-23 15:17 PST DIED [private] ot-run oth-ubuntu-3656065-1798065151 on renewed-glider: rc=1 after 2698 s, ended 23:17:24, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q11__cl49ae4555/so4.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q11__cl49ae4555 --mem 84 --threads 16 -- env OT_NOMCAP=0 OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so4.log: - d
- 2026-12-23 15:18 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-412961-1798067844 on renewed-glider: rc=143 after 48 s, ended 23:18:08, log /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp/dummy/otrun_dummy.log, cmd: --mem 1 --threads 1 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp/dummy -- docker run --rm - | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun_dummy.log: Terminate
- 2026-12-23 15:18 PST FLEET-FIX [FLEET-FIX -> COORD] 23:18Z epyc9 scratch2 free 214.4 GB (+36.6 GB/h since watch start); epyc8 scratch2 free 216 GB; epyc9 root 202 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 15:19 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-447745-1798067947 on renewed-glider: rc=1 after 24 s, ended 23:19:27, log /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp/cut_a1.log, cmd: --mem 24 --threads 1 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp -- docker run --rm --memo | class=TOOL-TRACEBACK cause=Error: cut_dump.tcl, 3 invalid command name "doub
- 2026-12-23 15:19 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3081735-1798067984 on civil-redfish: rc=125 after 6 s, ended 23:19:47, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hepc_sram/run_epyc10/job.log, cmd: --threads 2 --disk 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hepc_sram/run_epyc10 --mem 24 -- docker run --rm -u 1000 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./job.log: Run 'docker run -
- 2026-12-23 15:22 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3261671-1798067931 on loved-redfish: rc=125 after 230 s, ended 23:22:36, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hepc_sram/run_epyc7/job.log, cmd: --threads 2 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hepc_sram/run_epyc7 --mem 24 -- docker run --rm -u 1000:1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./job.log: Run 'docker run 
- 2026-12-23 15:24 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3688058-1798060473 on mighty-parakeet: rc=1 after 7770 s, ended 23:23:58, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fwv2_trim13/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fwv2_trim13 --mem 110 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qw | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evi
- 2026-12-23 15:24 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1572470-1798064699 on civil-redfish: rc=1 after 3571 s, ended 23:24:23, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t30__cl1653104c/so_ctl2.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/slice_station__t30__cl1653104c --mem 48 --threads 8 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=- drc: NOT RUN | evi
- 2026-12-23 15:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69 signed but not counted for 28.0 h: missing gate merged-GDS DRC (retired record sle_st_a_v1__cl989804f6__cl18eece69: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 15:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h10_r0_p4__t1__pvc9270d09 signed but not counted for 2.4 h: missing gate merged-GDS DRC (retired record col_h10_r0_p4__t1__pvc9270d09: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 15:25 PST DIED [hub-coord] ot-run oth-ubuntu-579162-1798068278 on tolerant-swine: rc=90 after 30 s, ended 15:25:04, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-KRUN/sle_sc_v1__cl115da35f_otrun2.log, cmd: --mem 25 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-KRUN/sle_sc_v1__cl115da35f -- bash /srv/opentallas-scratch2/claude/QC-KRUN/s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so
- 2026-12-23 15:25 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-601563-1798068342 on renewed-glider: rc=126 after 8 s, ended 23:25:45 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so9/wi/b.log, cmd: --mem 40 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so9 --max-wait 21600 -- /tmp/wi_suc2.sh b /srv/open | class=SETUP cause=OT-RUN-EVIDENCE ./wi/b.log: /usr/local/lib/ot-
- 2026-12-23 15:25 PST DIED [hub-coord] ot-run oth-ubuntu-2020074-1798065563 on tolerant-swine: rc=1 after 4020 s, ended 15:25:53, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/hlogs/sle_fw_v3_drc_new.log, cmd: --threads 1 --disk 20 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3 --mem 64 --threads 8 -- env OT_LANE | class=DESIGN-FAIL cause=DRC_TRUTH markers 789 class_a 599 
- 2026-12-23 15:26 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-205352-1798052010 on mighty-parakeet: rc=143 after 16391 s, ended 23:26:37 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a/otrun_rr.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5a -- bash -c docker run --rm  | class=CANCEL cause=SIGTERM (rc 143): cancelled or un
- 2026-12-23 15:29 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2998054-1798063798 on tolerant-swine: rc=1 after 4778 s, ended 15:29:33 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2 --mem 84 --threads 16 -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENC

