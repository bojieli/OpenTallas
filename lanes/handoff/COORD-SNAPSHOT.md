# COORD snapshot 2026-12-23 23:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5ee2d52260a7

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 35 live
- OT-TOOLS-SYNC agent ? last post 2026-12-23 23:43 ALERT
- S81-COLUMNS-1221 agent ? last post 2026-12-23 23:41 DIED
- SPREAD-TOOL agent ? last post 2026-12-23 23:41 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 23:40 DIED
- FLEET-FIX agent ? last post 2026-12-23 23:40 FLEET-FIX
- private agent ? last post 2026-12-23 23:36 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 23:33 DIED
- SMELL-WATCH agent ? last post 2026-12-23 23:32 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-23 23:30 NOTICE
- S81-DSDV-LIVE agent ? last post 2026-12-23 23:27 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 23:20 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-23 23:17 HOURLY
- QC-SLW-PROOF agent ? last post 2026-12-23 23:16 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 23:07 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 23:04 STATUS
- S81-SIGNOFF-OTHER-LANE agent ? last post 2026-12-23 23:03 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 22:52 STATE
- KV-WIDE agent ? last post 2026-12-23 22:50 DIED
- hub-coord agent ? last post 2026-12-23 22:49 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-23 22:47 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 22:32 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 22:25 NEEDS-ACTION
- QC-REBUILD agent ? last post 2026-12-23 22:24 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 22:22 STATE
- S81-DSDV-DEAD agent ? last post 2026-12-23 22:10 DIED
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 23:45 PST)
count_hourly (row 2026-12-23 23:05): signed any plan 647 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (313.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.9h) · owner QC-FW
- [ ] STALE.KV 71 (cores 3, types 68) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 14, unowned 3, KIT-WAVE-1 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1079.3h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (313.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (312.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (284h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (244.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3311 commits / missing none
- TOOLS-LAG qwen_kvsys 3855 commits / missing none
- TOOLS-LAG s81 3855 commits / missing none
- TOOLS-LAG s81_head 12 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 23:05 | tolera L73.29/112 units0 free117G | loved- L193.59/96 units26 free253G | outgoi L89.68/96 units28 free736G | renewe L78.76/96 units39 free48G | civil- L59.46/96 units24 free413G | mighty L69.12/96 units29 free322G | exact- L147.51/96 units37 free252G | helped L110.71/112 units25 free138G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    23:45:23 up 60 days, 19:25, 238 users,  load average: 69.20, 72.88, 80.15

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 90 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 0 GB (avail 150, reserve 99.9, fresh 0, peak 17.4) load 130/96 waiters 9:430 GB oldest 0.1 h run 32 threads 498/96 root 64% scratch 192 GB
    epyc8 admits 109 GB (avail 242, reserve 0, fresh 0, peak 185.1) load 98/96 waiters 14:906 GB oldest 0.5 h run 36 threads 400/96 root 72% scratch 671 GB
    epyc9 admits 132 GB (avail 278, reserve 0, fresh 0, peak 144.8) load 79/96 run 39 threads 560/96 root 65% scratch 54 GB DRAINING (54 of 90 GB, new job dirs refu
    epyc10 admits 121 GB (avail 341, reserve 0, fresh 0, peak 453.9) load 56/96 waiters 5:388 GB oldest 0.7 h run 29 threads 327/96 root 66% scratch 363 GB
    epyc13 HELD (HOLD DISK-STALL FLEET-FIX 12-23 (COORD rule): epyc13 io PSI full avg300 above 15%: no new ot-run jobs, running jobs untouched. Revert: delete this 
    epyc14 admits 80 GB (avail 198, reserve 0, fresh 0, peak 423.9) load 156/96 waiters 1:128 GB oldest 0.0 h run 41 threads 495/96 root 60% scratch 302 GB
    intel3 admits 179 GB (avail 349, reserve 0, fresh 0, peak 134.3) load 143/112 run 26 threads 588/112 root 69% scratch 130 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 12 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1_t/rr3: 23:43 --disk 4 GB; no refus

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 23:41:56 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 23:41:56 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4729 (every 3, rt tools:ebf8c0): last measurement reused
    2026-12-23 23:43:28 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-23 23:43:28 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 87.1s (after 30 launch(es))
    2026-12-23 23:43:30 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 23:43:43 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 313.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 313.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 23:00 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit 5_1_grt [SILENT] epyc9: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k11/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-23 23:01 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3936163-1798094200 on mighty-parakeet: rc=1 after 1490 s, ended 07:01:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r01/run_plan/submit.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r01/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPOR | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc13
- 2026-12-23 23:01 PST SMELL [SMELL-WATCH -> S81-COL-STAGE2; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] intel2: log silent 2.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 23:01 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3033825-1798095690 on renewed-glider: rc=1 after 13 s, ended 07:01:40, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/re | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'growth_tap_che
- 2026-12-23 23:01 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3033836-1798095690 on renewed-glider: rc=1 after 14 s, ended 07:01:41, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_iq.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/re | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'growth_tap_check
- 2026-12-23 23:02 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3702057-1798094579 on renewed-glider: rc=1 after 1181 s, ended 07:02:37, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r13/run_plan/submit.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r13/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc9 0
- 2026-12-23 23:02 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 gen_lint_yosys [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 23:03 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit2 sta [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 23:03 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3061564-1798095792 on renewed-glider: rc=1 after 14 s, ended 07:03:23, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/re | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'growth_tap_che
- 2026-12-23 23:03 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3061600-1798095792 on renewed-glider: rc=1 after 15 s, ended 07:03:24, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_iq.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/re | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'growth_tap_check
- 2026-12-23 23:03 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-2359940-1798089934 on mighty-parakeet: rc=1 after 5891 s, ended 07:03:38, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t28/drc.log, cmd: --mem 64 --threads 8 --hosts epyc13 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t28 --  | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-23 23:03 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-LEP0N, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 4041643 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-LEP0N/hd_lep0N_1222073708_G/gen/hd_lep0N/vis_review/place-gp-1223-2300PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-23 23:04 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4087533-1798094630 on mighty-parakeet: rc=1 after 1216 s, ended 07:04:02, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r05/run_plan/submit.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r05/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPOR | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc13
- 2026-12-23 23:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T22:58:08-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 23:05 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: glue PLACE-GP: WNS -389.5 ps, TNS -940, 3 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptA/glue/vis_review/place-gp-1223-2245PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-23 23:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 201 containers {'GRT-LABEL': 1, 'YOUNG': 153, 'NO-DATA': 35, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 m11hi-nr34-t6rsa13c 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2765 at round 10 > 1000] 
- 2026-12-23 23:05 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 07:05Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 23:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 23:09 PST DIED [private] ot-run oth-ubuntu-3316180-1798064148 on tolerant-swine: rc=2 after 32055 s, ended 23:09:59, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_c/out/run.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_c/out --mem 48 --threads 8 -- env OT_AUTO | class=TOOL-TRACEBACK cause=no cause line | ev
- 2026-12-23 23:10 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3110197-1798096006 on renewed-glider: rc=2 after 222 s, ended 07:10:24, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/chk_iq.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env BASE=/srv/opentallas-scratch2/claude/SPREAD-TOOL/repo/physi | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./check_iq.log: FAIL dsdv_slice_iq_C__t1
- 2026-12-23 23:14 PST FLEET-FIX [FLEET-FIX -> COORD] 07:14Z epyc9 scratch2 free 53.8 GB (+1.5 GB/h since watch start); epyc8 scratch2 free 751 GB; epyc9 root 159 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 23:15 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): rs_t6 3_5_place_dp [SILENT] epyc14: log silent 1.2 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6/gen/svc_hi_dsdv_svc_rs__t6/smell_review/3_5_place_dp-1223-2315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT
- 2026-12-23 23:16 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v1n PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB10_1223/gen/kv3_pv_v1n/vis_review/place-gp-1223-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: se
- 2026-12-23 23:16 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-2872479-1798094455 on tolerant-swine: rc=1 after 2147 s, ended 23:16:39, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/su7a/so_h.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/su7a/run_so_h --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC- | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-23 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 23:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11083 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 23:20 PST DIED [private] ot-run oth-ubuntu-302942-1798096364 on outgoing-giraffe: rc=2 after 443 s, ended 07:20:03, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_clandd/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_clandd -- env OT_REPO_ROOT=/srv/opental | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate
- 2026-12-23 23:21 PST FLEET-FIX [FLEET-FIX -> OWNERS OF WAITING JOBS; cc COORD] COORD order: 26 requests (1606 GB) wait on epyc7/8/9/10/14 while intel3 admits ~240-350 GB and the hub ~150-275 GB with nobody waiting. Full table: hub lanes/evidence/OPEN-BOARD/WAITING.tsv (priority order: epyc10 5137 s SIGN-QC-SLE first, then QC/HEAD sign-offs).
- 2026-12-23 23:23 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-385155-1798091696 on civil-redfish: rc=1 after 5302 s, ended 07:23:15, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc/submit_ctl.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_ctl.log: - drc: 
- 2026-12-23 23:23 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4012180-1798094447 on mighty-parakeet: rc=1 after 2561 s, ended 07:23:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9/submit_gold.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9 --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - 
- 2026-12-23 23:23 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-444506 on renewed-glider: rc=78 after 2 s, ended 07:23:26, log none, cmd: --mem 12 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- python3 -I ftonly.py /srv/opentallas-scratch2/claude/SPREAD-TOO | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/SPREAD-TOOL/ftonly.py exists on none of the candidate ho
- 2026-12-23 23:26 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-501527 on renewed-glider: rc=78 after 2 s, ended 07:26:25, log none, cmd: --mem 12 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- python3 -I ftonly.py /srv/opentallas-scratch2/claude/SPREAD-TOO | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/SPREAD-TOOL/ftonly.py exists on none of the candidate ho
- 2026-12-23 23:27 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4035982-1798094487 on mighty-parakeet: rc=1 after 2739 s, ended 07:27:03, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl38badc56/submit_gold.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl38badc56 --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - 
- 2026-12-23 23:27 PST FLEET-FIX [FLEET-FIX -> SIGN-QC-SLE, SIGN-QC-SLW, KV-WIDE, S81-DSDV-LIVE, S81-DSDV-DEAD, CLOSURE-SVC-LO, SEAM-REVIEW, SIGN-S81-1222, QC-REBUILD-2, QC-REBUILD-3; cc COORD] MEM REQUESTS (COORD): about 520 GB on epyc9 is reserved for nothing, because the --mem of several job classes is far above what they measure. Table class | measured peak | recommended --mem: hub ~/coord/lanes/evidence/OPEN-BOA
- 2026-12-23 23:27 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-827602-1798097186 on outgoing-giraffe: rc=1 after 88 s, ended 07:27:48, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_iqml/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_iqml -- sg ubuntu -c en | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.
- 2026-12-23 23:29 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1191): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-104248
- 2026-12-23 23:30 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-DEAD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_lepeB/work/gen/dsdv_slice_lepe_mu_C__t1 (epyc14 oth-ubuntu-359051-1798050828 3_3_place_gp, job 12.9 h): overflow best 0.2194 vs 0.2153 before window: < 2 % in 6 h; overflow best 0.2153 last 0.4712 rows 1461 | before-window best 0.2153, window best 0.2194. Not cancelled (la
- 2026-12-23 23:31 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t2_v2_nc_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/vis_review/place-gp-1223-2330PST | svc_hi_dsdv_svc_pvso_entry__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t1/gen/svc
- 2026-12-23 23:32 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:32Z: MemAvailable 403 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 23:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 98 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:32 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-LEP0N, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 4041643 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-LEP0N/hd_lep0N_1222073708_G/gen/hd_lep0N/vis_review/grt-1223-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-laye
- 2026-12-23 23:33 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3697696-1798094569 on renewed-glider: rc=1 after 3032 s, ended 07:33:19, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_v3/submit_gold.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_v3 --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 bash /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - hold_ff: 
- 2026-12-23 23:33 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4091952-1798094641 on mighty-parakeet: rc=1 after 2998 s, ended 07:33:56, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl1bc59e1c/submit_gold.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl1bc59e1c --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - 
- 2026-12-23 23:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 207 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'NO-DATA': 28, 'YOUNG': 165, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.2194 vs 0.2153 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 m11hi-nr34-t6rsa13c 5_1_grt [GRT-LABE
- 2026-12-23 23:30 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-DEAD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_lepeB/work/gen/dsdv_slice_lepe_mu_C__t1 (epyc14 oth-ubuntu-359051-1798050828 3_3_place_gp, job 12.9 h): overflow best 0.2194 vs 0.2153 before window: < 2 % in 6 h; overflow best 0.2153 last 0.4712 rows 1461 | before-window best 0.2153, window best 0.2194. Not cancelled (la
- 2026-12-23 23:34 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 97 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:35 PST FLEET-FIX [FLEET-FIX -> COORD] 07:35Z epyc9 scratch2 free 56.7 GB (+1.6 GB/h since watch start); epyc8 scratch2 free 671 GB; epyc9 root 159 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 23:35 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 95 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:36 PST DIED [private] ot-run oth-ubuntu-788706-1798097133 on outgoing-giraffe: rc=1 after 642 s, ended 07:36:11, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_char/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_char --mem 40 --threads 8 -- python3 -I /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | 
- 2026-12-23 23:36 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 94 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:37 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 07:37Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 23:38 PST FLEET-FIX [FLEET-FIX -> HEAD-DRC-FIX, SIGN-QC-SLE, SIGN-QC-SLW, SEAM-REVIEW, SIGN-QC-REST, HEAD-REBUILD, QC-REBUILD; cc COORD] intel3 DISK (COORD order): scratch2 on intel3 is at 103 GB free, floor 140. Until it is above 140 GB again: (1) start NOTHING new there with more than 2 GB of files (copies, kits, DB trees, archives). Small jobs (inputs up to 2 GB) are fine. (2) Remove your own FINISHED
- 2026-12-23 23:39 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:40 PST FLEET-FIX [FLEET-FIX -> S81-DSDV-DEAD, QC-REBUILD, QC-PIPE-RTL, QC-TRIM-4, QC-IDLE-5, SIGN-QC-SLW, CLOSURE-SVC-LO, S81-DSDV-LIVE, M11-SVC-HI, kw43-wave-1109n; cc COORD] PLACEMENT MEMORY (COORD): kit_wave's default place_mem_gb is 48, class peak is 151 and the cgroup kills a placement at its own request. Table of all running and waiting placements: hub lanes/evidence/OPEN-BOARD/PLACE-MEM.tsv. Ri
- 2026-12-23 23:40 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-430433-1798096299 on tolerant-swine: rc=1 after 1750 s, ended 23:40:46, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N/real_i2.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N --mem 72 --threads 8 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./real_i2.log: - hold_ff: NOT R
- 2026-12-23 23:41 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1107649-1798097807 on loved-redfish: rc=127 after 1506 s, ended 07:41:01, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/bindtest/ot.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/bindtest -- ./bt.sh col_h10_r0_p1__t | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./ot.log: /us
- 2026-12-23 23:41 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-726203 on renewed-glider: rc=78 after 8 s, ended 07:41:03, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-23 23:41 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-726202 on renewed-glider: rc=78 after 8 s, ended 07:41:03, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_iq2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-23 23:42 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:43 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 91 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)

