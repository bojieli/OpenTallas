# COORD snapshot 2026-12-25 11:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 217089e2f5d2

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- FLEET-FIX agent ? last post 2026-12-25 10:59 FLEET-FIX
- S81-LEAF-REBUILD agent ? last post 2026-12-25 10:59 DIED
- SVC-RTL agent ? last post 2026-12-25 10:58 DIED
- SVC-LO-B agent ? last post 2026-12-25 10:57 DIED
- C1X-B agent ? last post 2026-12-25 10:57 DIED
- hub-coord agent ? last post 2026-12-25 10:57 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 10:57 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 10:54 STATUS
- SVC-LO-A agent ? last post 2026-12-25 10:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 10:53 STATE
- S81-LEAF agent ? last post 2026-12-25 10:52 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 10:52 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 10:51 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 10:51 ALERT
- S81-RTL-MAIN agent ? last post 2026-12-25 10:48 DIED
- C1X-A agent ? last post 2026-12-25 10:47 DIED
- SMELL-WATCH agent ? last post 2026-12-25 10:46 SMELL
- HEAD-REBUILD agent ? last post 2026-12-25 10:46 DIED
- KV-HUBS agent ? last post 2026-12-25 10:45 DIED
- AUTO-CLEAN agent ? last post 2026-12-25 10:45 ALERT
- QC-SIGN-B agent ? last post 2026-12-25 10:42 DIED
- SVC-HI agent ? last post 2026-12-25 10:31 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-25 10:29 DIED
- S81-SLICE-SVCHI agent ? last post 2026-12-25 10:26 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 10:19 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 10:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 10:17 HOURLY
- private agent ? last post 2026-12-25 10:16 DIED
- S81-STREET agent ? last post 2026-12-25 10:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 10:07 STATE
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
- SVC-LO-C agent ? last post 2026-12-25 08:13 DIED
- hub-git-sync agent ? last post 2026-12-25 08:12 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 11:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 80 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (349.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (349.1h) · owner S81-INT-R3
- [ ] STALE.KV 77 (cores 1, types 76) · by owner: OPUS-FIX-KV-PV-R7 26, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1114.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (349.1h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (349.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (347.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (319.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (279.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4300 commits / missing none
- TOOLS-LAG qwen_kvsys 4289 commits / missing none
- TOOLS-LAG s81 4300 commits / missing none
- TOOLS-LAG s81_head 226 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 10:05 | tolera L25.21/112 units0 free131G | loved- L67.04/96 units20 free146G | outgoi L104.40/96 units32 free73G | renewe L167.20/96 units29 free71G | civil- L74.72/96 units32 free113G | mighty L126.48/96 units44 free192G | exact- L97.09/96 units29 free80G | helped L92.27/112 units17 free107G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  405G   40G  92% /
    11:00:30 up 62 days,  6:40, 257 users,  load average: 108.51, 110.70, 123.39

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 146 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 69 GB (avail 415, reserve 234.4, fresh 0, peak 63.2) load 181/96 run 24 threads 299/96 root 79% scratch 142 GB DRAINING (142 of 150 GB, new job dir
    epyc8 admits 574 GB (avail 712, reserve 0, fresh 0, peak 163) load 95/96 run 14 threads 349/96 root 73% scratch 52 GB DRAINING (52 of 90 GB, new job dirs refuse
    epyc9 admits 653 GB (avail 763, reserve 0, fresh 0, peak 58.3) load 123/96 run 17 threads 339/96 root 78% scratch 99 GB DRAINING (99 of 150 GB, new job dirs ref
    epyc10 admits 562 GB (avail 681, reserve 0, fresh 0, peak 759.6) load 77/96 run 24 threads 560/96 root 65% scratch 60 GB DRAINING (60 of 150 GB, new job dirs re
    epyc13 admits 12 GB (avail 156, reserve 62.1, fresh 0, peak 32.7) load 157/96 waiters 2:68 GB oldest 0.2 h run 41 threads 416/96 root 74% scratch 140 GB DRAININ
    epyc14 admits 434 GB (avail 676, reserve 0, fresh 0, peak 148.6) load 63/96 run 18 threads 546/96 root 71% scratch 72 GB DRAINING (72 of 90 GB, new job dirs ref
    intel3 admits 289 GB (avail 443, reserve 0, fresh 0, peak 300.3) load 67/112 run 26 threads 451/112 root 72% scratch 127 GB DRAINING (127 of 150 GB, new job dir
    next 16-thread 32 GB job: no eligible host

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 11:00:07 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 5 would-b
    2026-12-25 11:00:07 PST AUTOPILOT: KIT-WAVE NO-LAUNCH s81: 8 eligible row(s), 0 scheduled this tick; skipped: 219x counted by the sign-off counter; 46x die-owned hold: owner=COORD eta=2026-12-13 12:00
    2026-12-25 11:00:07 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-25 11:00:07 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 0 scheduled this tick
    2026-12-25 11:00:07 PST AUTOPILOT: KIT-WAVE NO-LAUNCH s81_head: 6 eligible row(s), 0 scheduled this tick; skipped: 9x counted by the sign-off counter; 9x outside configured only_items; 6x DRAIN-HOLD e
    2026-12-25 11:00:08 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4993 (every 3, rt tools:3c0eb2): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 10:34 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-2200801-1798223587 on outgoing-giraffe: rc=143 after 113 s, ended 18:34:56, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/t30/mk2.log, cmd: --mem 40 --threads 12 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/t30 -- bash /srv/opentallas-scratch | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | 
- 2026-12-25 10:36 PST DIED [C1X-A] ot-run oth-ubuntu-2619112-1798222373 on civil-redfish: rc=102 after 1397 s, ended 18:36:07, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n2/r1_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n2/r1_ot_s81sl_leaf__t21 -- env RT | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./reh.
- 2026-12-25 10:36 PST DIED [C1X-A] ot-run oth-ubuntu-2619106-1798222373 on civil-redfish: rc=102 after 1402 s, ended 18:36:12, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n2/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n2/r1_dsdv_slice_c1x_C__t5 -- env  | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./re
- 2026-12-25 10:37 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-2532226 on loved-redfish: rc=78 after 4 s, ended 18:37:24, log none, cmd: --mem 24 --threads 6 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/rstq/on -- bash /dev/shm/s81rtl_glue/rq.sh on | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (136 of 150 GB scratch free); a draining host takes n
- 2026-12-25 10:37 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-2532899 on loved-redfish: rc=78 after 3 s, ended 18:37:25, log none, cmd: --mem 24 --threads 6 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/rstq/off -- bash /dev/shm/s81rtl_glue/rq.sh off | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (135 of 150 GB scratch free); a draining host takes n
- 2026-12-25 10:37 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-2534495 on loved-redfish: rc=78 after 5 s, ended 18:37:29, log none, cmd: --mem 24 --threads 6 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/rstq/alone -- bash /dev/shm/s81rtl_glue/rq.sh alone | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (135 of 150 GB scratch free); a draining host takes n
- 2026-12-25 10:37 PST DIED [S81-RTL-MAIN] ot-run otrun-loved-redfish-2536107 on loved-redfish: rc=78 after 5 s, ended 18:37:31, log none, cmd: --mem 24 --threads 6 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/rstq/late -- bash /dev/shm/s81rtl_glue/rq.sh late | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (135 of 150 GB scratch free); a draining host takes n
- 2026-12-25 10:40 PST DIED [SVC-RTL] ot-run oth-ubuntu-802998-1798223863 on ubuntu: rc=1 after 166 s, ended 10:40:18, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6 -- bash /dev/shm/SVC-RTL-tb/t2v6.sh ela | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./CHAIN.log: 2026-12-25T18:40:17Z STOP el
- 2026-12-25 10:40 PST DIED [hub-coord] ot-run oth-ubuntu-748119-1798223776 on tolerant-swine: rc=1 after 265 s, ended 10:40:28, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/c7.log, cmd: --mem 8 --threads 4 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2b/job_c7 --hosts epyc13 -- env OT_LANE=S81-COL bash /sr | class=RUNTIME-INPUT-MISSING cause=sha256sum: /
- 2026-12-25 10:42 PST DIED [QC-SIGN-B] ot-run oth-ubuntu-3662226-1798222039 on mighty-parakeet: rc=1 after 2108 s, ended 18:42:20, log /srv/opentallas-scratch2/claude/QC-SIGN-B/pv94/fit/sub.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-SIGN-B/pv94/fit --mem 16 --threads 2 --max-wait 5400 -- bash /srv/open | class=DESIGN-FAIL cause=PGPINFIT FAIL checked 78395 bad 9128 cores {'qfd_til
- 2026-12-25 10:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 158 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 10:45 PST DIED [KV-HUBS] ot-run oth-ubuntu-346031-1798223274 on mighty-parakeet: rc=1 after 1051 s, ended 18:45:19, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubWo_h8aq.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubWo_h8aq -- bash /srv/opentallas-scratch2/claude/KV | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate_pre LIS
- 2026-12-25 10:45 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_head_eighth_e0__216x216 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 52 timing-driven passes (> 8); render host-unfit: /srv/opentallas-scratch2 has 74 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are
- 2026-12-25 10:46 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3560329 on ubuntu: rc=78 after 6 s, ended 10:46:01, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (149 of 15
- 2026-12-25 10:46 PST DIED [SVC-RTL] ot-run oth-ubuntu-3149467-1798223432 on ubuntu: rc=78 after 951 s, ended 10:46:15, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_st2.out, cmd: --hosts intel2 --mem 14 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/cl/runst.sh | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run status 255)
- 2026-12-25 10:46 PST DIED [SVC-RTL] ot-run oth-ubuntu-3650750-1798223859 on ubuntu: rc=78 after 525 s, ended 10:46:15, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_sf.out, cmd: --hosts intel2 --mem 8 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/cl/runsf.sh | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run status 255)
- 2026-12-25 10:46 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 1 kit-class(es): kit gate_b.ys [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 10:46 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2902847-1798224397 on loved-redfish: rc=1 after 15 s, ended 18:46:44 env=wave+15, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/h9e/chk/a4f/out, cmd: --mem 40 --threads 8 --disk 5 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/h9e/chk/a4f -- bash /srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./full/TT.log: Run 'dock
- 2026-12-25 10:47 PST DIED [C1X-A] ot-run oth-ubuntu-3836423-1798224279 on civil-redfish: rc=102 after 172 s, ended 18:47:27, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f6f/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f6f/r1_dsdv_slice_c1x_C__t5 -- env RT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: 
- 2026-12-25 10:47 PST DIED [C1X-A] ot-run oth-ubuntu-3105599-1798223124 on civil-redfish: rc=102 after 1330 s, ended 18:47:29, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r2_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r2_dsdv_slice_c1x_C__t5 -- env  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bin
- 2026-12-25 10:47 PST DIED [C1X-A] ot-run oth-ubuntu-3105900-1798223125 on civil-redfish: rc=102 after 1332 s, ended 18:47:31, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r2_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r2_ot_s81sl_leaf__t21 -- env RT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind:
- 2026-12-25 10:47 PST DIED [C1X-A] ot-run oth-ubuntu-3836963-1798224279 on civil-redfish: rc=102 after 180 s, ended 18:47:35, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f6f/r1_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f6f/r1_ot_s81sl_leaf__t21 -- env RT=/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: RE
- 2026-12-25 10:48 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-1373465-1798224508 on mighty-parakeet: rc=10 after 12 s, ended 18:48:33 env=wave+6, log none, cmd: --mem 16 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/rstq/on -- bash /dev/shm/s81rtl_glue/syn/k1/gen/run_k | class=SETUP cause=command could not start (rc 10)
- 2026-12-25 10:48 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-1375649-1798224509 on mighty-parakeet: rc=10 after 11 s, ended 18:48:34 env=wave+6, log none, cmd: --mem 16 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/rstq/off -- bash /dev/shm/s81rtl_glue/syn/k0/gen/run_ | class=SETUP cause=command could not start (rc 10)
- 2026-12-25 10:48 PST DIED [SVC-RTL] ot-run oth-ubuntu-282259-1798224503 on ubuntu: rc=78 after 34 s, ended 10:48:51, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rd4.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/g_rd.sh | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run status 255)
- 2026-12-25 10:49 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1940414-1798222985 on loved-redfish: rc=1 after 1586 s, ended 18:49:20, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_ms.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./r3_ms.log: FileNotFou
- 2026-12-25 10:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 10:50 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3598582 on ubuntu: rc=78 after 7 s, ended 10:50:19, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (145 of 15
- 2026-12-25 10:51 PST ALERT [FLOW-HEALTH-1 -> COORD, COORD] kit_wave.json DRIFT in die(s) s81: the working autopilot/kit_wave.json (sha1 e1fce312db5e) differs from origin/coord/state for 2 ticks (6 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json
- 2026-12-25 10:51 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-2458744-1798220475 on mighty-parakeet: rc=7 after 4240 s, ended 18:51:43, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/trial/bind.log, cmd: --mem 75 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/trial --hosts epyc13 --strict-host -- env PRECHECKED=1 bash bindG | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: 18:51Z STOP bin
- 2026-12-25 10:52 PST DIED [S81-LEAF] ot-run oth-ubuntu-2853701-1798214546 on mighty-parakeet: rc=1 after 10177 s, ended 18:51:58, log /srv/opentallas-scratch3/claude/S81-LEAF/mdrc/t60/mdrc.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch3/claude/S81-LEAF/mdrc/t60 --mem 60 --threads 16 -- python3 -I /srv/opentallas-scr | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./mdrc.log: MDRC_RECORD FAIL {"desi
- 2026-12-25 10:52 PST DIED [IQ-LEPW-KV512] ot-run otrun-loved-redfish-3117800 on loved-redfish: rc=1 after 0 s, ended 18:52:06, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3b_lw.out, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 --log /srv/opentallas-scratch2/clau | class=SETUP cause=died after 0 s with no log: the command failed at start (rc
- 2026-12-25 10:52 PST DIED [IQ-LEPW-KV512] ot-run otrun-loved-redfish-3117830 on loved-redfish: rc=1 after 0 s, ended 18:52:06, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3b_iq.out, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 --log /srv/opentallas-scratch2/clau | class=SETUP cause=died after 0 s with no log: the command failed at start (rc
- 2026-12-25 10:52 PST DIED [hub-coord] ot-run otrun-tolerant-swine-578987 on tolerant-swine: rc=78 after 11 s, ended 10:52:11, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/mdm_clac068e56.log, cmd: --mem 55 --threads 16 --disk 5 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/mem --hosts epyc13 -- env OT_LANE=S81-COL MDRC_MEM=/dev/sh | class=NOT-RUN cause=NOT-RUN SETUP: 
- 2026-12-25 10:52 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3616775 on ubuntu: rc=78 after 6 s, ended 10:52:25, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/t2v6m_elab.submit, cmd: --mem 60 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/t2v6m -- bash /dev/shm/SVC-RTL-tb/t2v6.sh el | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (143 of 15
- 2026-12-25 10:52 PST DIED [SVC-RTL] ot-run oth-ubuntu-133181-1798224382 on ubuntu: rc=78 after 388 s, ended 10:52:45, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_st3.out, cmd: --hosts intel2 --mem 12 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/cl/runst3.sh | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run status 255)
- 2026-12-25 10:53 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-4121151 on civil-redfish: rc=78 after 2 s, ended 18:53:25, log /srv/opentallas-scratch2/claude/SVC-LO-A/w22logs/t7.log, cmd: --hosts epyc10 --strict-host --mem 16 --threads 4 --dir /srv/opentallas-scratch/claude/SVC-LO-A/w22taps/job_t7 -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (66 of 1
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

