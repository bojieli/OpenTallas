# COORD snapshot 2026-12-24 00:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 187864b9cdd2

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 0 live

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 00:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 76 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (314.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.1h) · owner QC-FW
- [ ] STALE.KV 72 (cores 3, types 69) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, unowned 3, KIT-WAVE-1 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1079.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (312.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (284.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (244.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (173.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3323 commits / missing none
- TOOLS-LAG qwen_kvsys 3867 commits / missing none
- TOOLS-LAG s81 3867 commits / missing none
- TOOLS-LAG s81_head 24 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 23:05 | tolera L73.29/112 units0 free117G | loved- L193.59/96 units26 free253G | outgoi L89.68/96 units28 free736G | renewe L78.76/96 units39 free48G | civil- L59.46/96 units24 free413G | mighty L69.12/96 units29 free322G | exact- L147.51/96 units37 free252G | helped L110.71/112 units25 free138G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    00:00:27 up 60 days, 19:40, 238 users,  load average: 70.67, 72.02, 74.90

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 88 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 0 GB (avail 172, reserve 117.9, fresh 0, peak 19.1) load 147/96 waiters 16:707 GB oldest 0.2 h run 28 threads 562/96 root 64% scratch 165 GB
    epyc8 admits 108 GB (avail 241, reserve 0, fresh 0, peak 317.5) load 98/96 waiters 18:907 GB oldest 0.2 h run 37 threads 411/96 root 72% scratch 646 GB
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 40 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 admits 86 GB (avail 287, reserve 0, fresh 0, peak 288.5) load 54/96 waiters 9:710 GB oldest 0.9 h run 28 threads 317/96 root 69% scratch 387 GB
    epyc13 admits 640 GB (avail 760, reserve 56, fresh 0, peak 15.6) load 13/96 run 10 threads 157/96 root 60% scratch 318 GB
    epyc14 admits 109 GB (avail 242, reserve 0, fresh 0, peak 368.4) load 145/96 waiters 1:128 GB oldest 0.1 h run 38 threads 429/96 root 60% scratch 355 GB
    intel3 admits 199 GB (avail 380, reserve 0, fresh 0, peak 113.2) load 146/112 run 23 threads 554/112 root 69% scratch 128 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 23 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fe8210_hyb_NOT_FOR_COUNT: 23:58 --disk 20 GB (default); no refusal on the 
    ot-run status: BLOCKED 18 min HEAD-REBUILD /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N: 23:52 --disk 20 GB (default); localhost: scratch disk /srv/openta

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 23:58:46 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 23:58:46 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 23:59:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3867 commits / missing none
    2026-12-23 23:59:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3867 commits / missing none
    2026-12-23 23:59:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 24 commits / missing none
    2026-12-23 23:59:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3323 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 23:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): pvso_t1 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t1/gen/svc_hi_dsdv_svc_pvso_entry__t1/smell_review/3_5_place_dp-1223-2345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running
- 2026-12-23 23:46 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl19bb38ef_1224055400/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1223-2345PST (floorplan.png, density.png
- 2026-12-23 23:47 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 90 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:48 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3865714-1798093949 on mighty-parakeet: rc=1 after 4539 s, ended 07:48:03, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pve230954c/submit_gold.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pve230954c --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - 
- 2026-12-23 23:48 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 89 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:49 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-2398510 on tolerant-swine: rc=78 after 4 s, ended 23:49:26 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6/otrun_dr.log, cmd: --mem 64 --threads 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6 -- bash -c docker run --r | class=RAIL-KILL cause=NOT-RUN no host qualifies (localho
- 2026-12-23 23:49 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1723920-1798098514 on outgoing-giraffe: rc=2 after 79 s, ended 07:49:46, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_lepml/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_lepml -- sg ubuntu -c e | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind
- 2026-12-23 23:49 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1724417-1798098515 on outgoing-giraffe: rc=2 after 80 s, ended 07:49:48, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_iqml/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_iqml -- sg ubuntu -c en | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind:
- 2026-12-23 23:49 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1724235-1798098515 on outgoing-giraffe: rc=2 after 81 s, ended 07:49:48, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_t9ml/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_t9ml -- sg ubuntu -c en | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind:
- 2026-12-23 23:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 10998 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 23:50 PST FLEET-FIX [FLEET-FIX -> SEAM-REVIEW, SIGN-S81, SIGN-KV, TOOLFIX, S81-COLUMNS-1222; cc COORD] epyc13 IS OPEN (COORD rule). Write test, 3 runs each: series 1 = 66 / 120 / 134 MB/s, series 2 = 432 / 135 / 135 MB/s, reads 2.4-4.9 GB/s, PSI full avg300 under 1 % in series 2, admit 697 GB, disk 175 GB free. I removed the `epyc13 HOLD` line from held_hosts on the client machines (backup .bak-ff-1224).
- 2026-12-23 23:51 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3758464-1798094716 on renewed-glider: rc=1 after 3984 s, ended 07:51:37, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl16607c7a/submit_gold.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl16607c7a --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - h
- 2026-12-23 23:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 23:52 PST: 195 running jobs, PROGRESSING 179, PLATEAU 0, SLOW 10, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-23 23:52 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 91 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:53 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3737076-1798098682 on renewed-glider: rc=1 after 114 s, ended 07:53:13, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=TOOL-TRACEBACK cause=ValueError: dsdv_slice_lepw_mu_C__t1: explicit tap
- 2026-12-23 23:53 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 90 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 23:55 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T23:31:46-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 23:55 PST FLEET-FIX [FLEET-FIX -> COORD] 07:55Z epyc9 scratch2 free 46.1 GB (+0.8 GB/h since watch start); epyc8 scratch2 free 654 GB; epyc9 root 159 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 23:56 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4103404-1798094672 on mighty-parakeet: rc=1 after 4315 s, ended 07:56:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl8210183c/submit_gold.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl8210183c --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - 
- 2026-12-23 23:58 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3807676-1798098983 on renewed-glider: rc=3 after 105 s, ended 07:58:04, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause="max_disp_um": 820.8
- 2026-12-23 23:58 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 89 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)

