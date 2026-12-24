# COORD snapshot 2026-12-23 21:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: eb8384bbc2e3

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- hub-coord agent ? last post 2026-12-23 21:43 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 21:42 ALARM
- S81-OUTLINE-FIT agent ? last post 2026-12-23 21:40 DIED
- KV-WIDE agent ? last post 2026-12-23 21:39 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 21:39 DIED
- FLEET-FIX agent ? last post 2026-12-23 21:38 FLEET-FIX
- QC-SLW-PROOF agent ? last post 2026-12-23 21:38 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 21:37 STATE
- SMELL-WATCH agent ? last post 2026-12-23 21:33 SMELL
- OT-TOOLS-SYNC agent ? last post 2026-12-23 21:26 ALERT
- S81-DSDV-DEAD agent ? last post 2026-12-23 21:21 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 21:20 ALERT
- S81-COL-STAGE2 agent ? last post 2026-12-23 21:20 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 21:18 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-23 21:17 HOURLY
- private agent ? last post 2026-12-23 21:17 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 21:15 STATE
- SIGN-QC-REST agent ? last post 2026-12-23 21:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 21:07 STATE
- QC-IDLE-5 agent ? last post 2026-12-23 21:05 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 21:02 STATUS
- qwen_compute agent ? last post 2026-12-23 21:01 KIT-WAVE
- DIE-QC2 agent ? last post 2026-12-23 20:59 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 20:59 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 20:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 20:52 STATE
- QC-DRC-CLASS agent ? last post 2026-12-23 20:40 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 20:35 DIED
- M11-SVC-HI agent ? last post 2026-12-23 20:27 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 20:25 NEEDS-ACTION
- QC-START agent ? last post 2026-12-23 20:24 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 20:21 DIED
- PR-REVIEW-4-1223e14 agent ? last post 2026-12-23 20:14 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 20:05 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 20:04 DIED
- hub-git-sync agent ? last post 2026-12-23 19:57 FLEET
- kw43-wave-1109n agent ? last post 2026-12-23 19:39 DIED
- PR-REVIEW agent ? last post 2026-12-23 19:36 DIED
- QC-REBUILD agent ? last post 2026-12-23 19:19 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-23 19:15 DIED
- KIT-WAVE agent ? last post 2026-12-23 19:12 WAIT-STATE
- RESULT-WATCH-1 agent ? last post 2026-12-23 19:07 RESULT-WATCH
- S81-SERDES2 agent ? last post 2026-12-23 19:00 WATCH
- PHY-BRIDGE agent ? last post 2026-12-23 18:57 DIED
- WS-DISK agent ? last post 2026-12-23 18:55 FLEET-FIX

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 21:45 PST)
count_hourly (row 2026-12-23 21:05): signed any plan 647 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 20 (cbn_q00__cldbcda913, +19) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 76 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (311.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.9h) · owner S81-INT-R3
- [ ] STALE.KV 73 (cores 3, types 70) · by owner: OPUS-FIX-KV-PV-R7 25, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, unowned 3, KIT-WAVE-1 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1077.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.9h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (311.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (310.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (282h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (242.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (171.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3265 commits / missing none
- TOOLS-LAG qwen_kvsys 3809 commits / missing none
- TOOLS-LAG s81 3809 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 21:05 | tolera L157.32/112 units0 free209G | loved- L152.72/96 units27 free57G | outgoi L48.58/96 units24 free133G | renewe L85.46/96 units42 free43G | civil- L63.92/96 units22 free352G | mighty L90.97/96 units32 free390G | exact- L109.71/96 units33 free191G | helped L126.43/112 units25 free84G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    21:45:26 up 60 days, 17:25, 239 users,  load average: 113.11, 111.33, 114.45

## ot-run status
    ot-run status: localhost admits 143 GB (avail 379, reserve 0, fresh 0, peak 171.7) load 113/112 run 25 threads 845/112 root 98% scratch 184 GB ONLY --dir on scr
    epyc7 admits 0 GB (avail 193, reserve 232.1, fresh 0, peak -13.8) load 129/96 waiters 2:71 GB oldest 0.0 h run 24 threads 446/96 root 60% scratch 140 GB
    epyc8 admits 108 GB (avail 241, reserve 0, fresh 0, peak 363.7) load 90/96 waiters 5:443 GB oldest 0.1 h run 28 threads 717/96 root 72% scratch 173 GB
    epyc9 admits 213 GB (avail 403, reserve 0, fresh 0, peak 246.8) load 79/96 waiters 1:200 GB oldest 0.9 h run 38 threads 587/96 root 63% scratch 106 GB
    epyc10 admits 341 GB (avail 527, reserve 0, fresh 0, peak 434.9) load 53/96 run 29 threads 286/96 root 66% scratch 291 GB
    epyc13 admits 261 GB (avail 389, reserve 0, fresh 0, peak 79.7) load 88/96 run 24 threads 307/96 root 60% scratch 372 GB
    epyc14 admits 158 GB (avail 317, reserve 0, fresh 0, peak 259.6) load 134/96 run 35 threads 379/96 root 60% scratch 132 GB
    intel3 admits 233 GB (avail 364, reserve 0, fresh 0, peak 0) load 129/112 run 20 threads 533/112 root 65% scratch 83 GB DRAINING (83 of 90 GB, new job dirs refu
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 26 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_nk3_cl5cc: 21:39 --disk 20 GB (default); no refusal on the ot-run side: the h
    ot-run status: BLOCKED 26 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_nk3_clab6: 21:39 --disk 20 GB (default); no refusal on the ot-run side: the h

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 21:43:43 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-23 21:43:43 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc10 -> epyc7 (most free memory)
    2026-12-23 21:43:44 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 21:43:44 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 21:43:44 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 21:43:45 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4715 (every 3, rt tools:39ccbc): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 20:57 PST DIED [private] ot-run oth-ubuntu-128053-1798085154 on mighty-parakeet: rc=1 after 3087 s, ended 04:57:18, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e13/dt.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e13 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH markers 3
- 2026-12-23 20:59 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-572368 on outgoing-giraffe: rc=78 after 3 s, ended 04:59:44, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/sle_st_b_v1_pv38_rep_x-aac44602c526 -- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 20:59 PST DIED [DIE-QC2] ot-run oth-ubuntu-87740-1798087654 on outgoing-giraffe: rc=2 after 743 s, ended 04:59:53, log /srv/opentallas-scratch2/claude/QC-REBUILD-2/bindQ2s/bind_q2s.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=DESIGN-FAIL cause={"partitions": 377, "types": 130, "crossings": 19
- 2026-12-23 20:59 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 04:59Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 21:00 PST NOTICE [NOPROG-WATCHDOG -> CLOSURE-SVC-LO] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T7b/kit/gen/svc_lo_dsdv_svc_rs__t7 (epyc8 oth-ubuntu-469430-1798022479 5_1_grt, job 18.2 h): grt_overflow best 298 vs 0 before window: < 2 % in 6 h; grt_overflow best 0 last 298 rows 2 | before-window best 0, window best 298. Not cancelled (lane-own kit, COORD 11-
- 2026-12-23 21:01 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-496011-1798088189 on tolerant-swine: rc=2 after 306 s, ended 21:01:32, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/bind/bind.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/tree3 -- env OT_PLAN_ROOT=/srv/opent | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refus
- 2026-12-23 21:01 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): phy_serdes FAIL FLOW (INPUT-MISSING: an input is on no host; no retry until the inputs change @stack13_postgen: INPUT-MISSING /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwe) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/phy_serd
- 2026-12-23 21:02 PST DIED [S81-DSDV-DEAD] ot-run otrun-renewed-glider-1918419 on renewed-glider: rc=78 after 4 s, ended 05:02:26 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512V4/route.launch.log, cmd: --mem 64 --threads 16 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv51 | class=RAIL-KILL cause=NOT-RUN no host qualifi
- 2026-12-23 21:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T20:59:54-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 21:02 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_t6rsa 5_1_grt [GRT] epyc13: overflow 1314 at iteration 15 (> 1000 at iteration >= 10); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cance
- 2026-12-23 21:03 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-67695-1798087237 on loved-redfish: rc=4 after 1376 s, ended 05:03:22, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind7/bind.log, cmd: --mem 64 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2m11/bind7 -- sg ubuntu -c env PYT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: REFUS
- 2026-12-23 21:03 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit drv [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 21:04 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t1/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp-1223-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-23 21:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 182 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 132, 'NO-DATA': 33, 'PROGRESS': 14, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 svc_lo_dsdv_svc_rs__t7 5_1_grt [NO-PROGRESS: grt_overflow best 298 vs 0 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc13 m11hi-nr34-t6rsa13c 5_1_grt [GRT-
- 2026-12-23 21:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] m11hi-nr34-t6rsa13c: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: overflow 2765 at round 10 > 1000; grt rounds 16 overflow 10:2765 -> 11:2190 -> 12:2312 -> 13:1655 -> 14:1472 -> 15:1314). Label only, the job keeps running; no unchanged retry.
- 2026-12-23 21:00 PST NOTICE [NOPROG-WATCHDOG -> CLOSURE-SVC-LO] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T7b/kit/gen/svc_lo_dsdv_svc_rs__t7 (epyc8 oth-ubuntu-469430-1798022479 5_1_grt, job 18.2 h): grt_overflow best 298 vs 0 before window: < 2 % in 6 h; grt_overflow best 0 last 298 rows 2 | before-window best 0, window best 298. Not cancelled (lane-own kit, COORD 11-
- 2026-12-23 21:05 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-189366-1798085266 on mighty-parakeet: rc=1 after 3476 s, ended 05:05:37, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cs/c9/so.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cs/c9 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-PROO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL WNS -2.73
- 2026-12-23 21:05 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-722344-1798088751 on tolerant-swine: rc=2 after 6 s, ended 21:05:54, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/bind2/bind.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/tree3 -- env OT_REPO_ROOT=/srv/opent | class=SETUP cause=usage: bind.py [-h]
- 2026-12-23 21:06 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1167922-1798070882 on outgoing-giraffe: rc=2 after 17924 s, ended 05:06:40 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t7B/route.launch.log, cmd: --mem 48 --threads 12 --hosts outgoing-giraffe --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b | class=TOOL-TRACEBACK cause=Error: resize.tc
- 2026-12-23 21:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 21:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc7: rt/current d48ef7594e55 != hub 67c84fdddce1 ; epyc9: rt/current d48ef7594e55 != hub 67c84fdddce1. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 21:08 PST FLEET-FIX [FLEET-FIX -> ALL WRITING LANES: QC-KRUN, SEAM-REVIEW, QC-START, QC-DRC-CLASS, SIGN-QC-SLE, SIGN-QC-QFD, SIGN-QC-SLW, QC-MARKS-SLW, QC-TRIM-4, MERGED-DRC, S81-DSDV-LIVE, S81-DSDV-DEAD, S81-OUTLINE-FIT, CLOSURE-SVC-LO, M11-SVC-HI, DIE-HEAD-PIPE, PIN-GAP, kw43-wave-1109n, DISK-2, DISK-3, AUTO-CLOSE, COORD; cc COORD] Placement from now (COORD): epyc14 is OPEN again (hold lifted 05:01Z; 2
- 2026-12-23 21:08 PST DIED [S81-DSDV-DEAD] ot-run otrun-renewed-glider-2021778 on renewed-glider: rc=78 after 4 s, ended 05:08:47, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t7Xb/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t7Xb -- sg ubuntu -c env  | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scrat
- 2026-12-23 21:09 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1904530-1798077958 on tolerant-swine: rc=3 after 11010 s, ended 21:09:25, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2/rb.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2 --mem 72 --threads 8 -- python3 -I /srv/op | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log:
- 2026-12-23 21:09 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 05:09Z epyc9 scratch2 free 34.8 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-23 21:09 PST FLEET-FIX [FLEET-FIX -> DISK-2, AUTO-CLOSE; cc COORD] epyc9 /srv/opentallas-scratch2/claude/AUTO-CLOSE is 80.8 GB (read-only du, nothing touched): snap/ 57.3 GB: dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424 12.0 GB; col_h9_r1__t1__clf32cde8d__pv48cfde67-...-2496467-1796841901 9.9; col_h9_r2__t1__clce45cab5__pv4754d912-...-3401458-1796660623 9.4; col_h9_r2__t1__clce45cab5__p
- 2026-12-23 21:10 PST FLEET-FIX [FLEET-FIX -> DISK-2, AUTO-CLOSE; cc COORD] epyc9 /srv/opentallas-scratch2/claude/AUTO-CLOSE is 80.8 GB (read-only du, nothing touched): snap/ 57.3 GB: dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424 12.0 GB; col_h9_r1__t1__clf32cde8d__pv48cfde67-...-2496467-1796841901 9.9; col_h9_r2__t1__clce45cab5__pv4754d912-...-3401458-1796660623 9.4; col_h9_r2__t1__clce45cab5__p
- 2026-12-23 21:10 PST FLEET-FIX [FLEET-FIX -> COORD] 05:10Z epyc9 scratch2 free 34.8 GB (-0.0 GB/h since watch start); epyc8 scratch2 free 122 GB; epyc9 root 165 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 21:15 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 05:15Z: MemAvailable 201 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 21:15 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 kit-class(es): cores shorts [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 21:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1224024548/gen/glue/vis_review/place-gp-1223-2115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer o
- 2026-12-23 21:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 21:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 192 containers {'GRT-LABEL': 1, 'YOUNG': 137, 'NO-DATA': 37, 'KEEP': 2, 'PROGRESS': 14, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 m11hi-nr34-t6rsa13c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2765 at round 10 > 1000] 
- 2026-12-23 21:17 PST DIED [private] ot-run oth-ubuntu-2141101-1798089330 on renewed-glider: rc=2 after 515 s, ended 05:17:55, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_mdrc3/otrun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbx_mdrc3 --mem 64 --threads 8 -- env OT_AUTO_EXPORT=0 OT_CORE_G | class=RAIL-KILL cause=ot-run: PIN-WAIT: pinned epyc9 admits no 
- 2026-12-23 21:18 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_kv3_pv_v5: FAILED: register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/KV-PV-STRAP/pilot_v5_c5halo_b/work/gen__s2r1/kv3_pv_v5/s2close/i1_register.log); setup: step failed: insert failed (ins/drv.log): rc 1 error; host MemAvailable 574 GB; cause (a) stale global-route guide in the setup rebuffer (RSZ-0074 / 
- 2026-12-23 21:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11244 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 21:20 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-3500246-1798079162 on civil-redfish: rc=1 after 10487 s, ended 05:20:46 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e10/pvd11cc58b/k3_clk_d.log, cmd: --mem 55 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e10/pvd11cc58b -- env ROOTD=p4e10 bash /tmp/eco8 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./k
- 2026-12-23 21:20 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1096188-1798089583 on outgoing-giraffe: rc=2 after 69 s, ended 05:20:47, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t7Xb/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t7Xb -- sg ubuntu -c env  | class=DESIGN-FAIL cause=INT-R3/formG/source_s81_formG2g_no
- 2026-12-23 21:21 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1653418-1798085204 on civil-redfish: rc=1 after 4478 s, ended 05:21:13, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10G4/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10G4 -- sg ubuntu -c en | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsd
- 2026-12-23 21:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current d48ef7594e55 != hub 67c84fdddce1 ; epyc9: rt/current d48ef7594e55 != hub 67c84fdddce1
- 2026-12-23 21:22 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1130): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-104248
- 2026-12-23 21:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5348 min, rt/current 08130f8b9366: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 21:30 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 05:30Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 21:30 PST FLEET-FIX [FLEET-FIX -> COORD] 05:30Z epyc9 scratch2 free 79.6 GB (+4.0 GB/h since watch start); epyc8 scratch2 free 78 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 21:30 PST SMELL [SMELL-WATCH -> S81-COL-STAGE2; cc COORD] 1 kit-class(es): out landing [SILENT] intel2: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 21:31 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 kit-class(es): out_v2 deck_pin [SILENT] intel3: log silent 5.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 21:32 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t6 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6/gen/svc_hi_dsdv_svc_rs__t6/vis_review/place-gp-1223-2130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-23 21:33 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: glue PLACE-GP: WNS -486.2 ps, TNS -763, 2 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1224024548/gen/glue/vis_review
- 2026-12-23 21:34 PST DIED [hub-coord] ot-run oth-ubuntu-943135-1798080490 on tolerant-swine: rc=1 after 9989 s, ended 21:34:36, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-TRIM-4/so_fe1_hyb3.log, cmd: --hosts intel3 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/so/fe1 --mem 77 --disk 8 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=q | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -67.73 ps < 0 
- 2026-12-23 21:35 PST FLEET-FIX [FLEET-FIX -> ALL WRITING LANES: QC-KRUN, SEAM-REVIEW, QC-START, QC-DRC-CLASS, SIGN-QC-SLE, SIGN-QC-QFD, SIGN-QC-SLW, QC-MARKS-SLW, QC-TRIM-4, MERGED-DRC, S81-DSDV-LIVE, S81-DSDV-DEAD, S81-OUTLINE-FIT, CLOSURE-SVC-LO, M11-SVC-HI, DIE-HEAD-PIPE, PIN-GAP, KV-PV-REBUILD, KV-WIDE, kw43-wave-1109n, DISK-2, DISK-3, AUTO-CLOSE, COORD; cc COORD] COORD 21:34 PST, scratch2 free GB / memory avai
- 2026-12-23 21:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-23 21:38 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-3343788-1798089216 on civil-redfish: rc=1 after 1505 s, ended 05:38:36, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u2_P/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u2_P --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./launch.log: - drc: NOT R
- 2026-12-23 21:38 PST FLEET-FIX [FLEET-FIX -> ALL WRITING LANES, COORD; cc COORD] epyc13 is OPEN (COORD 21:4x PST) for jobs with LITTLE DISK TRAFFIC only: sign-offs, global routes, detailed routes, drc_truth, grid checks. At most 6 new jobs in the first hour (lanes: count yourselves, the tool does not). NO tree copies, NO kit generation, NO big archives or database copies on epyc13. epyc13 now: scratch2 374 GB free,
- 2026-12-23 21:38 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4092080-1798090731 on civil-redfish: rc=4 after 5 s, ended 05:38:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco/chain.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco --mem 120 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run1.log: rc=4 | evidence=.
- 2026-12-23 21:39 PST DIED [KV-WIDE] ot-run oth-ubuntu-1535390-1798090271 on loved-redfish: rc=1 after 515 s, ended 05:39:24, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_t5.ot-run.log, cmd: --strict-host --no-spill --hosts epyc7 --mem 90 --threads 8 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8/t5 -- bash /srv/ | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./r8.log: LIST ELAB-PORT-WIDTH checked 7
- 2026-12-23 21:39 PST DIED [KV-WIDE] ot-run oth-ubuntu-1495202-1798090194 on loved-redfish: rc=1 after 584 s, ended 05:39:24, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_elab.ot-run.log, cmd: --strict-host --no-spill --hosts epyc7 --mem 90 --threads 8 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8 -- bash /srv/ope | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./t5/r8.log: LIST ELAB-PORT-WIDTH chec
- 2026-12-23 21:39 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4113716-1798090776 on civil-redfish: rc=1 after 3 s, ended 05:39:37, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco/chain2.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco --mem 120 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=1; job log tai
- 2026-12-23 21:40 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-537360-1798068147 on renewed-glider: rc=2 after 22675 s, ended 05:40:15 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/resynth_kvt2_hier.out, cmd: --mem 65 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/kvt2m9_hier/gen/ot_s81sl_kv_leaf__t2 --stage /srv/opentallas- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_synt
- 2026-12-23 21:42 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 136 GB < 145. Writers: dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-114366  MB-upper;dpkit-dsdv_slice_lepe_mu_C__t1-392359  MB-upper;
- 2026-12-23 21:43 PST DIED [hub-coord] ot-run oth-ubuntu-3507927-1798089532 on tolerant-swine: rc=1 after 5786 s, ended 21:43:47, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/hlogs/sle_fw_v3_drc_base.log, cmd: --threads 1 --disk 20 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/trim/h/sle_fw_v3 --mem 64 --threads 8 -- env OT_LANE | class=DESIGN-FAIL cause=DRC_TRUTH markers 789 class_a 599

