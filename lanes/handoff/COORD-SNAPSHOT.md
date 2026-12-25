# COORD snapshot 2026-12-25 12:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e58614eb6606

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- SVC-LO-C agent ? last post 2026-12-25 11:59 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 11:59 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 11:56 STATUS
- S81-LEAF-LIBS agent ? last post 2026-12-25 11:56 DIED
- S81-SLICE agent ? last post 2026-12-25 11:53 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 11:53 DIED
- SVC-RTL agent ? last post 2026-12-25 11:53 DIED
- C1X-A agent ? last post 2026-12-25 11:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 11:52 STATE
- SMELL-WATCH agent ? last post 2026-12-25 11:46 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-25 11:45 STATE
- AUTO-CLEAN agent ? last post 2026-12-25 11:45 ALERT
- hub-coord agent ? last post 2026-12-25 11:40 DIED
- SVC-HI agent ? last post 2026-12-25 11:38 DIED
- FLEET-FIX agent ? last post 2026-12-25 11:37 KEEP-SWEEP
- S81-LEAF agent ? last post 2026-12-25 11:34 DIED
- S81-LEAF-REBUILD agent ? last post 2026-12-25 11:33 DIED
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
- MERGE-QUEUE-1 agent ? last post 2026-12-25 11:07 STATE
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
- COUNT agent ? last post 2026-12-25 09:05 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 12:00 PST)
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
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (350.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (350.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (350.1h) · owner S81-INT-R3
- [ ] STALE.KV 72 (cores 0, types 72) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 21, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1115.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (350.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (348.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (320.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (280.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (209.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4381 commits / missing none
- TOOLS-LAG qwen_kvsys 4379 commits / missing none
- TOOLS-LAG s81 4381 commits / missing none
- TOOLS-LAG s81_head 166 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 11:05 | tolera L95.70/112 units0 free145G | loved- L227.82/96 units26 free142G | outgoi L97.89/96 units15 free54G | renewe L140.94/96 units19 free100G | civil- L38.33/96 units16 free61G | mighty L173.26/96 units41 free137G | exact- L81.56/96 units17 free76G | helped L54.81/112 units22 free129G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  406G   39G  92% /
    12:00:29 up 62 days,  7:40, 269 users,  load average: 143.67, 112.09, 98.59

## ot-run status
    ot-run status: localhost admits 169 GB (avail 365, reserve 0, fresh 0, peak 197.6) load 144/112 run 32 threads 600/112 root 92% scratch 165 GB
    epyc7 admits 55 GB (avail 173, reserve 13.7, fresh 0, peak 55.7) load 185/96 run 37 threads 361/96 root 79% scratch 138 GB DRAINING (138 of 150 GB, new job dirs
    epyc8 admits 460 GB (avail 627, reserve 0, fresh 0, peak 313.2) load 113/96 run 14 threads 240/96 root 73% scratch 51 GB DRAINING (51 of 90 GB, new job dirs ref
    epyc9 admits 625 GB (avail 709, reserve 0, fresh 0, peak 313) load 101/96 run 13 threads 354/96 root 79% scratch 88 GB DRAINING (88 of 150 GB, new job dirs refu
    epyc10 admits 689 GB (avail 780, reserve 0, fresh 0, peak 19) load 34/96 run 9 threads 203/96 root 65% scratch 82 GB DRAINING (82 of 150 GB, new job dirs refuse
    epyc13 admits 188 GB (avail 308, reserve 34.1, fresh 4, peak 33.5) load 79/96 run 39 threads 367/96 root 74% scratch 143 GB DRAINING (143 of 150 GB, new job dir
    epyc14 admits 400 GB (avail 547, reserve 0, fresh 0, peak 134.5) load 71/96 run 23 threads 586/96 root 71% scratch 91 GB
    intel3 admits 205 GB (avail 377, reserve 0, fresh 0, peak 129) load 96/112 run 22 threads 402/112 root 72% scratch 149 GB DRAINING (149 of 150 GB, new job dirs 
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 11:56:18 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4381 commits / missing none
    2026-12-25 11:56:18 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 166 commits / missing none
    2026-12-25 11:56:18 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 4381 commits / missing none
    2026-12-25 11:57:28 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 67.2s (after 6 launch(es))
    2026-12-25 11:57:30 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 11:57:50 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 350.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 350.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 11:17 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-25 11:17 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3994397-1798226111 on loved-redfish: rc=1 after 174 s, ended 19:17:58, log /srv/opentallas-scratch2/claude/SVC-LO-C/row12/t1_fin.log, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/row12/k_t1 -- bash /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=reset_tree.ResetError: type svc_lo_dsdv_svc_rs__t1: lo
- 2026-12-25 11:20 PST DIED [TOOLFIX] ot-run oth-ubuntu-3062485-1798226398 on tolerant-swine: rc=1 after 11 s, ended 11:20:05, log none, cmd: --mem 8 --threads 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/near -- docker run --rm --network none --user 1000:1 | class=NO-LOG cause=rc 1 after 11 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 11:20 PST DIED [TOOLFIX] ot-run oth-ubuntu-2952718-1798226441 on mighty-parakeet: rc=1 after 14 s, ended 19:20:48, log none, cmd: --mem 8 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/near -- docker run --rm --network none --user 1000:1 | class=NO-LOG cause=rc 1 after 14 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 11:23 PST DIED [DIE-S81] ot-run oth-ubuntu-3542211-1798214467 on tolerant-swine: rc=137 after 12125 s, ended 11:23:10, log /home/ubuntu/s81kO/gallk5r.log, cmd: --mem 60 --threads 10 --strict-host --hosts intel3 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/gateall_k5r -- /srv/opentallas-scratch2 | class=OOM cause=bash: line 2: 3542211 Killed BASH_ENV=/srv/opentallas-scratch2/claude/rt/current/tools/f
- 2026-12-25 11:25 PST DIED [C3X-LEPE] ot-run otrun-renewed-glider-4139210 on renewed-glider: rc=78 after 0 s, ended 19:25:30, log /srv/opentallas-scratch2/claude/C3X-O/n/prec/prec30.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /dev/shm/C3X-LEPE -- bash /srv/opentallas-scratch2/claude/C3X-O/n/prec/run30.sh /dev/ | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/C3X-LEPE is under /dev/shm, a RAM filesys
- 2026-12-25 11:26 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-261286-1798226648 on loved-redfish: rc=1 after 130 s, ended 19:26:07, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3T_1225/setup2.log, cmd: --mem 8 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3T_1225 -- bash /srv/opentallas-scratch2/claude/KV-PV | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./setup2.log: LANDING-ROW-SYNC
- 2026-12-25 11:26 PST DIED [QC-SIGN-B] ot-run oth-ubuntu-1075619-1798224167 on mighty-parakeet: rc=1 after 2606 s, ended 19:26:07, log /srv/opentallas-scratch2/claude/QC-SIGN-B/pv94/chk.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-SIGN-B/pv94/j_1042 --mem 40 --threads 8 --max-wait 14400 -- bash /srv/ | class=DESIGN-FAIL cause=DRC rc 0 DRC_TRUTH markers 312 class_a 280 class_b 0 cla
- 2026-12-25 11:28 PST DIED [KV-HUBS] ot-run oth-ubuntu-2427555-1798225768 on mighty-parakeet: rc=1 after 1139 s, ended 19:28:20, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubEo_h8aq.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubEo_h8aq -- bash /srv/opentallas-scratch2/claude/KV | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate_pre LI
- 2026-12-25 11:29 PST DIED [SVC-RTL] ot-run oth-ubuntu-337403-1798224538 on ubuntu: rc=143 after 2443 s, ended 11:29:36, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rd4.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /srv/opentallas-scratch2/claude/S | class=CANCEL cause=OT-RUN-EVIDENCE ./rd/o/build.log: make[1]: *** [/srv/opentallas-scra
- 2026-12-25 11:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 203 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 11:30 PST DIED [C1X-A] ot-run oth-ubuntu-412563-1798225578 on civil-redfish: rc=102 after 1454 s, ended 19:30:29, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r2_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r2_ot_s81sl_leaf__t21 -- env RT=/s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: REF
- 2026-12-25 11:30 PST DIED [SVC-RTL] ot-run oth-ubuntu-3814509-1798226991 on ubuntu: rc=143 after 41 s, ended 11:30:27, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_pvh2.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /srv/opentallas-scratch2/claude/S | class=CANCEL cause=OT-RUN-EVIDENCE ./rd/pvh/build.log: make[1]: *** [/srv/opentallas-sc
- 2026-12-25 11:31 PST SMELL [SMELL-WATCH -> S81-SLICE; cc COORD] 1 kit-class(es): engc 5_1_grt [GRT] epyc13: overflow 37869 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/S81-SLICE/engc/dsdv_eng_rr_e_hw16/smell_review/5_1_grt-1225-1131PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are N
- 2026-12-25 11:31 PST DIED [S81-LEAF] ot-run oth-ubuntu-2457404-1798213825 on mighty-parakeet: rc=5 after 13244 s, ended 19:31:07, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t15run/r1b.run.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t15run --mem 100 --threads 16 -- bash /dev/shm/claude/S | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1b.run.log: BASE-AFTER 
- 2026-12-25 11:31 PST DIED [C1X-A] ot-run oth-ubuntu-412569-1798225578 on civil-redfish: rc=102 after 1513 s, ended 19:31:28, log /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r2_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/rehearse/f7/r2_dsdv_slice_c1x_C__t5 -- env RT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bind: R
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

