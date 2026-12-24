# COORD snapshot 2026-12-23 16:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 368eb56414fe

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- private agent ? last post 2026-12-23 16:27 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 16:26 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 16:20 ALERT
- FLEET-FIX agent ? last post 2026-12-23 16:19 FLEET-FIX
- SMELL-WATCH agent ? last post 2026-12-23 16:18 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-23 16:17 HOURLY
- S81-COL-STAGE2 agent ? last post 2026-12-23 16:17 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 16:12 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 16:07 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 15:57 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-23 15:52 STATE
- M11-SVC-HI agent ? last post 2026-12-23 15:44 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 15:44 DIED
- SEAM-REVIEW agent ? last post 2026-12-23 15:44 DIED
- PIN-GAP agent ? last post 2026-12-23 15:43 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 15:42 ALERT
- QC-REBUILD-3 agent ? last post 2026-12-23 15:39 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 15:38 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-23 15:38 NEEDS-LANE
- QC-DRC-CLASS agent ? last post 2026-12-23 15:36 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 15:35 DIED
- PLATEAU-ACT agent ? last post 2026-12-23 15:34 PLATEAU-ACT
- TRUTH-RECHECK agent ? last post 2026-12-23 15:32 DIED
- hub-coord agent ? last post 2026-12-23 15:25 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 15:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 15:25 NEEDS-ACTION
- SIGN-S81-1222 agent ? last post 2026-12-23 15:24 DIED
- SIGN-HEAD agent ? last post 2026-12-23 15:22 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 15:14 RESULT
- QC-MARKS-SLE agent ? last post 2026-12-23 15:13 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 15:07 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 14:59 DIED
- qwen_compute agent ? last post 2026-12-23 14:52 KIT-WAVE
- S81-DSDV-DEAD agent ? last post 2026-12-23 14:35 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 14:31 DIED
- QC-REBUILD agent ? last post 2026-12-23 14:23 DIED
- DIE-HEAD agent ? last post 2026-12-23 14:23 DIED
- DIE-QC2 agent ? last post 2026-12-23 14:16 DIED
- hub-git-sync agent ? last post 2026-12-23 13:49 FLEET
- S81-OUTLINE-FIT agent ? last post 2026-12-23 13:46 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 16:30 PST)
count_hourly (row 2026-12-23 16:05): signed any plan 647 | current plan 494 | deferred re-sign 29 (head 2, kv 3, qc 17, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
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
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (306.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (306.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (306.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (306.6h) · owner QC-FW
- [ ] STALE.KV 70 (cores 3, types 67) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1072.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (306.6h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (306.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (306.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (305.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (276.7h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (166.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3215 commits / missing none
- TOOLS-LAG qwen_kvsys 3759 commits / missing none
- TOOLS-LAG s81 3759 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 16:05 | tolera L80.20/112 units0 free226G | loved- L188.32/96 units32 free193G | outgoi L87.12/96 units23 free203G | renewe L92.02/96 units51 free245G | civil- L90.83/96 units26 free509G | mighty L23.91/96 units10 free63G | exact- L106.33/96 units36 free559G | helped L45.33/112 units12 free150G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  432G   13G  98% /
    16:30:22 up 60 days, 12:10, 222 users,  load average: 77.95, 77.47, 80.60

## ot-run status
    ot-run status: localhost admits 348 GB (avail 512, reserve 0, fresh 0, peak 93.5) load 78/112 run 19 threads 755/112 root 98% scratch 220 GB ONLY --dir on scrat
    epyc7 admits 174 GB (avail 342, reserve 0, fresh 0, peak 242.2) load 140/96 run 32 threads 521/96 root 73% scratch 172 GB
    epyc8 admits 246 GB (avail 453, reserve 0, fresh 0, peak 9.6) load 53/96 run 19 threads 637/96 root 72% scratch 198 GB
    epyc9 admits 123 GB (avail 264, reserve 0, fresh 0, peak 128.6) load 67/96 run 44 threads 885/96 root 60% scratch 239 GB
    epyc10 admits 22 GB (avail 188, reserve 0, fresh 0, peak 77.4) load 105/96 waiters 10:624 GB oldest 7.7 h run 25 threads 518/96 root 67% scratch 549 GB
    epyc13 admits 681 GB (avail 780, reserve 0, fresh 0, peak 0) load 15/96 run 8 threads 168/96 root 60% scratch 56 GB DRAINING (56 of 90 GB, new job dirs refused)
    epyc14 admits 77 GB (avail 192, reserve 0, fresh 0, peak 251.4) load 105/96 waiters 4:406 GB oldest 0.2 h run 34 threads 379/96 root 60% scratch 546 GB
    intel3 admits 619 GB (avail 729, reserve 0, fresh 0, peak 114.5) load 41/112 run 11 threads 393/112 root 66% scratch 147 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 483 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 15:37 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 188 min QC-SLW-PROOF /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cla2: 13:43 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 165 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/hhK: 14:15 --disk 20 GB (default); no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 165 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v3: 13:55 --disk 1 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 161 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB7_1223/gen/kv3_pv_v1n: 14:50 --disk 25 GB; no refusal on t
    ot-run status: BLOCKED 151 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/so/fe1: 14:30 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-
    ot-run status: BLOCKED 147 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fe1cb_so14: 16:27 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 147 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cbn_so14: 14:23 --disk 20 GB (default); no refusal on the ot-run side: th
    ot-run status: BLOCKED 132 min QC-DRC-CLASS /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3: 16:21 --disk 20 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 125 min QC-SLW-PROOF /srv/opentallas-scratch3/claude/QC-SLW-PROOF/l0: 14:36 --disk 20 GB (default); no refusal on the ot-run side: the ho
    ot-run status: BLOCKED 120 min QC-SLW-PROOF /srv/opentallas-scratch2/claude/QC-SLW-PROOF/l0: 15:00 --disk 20 GB (default); no refusal on the ot-run side: the ho
    ot-run status: BLOCKED 110 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so10: 16:23 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 66 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_c79_r2: 16:25 --disk 20 GB (default); no refusal on the ot-run side: the host
    ot-run status: BLOCKED 55 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/coll_ftc: 16:26 --disk 20 GB; no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 55 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v2__cl69f5e854: 16:26 --disk 20 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 44 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_m_f41b0d20be: 16:28 --disk 20 GB (default); no refusal on the ot-run side: th

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 16:29:11 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 16:29:11 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc10 -> epyc7 (most free memory)
    2026-12-23 16:29:36 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3759 commits / missing none
    2026-12-23 16:29:36 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3759 commits / missing none
    2026-12-23 16:29:36 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-23 16:29:36 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3215 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 15:33 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-770601-1798068826 on renewed-glider: rc=1 after 9 s, ended 23:33:50, log /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp/cut_rs_t5.log, cmd: --mem 24 --threads 1 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp -- docker run --rm --memo | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cut_rs_t5.log: [ERROR ORD-005
- 2026-12-23 15:34 PST PLATEAU-ACT [PLATEAU-ACT -> HEAD-WEST, COORD; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): hd_lep0N epyc7 oth-ubuntu-618458-1798016826: DRT flat but low (6 violations, best fell 0.0 % (< 5 %) over the last 12 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO waiter.
- 2026-12-23 15:34 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-213825-1798068378 on outgoing-giraffe: rc=1 after 504 s, ended 23:34:35, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep3/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep3 --mem 48 --threads 8 -- env OT_LANE=QC-DRC-CLASS python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/dr
- 2026-12-23 15:34 PST DIED [SEAM-REVIEW] ot-run otrun-tolerant-swine-3350233 on tolerant-swine: rc=78 after 3 s, ended 15:34:25, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 14 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input geom_win.py (u
- 2026-12-23 15:34 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1017): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 15:35 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-110597-1798061902 on mighty-parakeet: rc=2 after 7030 s, ended 23:35:26 env=wave+0, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/run_armL1e.log, cmd: --mem 18 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/kit -- bash /srv/opentallas-scratc | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./cbf_q00_s2/run_grt
- 2026-12-23 15:36 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 15:36 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-3464695-1798068979 on tolerant-swine: rc=139 after 8 s, ended 15:36:24, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 14 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./geom622/geomwin.log: O
- 2026-12-23 15:36 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-218929-1798068392 on outgoing-giraffe: rc=1 after 615 s, ended 23:36:40, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep4/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep4 --mem 48 --threads 8 -- env OT_LANE=QC-DRC-CLASS python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/dr
- 2026-12-23 15:36 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-832994-1798069013 on renewed-glider: rc=12 after 12 s, ended 23:36:59 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW/W65P1/run_W65P1.log, cmd: --mem 18 --threads 16 --disk 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW/W65P1/kit -- bash /srv/opentall | class=NO-PATTERN cause=RESYNTH-GUARD: make goa
- 2026-12-23 15:38 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS ab8a512e02 qwen_compute/stack13_postgen/FLOW INPUT-MISSING: an input is on no host; no retry until the in: 2 item(s), no RESULT/ACK from COORD in 39 min: phy_ucie_kv, phy_serdes. COORD: start or assign a lane for this class; this relay does not repeat (class ab8a512e02).
- 2026-12-23 15:38 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3402518-1798068915 on tolerant-swine: rc=1 after 181 s, ended 15:38:09, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_b/grt1_otrun.out, cmd: --mem 120 --threads 16 --priority die --hosts localhost --disk 80 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_b -- env PI | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./chain/combo/grt.lo
- 2026-12-23 15:38 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-852118-1798069050 on renewed-glider: rc=12 after 49 s, ended 23:38:16 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W69P1/run_W69P1.log, cmd: --mem 18 --threads 16 --disk 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W69P1/kit -- bash /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./cbf
- 2026-12-23 15:38 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-852164-1798069050 on renewed-glider: rc=12 after 50 s, ended 23:38:17 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W86P2/run_W86P2.log, cmd: --mem 18 --threads 16 --disk 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W86P2/kit -- bash /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./cbf
- 2026-12-23 15:38 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-3612492-1798069126 on tolerant-swine: rc=139 after 7 s, ended 15:38:50, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 14 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./geom622/geomwin2.log: 
- 2026-12-23 15:39 PST FLEET-FIX [FLEET-FIX -> COORD] 23:39Z epyc9 scratch2 free 347.1 GB (+59.5 GB/h since watch start); epyc8 scratch2 free 208 GB; epyc9 root 200 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 15:39 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-852140-1798069050 on renewed-glider: rc=12 after 112 s, ended 23:39:19 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W69P2/run_W69P2.log, cmd: --mem 18 --threads 16 --disk 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W69P2/kit -- bash /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./cb
- 2026-12-23 15:39 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-852186-1798069051 on renewed-glider: rc=12 after 114 s, ended 23:39:21 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W43P2/run_W43P2.log, cmd: --mem 18 --threads 16 --disk 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W43P2/kit -- bash /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./cb
- 2026-12-23 15:40 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-3723524-1798069220 on tolerant-swine: rc=139 after 7 s, ended 15:40:24, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 14 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./geom622/geomwin3.log: 
- 2026-12-23 15:41 PST DIED [private] ot-run oth-ubuntu-70374-1798065135 on tolerant-swine: rc=1 after 4143 s, ended 15:41:14, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbf_q00__cl870de686/so4.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbf_q00__cl870de686 --mem 84 --threads 16 -- env OT_NOMCAP=0 OT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so4.log: - drc
- 2026-12-23 15:42 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5003 min, rt/current c64291412ff1: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 15:43 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-4156231-1798069388 on loved-redfish: rc=1 after 29 s, ended 23:43:28, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/m7q/m7.log, cmd: --hosts epyc7 --mem 8 --threads 2 --no-spill --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/m7q -- docker run --rm --user 1000:1000 -v /sr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./m7.log: AttributeError: 'dbSBox' object
- 2026-12-23 15:43 PST DIED [PIN-GAP] ot-run oth-ubuntu-4165396-1798069402 on loved-redfish: rc=1 after 24 s, ended 23:43:41, log none, cmd: --threads 1 --disk 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PIN-GAP/maclib/sta_region_nb0_h15_n9_s11_bt3/w --mem 20 -- docker r | class=NO-LOG cause=rc 1 after 24 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 15:44 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-4180574-1798069427 on loved-redfish: rc=1 after 20 s, ended 23:44:01, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/m7q/m7.log, cmd: --hosts epyc7 --mem 8 --threads 2 --no-spill --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/m7q -- docker run --rm --user 1000:1000 -v /sr | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments for overload
- 2026-12-23 15:44 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-3955957-1798069443 on tolerant-swine: rc=139 after 11 s, ended 15:44:10, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/geom622/run.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW --mem 14 --threads 2 --disk 1 -- bash /srv/opentallas-scratch2/claude/SEAM- | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./geom622/geom_win3.log
- 2026-12-23 15:44 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-991752-1798069463 on renewed-glider: rc=1 after 19 s, ended 23:44:37, log /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp/cut_rs_t6rs.log, cmd: --mem 24 --threads 1 --disk 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/posttmp -- docker run --rm --memo | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cut_rs_t6rs.log: [ERROR OR
- 2026-12-23 15:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 23:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:289GB/oomkill+0/earlyoom+0 epyc10:237GB/oomkill+2/earlyoom+0 epyc13:675GB/oomkill+0/earlyoom+0 epyc14:247GB/oomkill+0/earlyoom+0 intel3:687GB/oomkill+0/earlyoom+0 epyc7:267GB/oomkill+2/earlyoom+0
- 2026-12-23 15:46 PST SMELL [SMELL-WATCH -> QC-KRUN; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc14: log silent 1.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 15:46 PST SMELL [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 15:46 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): armb_t8g sdc_lint [SILENT] epyc14: log silent 1.2 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8g/gen/dsdv_slice_c1x_C__t8/smell_review/sdc_lint-1223-1545PST (rendering) | dsdv_slice_kv512_C__t1 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/S
- 2026-12-23 15:47 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-GEOM-STUCK, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v3 4_1_cts [SILENT] intel2: log silent 1.1 h (> 1 h); render host-unfit: root 97 % full (> 95 %). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes
- 2026-12-23 15:47 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v8 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit8/v8/gen/kv3_hgi_v8/vis_review/grt-1223-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central q
- 2026-12-23 15:48 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 23:48Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 15:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 12659 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 15:52 PST: 188 running jobs, PROGRESSING 180, PLATEAU 0, SLOW 3, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 15:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 15:59 PST FLEET-FIX [FLEET-FIX -> COORD] 23:59Z epyc9 scratch2 free 250.7 GB (+38.6 GB/h since watch start); epyc8 scratch2 free 204 GB; epyc9 root 193 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 16:00 PST RENDER [SMELL-WATCH -> KV-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wo PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen/kv3_hub_Wo/vis_review/place-gp-1223-1600PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no centra
- 2026-12-23 16:05 PST DIED [private] ot-run oth-ubuntu-3710422-1798064537 on tolerant-swine: rc=1 after 6196 s, ended 16:05:29, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q01__clab6e67f2/so3.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q01__clab6e67f2 --mem 84 --threads 16 -- env OT_NOMCAP=0 OT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so3.log: - d
- 2026-12-23 16:06 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 00:06Z: MemAvailable 238 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 16:06 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1033): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 16:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 16:09 PST DIED [private] ot-run oth-ubuntu-655699-1798068517 on renewed-glider: rc=1 after 3692 s, ended 00:09:40, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbxctl_8a349096ef/so2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbxctl_8a349096ef --mem 72 --threads 16 -- env OT_NOMCAP=0 OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so2/t
- 2026-12-23 16:12 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3755679-1798068755 on loved-redfish: rc=6 after 2413 s, ended 00:12:41 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/rr_spn/so7.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/rr_spn --mem 37 --disk 4 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so7.log: EXPORT-GATE 
- 2026-12-23 16:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 00:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:241GB/oomkill+0/earlyoom+0 epyc10:171GB/oomkill+2/earlyoom+0 epyc13:778GB/oomkill+0/earlyoom+0 epyc14:235GB/oomkill+0/earlyoom+0 intel3:713GB/oomkill+0/earlyoom+0 epyc7:380GB/oomkill+2/earlyoom+0
- 2026-12-23 16:15 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit 5_1_grt [SILENT] epyc9: log silent 1.2 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k5eco/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets
- 2026-12-23 16:16 PST SMELL [SMELL-WATCH -> S81-COL-STAGE2; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc10: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 16:16 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t10 gen_lint_yosys [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 16:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 16:17 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7/cl42/gen/kv3_hgi_v1__cl42bc8b12/vis_review/place-gp-1223-1600PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-23 16:17 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-1506600-1798047522 on tolerant-swine: rc=1 after 23960 s, ended 16:17:57, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pv11b6518d/run.log, cmd: --mem 40 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pv11b6518d -- python3 -I /srv/opentallas-scrat | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_RE
- 2026-12-23 16:18 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_armC_stmov_1223/gen/kv3_pv_v3/vis_review/place-gp-1223-1615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-23 16:18 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t8 GRT on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8g/gen/dsdv_slice_c1x_C__t8/vis_review/grt-1223-1615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5
- 2026-12-23 16:19 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 00:19Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 16:19 PST FLEET-FIX [FLEET-FIX -> COORD] 00:19Z epyc9 scratch2 free 243.4 GB (+35.2 GB/h since watch start); epyc8 scratch2 free 198 GB; epyc9 root 187 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 16:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 12665 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 16:23 PST DIED [private] ot-run oth-ubuntu-602618-1798065740 on tolerant-swine: rc=1 after 6649 s, ended 16:23:00, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q01__clab6e67f2/so4.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q01__clab6e67f2 --mem 84 --threads 16 -- env OT_NOMCAP=0 OT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so4.log: - dr
- 2026-12-23 16:23 PST DIED [private] ot-run oth-ubuntu-658938-1798069455 on outgoing-giraffe: rc=1 after 6633 s, ended 00:23:10, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q11__cl5cc92dfe/so4.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q11__cl5cc92dfe --mem 84 --threads 16 -- env OT_NOMCAP=0 OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so4.log: - 
- 2026-12-23 16:26 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3259707-1798068760 on tolerant-swine: rc=1 after 3246 s, ended 16:26:42, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2/base/dt.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2/base --mem 40 --threads 8 -- python3 -I /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt
- 2026-12-23 16:27 PST DIED [private] ot-run oth-ubuntu-1047491-1798069659 on renewed-glider: rc=1 after 3616 s, ended 00:27:18, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbxctl_8a349096ef/so2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbxctl_8a349096ef --mem 72 --threads 16 -- env OT_NOMCAP=0 OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so2.

