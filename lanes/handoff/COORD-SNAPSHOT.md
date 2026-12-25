# COORD snapshot 2026-12-25 11:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 16e05e3c73b4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- S81-LEAF agent ? last post 2026-12-25 11:14 DIED
- SVC-LO-C agent ? last post 2026-12-25 11:13 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 11:13 DIED
- SVC-RTL agent ? last post 2026-12-25 11:13 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 11:10 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 11:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 11:07 STATE
- FLEET-FIX agent ? last post 2026-12-25 11:05 KEEP-SWEEP
- C1X-A agent ? last post 2026-12-25 11:05 DIED
- hub-coord agent ? last post 2026-12-25 11:05 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 11:01 DIED
- SVC-LO-B agent ? last post 2026-12-25 11:00 DIED
- TOOLFIX-O agent ? last post 2026-12-25 11:00 DIED
- AUTO-CLEAN agent ? last post 2026-12-25 11:00 ALERT
- S81-LEAF-REBUILD agent ? last post 2026-12-25 10:59 DIED
- C1X-B agent ? last post 2026-12-25 10:57 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 10:54 STATUS
- SVC-LO-A agent ? last post 2026-12-25 10:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 10:53 STATE
- S81-SLICE-GUNIT agent ? last post 2026-12-25 10:51 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 10:51 ALERT
- S81-RTL-MAIN agent ? last post 2026-12-25 10:48 DIED
- SMELL-WATCH agent ? last post 2026-12-25 10:46 SMELL
- KV-HUBS agent ? last post 2026-12-25 10:45 DIED
- QC-SIGN-B agent ? last post 2026-12-25 10:42 DIED
- SVC-HI agent ? last post 2026-12-25 10:31 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-25 10:29 DIED
- S81-SLICE-SVCHI agent ? last post 2026-12-25 10:26 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 10:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 10:17 HOURLY
- private agent ? last post 2026-12-25 10:16 DIED
- S81-STREET agent ? last post 2026-12-25 10:09 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 10:04 DIED
- TOOLFIX agent ? last post 2026-12-25 10:03 DIED
- S81-LEPW-ROW agent ? last post 2026-12-25 10:01 DIED
- S81-LEAF-RING agent ? last post 2026-12-25 09:59 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 09:52 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 09:48 DIED
- DIE-QC2 agent ? last post 2026-12-25 09:24 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 09:18 DIED
- COUNT agent ? last post 2026-12-25 09:05 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 09:00 STATE
- KV-HUB-HGI agent ? last post 2026-12-25 08:59 DIED
- DRC-FIX agent ? last post 2026-12-25 08:56 DIED
- DIE-S81 agent ? last post 2026-12-25 08:31 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 08:29 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-25 08:19 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 11:15 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 152 (col_h10_r1__t1__cl95b37463__pv0713a75a, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 82 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (349.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (349.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (349.4h) · owner S81-INT-R3
- [ ] STALE.KV 79 (cores 1, types 78) · by owner: OPUS-FIX-KV-PV-R7 26, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1114.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (349.4h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (349.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (348h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (319.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (280.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4330 commits / missing none
- TOOLS-LAG qwen_kvsys 4330 commits / missing none
- TOOLS-LAG s81 4330 commits / missing none
- TOOLS-LAG s81_head 115 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 11:05 | tolera L95.70/112 units0 free145G | loved- L227.82/96 units26 free142G | outgoi L97.89/96 units15 free54G | renewe L140.94/96 units19 free100G | civil- L38.33/96 units16 free61G | mighty L173.26/96 units41 free137G | exact- L81.56/96 units17 free76G | helped L54.81/112 units22 free129G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  406G   40G  92% /
    11:15:29 up 62 days,  6:55, 244 users,  load average: 75.24, 89.44, 104.85

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 135 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 68 GB (avail 278, reserve 99.3, fresh 0, peak 62.6) load 200/96 run 31 threads 374/96 root 79% scratch 213 GB
    epyc8 admits 544 GB (avail 712, reserve 0, fresh 0, peak 108.7) load 72/96 run 13 threads 368/96 root 73% scratch 50 GB DRAINING (50 of 90 GB, new job dirs refu
    epyc9 admits 626 GB (avail 751, reserve 0, fresh 0, peak 79.4) load 39/96 run 12 threads 249/96 root 78% scratch 98 GB DRAINING (98 of 150 GB, new job dirs refu
    epyc10 admits 608 GB (avail 723, reserve 0, fresh 0, peak 422.2) load 48/96 run 20 threads 410/96 root 65% scratch 68 GB DRAINING (68 of 150 GB, new job dirs re
    epyc13 admits 107 GB (avail 245, reserve 44.9, fresh 0, peak 44.3) load 111/96 run 33 threads 374/96 root 74% scratch 136 GB DRAINING (136 of 150 GB, new job di
    epyc14 admits 420 GB (avail 675, reserve 0, fresh 0, peak 174) load 66/96 run 18 threads 506/96 root 71% scratch 66 GB DRAINING (66 of 90 GB, new job dirs refus
    intel3 admits 209 GB (avail 365, reserve 0, fresh 0, peak 228.9) load 109/112 run 24 threads 424/112 root 72% scratch 128 GB DRAINING (128 of 150 GB, new job di
    next 16-thread 32 GB job -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 11:12:48 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4330 commits / missing none
    2026-12-25 11:12:48 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 115 commits / missing none
    2026-12-25 11:12:48 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 4330 commits / missing none
    2026-12-25 11:13:53 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 63.1s (after 0 launch(es))
    2026-12-25 11:13:55 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 11:14:11 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 349.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 349.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 10:53 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-4121148 on civil-redfish: rc=78 after 2 s, ended 18:53:25, log /srv/opentallas-scratch2/claude/SVC-LO-A/w22logs/t4.log, cmd: --hosts epyc10 --strict-host --mem 16 --threads 4 --dir /srv/opentallas-scratch/claude/SVC-LO-A/w22taps/job_t4 -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (66 of 1
- 2026-12-25 10:53 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-4121149 on civil-redfish: rc=78 after 2 s, ended 18:53:25, log /srv/opentallas-scratch2/claude/SVC-LO-A/w22logs/t6.log, cmd: --hosts epyc10 --strict-host --mem 16 --threads 4 --dir /srv/opentallas-scratch/claude/SVC-LO-A/w22taps/job_t6 -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (66 of 1
- 2026-12-25 10:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 10:52 PST: 138 running jobs, PROGRESSING 130, PLATEAU 0, SLOW 1, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 10:54 PST DIED [SVC-LO-A] ot-run otrun-tolerant-swine-768868 on tolerant-swine: rc=78 after 2 s, ended 10:54:16, log /srv/opentallas-scratch2/claude/SVC-LO-A/w22logs/t6.log, cmd: --hosts intel2 --strict-host --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-A/w22job_t6 -- bash /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-LO-A/w22
- 2026-12-25 10:54 PST DIED [SVC-LO-A] ot-run otrun-tolerant-swine-768867 on tolerant-swine: rc=78 after 2 s, ended 10:54:16, log /srv/opentallas-scratch2/claude/SVC-LO-A/w22logs/t4.log, cmd: --hosts intel2 --strict-host --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-A/w22job_t4 -- bash /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-LO-A/w22
- 2026-12-25 10:54 PST DIED [SVC-LO-A] ot-run otrun-tolerant-swine-768870 on tolerant-swine: rc=78 after 3 s, ended 10:54:17, log /srv/opentallas-scratch2/claude/SVC-LO-A/w22logs/t7.log, cmd: --hosts intel2 --strict-host --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-A/w22job_t7 -- bash /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-LO-A/w22
- 2026-12-25 10:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 10:54 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3639197 on ubuntu: rc=78 after 6 s, ended 10:54:31, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (145 of 15
- 2026-12-25 10:56 PST DIED [SVC-RTL] ot-run otrun-tolerant-swine-960887 on tolerant-swine: rc=78 after 3 s, ended 10:56:13, log /srv/opentallas-scratch2/claude/SVC-RTL/diepos/otrun1.log, cmd: --mem 16 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/diepos -- bash /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scrat
- 2026-12-25 10:56 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3661017 on ubuntu: rc=78 after 5 s, ended 10:56:37, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (144 of 15
- 2026-12-25 10:56 PST DIED [SVC-RTL] ot-run oth-ubuntu-1023551-1798225010 on tolerant-swine: rc=1 after 9 s, ended 10:56:54, log /srv/opentallas-scratch2/claude/SVC-RTL/diepos/otrun2.log, cmd: --mem 16 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/diepos -- bash /srv/opentallas-scratch2/clau | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun2.log: DIEPOS_GATE FAIL | evidence=.
- 2026-12-25 10:56 PST DIED [SVC-LO-B] ot-run oth-ubuntu-7124-1798224965 on civil-redfish: rc=1 after 53 s, ended 18:56:54, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t2_a21.log, cmd: --mem 32 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env O=/dev/shm/SVC-LO-B/a21 BOX=1  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t2_a21.log: ValueError: svc_lo_dsdv_svc_
- 2026-12-25 10:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-45325-1798225020 on civil-redfish: rc=1 after 10 s, ended 18:57:07, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t2_a21.log, cmd: --mem 32 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env O=/dev/shm/SVC-LO-B/a21 BOX=1  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t2_a21.log: FileExistsError: [Errno 17]
- 2026-12-25 10:57 PST DIED [SVC-RTL] ot-run oth-ubuntu-1057472-1798225029 on tolerant-swine: rc=1 after 9 s, ended 10:57:13, log /srv/opentallas-scratch2/claude/SVC-RTL/diepos/otrun3.log, cmd: --mem 16 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/diepos -- bash /srv/opentallas-scratch2/clau | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun3.log: DIEPOS_GATE FAIL | evidence=.
- 2026-12-25 10:57 PST DIED [C1X-B] ot-run oth-ubuntu-2256208-1798223665 on outgoing-giraffe: rc=137 after 1398 s, ended 18:57:38, log none, cmd: --mem 45 --threads 6 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/kit_c1xr9bk --stage /srv/opentallas-scratch2/claude/S81-DSDV-LI | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./gen/dsdv_slice_c1x_C__t9/run_place.log: 3 | 192835 | 19460 | 150094 ./g
- 2026-12-25 10:57 PST DIED [C1X-B] ot-run oth-ubuntu-2618372-1798224215 on outgoing-giraffe: rc=137 after 858 s, ended 18:57:49 env=wave+6, log none, cmd: --mem 110 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/kit_c1xr7ck --stage /srv/opentallas-scratch2/claude/S81-DSDV- | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-25 10:57 PST DIED [QC-REBUILD-A] ot-run otrun-tolerant-swine-1143258 on tolerant-swine: rc=78 after 0 s, ended 10:57:55, log none, cmd: --mem 16 --threads 4 --dir /dev/shm/qrbA_rom --hosts intel2 -- bash /dev/shm/qrbA_rom/go.sh | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/qrbA_rom is under /dev/shm, a RAM filesystem (its records spend memory and its disk hol
- 2026-12-25 10:57 PST DIED [hub-coord] ot-run oth-ubuntu-308715-1798212932 on tolerant-swine: rc=1 after 12114 s, ended 10:57:24, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/md_pv1619ecc6.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/mem --hosts epyc9 -- env OT_LANE=S81-COL bash /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-25 10:58 PST DIED [SVC-RTL] ot-run oth-ubuntu-1173800-1798225092 on tolerant-swine: rc=1 after 8 s, ended 10:58:16, log /srv/opentallas-scratch2/claude/SVC-RTL/diepos/otrun4.log, cmd: --mem 16 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/diepos -- bash /srv/opentallas-scratch2/clau | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun4.log: DIEPOS_GATE FAIL | evidence=.
- 2026-12-25 10:58 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-2044352-1798223353 on outgoing-giraffe: rc=1 after 1769 s, ended 18:58:39, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr5/run.log, cmd: --mem 12 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr5 -- python3 /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: LS3 three on ('
- 2026-12-25 10:58 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3681113 on ubuntu: rc=78 after 6 s, ended 10:58:43, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (143 of 15
- 2026-12-25 10:59 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-1805905-1798222933 on outgoing-giraffe: rc=143 after 2221 s, ended 18:59:10, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr3/run.log, cmd: --mem 12 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr3 -- python3 /srv/opentallas-scrat | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped |
- 2026-12-25 10:59 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 18:59Z: MemAvailable 695 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 10:59 PST DIED [SVC-LO-B] ot-run oth-ubuntu-116986-1798225142 on civil-redfish: rc=1 after 58 s, ended 18:59:57, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t2_a21.log, cmd: --mem 32 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env O=/dev/shm/SVC-LO-B/a21b BOX=1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t2_a21.log: ValueError: svc_lo_dsdv_sv
- 2026-12-25 11:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 173 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 11:00 PST DIED [TOOLFIX-O] ot-run oth-ubuntu-3372551-1798225142 on loved-redfish: rc=3 after 97 s, ended 19:00:30, log /srv/opentallas-scratch2/claude/TOOLFIX-O/nl/good_svchi_t3/log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/nl/good_svchi_t3 --mem 60 --threads 4 -- docker run --rm --netwo | class=DESIGN-FAIL cause=OT_NET_LOAD FAIL input nets over 32 loads or 300.0 f
- 2026-12-25 11:00 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3705734 on ubuntu: rc=78 after 6 s, ended 11:00:49, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (139 of 15
- 2026-12-25 11:00 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2355065-1798221858 on civil-redfish: rc=137 after 3405 s, ended 19:00:58 env=wave+6, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/t3old_route10.out, cmd: --mem 120 --threads 16 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t3_band/kit/gen/svc_lo_dsdv_svc_rs__t3 --stage /srv | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run
- 2026-12-25 11:01 PST DIED [hub-coord] ot-run oth-ubuntu-903312-1798214131 on tolerant-swine: rc=4 after 11140 s, ended 11:01:08, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r2__t1__clce45cab5__pvf390b1f5.route.log, cmd: --mem 100 --threads 16 --disk 20 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r2__t1__clce45cab5__pvf390b1f5 --hosts epyc9 -- | cla
- 2026-12-25 11:01 PST DIED [QC-REBUILD-A] ot-run otrun-civil-redfish-242525 on civil-redfish: rc=80 after 2 s, ended 19:01:40, log /srv/opentallas-scratch3/claude/QC-REBUILD/romface_1225/go.log, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch3/claude/QC-REBUILD/romface_1225 --hosts epyc10 -- bash /dev/shm/QC-REBUILD/rom/go.sh | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-scratch3/claude
- 2026-12-25 11:01 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3714975 on ubuntu: rc=78 after 3 s, ended 11:01:41, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/eb.res, cmd: --mem 24 --disk 1 --threads 6 --dir /srv/opentallas-scratch3/claude/SVC-RTL/h1run --hosts epyc10 -- xargs -a /dev/shm/SVC-RTL/h1/tbl.txt -P  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (6 of 150 GB scrat
- 2026-12-25 11:01 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3714976 on ubuntu: rc=78 after 3 s, ended 11:01:41, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e7.res, cmd: --mem 45 --disk 1 --threads 9 --dir /srv/opentallas-scratch3/claude/SVC-RTL/h1run --hosts epyc10 -- bash /dev/shm/SVC-RTL/h1/te.sh t7_444 0x | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (6 of 150 GB scrat
- 2026-12-25 11:02 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3730581 on ubuntu: rc=78 after 5 s, ended 11:02:54, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (138 of 15
- 2026-12-25 11:05 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2067): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-10219
- 2026-12-25 11:05 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3751656 on ubuntu: rc=78 after 7 s, ended 11:05:01, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (136 of 15
- 2026-12-25 11:05 PST DIED [C1X-A] ot-run oth-ubuntu-306898-1798225405 on civil-redfish: rc=102 after 122 s, ended 19:05:25, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r1_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r1_ot_s81sl_leaf__t21 -- env RT=/s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: REFU
- 2026-12-25 11:05 PST DIED [C1X-A] ot-run oth-ubuntu-306893-1798225405 on civil-redfish: rc=102 after 123 s, ended 19:05:26, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r1_dsdv_slice_c1x_C__t5 -- env RT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: RE
- 2026-12-25 11:05 PST DIED [hub-coord] ot-run oth-ubuntu-138664-1798210162 on tolerant-swine: rc=1 after 15398 s, ended 11:05:56, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/md_pv152ea348.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/mem --hosts epyc10 -- env OT_LANE=S81-COL bash /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-25 11:07 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3773766 on ubuntu: rc=78 after 7 s, ended 11:07:08, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (134 of 15
- 2026-12-25 11:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 11:07 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-1958995-1798223016 on loved-redfish: rc=2 after 2644 s, ended 19:07:27 env=wave+13, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbf_q00_s2/cts.out, cmd: --mem 45 --threads 16 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbf_q00_s2 -- env OT_LANE=QC-REBUIL | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./gen/cbf_q00_s
- 2026-12-25 11:08 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3529116-1798225363 on loved-redfish: rc=1 after 372 s, ended 19:08:43, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3b_kv.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./chain2_kv3.log: CHAIN_END STOP c
- 2026-12-25 11:09 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3791346 on ubuntu: rc=78 after 11 s, ended 11:09:06, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e7a.res, cmd: --mem 60 --disk 1 --threads 9 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc7 -- xargs -a /dev/shm/SVC-RTL/h1/fbA.txt -P 2 | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run exists 
- 2026-12-25 11:09 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3793501 on ubuntu: rc=78 after 5 s, ended 11:09:13, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (134 of 15
- 2026-12-25 11:09 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3793408 on ubuntu: rc=78 after 10 s, ended 11:09:17, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e7b.res, cmd: --mem 40 --disk 1 --threads 6 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc7 -- xargs -a /dev/shm/SVC-RTL/h1/fbB.txt -P 1 | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run exists 
- 2026-12-25 11:10 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3799056-1798225806 on loved-redfish: rc=139 after 17 s, ended 19:10:15, log none, cmd: --mem 8 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hostw_pins -- docker run --rm --name hrb- | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-25 11:11 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3810301 on ubuntu: rc=78 after 5 s, ended 11:11:19, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (135 of 15
- 2026-12-25 11:12 PST DIED [S81-LEAF] ot-run otrun-renewed-glider-3744482 on renewed-glider: rc=78 after 3 s, ended 19:12:11, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t6.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- python3 -I deffill.py /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas
- 2026-12-25 11:13 PST DIED [SVC-LO-C] ot-run otrun-mighty-parakeet-2587404 on mighty-parakeet: rc=78 after 2 s, ended 19:13:06, log /srv/opentallas-scratch2/claude/SVC-LO-C/row12/t1_fin.log, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/row12/k_t1 -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (1
- 2026-12-25 11:13 PST DIED [SVC-RTL] ot-run oth-ubuntu-2531468-1798225988 on ubuntu: rc=139 after 10 s, ended 11:13:11, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_hop.out, cmd: --hosts intel2 --mem 6 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash -c cd /srv/opentallas-scratch2/cla | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./cle/l_m2_1.log: FAULT block 123 sto
- 2026-12-25 11:13 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3838976 on ubuntu: rc=78 after 5 s, ended 11:13:24, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (132 of 15
- 2026-12-25 11:13 PST DIED [S81-LEAF] ot-run oth-ubuntu-3792235-1798226003 on renewed-glider: rc=1 after 18 s, ended 19:13:37, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t6.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- bash df1.sh t6 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t6.log: ValueError: could not convert string t
- 2026-12-25 11:13 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-800849-1798224875 on tolerant-swine: rc=1 after 1161 s, ended 11:13:52, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/v5u/coll_ucie_t1/bind.log, cmd: --plan-job bind --mem 48 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/v5u/coll_ucie_t1 -- env OT_LANE=QC- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_g
- 2026-12-25 11:13 PST DIED [S81-LEAF] ot-run oth-ubuntu-3804614-1798226025 on renewed-glider: rc=1 after 17 s, ended 19:13:58, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t61.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- bash df1.sh t61 | class=TOOL-TRACEBACK cause=IndexError: index 420 is out of bounds for axis 1 with size 42
- 2026-12-25 11:13 PST DIED [S81-LEAF] ot-run oth-ubuntu-3802738-1798226023 on renewed-glider: rc=1 after 20 s, ended 19:13:58, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t61.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- bash df1.sh t61 | class=TOOL-TRACEBACK cause=IndexError: index 420 is out of bounds for axis 1 with size 42
- 2026-12-25 11:14 PST DIED [S81-LEAF] ot-run oth-ubuntu-3817007-1798226042 on renewed-glider: rc=1 after 19 s, ended 19:14:18, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t67.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- bash df1.sh t67 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t67.log: OT-RUN-EVIDENCE ./t67.log: IndexErr
- 2026-12-25 11:14 PST DIED [S81-LEAF] ot-run oth-ubuntu-3817136-1798226042 on renewed-glider: rc=1 after 19 s, ended 19:14:18, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t67.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- bash df1.sh t67 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t67.log: OT-RUN-EVIDENCE ./t67.log: IndexErr
- 2026-12-25 11:14 PST DIED [S81-LEAF] ot-run oth-ubuntu-3827741-1798226062 on renewed-glider: rc=1 after 18 s, ended 19:14:37, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t23.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- bash df1.sh t23 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t23.log: OT-RUN-EVIDENCE ./t23.log: IndexErr
- 2026-12-25 11:14 PST DIED [S81-LEAF] ot-run oth-ubuntu-3828454-1798226062 on renewed-glider: rc=1 after 17 s, ended 19:14:37, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill/t23.log, cmd: --mem 4 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/deffill -- bash df1.sh t23 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t23.log: OT-RUN-EVIDENCE ./t23.log: IndexErr
- 2026-12-25 11:14 PST DIED [S81-LEAF] ot-run oth-ubuntu-2948786-1798221087 on mighty-parakeet: rc=7 after 5005 s, ended 19:14:45, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t26g.log, cmd: --mem 75 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b -- env RTF=RT.d050 RELENV=releas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./B/t26g.log: REPORT {'n_errors':

