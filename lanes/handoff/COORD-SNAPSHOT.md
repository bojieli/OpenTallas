# COORD snapshot 2026-12-25 12:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3d23bd29bdd2

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- SVC-RTL agent ? last post 2026-12-25 12:14 DIED
- S81-SLICE agent ? last post 2026-12-25 12:13 DIED
- FLEET-FIX agent ? last post 2026-12-25 12:09 KEEP-SWEEP
- MERGE-QUEUE-1 agent ? last post 2026-12-25 12:07 STATE
- S81-LEAF-REBUILD agent ? last post 2026-12-25 12:06 DIED
- SMELL-WATCH agent ? last post 2026-12-25 12:01 SMELL
- AUTO-CLEAN agent ? last post 2026-12-25 12:00 ALERT
- SVC-LO-C agent ? last post 2026-12-25 11:59 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 11:59 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 11:56 STATUS
- S81-LEAF-LIBS agent ? last post 2026-12-25 11:56 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 11:53 DIED
- C1X-A agent ? last post 2026-12-25 11:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 11:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-25 11:45 STATE
- hub-coord agent ? last post 2026-12-25 11:40 DIED
- SVC-HI agent ? last post 2026-12-25 11:38 DIED
- S81-LEAF agent ? last post 2026-12-25 11:34 DIED
- KV-HUBS agent ? last post 2026-12-25 11:28 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 11:26 DIED
- QC-SIGN-B agent ? last post 2026-12-25 11:26 DIED
- C3X-LEPE agent ? last post 2026-12-25 11:25 DIED
- DIE-S81 agent ? last post 2026-12-25 11:23 DIED
- TOOLFIX agent ? last post 2026-12-25 11:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 11:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-25 11:17 ALERT
- QC-REBUILD-B agent ? last post 2026-12-25 11:13 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 11:10 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 11:01 DIED
- SVC-LO-B agent ? last post 2026-12-25 11:00 DIED
- TOOLFIX-O agent ? last post 2026-12-25 11:00 DIED
- C1X-B agent ? last post 2026-12-25 10:57 DIED
- SVC-LO-A agent ? last post 2026-12-25 10:54 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 10:51 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 10:51 ALERT
- S81-RTL-MAIN agent ? last post 2026-12-25 10:48 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-25 10:29 DIED
- S81-SLICE-SVCHI agent ? last post 2026-12-25 10:26 DIED
- private agent ? last post 2026-12-25 10:16 DIED
- S81-STREET agent ? last post 2026-12-25 10:09 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 10:04 DIED
- S81-LEPW-ROW agent ? last post 2026-12-25 10:01 DIED
- S81-LEAF-RING agent ? last post 2026-12-25 09:59 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 09:52 DIED
- DIE-QC2 agent ? last post 2026-12-25 09:24 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 12:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 77 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (350.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (350.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (350.4h) · owner S81-INT-R3
- [ ] STALE.KV 73 (cores 1, types 72) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 21, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1115.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (350.4h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (350.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (349h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (320.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (281.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (210.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4381 commits / missing none
- TOOLS-LAG qwen_kvsys 4379 commits / missing none
- TOOLS-LAG s81 4381 commits / missing none
- TOOLS-LAG s81_head 166 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 12:05 | tolera L145.92/112 units0 free172G | loved- L174.23/96 units35 free139G | outgoi L168.68/96 units21 free71G | renewe L73.50/96 units10 free114G | civil- L24.74/96 units9 free142G | mighty L91.26/96 units44 free148G | exact- L77.31/96 units21 free92G | helped L88.74/112 units22 free152G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  406G   39G  92% /
    12:15:43 up 62 days,  7:55, 253 users,  load average: 94.47, 107.85, 110.39

## ot-run status
    ot-run status: localhost admits 133 GB (avail 371, reserve 0, fresh 0, peak 140.9) load 94/112 run 25 threads 577/112 root 92% scratch 165 GB
    epyc7 admits 18 GB (avail 151, reserve 49.7, fresh 0, peak 35.6) load 201/96 run 30 threads 375/96 root 79% scratch 135 GB DRAINING (135 of 150 GB, new job dirs
    epyc8 admits 535 GB (avail 702, reserve 0, fresh 0, peak 541.2) load 46/96 run 16 threads 314/96 root 74% scratch 69 GB DRAINING (69 of 90 GB, new job dirs refu
    epyc9 admits 645 GB (avail 728, reserve 0, fresh 0, peak 136.7) load 32/96 run 7 threads 360/96 root 79% scratch 148 GB DRAINING (148 of 150 GB, new job dirs re
    epyc10 admits 624 GB (avail 758, reserve 0, fresh 0, peak 224.3) load 48/96 run 22 threads 321/96 root 65% scratch 255 GB
    epyc13 admits 89 GB (avail 223, reserve 0, fresh 8, peak 76.8) load 87/96 run 41 threads 379/96 root 74% scratch 160 GB
    epyc14 admits 407 GB (avail 549, reserve 0, fresh 0, peak 131.7) load 78/96 run 19 threads 637/96 root 71% scratch 89 GB DRAINING (89 of 90 GB, new job dirs ref
    intel3 admits 185 GB (avail 355, reserve 0, fresh 0, peak 99.1) load 131/112 run 24 threads 406/112 root 72% scratch 148 GB DRAINING (148 of 150 GB, new job dir
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 12:11:30 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 12:11:30 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_su_l0__cl1e5219ea: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-25 12:11:31 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 5003 (every 3, rt tools:f3c61c): last measurement reused
    2026-12-25 12:12:31 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 56.0s (after 27 launch(es))
    2026-12-25 12:12:33 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 12:12:53 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 350.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 350.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 11:31 PST DIED [C1X-A] ot-run oth-ubuntu-520461-1798225685 on civil-redfish: rc=102 after 1425 s, ended 19:31:47, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7n/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7n/r1_dsdv_slice_c1x_C__t5 -- env RT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: 
- 2026-12-25 11:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 112 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 31, 'KEEP': 4, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 663214 otrun [NO-PROGRESS: no new non-iteration log line for 18.3 h] REPORT-ONLY: lane-own kit (Q; epyc9 festive_antonelli f_lk_phase.eq_ok [NO-PROGRESS: no new non-iteration l
- 2026-12-25 11:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] dsdv_eng_rr_e_hw16: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: overflow 37869 at round 10 > 1000; grt rounds 2 overflow 5:22736 -> 10:37869). Label only, the job keeps running; no unchanged retry.
- 2026-12-25 11:32 PST DIED [C1X-A] ot-run oth-ubuntu-520465-1798225685 on civil-redfish: rc=102 after 1446 s, ended 19:32:08, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7n/r1_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7n/r1_ot_s81sl_leaf__t21 -- env RT=/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: RE
- 2026-12-25 11:32 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 19:32Z: MemAvailable 760 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 11:32 PST DIED [KV-HG] ot-run oth-ubuntu-100833-1798226465 on loved-redfish: rc=2 after 682 s, ended 19:32:15, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_hub_C.q6.run.log, cmd: --hosts epyc7 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HG/bind -- bash hubbind.sh /srv/opentallas-scratch | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./kv3_hub_C.q6.run.log: HOOKC
- 2026-12-25 11:33 PST DIED [SVC-LO-C] ot-run otrun-mighty-parakeet-3495650 on mighty-parakeet: rc=78 after 4 s, ended 19:33:12, log /srv/opentallas-scratch2/claude/SVC-LO-C/dry/on.log, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/dry/job_on -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (148 of 
- 2026-12-25 11:33 PST DIED [SVC-LO-C] ot-run otrun-mighty-parakeet-3495653 on mighty-parakeet: rc=78 after 4 s, ended 19:33:12, log /srv/opentallas-scratch2/claude/SVC-LO-C/dry/off.log, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/dry/job_off -- bash /srv/opentallas-scratch | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc13 DRAINING (148 of
- 2026-12-25 11:33 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-1022364-1798226921 on outgoing-giraffe: rc=143 after 323 s, ended 19:33:58, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/vfy/run3.log, cmd: --mem 16 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/vfy -- env COUNT= bash /srv/opentall | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped |
- 2026-12-25 11:34 PST DIED [S81-LEAF] ot-run oth-ubuntu-3352706-1798227003 on mighty-parakeet: rc=143 after 287 s, ended 19:34:43, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t29/rdy30.log, cmd: --mem 24 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t29 -- bash rdy30.sh | class=CANCEL cause=OT-RUN-EVIDENCE ./R30/t67.rdy.log: Terminated
- 2026-12-25 11:35 PST DIED [SVC-LO-C] ot-run otrun-loved-redfish-949005 on loved-redfish: rc=78 after 18 s, ended 19:35:47, log /srv/opentallas-scratch2/claude/SVC-LO-C/dry/dry.log, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/dry/job -- bash -c bash /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-LO-C/dry/job
- 2026-12-25 11:37 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2064): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-10219
- 2026-12-25 11:38 PST DIED [SVC-HI] ot-run oth-ubuntu-1623293-1798227404 on civil-redfish: rc=143 after 100 s, ended 19:38:21, log /srv/opentallas-scratch2/claude/SVC-HI/cut/fin_t6.log, cmd: --mem 28 --threads 3 --dir /srv/opentallas-scratch2/claude/SVC-HI/cut --hosts epyc10 -- bash fin.sh t6 c3 0xCA86 dem/t6_new7/inst.gz dem/t6_ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./go_t1c2.l
- 2026-12-25 11:40 PST DIED [SVC-RTL] ot-run oth-ubuntu-3801670-1798226984 on ubuntu: rc=143 after 626 s, ended 11:40:05, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rdl.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- env OPTS=OT_SVC_ATT_RDPIPE MUT1=OT_SVC | class=CANCEL cause=OT-RUN-EVIDENCE ./rd/lib.log: make: *** [/home/ubuntu/.local/opental
- 2026-12-25 11:40 PST DIED [hub-coord] ot-run oth-ubuntu-1608368-1798213010 on tolerant-swine: rc=1 after 14604 s, ended 11:40:11, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/md_pvec137455.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/mem --hosts epyc10 -- env OT_LANE=S81-COL bash /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-25 11:41 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-937669-1798227319 on loved-redfish: rc=143 after 517 s, ended 19:41:55, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3b_kv.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./r3b_kv.log: Terminated bash /srv/op
- 2026-12-25 11:44 PST DIED [SVC-LO-C] ot-run oth-ubuntu-1512504-1798227815 on loved-redfish: rc=4 after 45 s, ended 19:44:07, log /srv/opentallas-scratch2/claude/SVC-LO-C/dry/dry2.log, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/dry/job2 -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=PermissionError: [Errno 13] Permission denied: '/srv/opentallas-scra
- 2026-12-25 11:44 PST DIED [SVC-LO-C] ot-run oth-ubuntu-1550115-1798227846 on loved-redfish: rc=3 after 30 s, ended 19:44:22, log /srv/opentallas-scratch2/claude/SVC-LO-C/dry/dry2.log, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/dry/job2 -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=cp: cannot create regular file '/srv/opentallas-scratch2/claude/SVC-
- 2026-12-25 11:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 218 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 11:46 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbn_q01__cld9ff4c40 deck_pin [SILENT] epyc7: log silent 3.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 11:46 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 1 kit-class(es): out landing [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 11:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 138 containers {'NO-PROGRESS': 3, 'YOUNG': 93, 'NO-DATA': 32, 'KEEP': 4, 'PROGRESS': 6}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 663214 otrun [NO-PROGRESS: no new non-iteration log line for 18.5 h] REPORT-ONLY: lane-own kit (p; epyc9 festive_antonelli f_lk_phase.eq_ok [NO-PROGRESS: no new non-iteration log line for 15.3 
- 2026-12-25 11:47 PST DIED [SVC-RTL] ot-run oth-ubuntu-586089-1798227727 on ubuntu: rc=143 after 346 s, ended 11:47:48, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rsb1.out, cmd: --hosts intel2 --mem 25 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /srv/opentallas-scratch2/claude/S | class=CANCEL cause=OT-RUN-EVIDENCE ./rd/rsb1/build.log: make: *** [/home/ubuntu/.local/
- 2026-12-25 11:49 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-766627-1798221894 on tolerant-swine: rc=1 after 6261 s, ended 11:49:13, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/ot_v41_bf_col3_c/otrun.log, cmd: --mem 12 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/ot_v41_bf_col3_c -- env | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco0.log: Exi
- 2026-12-25 11:49 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1457111-1798227771 on loved-redfish: rc=143 after 423 s, ended 19:49:41, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r4_lw.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./r4_lw.log: Terminated bash /srv/ope
- 2026-12-25 11:51 PST DIED [C1X-A] ot-run oth-ubuntu-1502924-1798227809 on loved-redfish: rc=102 after 474 s, ended 19:51:09, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10a/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 12 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10a/r1_dsdv_slice_c1x_C__t5 -- env RT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind:
- 2026-12-25 11:51 PST DIED [S81-SLICE] ot-run oth-ubuntu-121573-1798228229 on mighty-parakeet: rc=1 after 63 s, ended 19:51:27, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l5f/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l5f -- bash /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netlist must b
- 2026-12-25 11:51 PST DIED [S81-SLICE] ot-run oth-ubuntu-122757-1798228230 on mighty-parakeet: rc=1 after 71 s, ended 19:51:35, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l4r/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l4r -- bash /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netlist must b
- 2026-12-25 11:51 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 11:51 PST DIED [S81-SLICE] ot-run oth-ubuntu-123423-1798228230 on mighty-parakeet: rc=1 after 83 s, ended 19:51:47, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_dsrom_su_hcpost_lane_pr/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_dsrom_su_hcpost_lane_pr - | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --ne
- 2026-12-25 11:52 PST DIED [S81-SLICE] ot-run oth-ubuntu-124175-1798228230 on mighty-parakeet: rc=1 after 108 s, ended 19:52:12, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_ve_m__plan/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_ve_m__plan -- bash  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netlist 
- 2026-12-25 11:52 PST DIED [S81-SLICE] ot-run oth-ubuntu-124221-1798228230 on mighty-parakeet: rc=1 after 108 s, ended 19:52:12, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsfd_su_t_rxsf/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsfd_su_t_rxsf -- bash /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netlist must 
- 2026-12-25 11:52 PST DIED [C1X-A] ot-run oth-ubuntu-1510790-1798227814 on loved-redfish: rc=102 after 546 s, ended 19:52:22, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10b/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 12 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f10b/r1_dsdv_slice_c1x_C__t5 -- env RT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind:
- 2026-12-25 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 11:52 PST: 126 running jobs, PROGRESSING 118, PLATEAU 0, SLOW 1, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 11:52 PST DIED [S81-SLICE] ot-run oth-ubuntu-184595-1798228299 on mighty-parakeet: rc=1 after 67 s, ended 19:52:43, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_vs__plan/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_vs__plan -- bash /s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netlist mus
- 2026-12-25 11:53 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3169568-1798224813 on loved-redfish: rc=143 after 3592 s, ended 19:53:15, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3b_lw.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./r3b_lw.log: Terminated bash /srv/
- 2026-12-25 11:53 PST DIED [S81-SLICE] ot-run oth-ubuntu-193318-1798228311 on mighty-parakeet: rc=1 after 76 s, ended 19:53:03, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_vq/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_vq -- bash /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netlist must be i
- 2026-12-25 11:53 PST DIED [S81-SLICE] ot-run oth-ubuntu-177235-1798228292 on mighty-parakeet: rc=1 after 132 s, ended 19:53:39, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_ve_s__plan/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81sl_ve_s__plan -- bash  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lec.log: --netlist 
- 2026-12-25 11:53 PST DIED [SVC-RTL] ot-run oth-ubuntu-1150542-1798228180 on ubuntu: rc=143 after 240 s, ended 11:53:36, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_sms_l.out, cmd: --hosts intel2 --mem 15 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /srv/opentallas-scratch2/claude/S | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./rd/sms_l/
- 2026-12-25 11:56 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 11:56 PST DIED [S81-LEAF-LIBS] ot-run otrun-tolerant-swine-1715547 on tolerant-swine: rc=78 after 4 s, ended 11:56:54, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pins/log/ot_s81sl_leaf__t74.log, cmd: --mem 8 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/job34/pin_ot_s81sl_leaf__t74 - | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-25 11:56 PST DIED [S81-LEAF-LIBS] ot-run otrun-tolerant-swine-1715422 on tolerant-swine: rc=78 after 4 s, ended 11:56:54, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pins/log/ot_s81sl_leaf__t27.log, cmd: --mem 8 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/job34/pin_ot_s81sl_leaf__t27 - | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-25 11:59 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1936827-1798228756 on tolerant-swine: rc=3 after 8 s, ended 11:59:19, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/dsdv_bksel_c-714ddd43c267/dt.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/dsdv_bksel_c-714ddd43c267 --mem 64 --threads 8 --disk 1  | class=SETUP cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH 
- 2026-12-25 11:59 PST DIED [SVC-LO-C] ot-run otrun-loved-redfish-2552044 on loved-redfish: rc=78 after 3 s, ended 19:59:53, log /srv/opentallas-scratch2/claude/SVC-LO-C/row12/w1_fin.log, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/row12/k_w1 -- bash /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (138 of
- 2026-12-25 12:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 233 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 12:01 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbx_q10__cl89936551_h shorts [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 12:01 PST DIED [SVC-RTL] ot-run oth-ubuntu-1798000-1798228666 on ubuntu: rc=1 after 210 s, ended 12:01:10, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rsb2.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /srv/opentallas-scratch2/claude/S | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rd/rsb2/build.log: %Error: Command Failed ulimi
- 2026-12-25 12:05 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 20:05Z: MemAvailable 827 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 12:06 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-2903070-1798229146 on outgoing-giraffe: rc=143 after 57 s, ended 20:06:40, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/t30/mk17.log, cmd: --mem 16 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/t30 -- bash /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | 
- 2026-12-25 12:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 12:08 PST DIED [S81-SLICE] ot-run oth-ubuntu-870850-1798228950 on mighty-parakeet: rc=1 after 346 s, ended 20:08:11, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/CONTROL_xoff8_as_xoff0/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/CONTROL_xoff8_as_xoff0 -- ba | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC KE
- 2026-12-25 12:08 PST DIED [S81-SLICE] ot-run oth-ubuntu-755544-1798228853 on mighty-parakeet: rc=1 after 485 s, ended 20:08:54, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l1c/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/dsdv_gunit_l1c -- bash /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC NOT EQUIVA
- 2026-12-25 12:09 PST DIED [SVC-RTL] ot-run oth-ubuntu-2822112-1798229343 on ubuntu: rc=1 after 12 s, ended 12:09:07, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_ys.out, cmd: --hosts intel2 --mem 20 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt/jobs -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=/srv/opentallas-scratch2/claude/SVC-RTL/h2_topt/lx/lint/att.sv:862: 
- 2026-12-25 12:09 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2070): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-10219
- 2026-12-25 12:09 PST DIED [SVC-RTL] ot-run oth-ubuntu-2998014-1798229281 on loved-redfish: rc=143 after 94 s, ended 20:09:24, log /srv/opentallas-scratch2/claude/SVC-RTL/deadin_t29v2/run.log, cmd: --mem 20 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/deadin_t29v2 -- bash /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./ru
- 2026-12-25 12:09 PST DIED [SVC-RTL] ot-run oth-ubuntu-2887307-1798229395 on ubuntu: rc=1 after 10 s, ended 12:09:58, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_ys.out, cmd: --hosts intel2 --mem 20 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt/jobs -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=/srv/opentallas-scratch2/claude/SVC-RTL/h2_topt/lx/lint/att.sv:890: 
- 2026-12-25 12:13 PST DIED [SVC-RTL] ot-run oth-ubuntu-1476032-1798228432 on ubuntu: rc=143 after 1178 s, ended 12:13:26, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rdf.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /srv/opentallas-scratch2/claude/S | class=CANCEL cause=OT-RUN-EVIDENCE ./rd/rdf/pre.log: make[1]: *** [/srv/opentallas-scr
- 2026-12-25 12:13 PST DIED [S81-SLICE] ot-run oth-ubuntu-1162441-1798229268 on mighty-parakeet: rc=1 after 367 s, ended 20:13:50, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/CONTROL_bf_without_defines/otrun.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/CONTROL_bf_without_defines - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: L
- 2026-12-25 12:14 PST DIED [SVC-RTL] ot-run otrun-ubuntu-188116 on ubuntu: rc=78 after 2 s, ended 12:14:16, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e10b.res, cmd: --mem 16 --disk 1 --threads 8 --dir /srv/opentallas-scratch3/claude/SVC-RTL/h1run --hosts epyc10 -- bash -c for i in 1 2; do bash /dev/shm/S | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (8 of 150 GB scra
- 2026-12-25 12:14 PST DIED [SVC-RTL] ot-run otrun-ubuntu-188115 on ubuntu: rc=78 after 2 s, ended 12:14:16, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e10a.res, cmd: --mem 150 --disk 1 --threads 32 --dir /srv/opentallas-scratch3/claude/SVC-RTL/h1run --hosts epyc10 -- bash -c for i in 1 2 3 4 5 6 7 8; do b | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (8 of 150 GB scra

