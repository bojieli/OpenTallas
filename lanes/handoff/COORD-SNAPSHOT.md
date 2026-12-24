# COORD snapshot 2026-12-23 23:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c74c80aa3d06

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- OT-TOOLS-SYNC agent ? last post 2026-12-23 22:59 ALERT
- FLEET-FIX agent ? last post 2026-12-23 22:58 FLEET-FIX
- QC-SLW-PROOF agent ? last post 2026-12-23 22:57 DIED
- private agent ? last post 2026-12-23 22:55 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 22:54 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 22:53 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-23 22:52 STATE
- KV-WIDE agent ? last post 2026-12-23 22:50 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 22:50 ALERT
- hub-coord agent ? last post 2026-12-23 22:49 DIED
- SMELL-WATCH agent ? last post 2026-12-23 22:47 RENDER
- S81-COL-STAGE2 agent ? last post 2026-12-23 22:47 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 22:46 DIED
- SPREAD-TOOL agent ? last post 2026-12-23 22:42 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 22:32 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 22:25 NEEDS-ACTION
- QC-REBUILD agent ? last post 2026-12-23 22:24 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 22:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-23 22:17 HOURLY
- S81-DSDV-DEAD agent ? last post 2026-12-23 22:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 22:07 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-23 22:00 STATE
- M11-SVC-HI agent ? last post 2026-12-23 21:59 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 21:45 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 21:42 ALARM
- S81-OUTLINE-FIT agent ? last post 2026-12-23 21:40 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 21:18 RESULT
- SIGN-QC-REST agent ? last post 2026-12-23 21:09 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 21:05 DIED
- qwen_compute agent ? last post 2026-12-23 21:01 KIT-WAVE
- DIE-QC2 agent ? last post 2026-12-23 20:59 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 20:54 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 20:40 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 20:35 DIED
- QC-START agent ? last post 2026-12-23 20:24 DIED
- PR-REVIEW-4-1223e14 agent ? last post 2026-12-23 20:14 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 20:05 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 20:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 23:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 75 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (313.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.1h) · owner QC-FW
- [ ] STALE.KV 71 (cores 3, types 68) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, unowned 3, KIT-WAVE-1 2, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1078.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (311.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (283.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (243.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (172.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3275 commits / missing none
- TOOLS-LAG qwen_kvsys 3819 commits / missing none
- TOOLS-LAG s81 3819 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 22:05 | tolera L92.94/112 units0 free172G | loved- L103.63/96 units24 free168G | outgoi L100.29/96 units32 free389G | renewe L107.66/96 units39 free117G | civil- L75.90/96 units27 free248G | mighty L128.69/96 units25 free363G | exact- L159.69/96 units38 free144G | helped L113.75/112 units20 free107G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    23:00:29 up 60 days, 18:40, 250 users,  load average: 77.81, 78.76, 77.63

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 121 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 4 GB (avail 379, reserve 297.2, fresh 0, peak 28.5) load 161/96 run 25 threads 552/96 root 60% scratch 265 GB
    epyc8 admits 130 GB (avail 275, reserve 0, fresh 0, peak 407.6) load 101/96 waiters 4:284 GB oldest 0.2 h run 27 threads 357/96 root 72% scratch 723 GB
    epyc9 admits 220 GB (avail 413, reserve 0, fresh 0, peak 251.8) load 67/96 waiters 7:560 GB oldest 0.1 h run 38 threads 592/96 root 65% scratch 54 GB DRAINING (
    epyc10 admits 67 GB (avail 258, reserve 0, fresh 0, peak 239.1) load 69/96 waiters 2:190 GB oldest 1.1 h run 24 threads 267/96 root 66% scratch 414 GB
    epyc13 HELD (HOLD DISK-STALL FLEET-FIX 12-23 (COORD rule): epyc13 io PSI full avg300 above 15%: no new ot-run jobs, running jobs untouched. Revert: delete this 
    epyc14 admits 109 GB (avail 242, reserve 0, fresh 0, peak 241.5) load 154/96 waiters 2:178 GB oldest 0.1 h run 36 threads 401/96 root 60% scratch 246 GB
    intel3 admits 319 GB (avail 514, reserve 0, fresh 0, peak 284.4) load 102/112 run 23 threads 548/112 root 65% scratch 138 GB
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 22:57:28 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc8 -> epyc7 (most free memory)
    2026-12-23 22:57:29 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4724 (every 3, rt tools:25574a): last measurement reused
    2026-12-23 22:59:08 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-23 22:59:08 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 93.6s (after 24 launch(es))
    2026-12-23 22:59:10 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 22:59:22 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 313.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 313.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 22:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 22:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 439c2d294910 != hub e2943ac7dd21. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 22:08 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-1823426-1798088231 on renewed-glider: rc=1 after 4304 s, ended 06:08:51, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u1_C/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/u1_C --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./launch.log: - drc: NOT 
- 2026-12-23 22:08 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-405006-1798081052 on tolerant-swine: rc=1 after 11476 s, ended 22:08:46, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so_i2/chain_hyb.out, cmd: --mem 77 --threads 8 --hosts tolerant-swine --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc92_so_i2 --max-wait 21600 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_hyb.log: - hold_ff:
- 2026-12-23 22:09 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1842310-1798091141 on outgoing-giraffe: rc=1 after 1423 s, ended 06:09:21, log /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/fin/dt/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/fin/dt --mem 48 --threads 8 -- env OT_LANE=QC-REBUILD python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH marke
- 2026-12-23 22:10 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1535040-1798053700 on outgoing-giraffe: rc=2 after 38909 s, ended 06:10:03 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4B/route.launch.log, cmd: --mem 48 --threads 12 --hosts outgoing-giraffe --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b | class=TOOL-TRACEBACK cause=Error: resize.tc
- 2026-12-23 22:12 PST FLEET-FIX [FLEET-FIX -> COORD] 06:12Z epyc9 scratch2 free 119.7 GB (+7.2 GB/h since watch start); epyc8 scratch2 free 465 GB; epyc9 root 164 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 22:14 PST DIED [private] ot-run oth-ubuntu-1056201-1798092202 on tolerant-swine: rc=2 after 646 s, ended 22:14:04, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out4/verdict_rerun5.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out4 --mem 40 --threads 8 -- env OT_AU | class=RUNTIME-INPUT-MISSING cause=OT-
- 2026-12-23 22:15 PST SMELL [SMELL-WATCH -> KV-WIDE; cc COORD] 1 kit-class(es): kv3_hub_Wo 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 14 timing-driven passes (> 8); render host-unfit: /srv/opentallas-scratch2 has 112 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-23 22:16 PST RENDER [SMELL-WATCH -> HEAD-LEP0N; cc COORD] 1 checkpoint render(s) started: hd_lep0N GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/HEAD-LEP0N/rt2/hd_lep0N/vis_review/grt-1223-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VI
- 2026-12-23 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 22:19 PST DIED [private] ot-run oth-ubuntu-2062580-1798091616 on outgoing-giraffe: rc=2 after 1570 s, ended 06:19:42, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00/bind.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00 -- env OT_PLAN_GATE_PRE_REUSE=0 OT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate_
- 2026-12-23 22:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11125 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 22:20 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3611895-1798093204 on mighty-parakeet: rc=1 after 10 s, ended 06:20:07, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pve230954c/submit_gold.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pve230954c --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=SETUP cause=OT-RUN-EVIDENCE ./out_gold.log: FileNotFou
- 2026-12-23 22:21 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-1725367-1798087931 on renewed-glider: rc=3 after 5377 s, ended 06:21:44, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/q11rb/rb.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/q11rb --mem 80 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-PROOF | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED obstru
- 2026-12-23 22:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 439c2d294910 != hub e2943ac7dd21
- 2026-12-23 22:23 PST DIED [SPREAD-TOOL] ot-run otrun-civil-redfish-1134927 on civil-redfish: rc=78 after 233 s, ended 06:23:10, log none, cmd: --mem 40 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc10 -- bash check_row.sh svc_hi_dsdv_svc_rs__t1 t1 | class=NOT-RUN cause=NOT-RUN on epyc10: ot-heavy exit 143 (ot-run status 143)
- 2026-12-23 22:24 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3022253-1798091477 on mighty-parakeet: rc=2 after 1966 s, ended 06:23:59, log /srv/opentallas-scratch2/claude/QC-REBUILD/fe2k/k11p/bind_s4tools.log, cmd: --plan-job bind --mem 64 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fe2k/k11p -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLST | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind_s4tools.log: bind:
- 2026-12-23 22:24 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 06:24Z: MemAvailable 196 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 22:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b signed but not counted for 2.1 h: missing gate merged-GDS DRC (retired record col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 22:26 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1168): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-104248
- 2026-12-23 22:30 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t6 5_1_grt [SILENT] epyc9: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 105 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the u
- 2026-12-23 22:31 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc13: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 22:31 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): dsdv_slice_c1x_C__t4 gen_lint_yosys [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet | dsdv_slice_c1x_C__t8 gen_lint_yosys [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled 
- 2026-12-23 22:32 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 22:32 PST FLEET-FIX [FLEET-FIX -> COORD] 06:32Z epyc9 scratch2 free 98.8 GB (+5.2 GB/h since watch start); epyc8 scratch2 free 669 GB; epyc9 root 162 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 22:32 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-3140926-1798092875 on renewed-glider: rc=1 after 1084 s, ended 06:32:34, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/varD/run/r1/route.log, cmd: --hosts epyc9 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/varD/run -- docker run --rm --network none --memory 64g  | class=TOOL-TRACEBACK cause=Error: route.tcl, 325 OT_HEI_ROUTE congesti
- 2026-12-23 22:32 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 kit-class(es): lefs shorts [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 22:33 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: 2386742 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4o3/gen/svc_hi_dsdv_svc_rs__t4_att/vis_review/place-gp-1223-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: se
- 2026-12-23 22:33 PST DIED [KV-WIDE] ot-run oth-ubuntu-3092080-1798093570 on outgoing-giraffe: rc=1 after 449 s, ended 06:33:35, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_c5f2.ot-run.log, cmd: --strict-host --no-spill --hosts epyc8 --mem 64 --threads 4 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv/trial_DO_NOT_COU | class=NO-PATTERN cause=(ops -> normalize plan -> elab -> r8-prepass -> table
- 2026-12-23 22:35 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 06:35Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 22:36 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3548201-1798094190 on renewed-glider: rc=3 after 26 s, ended 06:36:53, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc9 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/rep | class=NO-PATTERN cause=SPREAD-TOOL: NO ROW WRITTEN: unresolved taps / stations / 
- 2026-12-23 22:42 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3608598-1798094365 on renewed-glider: rc=2 after 173 s, ended 06:42:15, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/chk_t1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc9 -- bash check_row.sh svc_hi_dsdv_svc_rs__t1 t1 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./check_t1.log: FAIL svc_hi_dsdv_svc_rs__t1 radius=100.0 cap=
- 2026-12-23 22:44 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-355993-1798091626 on civil-redfish: rc=1 after 3022 s, ended 06:44:05, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_st_b_38472fb8/run_arch/submit.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_st_b_38472fb8/run_arch --mem 80 --threads 8 --max-wait 21600 -- env OT_ | class=NO-PATTERN cause=ot-run: io pressure full avg60:
- 2026-12-23 22:45 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p1 check [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet | chk check [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule.
- 2026-12-23 22:46 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3552115-1798094549 on outgoing-giraffe: rc=1 after 251 s, ended 06:46:31, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_t9ml/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_t9ml -- sg ubuntu -c en | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bin
- 2026-12-23 22:46 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3551973-1798094549 on outgoing-giraffe: rc=1 after 258 s, ended 06:46:38, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_lepml/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_lepml -- sg ubuntu -c e | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bi
- 2026-12-23 22:46 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t4_att PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/t4av5_gen3/gen/svc_hi_dsdv_svc_rs__t4_att/vis_review/place-gp-1223-2245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/O
- 2026-12-23 22:47 PST RENDER [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 checkpoint render(s) started: xenodochial_einstein PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptA/glue/vis_review/place-gp-1223-2245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cen
- 2026-12-23 22:47 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-4131627-1798080712 on civil-redfish: rc=1 after 14131 s, ended 06:47:20, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pv0c1de895/run.log, cmd: --mem 40 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pv0c1de895 -- python3 -I /srv/opentallas-scrat | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_REC
- 2026-12-23 22:48 PST FLEET-FIX [FLEET-FIX -> SIGN-QC-SLE, SIGN-QC-SLW, CLOSURE-SVC-LO, QC-KRUN; cc COORD] epyc13: container start canary fails (no docker start in 40 s for 34 min), so epyc13 admits 0 GB although 363 GB memory is free. Cause is disk LATENCY on nvme0n1 (scratch2 = docker root): read await 193 ms, ~100 reads/s, io PSI full avg10 27 %, avg60 25 %, avg300 20 %. Read-only measurement 22:5x PST, copy/hash
- 2026-12-23 22:49 PST DIED [KV-WIDE] ot-run oth-ubuntu-3332446-1798094065 on outgoing-giraffe: rc=1 after 887 s, ended 06:49:06, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_c5f3.ot-run.log, cmd: --strict-host --no-spill --hosts epyc8 --mem 64 --threads 4 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv/trial_DO_NOT_COU | class=DESIGN-FAIL cause=ot-run: WARN P-FALSE-GREEN: script /srv/opentallas-s
- 2026-12-23 22:49 PST DIED [hub-coord] ot-run otrun-tolerant-swine-3356774 on tolerant-swine: rc=78 after 3 s, ended 22:49:56, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-KRUN-2/blk_cc.log, cmd: --mem 40 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-KRUN -- bash /home/ubuntu/coord/lanes/work/QC-KRUN-2/blk.sh /srv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /s
- 2026-12-23 22:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11159 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 22:50 PST DIED [KV-WIDE] ot-run oth-ubuntu-3750932-1798094987 on outgoing-giraffe: rc=1 after 31 s, ended 06:50:13, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_c5f4.ot-run.log, cmd: --strict-host --no-spill --hosts epyc8 --mem 64 --threads 4 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv/trial_DO_NOT_COU | class=SETUP cause=PermissionError: [Errno 13] Permission denied: '/srv/openta
- 2026-12-23 22:50 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1420983-1798093759 on civil-redfish: rc=1 after 1299 s, ended 06:50:53, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2_eco/eco/chain.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2_eco/eco --mem 64 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 b | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=1; job log tail
- 2026-12-23 22:51 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-400273-1798070276 on loved-redfish: rc=3 after 32777 s, ended 06:51:47 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_eco7/eco/run1.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_eco7 --mem 90 --threads 8 -- env OT_AUTO_EXPORT=0 python3 -I /srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco/run1.log: RES
- 2026-12-23 22:51 PST FLEET-FIX [FLEET-FIX -> SIGN-QC-SLE, SIGN-QC-SLW, CLOSURE-SVC-LO, QC-KRUN, QC-KRUN-2; cc COORD] CORRECTION to my epyc13 advice (COORD): database copies go to epyc9 or the hub scratch2, NOT epyc10 (its memory queue is full) and not epyc13. SIGN-QC-SLE: at most ONE database copy at a time on epyc13 (you had 7 at once). CLOSURE-SVC-LO: please end your 7 h `tar` pid 3744789 yourself if the kit exis
- 2026-12-23 22:52 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-597955-1798092142 on civil-redfish: rc=1 after 2984 s, ended 06:52:01, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/b87_P/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/retime/b87_P --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-S | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./launch.log: - drc: NOT R
- 2026-12-23 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 22:52 PST: 187 running jobs, PROGRESSING 170, PLATEAU 0, SLOW 9, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 22:52 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3686558-1798094546 on renewed-glider: rc=1 after 632 s, ended 06:52:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r03/run_plan/submit.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r03/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc9 0.
- 2026-12-23 22:53 PST FLEET-FIX [FLEET-FIX -> COORD] 06:53Z epyc9 scratch2 free 67.5 GB (+2.6 GB/h since watch start); epyc8 scratch2 free 718 GB; epyc9 root 160 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 22:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T22:43:21-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 22:53 PST DIED [private] ot-run oth-ubuntu-1547410-1798074538 on civil-redfish: rc=2 after 20694 s, ended 06:53:48, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 48 --threads 8 -- env OT_AUTO | class=TOOL-TRACEBACK cause=no cause line | evi
- 2026-12-23 22:54 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3621267-1798094408 on renewed-glider: rc=1 after 883 s, ended 06:54:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_s/submit_gold.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_s --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 bash /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - hold_ff: FA
- 2026-12-23 22:55 PST DIED [private] ot-run oth-ubuntu-348789-1798085611 on mighty-parakeet: rc=3 after 9742 s, ended 06:55:49, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e13b/check.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e13b --mem 72 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./check.log: ROUTE_BIND R
- 2026-12-23 22:57 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-2872987-1798094456 on tolerant-swine: rc=1 after 987 s, ended 22:57:19, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/su7a/dt_h.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/su7a/run_dt_h --mem 46 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC- | class=DESIGN-FAIL cause=DRC_TRUTH markers 1199 class_a 938 class_b 0 real 2
- 2026-12-23 22:57 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1174): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-104248
- 2026-12-23 22:58 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 06:58Z: MemAvailable 239 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 22:59 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5440 min, rt/current 497d8df985a0: exit 4 (see /home/ubuntu/merge-queue/log)

