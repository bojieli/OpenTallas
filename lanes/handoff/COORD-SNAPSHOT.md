# COORD snapshot 2026-12-25 13:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 83ec095e7da1

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- S81-SLICE agent ? last post 2026-12-25 13:44 DIED
- FLEET-FIX agent ? last post 2026-12-25 13:42 KEEP-SWEEP
- S81-LEAF-LIBS agent ? last post 2026-12-25 13:42 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 13:39 DIED
- SMELL-WATCH agent ? last post 2026-12-25 13:31 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-25 13:30 NEEDS-LANE
- AUTO-CLEAN agent ? last post 2026-12-25 13:30 ALERT
- SVC-LO-A agent ? last post 2026-12-25 13:25 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 13:17 HOURLY
- TOOLFIX agent ? last post 2026-12-25 13:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 13:07 STATE
- S81-STREET agent ? last post 2026-12-25 13:07 DIED
- C1X-A agent ? last post 2026-12-25 13:05 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 13:05 DIED
- WS-DISK agent ? last post 2026-12-25 13:05 FLEET-FIX
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 12:57 STATUS
- S81-LEAF agent ? last post 2026-12-25 12:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 12:52 STATE
- IQ-LEPW-KV512 agent ? last post 2026-12-25 12:52 DIED
- private agent ? last post 2026-12-25 12:46 DIED
- SVC-RTL agent ? last post 2026-12-25 12:46 DIED
- QC-KRUN-2 agent ? last post 2026-12-25 12:46 DIED
- DIE-S81 agent ? last post 2026-12-25 12:45 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 12:40 RESOLVED
- S81-LEAF-REBUILD agent ? last post 2026-12-25 12:28 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 12:23 DIED
- VIEW-CANARY agent ? last post 2026-12-25 12:17 ALERT
- SVC-LO-C agent ? last post 2026-12-25 11:59 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 11:59 DIED
- hub-coord agent ? last post 2026-12-25 11:40 DIED
- SVC-HI agent ? last post 2026-12-25 11:38 DIED
- KV-HUBS agent ? last post 2026-12-25 11:28 DIED
- QC-SIGN-B agent ? last post 2026-12-25 11:26 DIED
- C3X-LEPE agent ? last post 2026-12-25 11:25 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 11:13 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 11:10 DIED
- SVC-LO-B agent ? last post 2026-12-25 11:00 DIED
- TOOLFIX-O agent ? last post 2026-12-25 11:00 DIED
- C1X-B agent ? last post 2026-12-25 10:57 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 10:51 DIED
- S81-RTL-MAIN agent ? last post 2026-12-25 10:48 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 13:45 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 151 (col_h10_r1__t1__cl95b37463__pv0713a75a, +150) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 85 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (351.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (351.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (351.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 80 (cores 1, types 79) · by owner: OPUS-FIX-KV-PV-R7 27, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1117.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (351.9h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (351.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (350.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (322h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (282.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (211.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4431 commits / missing none
- TOOLS-LAG qwen_kvsys 4431 commits / missing none
- TOOLS-LAG s81 4431 commits / missing none
- TOOLS-LAG s81_head 216 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 13:05 | tolera L59.81/112 units0 free147G | loved- L71.43/96 units17 free122G | outgoi L103.36/96 units16 free97G | renewe L218.16/96 units25 free154G | civil- L150.38/96 units47 free204G | mighty L74.45/96 units27 free140G | exact- L65.86/96 units21 free188G | helped L63.90/112 units17 free143G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  406G   39G  92% /
    13:45:18 up 62 days,  9:25, 195 users,  load average: 24.27, 22.71, 30.84

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 133 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 199 GB (avail 289, reserve 0, fresh 0, peak 41.6) load 34/96 run 10 threads 235/96 root 80% scratch 105 GB DRAINING (105 of 150 GB, new job dirs re
    epyc8 admits 479 GB (avail 647, reserve 0, fresh 0, peak 4.5) load 9/96 run 6 threads 158/96 root 74% scratch 91 GB
    epyc9 admits 491 GB (avail 650, reserve 0, fresh 0, peak 125.9) load 177/96 run 19 threads 562/96 root 79% scratch 149 GB DRAINING (149 of 150 GB, new job dirs 
    epyc10 admits 485 GB (avail 616, reserve 0, fresh 0, peak 200) load 47/96 run 18 threads 302/96 root 65% scratch 200 GB
    epyc13 admits 74 GB (avail 128, reserve 0, fresh 0, peak 5.8) load 32/96 run 15 threads 216/96 root 74% scratch 120 GB DRAINING (120 of 150 GB, new job dirs ref
    epyc14 admits 426 GB (avail 557, reserve 0, fresh 0, peak 320.7) load 70/96 run 21 threads 768/96 root 71% scratch 181 GB
    intel3 admits 493 GB (avail 595, reserve 0, fresh 0, peak 51.7) load 35/112 run 11 threads 339/112 root 72% scratch 139 GB DRAINING (139 of 150 GB, new job dirs
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 13:41:13 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 216 commits / missing none
    2026-12-25 13:41:13 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 4431 commits / missing none
    2026-12-25 13:41:57 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 42.7s (after 0 launch(es))
    2026-12-25 13:41:58 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 13:42:09 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 351.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 351.8 h, FLAGGED
    2026-12-25 13:45:21 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 12:49 PST DIED [S81-SLICE] ot-run oth-ubuntu-3179460-1798231661 on mighty-parakeet: rc=139 after 100 s, ended 20:49:16, log /srv/opentallas-scratch2/claude/S81-SLICE/engc/look/dpl.log, cmd: --mem 10 --threads 2 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/engc/look -- bash /srv/opentallas | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./dpl.log: 11# ord::tcl
- 2026-12-25 12:50 PST DIED [C1X-A] ot-run oth-ubuntu-2220790-1798228452 on loved-redfish: rc=102 after 3370 s, ended 20:50:11, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10c/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 12 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10c/r1_dsdv_slice_c1x_C__t5 -- env RT | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./reh.log: b
- 2026-12-25 12:52 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-309227-1798231579 on civil-redfish: rc=137 after 375 s, ended 20:52:26 env=wave+6, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/grt_kv1h.log, cmd: --mem 110 --threads 16 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/kitb_kv1h/work/gen -- env OT_AUTO_EX | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./dsd
- 2026-12-25 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 12:52 PST: 142 running jobs, PROGRESSING 136, PLATEAU 0, SLOW 2, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 12:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 12:55 PST DIED [S81-LEAF] ot-run otrun-outgoing-giraffe-1354440 on outgoing-giraffe: rc=78 after 0 s, ended 20:55:38, log none, cmd: --mem 40 --threads 8 --hosts epyc8 --strict-host --dir /dev/shm/S81-LEAF-PATHS-T30 -- bash synall.sh t50 t70 t16 t59 t17 t23 t10 t2 | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-LEAF-PATHS-T30 is under /dev/shm, a RAM filesystem (its records spend memory and it
- 2026-12-25 12:56 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 8 GB free (step 10 GB: at 0 every lane stops) at 2026-12-25T20:55:01Z. Grew most since the last run: /tmp/pytest-of-ubuntu +6771MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=20814MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubuntu-Open
- 2026-12-25 12:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 12:58 PST DIED [C1X-A] ot-run oth-ubuntu-2803414-1798229048 on loved-redfish: rc=102 after 3287 s, ended 20:58:45, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10c/r2_all60/reh.log, cmd: --mem 16 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10c/r2_all60 -- env RT=/srv/opentalla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./reh.log: bind: STOP PRECH
- 2026-12-25 13:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 293 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 13:00 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 13:01 PST RENDER [SMELL-WATCH -> DIE-HEAD-QC; cc COORD] 1 checkpoint render(s) started: dhq_gap_e2_f_4027678 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/DIE-HEAD-QC/gap/e2_f/vis_review/place-gp-1225-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no c
- 2026-12-25 13:05 PST DIED [C1X-A] ot-run oth-ubuntu-2259339-1798228484 on loved-redfish: rc=102 after 4234 s, ended 21:05:09, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10d/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 12 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10d/r1_dsdv_slice_c1x_C__t5 -- env RT | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./reh.log: b
- 2026-12-25 13:05 PST DIED [TOOLFIX] ot-run oth-ubuntu-2568041-1798232457 on tolerant-swine: rc=1 after 261 s, ended 13:05:15, log none, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER --mem 14 --threads 1 -- docker run --rm --network none --u | class=NO-LOG cause=rc 1 after 261 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 13:05 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2419522-1798232046 on renewed-glider: rc=1 after 697 s, ended 21:05:38, log /srv/opentallas-scratch2/claude/QC-REBUILD/seamarr/slw_st_a_v2__clf4365a62/ff/run.log, cmd: --mem 48 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/seamarr/slw_st_a_v2__clf4365a62/ff -- docker run --rm --user 1000 -v | class=TOOL-TRACEBACK cause=Error: session.tcl, 5
- 2026-12-25 13:05 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (12 GB) at 2026-12-25T21:05:01Z.
- 2026-12-25 13:05 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2419703-1798232046 on renewed-glider: rc=1 after 711 s, ended 21:05:52, log /srv/opentallas-scratch2/claude/QC-REBUILD/seamarr/slw_st_a_v2__clf4365a62/tt/run.log, cmd: --mem 48 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/seamarr/slw_st_a_v2__clf4365a62/tt -- docker run --rm --user 1000 -v | class=TOOL-TRACEBACK cause=Error: session.tcl, 5
- 2026-12-25 13:06 PST DIED [S81-STREET] ot-run oth-ubuntu-1800204-1798232794 on civil-redfish: rc=1 after 13 s, ended 21:06:40, log /srv/opentallas-scratch2/claude/S81-STREET/pdctest1/t.log, cmd: --mem 8 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-STREET/pdctest1 -- docker run --rm -v /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t.log: [ERROR STA-0511] find_timing
- 2026-12-25 13:06 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-766625-1798221894 on tolerant-swine: rc=1 after 10913 s, ended 13:06:45, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/ot_v41_rom_elem_q_qxpq_w10_gb_hw_ctl/otrun.log, cmd: --mem 12 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/ot_v41_rom_elem_q_qxpq_ | class=NO-PATTERN cause=OT-RUN-EVI
- 2026-12-25 13:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 13:07 PST DIED [S81-STREET] ot-run oth-ubuntu-1829851-1798232835 on civil-redfish: rc=1 after 13 s, ended 21:07:23, log /srv/opentallas-scratch2/claude/S81-STREET/pdctest2/t.log, cmd: --mem 8 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-STREET/pdctest2 -- docker run --rm -v /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t.log: [ERROR STA-0511] report_chec
- 2026-12-25 13:07 PST DIED [S81-STREET] ot-run oth-ubuntu-1852337-1798232863 on civil-redfish: rc=1 after 11 s, ended 21:07:48, log /srv/opentallas-scratch2/claude/S81-STREET/pdctest3/t.log, cmd: --mem 8 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-STREET/pdctest3 -- docker run --rm -v /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=Error: pdctest.tcl, 12 no port ft0_i[3] | evidence=./
- 2026-12-25 13:08 PST DIED [TOOLFIX] ot-run oth-ubuntu-2667360-1798232458 on renewed-glider: rc=137 after 457 s, ended 21:08:29, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER --mem 35 --threads 1 -- docker run --rm --network none --us | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-25 13:08 PST DIED [TOOLFIX] ot-run oth-ubuntu-2666955-1798232458 on renewed-glider: rc=137 after 458 s, ended 21:08:30, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER --mem 35 --threads 1 -- docker run --rm --network none --us | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-25 13:08 PST DIED [TOOLFIX] ot-run oth-ubuntu-2667419-1798232458 on renewed-glider: rc=137 after 458 s, ended 21:08:30, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER --mem 35 --threads 1 -- docker run --rm --network none --us | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-25 13:08 PST DIED [KV-HG] ot-run oth-ubuntu-2941580-1798232916 on renewed-glider: rc=2 after 15 s, ended 21:08:46, log /srv/opentallas-scratch2/claude/KV-HG/ectlk/qkd_ectlk_q0__216x172.8.syn4.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/ectlk/trial_1300/qkd_ectlk_q0__216x172.8 --mem 4 --threads 4 -- bash | class=SETUP cause=find: ‘/srv/opentallas-scratch2/claude/KV-HG/ec
- 2026-12-25 13:08 PST DIED [KV-HG] ot-run oth-ubuntu-2944591-1798232918 on renewed-glider: rc=2 after 14 s, ended 21:08:47, log /srv/opentallas-scratch2/claude/KV-HG/ectlk/qkd_ectlk_q1__243.648x172.8.syn4.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/ectlk/trial_1300/qkd_ectlk_q1__243.648x172.8 --mem 4 --threads 4 --  | class=SETUP cause=find: ‘/srv/opentallas-scratch2/claude/KV-H
- 2026-12-25 13:08 PST DIED [KV-HG] ot-run oth-ubuntu-2947093-1798232920 on renewed-glider: rc=2 after 13 s, ended 21:08:48, log /srv/opentallas-scratch2/claude/KV-HG/ectlk/qkd_ectlk_q2__243.648x172.8.syn4.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/ectlk/trial_1300/qkd_ectlk_q2__243.648x172.8 --mem 4 --threads 4 --  | class=SETUP cause=find: ‘/srv/opentallas-scratch2/claude/KV-H
- 2026-12-25 13:08 PST DIED [KV-HG] ot-run oth-ubuntu-2949922-1798232922 on renewed-glider: rc=2 after 14 s, ended 21:08:51, log /srv/opentallas-scratch2/claude/KV-HG/ectlk/qkd_ectlk_q3__216x172.8.syn4.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/ectlk/trial_1300/qkd_ectlk_q3__216x172.8 --mem 4 --threads 4 -- bash | class=SETUP cause=find: ‘/srv/opentallas-scratch2/claude/KV-HG/ec
- 2026-12-25 13:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2077): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-10219
- 2026-12-25 13:12 PST DIED [KV-HG] ot-run oth-ubuntu-330591-1798231563 on loved-redfish: rc=1 after 1572 s, ended 21:12:05, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_hub_C.t4.run.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/bind --mem 32 --threads 8 -- bash /srv/opentallas-scratch2/claude/KV | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./kv3_hub_C.t4.run.log: HOOK
- 2026-12-25 13:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 308 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 13:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t7 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 93 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ov
- 2026-12-25 13:16 PST DIED [S81-SLICE] ot-run oth-ubuntu-531626-1798233372 on mighty-parakeet: rc=139 after 18 s, ended 21:16:27, log none, cmd: --mem 5 --threads 1 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/engc/look -- bash /srv/opentallas- | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-25 13:16 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t1 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/arm_rst19/kit/gen/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-25 13:16 PST SMELL [SMELL-WATCH -> QC-REBUILD-B; cc COORD] 3 kit-class(es): k5p_cbf_q00_s2 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 109 GB free (< 150 GB scratch floor: draining) | k5p_cbf_q01_s2 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 109 GB free (< 150 GB scratch floor: draining) | k5p_cbn_q00__cldbc
- 2026-12-25 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 13:17 PST SMELL [SMELL-WATCH -> S81-SLICE; cc COORD] 5 kit-class(es): kit gold.ys [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet | kit gold.ys [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet | kit gold.ys [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet | kit gold.ys [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet | kit gold.ys [SILENT] epyc13: log sile
- 2026-12-25 13:18 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 21:18Z: MemAvailable 453 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 13:25 PST DIED [SVC-LO-A] ot-run otrun-mighty-parakeet-926139 on mighty-parakeet: rc=78 after 2 s, ended 21:24:58, log /tmp/svcloA_t4pic.log, cmd: --mem 24 --threads 2 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/dem_t4R -- do | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (129 of 150 GB scratch free); a drainin
- 2026-12-25 13:25 PST DIED [S81-SLICE] ot-run oth-ubuntu-945354-1798233932 on mighty-parakeet: rc=2 after 23 s, ended 21:25:52, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l5/otrun.log, cmd: --mem 8 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l5 -- bash /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC UNPROVEN: ds
- 2026-12-25 13:26 PST DIED [S81-SLICE] ot-run oth-ubuntu-958844-1798233962 on mighty-parakeet: rc=2 after 12 s, ended 21:26:09, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_svc_sx_hrow/otrun.log, cmd: --mem 8 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_svc_sx_hrow -- bash /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC UNPROVEN:
- 2026-12-25 13:28 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1960659-1798233001 on civil-redfish: rc=1 after 1117 s, ended 21:28:33, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/tr6b_inv.log, cmd: --mem 24 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/tr6b/inv -- docker run -- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec/lec.log: [1;37m/eco/lec
- 2026-12-25 13:29 PST DIED [S81-SLICE] ot-run oth-ubuntu-870989-1798228950 on mighty-parakeet: rc=1 after 5214 s, ended 21:29:19, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_xrt3__trim/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_xrt3__trim -- bash  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC NOT 
- 2026-12-25 13:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 323 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 13:30 PST SMELL [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 kit-class(es): hd_lep0N 5_1_grt [GRT] epyc7: overflow 1793 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 109 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one al
- 2026-12-25 13:31 PST SMELL [SMELL-WATCH -> KV-BRIDGE-PC; cc COORD] 1 kit-class(es): y1_pc_WS_4__3 4_1_cts [CTS] epyc14: post-CTS hold -79 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/y1_pc_WS_4__3/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets
- 2026-12-25 13:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 126 containers {'GRT-LABEL': 1, 'YOUNG': 89, 'NO-DATA': 24, 'KEEP': 2, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 hrb-grtp 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] 
- 2026-12-25 13:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] hrb-grtp: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion); grt rounds 11 overflow 5:2100 -> 6:1796 -> 7:1195 -> 8:896 -> 9:1199 -> 10:1793). Label only, the job keeps running; no unchanged retry.
- 2026-12-25 13:34 PST DIED [S81-SLICE] ot-run oth-ubuntu-1172710-1798234260 on mighty-parakeet: rc=1 after 239 s, ended 21:34:54, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff0/otrun.log, cmd: --mem 8 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff0 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: 
- 2026-12-25 13:36 PST DIED [KV-HG] ot-run oth-ubuntu-1495151-1798233470 on loved-redfish: rc=1 after 1113 s, ended 21:36:18, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_hub_C.t5.run.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/bind --mem 32 --threads 8 -- bash /srv/opentallas-scratch2/claude/KV | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./kv3_hub_C.t5.run.log: HOO
- 2026-12-25 13:37 PST DIED [S81-SLICE] ot-run oth-ubuntu-871671-1798228950 on mighty-parakeet: rc=1 after 5699 s, ended 21:37:24, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_xrt1__trim/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_xrt1__trim -- bash  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC NOT 
- 2026-12-25 13:38 PST DIED [S81-SLICE] ot-run oth-ubuntu-310347-1798228433 on mighty-parakeet: rc=1 after 6286 s, ended 21:38:33, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_vs__plan/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_vs__plan -- bash /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC NOT EQ
- 2026-12-25 13:39 PST DIED [S81-SLICE] ot-run oth-ubuntu-1285540-1798234501 on mighty-parakeet: rc=1 after 267 s, ended 21:39:23, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff16/otrun.log, cmd: --mem 8 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff16  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log:
- 2026-12-25 13:39 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-562079-1798234456 on tolerant-swine: rc=1 after 345 s, ended 13:39:58, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0A_1225/v/drc_truth.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0A_1225 --mem 43 --threads 8 -- env OT_LANE=KV-PV python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./v/drc_truth.log: DRC_
- 2026-12-25 13:41 PST DIED [S81-SLICE] ot-run oth-ubuntu-1392805-1798234720 on mighty-parakeet: rc=1 after 156 s, ended 21:41:11, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff8/otrun.log, cmd: --mem 8 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff8 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: 
- 2026-12-25 13:42 PST DIED [S81-SLICE] ot-run oth-ubuntu-1360714-1798234651 on mighty-parakeet: rc=1 after 288 s, ended 21:42:14, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff24/otrun.log, cmd: --mem 8 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_hdc_v41x_attn_tr_x_xoff24  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log:
- 2026-12-25 13:42 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2943009-1798234117 on civil-redfish: rc=1 after 846 s, ended 21:42:39, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/tr6b_delay.log, cmd: --mem 24 --threads 4 --disk 1 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/tr6b/delay -- docker run  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec/lec.log: [1;37m/eco/le
- 2026-12-25 13:42 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2062): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-10219
- 2026-12-25 13:44 PST DIED [S81-SLICE] ot-run oth-ubuntu-1449381-1798234818 on mighty-parakeet: rc=1 after 236 s, ended 21:44:09, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smc/otrun.log, cmd: --mem 8 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smc -- bash /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC NOT EQUIVA

