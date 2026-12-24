# COORD snapshot 2026-12-23 22:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d3d7c3ed5cbb

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- private agent ? last post 2026-12-23 22:14 DIED
- FLEET-FIX agent ? last post 2026-12-23 22:12 FLEET-FIX
- S81-DSDV-DEAD agent ? last post 2026-12-23 22:10 DIED
- QC-REBUILD agent ? last post 2026-12-23 22:09 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 22:08 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 22:08 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 22:07 DRIFT
- MERGE-QUEUE-1 agent ? last post 2026-12-23 22:07 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 22:03 STATUS
- SMELL-WATCH agent ? last post 2026-12-23 22:02 SMELL
- SPREAD-TOOL agent ? last post 2026-12-23 22:02 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 22:00 STATE
- M11-SVC-HI agent ? last post 2026-12-23 21:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 21:52 STATE
- FLEET-OPS-R agent ? last post 2026-12-23 21:50 ALERT
- KV-WIDE agent ? last post 2026-12-23 21:47 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 21:45 DIED
- hub-coord agent ? last post 2026-12-23 21:43 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 21:42 ALARM
- S81-OUTLINE-FIT agent ? last post 2026-12-23 21:40 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 21:26 ALERT
- S81-COL-STAGE2 agent ? last post 2026-12-23 21:20 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 21:18 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-23 21:17 HOURLY
- SIGN-QC-REST agent ? last post 2026-12-23 21:09 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 21:05 DIED
- qwen_compute agent ? last post 2026-12-23 21:01 KIT-WAVE
- DIE-QC2 agent ? last post 2026-12-23 20:59 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 20:54 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 20:40 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 20:35 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 20:25 NEEDS-ACTION
- QC-START agent ? last post 2026-12-23 20:24 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 20:21 DIED
- PR-REVIEW-4-1223e14 agent ? last post 2026-12-23 20:14 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 20:05 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 20:04 DIED
- hub-git-sync agent ? last post 2026-12-23 19:57 FLEET
- kw43-wave-1109n agent ? last post 2026-12-23 19:39 DIED
- PR-REVIEW agent ? last post 2026-12-23 19:36 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-23 19:15 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 22:15 PST)
count_hourly (row 2026-12-23 22:05): signed any plan 647 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 73 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (312.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (312.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (312.4h) · owner S81-INT-R3
- [ ] STALE.KV 70 (cores 2, types 68) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 14, unowned 3, KIT-WAVE-1 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1077.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (312.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (312.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (312.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (311h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (282.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (243.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3274 commits / missing none
- TOOLS-LAG qwen_kvsys 3818 commits / missing none
- TOOLS-LAG s81 3818 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 22:05 | tolera L92.94/112 units0 free172G | loved- L103.63/96 units24 free168G | outgoi L100.29/96 units32 free389G | renewe L107.66/96 units39 free117G | civil- L75.90/96 units27 free248G | mighty L128.69/96 units25 free363G | exact- L159.69/96 units38 free144G | helped L113.75/112 units20 free107G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    22:15:23 up 60 days, 17:55, 229 users,  load average: 69.87, 77.22, 90.97

## ot-run status
    ot-run status: localhost admits 269 GB (avail 550, reserve 0, fresh 0, peak 148) load 71/112 run 20 threads 821/112 root 98% scratch 169 GB ONLY --dir on scratc
    epyc7 admits 0 GB (avail 272, reserve 204.1, fresh 0, peak 23.8) load 136/96 waiters 1:30 GB oldest 0.0 h run 24 threads 532/96 root 60% scratch 168 GB
    epyc8 admits 121 GB (avail 261, reserve 0, fresh 0, peak 391.5) load 104/96 waiters 5:525 GB oldest 0.1 h run 30 threads 389/96 root 72% scratch 472 GB
    epyc9 admits 194 GB (avail 373, reserve 0, fresh 0, peak 299.2) load 108/96 run 38 threads 599/96 root 64% scratch 111 GB
    epyc10 admits 34 GB (avail 207, reserve 0, fresh 0, peak 556.6) load 108/96 waiters 16:978 GB oldest 0.3 h run 30 threads 345/96 root 66% scratch 359 GB
    epyc13 admits 110 GB (avail 336, reserve 92, fresh 0, peak 85.4) load 107/96 run 29 threads 366/96 root 60% scratch 355 GB
    epyc14 admits 99 GB (avail 227, reserve 0, fresh 0, peak 170.8) load 159/96 waiters 3:197 GB oldest 0.0 h run 38 threads 385/96 root 60% scratch 160 GB
    intel3 admits 284 GB (avail 417, reserve 0, fresh 0, peak 142.5) load 115/112 run 21 threads 534/112 root 65% scratch 130 GB
    next 16-thread 32 GB job -> intel3
    with --dir on scratch2 -> localhost
    ot-run status: BLOCKED 56 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_nk3_cl5cc: 22:09 --disk 20 GB (default); no refusal on the ot-run side: the h
    ot-run status: BLOCKED 56 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_nk3_clab6: 22:10 --disk 20 GB (default); no refusal on the ot-run side: the h
    ot-run status: BLOCKED 11 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/eco13: 22:14 --disk 40 GB; no refusal on the ot-run side: the host queue (ot-h

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 22:13:02 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 119.1s (after 29 launch(es))
    2026-12-23 22:13:03 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-23 22:13:03 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-23 22:13:03 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-23 22:13:03 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 22:13:15 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 312.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 312.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 21:45 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1787321-1798091042 on outgoing-giraffe: rc=1 after 73 s, ended 05:45:11, log /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/fin/dt/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/fin/dt --mem 48 --threads 8 -- env OT_LANE=QC-REBUILD python3 -I /sr | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./run.log: FileNot
- 2026-12-23 21:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): pvso_t2_rs_gen3 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 132 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsign
- 2026-12-23 21:45 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-1846148 on outgoing-giraffe: rc=78 after 3 s, ended 05:45:54, log none, cmd: --mem 16 --threads 1 --disk 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pj/sle_su_l1_cl5ea486db_eco3_x-304bf9d5d4 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/m7/pindump.py
- 2026-12-23 21:46 PST RENDER [SMELL-WATCH -> HEAD-LEP0N; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/HEAD-LEP0N/rt2/hd_lep0N/vis_review/place-gp-1223-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue
- 2026-12-23 21:47 PST DIED [KV-WIDE] ot-run oth-ubuntu-1877639-1798091012 on loved-redfish: rc=1 after 231 s, ended 05:47:07, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_bind.ot-run.log, cmd: --strict-host --no-spill --hosts epyc7 --mem 90 --threads 8 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8 -- bash /srv/ope | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./trial_DO_NOT_COUNT_pv_v1n/bind.log: 
- 2026-12-23 21:47 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1224024548/gen/glue/vis_review/grt-1223-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, w
- 2026-12-23 21:48 PST DIED [QC-SLW-PROOF] ot-run otrun-mighty-parakeet-2934936 on mighty-parakeet: rc=78 after 4 s, ended 05:47:59, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/b2c/rb_l0/check.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/b2c/rb_l0/run --mem 80 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-S | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/cla
- 2026-12-23 21:48 PST DIED [QC-SLW-PROOF] ot-run otrun-mighty-parakeet-2937770 on mighty-parakeet: rc=78 after 4 s, ended 05:48:07, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/c79e/eco/ot.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/c79e/eco --mem 48 --disk 20 --threads 8 -- bash /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-23 21:49 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 05:49Z: MemAvailable 519 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 21:49 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4032544-1798090628 on civil-redfish: rc=2 after 751 s, ended 05:49:34 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/place_b5stft_rst1.out, cmd: --mem 12 --threads 8 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5stft_rst1_gen3/ge | class=ROUTE-FAIL cause=FAIL_route make exit 2: make: *** [Mak
- 2026-12-23 21:50 PST DIED [QC-REBUILD] ot-run oth-ubuntu-2972755-1798091366 on mighty-parakeet: rc=2 after 39 s, ended 05:50:00, log /srv/opentallas-scratch2/claude/QC-REBUILD/fe2k/k11p/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fe2k/k11p -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLST | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind.log: bind: TREE-PRECHECK FA
- 2026-12-23 21:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11181 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 21:51 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4032453-1798090628 on civil-redfish: rc=2 after 848 s, ended 05:51:11 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/place_pvso_t2_v2_nc.out, cmd: --mem 16 --threads 8 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t2_v2_nc_gen3/ | class=ROUTE-FAIL cause=FAIL_route make exit 2: make: *** [M
- 2026-12-23 21:51 PST FLEET-FIX [FLEET-FIX -> COORD] 05:51Z epyc9 scratch2 free 102.8 GB (+5.9 GB/h since watch start); epyc8 scratch2 free 278 GB; epyc9 root 164 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 21:51 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T21:48:16-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 21:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 21:52 PST: 183 running jobs, PROGRESSING 169, PLATEAU 0, SLOW 8, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 21:54 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1149): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-104248
- 2026-12-23 21:59 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4032458-1798090628 on civil-redfish: rc=2 after 1332 s, ended 05:59:15 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/place_b5stft_pvt1.out, cmd: --mem 12 --threads 8 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5stft_pvt1_gen3/ge | class=ROUTE-FAIL cause=FAIL_route make exit 2: make: *** [Ma
- 2026-12-23 22:01 PST SMELL [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 kit-class(es): kv3_hgi_v1__cl42bc8b12 stage1 [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7/cl42/gen/kv3_hgi_v1__cl42bc8b12/smell_review/stage1-1223-2201PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are N
- 2026-12-23 22:01 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 22:02 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 06:02Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 22:02 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t5 5_1_grt [GRT] epyc14: overflow 4774 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 140 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-23 22:02 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-576203-1798092110 on civil-redfish: rc=1 after 14 s, ended 06:02:01, log none, cmd: --mem 24 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc10 -- python3 -I spread_type.py base_f7n.json svc_hi_dsdv_svc_rs__t6_ | class=NO-LOG cause=rc 1 after 14 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 22:02 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-589521-1798092130 on civil-redfish: rc=1 after 16 s, ended 06:02:21, log none, cmd: --mem 24 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc10 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/S81-GROWTH-PLA | class=NO-LOG cause=rc 1 after 16 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 22:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 194 containers {'GRT-LABEL': 1, 'YOUNG': 145, 'NO-DATA': 30, 'KEEP': 1, 'PROGRESS': 16, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 dsdv_slice_c1x_C__t5 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 4774 at round 10 > 1000] 
- 2026-12-23 22:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T22:02:52-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 22:05 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-3320530-1798089152 on civil-redfish: rc=1 after 3205 s, ended 06:05:51, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u1_P/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u1_P --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./launch.log: - hold_ff: F
- 2026-12-23 22:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 22:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 439c2d294910 != hub e2943ac7dd21. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 22:08 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-1823426-1798088231 on renewed-glider: rc=1 after 4304 s, ended 06:08:51, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u1_C/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u1_C --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./launch.log: - drc: NOT 
- 2026-12-23 22:08 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-405006-1798081052 on tolerant-swine: rc=1 after 11476 s, ended 22:08:46, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so_i2/chain_hyb.out, cmd: --mem 77 --threads 8 --hosts tolerant-swine --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so_i2 --max-wait 21600 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_hyb.log: - hold_ff:
- 2026-12-23 22:09 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1842310-1798091141 on outgoing-giraffe: rc=1 after 1423 s, ended 06:09:21, log /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/fin/dt/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/fin/dt --mem 48 --threads 8 -- env OT_LANE=QC-REBUILD python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH marke
- 2026-12-23 22:10 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1535040-1798053700 on outgoing-giraffe: rc=2 after 38909 s, ended 06:10:03 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4B/route.launch.log, cmd: --mem 48 --threads 12 --hosts outgoing-giraffe --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b | class=TOOL-TRACEBACK cause=Error: resize.tc
- 2026-12-23 22:12 PST FLEET-FIX [FLEET-FIX -> COORD] 06:12Z epyc9 scratch2 free 119.7 GB (+7.2 GB/h since watch start); epyc8 scratch2 free 465 GB; epyc9 root 164 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 22:14 PST DIED [private] ot-run oth-ubuntu-1056201-1798092202 on tolerant-swine: rc=2 after 646 s, ended 22:14:04, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out4/verdict_rerun5.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out4 --mem 40 --threads 8 -- env OT_AU | class=RUNTIME-INPUT-MISSING cause=OT-

