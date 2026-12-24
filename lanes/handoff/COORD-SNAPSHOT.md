# COORD snapshot 2026-12-23 17:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 368eb56414fe

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 37 live
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 17:25 NEEDS-ACTION
- S81-DSDV-DEAD agent ? last post 2026-12-23 17:22 DIED
- FLEET-FIX agent ? last post 2026-12-23 17:21 FLEET-FIX
- FLEET-OPS-R agent ? last post 2026-12-23 17:20 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-23 17:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-23 17:17 ALERT
- SMELL-WATCH agent ? last post 2026-12-23 17:16 RENDER
- private agent ? last post 2026-12-23 17:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 17:07 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 16:58 STATUS
- M11-SVC-HI agent ? last post 2026-12-23 16:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 16:52 STATE
- QC-REBUILD-2 agent ? last post 2026-12-23 16:48 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 16:47 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-23 16:17 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 16:12 DIED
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
- SIGN-S81-1222 agent ? last post 2026-12-23 15:24 DIED
- SIGN-HEAD agent ? last post 2026-12-23 15:22 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 15:14 RESULT
- QC-MARKS-SLE agent ? last post 2026-12-23 15:13 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 15:07 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 14:59 DIED
- qwen_compute agent ? last post 2026-12-23 14:52 KIT-WAVE
- QC-IDLE-5 agent ? last post 2026-12-23 14:31 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 17:30 PST)
count_hourly (row 2026-12-23 17:05): signed any plan 647 | current plan 494 | deferred re-sign 29 (head 2, kv 3, qc 17, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 75 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (307.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (307.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (307.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (307.6h) · owner QC-FW
- [ ] STALE.KV 71 (cores 3, types 68) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1073.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (307.6h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (307.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (307.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (306.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (277.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (238.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (167.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3215 commits / missing none
- TOOLS-LAG qwen_kvsys 3759 commits / missing none
- TOOLS-LAG s81 3759 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 17:05 | tolera L64.80/112 units0 free218G | loved- L136.16/96 units28 free150G | outgoi L44.94/96 units16 free195G | renewe L42.46/96 units33 free230G | civil- L78.96/96 units22 free548G | mighty L10.88/96 units6 free53G | exact- L92.42/96 units29 free533G | helped L36.87/112 units9 free147G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  432G   13G  98% /
    17:30:19 up 60 days, 13:10, 198 users,  load average: 36.58, 40.23, 50.17

## ot-run status
    ot-run status: localhost admits 413 GB (avail 581, reserve 0, fresh 0, peak 0) load 37/112 run 14 threads 657/112 root 98% scratch 206 GB ONLY --dir on scratch2
    epyc7 admits 164 GB (avail 326, reserve 0, fresh 0, peak 281.5) load 123/96 run 24 threads 453/96 root 73% scratch 195 GB
    epyc8 admits 377 GB (avail 565, reserve 0, fresh 0, peak 66.5) load 36/96 run 17 threads 645/96 root 72% scratch 183 GB
    epyc9 admits 192 GB (avail 370, reserve 0, fresh 0, peak 4.3) load 57/96 run 34 threads 741/96 root 63% scratch 228 GB
    epyc10 admits 56 GB (avail 241, reserve 0, fresh 0, peak 206.2) load 84/96 waiters 6:451 GB oldest 8.7 h run 22 threads 496/96 root 67% scratch 626 GB
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 36 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 admits 172 GB (avail 339, reserve 0, fresh 0, peak 121.6) load 81/96 waiters 1:48 GB oldest 0.1 h run 28 threads 327/96 root 60% scratch 518 GB
    intel3 admits 638 GB (avail 734, reserve 0, fresh 0, peak 55.2) load 35/112 run 8 threads 369/112 root 66% scratch 147 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 543 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 15:37 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 221 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB7_1223/gen/kv3_pv_v1n: 14:50 --disk 25 GB; no refusal on t
    ot-run status: BLOCKED 211 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/so/fe1: 14:30 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-
    ot-run status: BLOCKED 207 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fe1cb_so14: 17:28 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 191 min QC-DRC-CLASS /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3: 17:22 --disk 20 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 185 min QC-SLW-PROOF /srv/opentallas-scratch3/claude/QC-SLW-PROOF/l0: 14:36 --disk 20 GB (default); no refusal on the ot-run side: the ho
    ot-run status: BLOCKED 180 min QC-SLW-PROOF /srv/opentallas-scratch2/claude/QC-SLW-PROOF/l0: 15:00 --disk 20 GB (default); no refusal on the ot-run side: the ho
    ot-run status: BLOCKED 169 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so10: 17:24 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 115 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/coll_ftc: 17:27 --disk 20 GB; no refusal on the ot-run side: the host queue

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 17:27:53 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-23 17:27:53 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3215 commits / missing none
    2026-12-23 17:29:27 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 2, 'NODATA': 1, 'RESUMED': 0}
    2026-12-23 17:29:27 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 92.0s (after 28 launch(es))
    2026-12-23 17:29:28 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 17:29:36 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 307.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 307.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 16:30 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t3 3_3_place_gp [PLACE] epyc8: placement density 1.0791 (> 0.8); render epyc8:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t3B/work/gen/dsdv_slice_c1x_C__t3/smell_review/3_3_place_gp-1223-1630PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-12-23 16:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 16:38 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1036): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 16:40 PST FLEET-FIX [FLEET-FIX -> COORD] 00:40Z epyc9 scratch2 free 236.4 GB (+32.1 GB/h since watch start); epyc8 scratch2 free 194 GB; epyc9 root 165 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 16:41 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 00:41Z: MemAvailable 192 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 16:41 PST ALERT [FLEET-OPS-R -> COORD] lane quota: scratch3:DIE-HEAD on epyc9 wrote 33 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-23 16:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 00:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:307GB/oomkill+0/earlyoom+0 epyc10:212GB/oomkill+2/earlyoom+0 epyc13:780GB/oomkill+0/earlyoom+0 epyc14:201GB/oomkill+0/earlyoom+0 intel3:737GB/oomkill+0/earlyoom+0 epyc7:320GB/oomkill+2/earlyoom+0
- 2026-12-23 16:45 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t10 3_3_place_gp [PLACE] epyc10: placement density 0.947903 (> 0.8); render epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t10B/work/gen/dsdv_slice_c1x_C__t10/smell_review/3_3_place_gp-1223-1645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now
- 2026-12-23 16:46 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7/cl42/gen/kv3_hgi_v1__cl42bc8b12/vis_review/grt-1223-1630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched
- 2026-12-23 16:46 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_kv512d2c/work/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1223-1645PST | dsdv_slice_c1x_C__t5 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t5B/work/gen/dsdv_slice_c1x_C__t5/vis
- 2026-12-23 16:47 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3088612-1798063884 on tolerant-swine: rc=3 after 9352 s, ended 16:47:13, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2/rb.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2 --mem 72 --threads 8 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log:
- 2026-12-23 16:47 PST RENDER [SMELL-WATCH -> private; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W86P2/kit/cbf_q00_s2/vis_review/place-gp-1223-1645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-23 16:48 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-1102881-1798054855 on loved-redfish: rc=127 after 20128 s, ended 00:48:41, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/route_slw_stm_v1__cle34a73c3_1223142954.log, cmd: --hosts intel2,epyc10,epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r0 | class=RUNTIME-INPUT-MISSING cause=
- 2026-12-23 16:49 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 00:49Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 16:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 12687 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 16:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 16:52 PST: 133 running jobs, PROGRESSING 120, PLATEAU 0, SLOW 6, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 16:55 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2484007-1798022968 on mighty-parakeet: rc=21 after 50780 s, ended 00:55:43 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1r/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1r/gen | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv_s
- 2026-12-23 16:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T14:18:47-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 17:00 PST SMELL [SMELL-WATCH -> DIE-HEAD-PIPE; cc COORD] 1 kit-class(es): pg pg [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 17:01 PST FLEET-FIX [FLEET-FIX -> COORD] 01:01Z epyc9 scratch2 free 229.0 GB (+29.3 GB/h since watch start); epyc8 scratch2 free 194 GB; epyc9 root 165 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 17:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 17:08 PST DIED [private] ot-run oth-ubuntu-2807625-1798045040 on loved-redfish: rc=2 after 29499 s, ended 01:08:52, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out --mem 48 --threads 8 -- env OT_AUTO_EX | class=TOOL-TRACEBACK cause=no cause line | evide
- 2026-12-23 17:09 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1037): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-104722
- 2026-12-23 17:12 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2204984-1798051948 on loved-redfish: rc=2 after 22824 s, ended 01:12:35 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t3B/route.launch.log, cmd: --mem 48 --threads 12 --hosts loved-redfish --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/a | class=TOOL-TRACEBACK cause=Error: resize.tcl, 
- 2026-12-23 17:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 01:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:384GB/oomkill+0/earlyoom+0 epyc10:262GB/oomkill+2/earlyoom+0 epyc13:867GB/oomkill+0/earlyoom+0 epyc14:320GB/oomkill+0/earlyoom+0 intel3:747GB/oomkill+0/earlyoom+0 epyc7:340GB/oomkill+2/earlyoom+0
- 2026-12-23 17:15 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 01:15Z: MemAvailable 262 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 17:15 PST RENDER [SMELL-WATCH -> KV-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wo GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen/kv3_hub_Wo/vis_review/grt-1223-1715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; l
- 2026-12-23 17:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1223222835/gen/glue/vis_review/place-gp-1223-1715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer ove
- 2026-12-23 17:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl19bb38ef_1223231042/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1223-1715PST (floorplan.png, density.p
- 2026-12-23 17:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 17:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-23 17:17 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-23 17:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 12655 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 17:20 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 01:20Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 17:21 PST FLEET-FIX [FLEET-FIX -> COORD] 01:21Z epyc9 scratch2 free 226.3 GB (+27.5 GB/h since watch start); epyc8 scratch2 free 189 GB; epyc9 root 165 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 17:22 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-706444-1798053919 on civil-redfish: rc=2 after 21470 s, ended 01:22:57 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t9B/route.launch.log, cmd: --mem 48 --threads 12 --hosts civil-redfish --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/a | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5
- 2026-12-23 17:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69 signed but not counted for 2.0 h: missing gate flow tag (record has no src_commit / flow_tag) (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002l_1201/items/sle_st_a_v1__cl989804f6__cl18eece); table lanes/UNCOUNTED-SIGNED

