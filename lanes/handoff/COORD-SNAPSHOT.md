# COORD snapshot 2026-12-25 10:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b092428bde25

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- QC-SIGN-B agent ? last post 2026-12-25 10:42 DIED
- hub-coord agent ? last post 2026-12-25 10:40 DIED
- SVC-RTL agent ? last post 2026-12-25 10:40 DIED
- S81-RTL-MAIN agent ? last post 2026-12-25 10:37 DIED
- C1X-A agent ? last post 2026-12-25 10:36 DIED
- S81-LEAF-REBUILD agent ? last post 2026-12-25 10:34 DIED
- FLEET-FIX agent ? last post 2026-12-25 10:33 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-25 10:31 SMELL
- SVC-HI agent ? last post 2026-12-25 10:31 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 10:30 DIED
- AUTO-CLEAN agent ? last post 2026-12-25 10:30 ALERT
- S81-LEAF-TIMING agent ? last post 2026-12-25 10:29 DIED
- KV-HUBS agent ? last post 2026-12-25 10:27 DIED
- S81-SLICE-SVCHI agent ? last post 2026-12-25 10:26 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 10:21 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 10:19 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 10:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 10:17 HOURLY
- S81-LEAF agent ? last post 2026-12-25 10:17 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 10:17 DIED
- private agent ? last post 2026-12-25 10:16 DIED
- C1X-B agent ? last post 2026-12-25 10:14 DIED
- S81-STREET agent ? last post 2026-12-25 10:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 10:07 STATE
- DIE-HEAD-QC agent ? last post 2026-12-25 10:04 DIED
- TOOLFIX agent ? last post 2026-12-25 10:03 DIED
- S81-LEPW-ROW agent ? last post 2026-12-25 10:01 DIED
- S81-LEAF-RING agent ? last post 2026-12-25 09:59 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 09:52 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 09:52 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-25 09:52 STATE
- SVC-LO-A agent ? last post 2026-12-25 09:50 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 09:48 DIED
- DIE-QC2 agent ? last post 2026-12-25 09:24 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 09:18 DIED
- COUNT agent ? last post 2026-12-25 09:05 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 09:00 STATE
- KV-HUB-HGI agent ? last post 2026-12-25 08:59 DIED
- DRC-FIX agent ? last post 2026-12-25 08:56 DIED
- DIE-S81 agent ? last post 2026-12-25 08:31 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 08:29 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 08:26 ALERT
- S81-GUNIT-SCAN agent ? last post 2026-12-25 08:19 DIED
- SVC-LO-C agent ? last post 2026-12-25 08:13 DIED
- hub-git-sync agent ? last post 2026-12-25 08:12 FLEET
- QC-REBUILD-A agent ? last post 2026-12-25 07:59 DIED
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 10:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 77 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (348.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (348.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (348.9h) · owner S81-INT-R3
- [ ] STALE.KV 73 (cores 0, types 73) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 22, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1114.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (348.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (347.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (319h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (279.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4256 commits / missing none
- TOOLS-LAG qwen_kvsys 4256 commits / missing none
- TOOLS-LAG s81 4256 commits / missing none
- TOOLS-LAG s81_head 182 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 10:05 | tolera L25.21/112 units0 free131G | loved- L67.04/96 units20 free146G | outgoi L104.40/96 units32 free73G | renewe L167.20/96 units29 free71G | civil- L74.72/96 units32 free113G | mighty L126.48/96 units44 free192G | exact- L97.09/96 units29 free80G | helped L92.27/112 units17 free107G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  405G   40G  92% /
    10:45:31 up 62 days,  6:25, 234 users,  load average: 118.48, 160.35, 147.62

## ot-run status
    ot-run status: localhost admits 129 GB (avail 258, reserve 0, fresh 0, peak 194.6) load 118/112 run 16 threads 698/112 root 92% scratch 177 GB
    epyc7 admits 92 GB (avail 347, reserve 131, fresh 0, peak 75.7) load 191/96 run 23 threads 273/96 root 79% scratch 120 GB DRAINING (120 of 150 GB, new job dirs 
    epyc8 admits 554 GB (avail 731, reserve 0, fresh 0, peak 85.5) load 50/96 run 13 threads 354/96 root 73% scratch 58 GB DRAINING (58 of 90 GB, new job dirs refus
    epyc9 admits 424 GB (avail 530, reserve 0, fresh 0, peak 99.2) load 137/96 run 19 threads 369/96 root 77% scratch 73 GB DRAINING (73 of 150 GB, new job dirs ref
    epyc10 admits 505 GB (avail 634, reserve 0, fresh 0, peak 1158.1) load 87/96 run 49 threads 705/96 root 65% scratch 70 GB DRAINING (70 of 150 GB, new job dirs r
    epyc13 admits 0 GB (avail 194, reserve 102.5, fresh 14, peak 27) load 148/96 waiters 2:64 GB oldest 0.0 h run 47 threads 488/96 root 74% scratch 150 GB
    epyc14 admits 389 GB (avail 633, reserve 0, fresh 0, peak 400.8) load 81/96 run 23 threads 580/96 root 71% scratch 65 GB DRAINING (65 of 90 GB, new job dirs ref
    intel3 admits 142 GB (avail 294, reserve 0, fresh 0, peak 358.3) load 152/112 run 30 threads 470/112 root 72% scratch 130 GB DRAINING (130 of 150 GB, new job di
    next 16-thread 32 GB job -> epyc13 (would queue)

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 10:44:48 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-25 10:44:48 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-25 10:44:51 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-25 10:45:13 PST AUTOPILOT: KIT-WAVE GEN-DISK-LOW epyc8=59 GB < 60: new/restaged attempts go to gen hosts with room (KW-FIX-24)
    2026-12-25 10:45:24 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-25 10:45:24 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 10:09 PST DIED [S81-STREET] ot-run oth-ubuntu-3737965-1798222137 on mighty-parakeet: rc=1 after 12 s, ended 18:09:06 env=wave+9, log /srv/opentallas-scratch2/claude/S81-STREET/st/ev_leaf.log, cmd: --mem 40 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-STREET/st -- bash /srv/opentallas-scratch2/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ev_leaf.log: EV-STOP no 3_
- 2026-12-25 10:09 PST DIED [KV-HUBS] ot-run oth-ubuntu-3422420-1798221697 on mighty-parakeet: rc=1 after 504 s, ended 18:09:52, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2p.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2p -- bash /srv/opentallas-scratch2/claude/KV-H | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./hook_check.log: FileNotF
- 2026-12-25 10:11 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3245496 on ubuntu: rc=78 after 0 s, ended 10:11:07, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rd.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /dev/shm/SVC-RTL-H2 -- bash /dev/shm/SVC-RTL-H2/j2.sh rd OT_SVC_ATT_RDPIPE OT_SVC_ATT_RDP | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL-H2 is under /dev/shm, a RAM filesystem (its recor
- 2026-12-25 10:11 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3245494 on ubuntu: rc=78 after 0 s, ended 10:11:07, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_mem1.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /dev/shm/SVC-RTL-H2 -- bash /dev/shm/SVC-RTL-H2/j1.sh 1 | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL-H2 is under /dev/shm, a RAM filesystem (its records spend memory and its disk h
- 2026-12-25 10:12 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1473415-1798222303 on loved-redfish: rc=1 after 25 s, ended 18:12:05, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_ms.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./r3_ms.log: FileNotFoundError: [Errno 2]
- 2026-12-25 10:12 PST DIED [C1X-B] ot-run otrun-outgoing-giraffe-1451860 on outgoing-giraffe: rc=78 after 0 s, ended 18:12:47 env=wave+6, log none, cmd: --mem 38 --threads 6 --dir /dev/shm/C1X-B/kit_c1xr7cs/gen/dsdv_slice_c1x_C__t7 --stage /dev/shm/C1X-B/kit_c1xr7cs/gen/dsdv_slice_c1x_C__t7 - | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/C1X-B/kit_c1xr7cs/gen/dsdv_slice_c1x_C__t7 is under /dev/shm, a RAM filesystem (
- 2026-12-25 10:14 PST DIED [C1X-B] ot-run otrun-outgoing-giraffe-1483548 on outgoing-giraffe: rc=78 after 1 s, ended 18:14:01, log none, cmd: --mem 45 --threads 6 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/kit_c1xr7ck/x35job --stage /srv/opentallas-scratch2/claude/S81- | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (71 of 90 GB scratch free); a draining host takes no 
- 2026-12-25 10:14 PST DIED [SVC-RTL] ot-run oth-ubuntu-1542222-1798222361 on ubuntu: rc=127 after 133 s, ended 10:14:49, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_mem1.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/j1.sh 1 | class=RUNTIME-INPUT-MISSING cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: bash /dev/
- 2026-12-25 10:14 PST DIED [SVC-RTL] ot-run oth-ubuntu-1542644-1798222361 on ubuntu: rc=127 after 133 s, ended 10:14:49, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_pvh.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/j2.sh pvh OT_ | class=RUNTIME-INPUT-MISSING cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: bash 
- 2026-12-25 10:14 PST DIED [SVC-RTL] ot-run oth-ubuntu-1542602-1798222361 on ubuntu: rc=127 after 136 s, ended 10:14:52, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rd.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/j2.sh rd OT_S | class=RUNTIME-INPUT-MISSING cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: bash /
- 2026-12-25 10:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 128 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 10:15 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbf_q00__cl1b5a6458 deck_pin [SILENT] epyc10: log silent 3.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 10:16 PST SMELL [SMELL-WATCH -> S81-COL-WAVE; cc COORD] 1 kit-class(es): out landing [SILENT] epyc10: log silent 2.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 10:16 PST DIED [SVC-RTL] ot-run oth-ubuntu-1882616-1798222578 on ubuntu: rc=2 after 8 s, ended 10:16:21, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_mem1.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/g_mem1.sh | class=SETUP cause=grep: /dev/shm/SVC-RTL-H2/mem1/run_s*.log: No such file or directory
- 2026-12-25 10:16 PST DIED [private] ot-run oth-ubuntu-1255322-1798222183 on tolerant-swine: rc=143 after 403 s, ended 10:16:24, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/blk7/run.out, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/blk7 --mem 16 --threads 2 --max-wait 5400 -- bash /srv/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 10:16 PST DIED [C1X-A] ot-run oth-ubuntu-602532-1798221395 on outgoing-giraffe: rc=102 after 1219 s, ended 18:16:47, log /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/r2_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/r2_ot_s81sl_leaf__t21 -- env RT= | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./re
- 2026-12-25 10:16 PST DIED [C1X-A] ot-run oth-ubuntu-602968-1798221396 on outgoing-giraffe: rc=102 after 1221 s, ended 18:16:49, log /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/r2_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/r2_dsdv_slice_c1x_C__t5 -- env R | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./
- 2026-12-25 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 10:17 PST DIED [S81-LEAF] ot-run oth-ubuntu-3819880-1798216272 on mighty-parakeet: rc=7 after 6362 s, ended 18:17:08, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t11f.log, cmd: --mem 75 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t11f -- env RTF=RT.d050 RELENV | class=DESIGN-FAIL cause=REPORT {'n_errors': 0, 'n_advisories': 0, 'plan_s
- 2026-12-25 10:17 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1561047-1798222434 on loved-redfish: rc=1 after 203 s, ended 18:17:13, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_ms.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such fil
- 2026-12-25 10:17 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1692513-1798222630 on loved-redfish: rc=139 after 36 s, ended 18:17:40, log none, cmd: --mem 12 --threads 2 --disk 5 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/h9e/chk -- docker run --rm --na | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./void/post/FF.log: PAIRQ REGHOLD below 5 ps: 1884 ./void/post/FF.log: PAIRQ R
- 2026-12-25 10:18 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-1144933-1798221798 on loved-redfish: rc=2 after 897 s, ended 18:18:11 env=wave+12, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbn_q00__cldbcda913/cts.out, cmd: --mem 45 --threads 16 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbn_q00__cldbcda913 -- env OT_LANE= | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./gen/c
- 2026-12-25 10:18 PST DIED [KV-HUBS] ot-run oth-ubuntu-3775126-1798222198 on mighty-parakeet: rc=1 after 510 s, ended 18:18:22, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/n_b2_nohold.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/n_b2_nohold -- env TREE=treeB bash /srv/opentallas-sc | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scra
- 2026-12-25 10:18 PST DIED [C1X-A] ot-run oth-ubuntu-2704194-1798222496 on civil-redfish: rc=102 after 223 s, ended 18:18:35, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n3/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n3/r1_dsdv_slice_c1x_C__t5 -- env  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind
- 2026-12-25 10:18 PST DIED [C1X-A] ot-run oth-ubuntu-2704207-1798222496 on civil-redfish: rc=102 after 224 s, ended 18:18:36, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n3/r1_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n3/r1_ot_s81sl_leaf__t21 -- env RT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: 
- 2026-12-25 10:19 PST DIED [S81-LEAF-LIBS] ot-run otrun-tolerant-swine-2140581 on tolerant-swine: rc=78 after 2 s, ended 10:19:06, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new32/dsdv_gunit_l0r.log, cmd: --mem 30 --threads 4 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new32 -- bash /srv/opentallas | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 6
- 2026-12-25 10:19 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-1734861-1798222692 on loved-redfish: rc=143 after 109 s, ended 18:19:48, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/pos --mem 14 --threads 1 -- env OT_LANE=S81-LEAF-TIMING ba | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./ot_s81sl_leaf__t53__cl958451dd/run.log: OpenROAD 
- 2026-12-25 10:19 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-1011163-1798221598 on loved-redfish: rc=2 after 1203 s, ended 18:19:55 env=wave+13, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbf_q01_s2/cts.out, cmd: --mem 45 --threads 16 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbf_q01_s2 -- env OT_LANE=QC-REBUIL | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./gen/cbf_q01_s
- 2026-12-25 10:21 PST DIED [C1X-A] ot-run oth-ubuntu-2810182-1798222672 on civil-redfish: rc=102 after 247 s, ended 18:21:55, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r1_dsdv_slice_c1x_C__t5 -- env  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind
- 2026-12-25 10:21 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-1685648-1798222785 on outgoing-giraffe: rc=2 after 134 s, ended 18:21:56, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/t30/mk1.log, cmd: --mem 30 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/t30 -- bash /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./mk1.log: /srv/opentallas-s
- 2026-12-25 10:21 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1546277-1798222417 on loved-redfish: rc=1 after 505 s, ended 18:21:57, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_ms.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./r3_ms.log: FileNotFoun
- 2026-12-25 10:22 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-1740068-1798222840 on outgoing-giraffe: rc=143 after 85 s, ended 18:22:03, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr3/run.log, cmd: --mem 12 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr3 -- python3 /srv/opentallas-scrat | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | e
- 2026-12-25 10:22 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-904239-1798221762 on outgoing-giraffe: rc=143 after 1169 s, ended 18:22:04, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr/run.log, cmd: --mem 12 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr -- python3 /srv/opentallas-scratc | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | e
- 2026-12-25 10:22 PST DIED [C1X-A] ot-run oth-ubuntu-2810489-1798222673 on civil-redfish: rc=102 after 306 s, ended 18:22:54, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r1_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/t28n4/r1_ot_s81sl_leaf__t21 -- env RT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: 
- 2026-12-25 10:25 PST DIED [SVC-RTL] ot-run oth-ubuntu-2096125-1798222712 on ubuntu: rc=2 after 435 s, ended 10:25:41, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_mem1.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/g_mem1.sh | class=RUNTIME-INPUT-MISSING cause=grep: /dev/shm/SVC-RTL-H2/mem1/run_s*.log: No such file or
- 2026-12-25 10:26 PST DIED [S81-SLICE-SVCHI] ot-run otrun-outgoing-giraffe-1965445 on outgoing-giraffe: rc=78 after 2 s, ended 18:26:43, log none, cmd: --hosts epyc8 --strict-host --mem 36 --threads 2 -- docker run --rm -i --network none --user 1000:1000 -v /srv/opentallas-scratch2/claude/DI | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (68 of 90 GB scratch free); a draining host tak
- 2026-12-25 10:26 PST DIED [S81-SLICE-SVCHI] ot-run otrun-outgoing-giraffe-1965438 on outgoing-giraffe: rc=78 after 2 s, ended 18:26:43, log none, cmd: --hosts epyc8 --strict-host --mem 36 --threads 2 -- docker run --rm -i --network none --user 1000:1000 -v /srv/opentallas-scratch2/claude/DI | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (68 of 90 GB scratch free); a draining host tak
- 2026-12-25 10:26 PST DIED [S81-SLICE-SVCHI] ot-run otrun-loved-redfish-2087380 on loved-redfish: rc=78 after 6 s, ended 18:26:50, log none, cmd: --hosts epyc7 --strict-host --mem 36 --threads 2 -- docker run --rm -i --network none --user 1000:1000 -v /srv/opentallas-scratch2/claude/M1 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (145 of 150 GB scratch free); a draining host takes n
- 2026-12-25 10:26 PST DIED [S81-SLICE-SVCHI] ot-run otrun-loved-redfish-2087375 on loved-redfish: rc=78 after 6 s, ended 18:26:50, log none, cmd: --hosts epyc7 --strict-host --mem 36 --threads 2 -- docker run --rm -i --network none --user 1000:1000 -v /srv/opentallas-scratch2/claude/M1 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (145 of 150 GB scratch free); a draining host takes n
- 2026-12-25 10:27 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 18:27Z: MemAvailable 561 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 10:27 PST DIED [KV-HUBS] ot-run oth-ubuntu-4119717-1798222711 on mighty-parakeet: rc=1 after 563 s, ended 18:27:45, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/n_b2.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/n_b2 -- env TREE=treeB bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scratch2/cl
- 2026-12-25 10:29 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-1932088-1798223139 on outgoing-giraffe: rc=143 after 208 s, ended 18:29:03, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr4/run.log, cmd: --mem 12 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr4 -- python3 /srv/opentallas-scrat | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | 
- 2026-12-25 10:29 PST DIED [SVC-RTL] ot-run oth-ubuntu-2413224-1798222924 on ubuntu: rc=78 after 437 s, ended 10:29:13, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_st.out, cmd: --hosts intel2 --mem 14 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/cl/runst.sh | class=NOT-RUN cause=NOT-RUN the unit did not start (ot-run status 255)
- 2026-12-25 10:29 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-72648-1798222858 on mighty-parakeet: rc=143 after 523 s, ended 18:29:29, log none, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/pos --mem 14 --threads 1 -- env OT_LANE=S81-LEAF-TIMING b | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./ot_s81sl_leaf__t14/run.log: OpenROAD 26Q3-1510-g6
- 2026-12-25 10:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 143 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 10:30 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-2081251-1798223406 on outgoing-giraffe: rc=1 after 45 s, ended 18:30:47, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/l0view/run.log, cmd: --mem 14 --threads 1 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/l0view -- bash /srv/opentallas-scratch2/claude/ | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: sha256sum: NEW.lef
- 2026-12-25 10:31 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 3 kit-class(es): cbn_q11__cl5cc92dfe shorts [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet | nk_caae5fdb shorts [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet | cbn_q01__cldd6ea846 shorts [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root
- 2026-12-25 10:31 PST DIED [SVC-HI] ot-run oth-ubuntu-2974463-1798222899 on civil-redfish: rc=1 after 612 s, ended 18:31:45, log /srv/opentallas-scratch2/claude/SVC-HI/cut/full_t1.log, cmd: --mem 30 --threads 6 --dir /srv/opentallas-scratch2/claude/SVC-HI/cut --hosts epyc10 -- bash full.sh t1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./full_t1.log: FULL_END finish stopped; job log tail: ./full_t1.log: ot-run: rt pinn
- 2026-12-25 10:33 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2065): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-101850
- 2026-12-25 10:34 PST DIED [SVC-RTL] ot-run oth-ubuntu-2185462-1798222778 on tolerant-swine: rc=137 after 891 s, ended 10:34:24, log /srv/opentallas-scratch2/claude/SVC-RTL/land/otrun.log, cmd: --mem 30 --threads 8 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/land -- bash /dev/shm/SVC-RTL-land/run.sh | class=OOM cause=OT-RUN-EVIDENCE ./otrun.log: bash: line 2: 2185462 Killed BASH_ENV=/s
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

