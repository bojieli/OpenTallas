# COORD snapshot 2026-12-23 01:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c05304940ae0

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 31 live
- S81-DSDV-LIVE agent ? last post 2026-12-23 01:29 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 01:28 DIED
- S81-START-PROVIDER agent ? last post 2026-12-23 01:26 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 01:26 ALERT
- QC-REBUILD agent ? last post 2026-12-23 01:26 DIED
- hub-coord agent ? last post 2026-12-23 01:24 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 01:24 DIED
- DIE-KV agent ? last post 2026-12-23 01:24 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 01:24 INFO
- M11-SVC-HI agent ? last post 2026-12-23 01:20 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-23 01:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 01:17 HOURLY
- QC-MARKS-SLE agent ? last post 2026-12-23 01:16 DIED
- SMELL-WATCH agent ? last post 2026-12-23 01:15 SMELL
- FLEET-FIX agent ? last post 2026-12-23 01:15 KEEP-SWEEP
- CLOSURE-SVC-LO agent ? last post 2026-12-23 01:15 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 01:07 STATE
- SIGN-QC-SLE agent ? last post 2026-12-23 01:07 DIED
- KIT-WAVE agent ? last post 2026-12-23 01:05 WAIT-STATE
- KV-HGI-WIDE agent ? last post 2026-12-23 01:04 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 01:03 STATUS
- KV-PV-REBUILD agent ? last post 2026-12-23 01:03 DIED
- SIGN-HEAD agent ? last post 2026-12-23 00:55 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 00:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 00:53 STATE
- HEAD-LEP0N agent ? last post 2026-12-23 00:53 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 00:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 00:30 STATE
- QC-DRC-CLASS agent ? last post 2026-12-23 00:25 DIED
- QC-START agent ? last post 2026-12-23 00:13 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 00:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 01:30 PST)
count_hourly (row 2026-12-23 01:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: none
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (291.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (291.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (291.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (291.6h) · owner QC-PLAN
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1057.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (291.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (290.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (261.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (222.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2771 commits / missing none
- TOOLS-LAG qwen_kvsys 3315 commits / missing none
- TOOLS-LAG s81 3315 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 01:05 | tolera L145.28/112 units0 free95G | loved- L88.90/96 units35 free330G | outgoi L11.66/96 units10 free78G | renewe L92.64/96 units40 free46G | civil- L81.41/96 units20 free37G | mighty L6.79/96 units7 free73G | exact- L26.81/96 units13 free34G | helped L127.36/112 units34 free59G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  357G   88G  81% /
    01:30:21 up 59 days, 21:10, 224 users,  load average: 85.28, 87.46, 105.98

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 108 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 19 GB (avail 105, reserve 0, fresh 0, peak 702.4) load 144/96 waiters 26:1083 GB oldest 0.3 h run 43 threads 597/96 root 41% scratch 185 GB
    epyc8 admits 641 GB (avail 725, reserve 0, fresh 0, peak 86.2) load 53/96 run 20 threads 615/96 root 68% scratch 57 GB DRAINING (57 of 90 GB, new job dirs refus
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 40 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 17 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 41 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 33 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 193 GB (avail 372, reserve 0, fresh 0, peak 671.4) load 110/112 run 32 threads 664/112 root 57% scratch 56 GB DRAINING (56 of 90 GB, new job dirs 
    next 16-thread 32 GB job -> epyc7 (would queue)
    ot-run status: BLOCKED 556 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 46 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 01:25 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 14 min S81-DSDV-LIVE /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/pipetest: 01:26 --disk 20 GB (default); localhost: scratch disk /sr

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 01:29:51 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS intel3: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 
    2026-12-23 01:29:51 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t5: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-23 01:29:52 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-23 01:29:52 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/svc_hi_dsdv_svc_rs__t4_att: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-12-23 01:29:52 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-23 01:29:52 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 00:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 00:52 PST: 144 running jobs, PROGRESSING 136, PLATEAU 0, SLOW 3, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 00:53 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2916100-1798009162 on ubuntu: rc=1 after 6866 s, ended 00:53:40, log /tmp/drct.otrun.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/mk --mem 64 --threads 8 -- env OT_LANE=HEAD-LEP0N python3 -I /srv/opentallas | class=DESIGN-FAIL cause=DRC_TRUTH markers 3205 class_a 2767 class_b 0 real 47 odb 566976b27306
- 2026-12-23 00:54 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-87830-1798016026 on loved-redfish: rc=139 after 32 s, ended 08:54:15, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 00:54 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-20958-1798015923 on loved-redfish: rc=139 after 138 s, ended 08:54:16, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 00:54 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-4127220-1798015772 on loved-redfish: rc=139 after 291 s, ended 08:54:19, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 00:55 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-26613-1798014713 on renewed-glider: rc=1 after 1425 s, ended 08:55:33 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_ctl_n_p/so_ctl2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_ctl_n_p --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl2.log: - drc: 
- 2026-12-23 00:57 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 98 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 00:58 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-279974-1798016300 on loved-redfish: rc=12 after 17 s, ended 08:58:28 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4o3/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4o3/gen | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route w
- 2026-12-23 00:58 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-281239-1798016300 on loved-redfish: rc=12 after 18 s, ended 08:58:29 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4s2/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4s2/gen | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route w
- 2026-12-23 00:58 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 96 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 00:59 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-496410 on renewed-glider: rc=78 after 4 s, ended 08:59:56, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch
- 2026-12-23 01:00 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 kit-class(es): out deck_pin [SILENT] intel3: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 01:02 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_sys_c PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_sys_c_1222225005/gen/kv3_sys_c/vis_review/place-gp-1223-0100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer ov
- 2026-12-23 01:03 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-472941-1798016593 on loved-redfish: rc=12 after 17 s, ended 09:03:20 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t3rd/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t3rd/gen | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route w
- 2026-12-23 01:03 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1992018-1798009070 on renewed-glider: rc=1 after 7538 s, ended 09:03:23, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3ne_fe9_1223/v3ne/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3ne_fe9_1223/v3ne --mem 64 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python | class=TOOL-TRACEBACK cause=no cause line | evidence=./
- 2026-12-23 01:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T00:08:30-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 01:04 PST DIED [KV-HGI-WIDE] ot-run otrun-tolerant-swine-1652262 on tolerant-swine: rc=78 after 500 s, ended 01:04:13, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/gate/gate_hgi3.log, cmd: --die --mem 48 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind/tree_cl -- /usr/bin/python3 -I /srv/opentallas-scratch2/claude/rt/93db | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk
- 2026-12-23 01:04 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 95 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:05 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-23 01:05 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:05 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-23 01:07 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-226708-1798014199 on tolerant-swine: rc=1 after 2634 s, ended 01:07:10 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/ctl_clf58b4dfb/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/ctl_clf58b4dfb --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_f
- 2026-12-23 01:07 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:07 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-892212-1798007580 on renewed-glider: rc=2 after 9288 s, ended 09:07:44 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/b5_t3/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/b5_t3/ge | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLAC
- 2026-12-23 01:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current 3d792fa702db != hub 9fefb77d3402 ; epyc9: rt/current f4dd972f2d23 != hub 9fefb77d3402. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 01:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 3d792fa702db != hub a26c271c904d ; epyc9: rt/current f4dd972f2d23 != hub a26c271c904d
- 2026-12-23 01:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 91 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:09 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-2475645-1798016764 on outgoing-giraffe: rc=1 after 215 s, ended 09:09:36, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed__r2/rep/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed__r2/rep --mem 48 --threads 8 -- docker run  | class=TOOL-TRACEBACK cause=OT-RUN-
- 2026-12-23 01:10 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-657437 on renewed-glider: rc=78 after 4 s, ended 09:10:00, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch
- 2026-12-23 01:11 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-23 01:12 PST STATUS [CLOSURE-SVC-LO] 09:12Z. (1) arm_M-T4g (svc_lo_dsdv_svc_rs__t4): bind copy epyc9 -> epyc7 done (6.2 GB, 39 files), kit stage started on epyc7 09:11:47Z (armkit_m11.sh, plan 0662a00ab592); freeze watcher armed; epyc9 has nothing more of mine running. (2) arm_M-T6c (svc_lo_dsdv_svc_rs__t6): run-item failed at kit_snap 01:02 PST (KIT_INPUT_MISSING: plan_m11_t6c absent on the die hosts epyc8
- 2026-12-23 01:12 PST DIED [DIE-KV] ot-run oth-ubuntu-2604881-1798017161 on outgoing-giraffe: rc=1 after 6 s, ended 09:12:45, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/bench_reset.run, cmd: --hosts epyc8 --mem 12 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x/bench -- docker run --rm --network none -u 1000:1000  | class=NO-PATTERN cause=%Error: verilator: Need --binary, --cc, --sc, --dpi-hdr
- 2026-12-23 01:13 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 90 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:15 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (492): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-11327
- 2026-12-23 01:15 PST SMELL [SMELL-WATCH -> SIGN-S81; cc COORD] 1 kit-class(es): slice_station__t17 base.drc [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 01:15 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-996439-1798010335 on loved-redfish: rc=137 after 8249 s, ended 09:15:50, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T2b-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T2b-35 -- bash /srv/opentallas | class=OOM cause=ot-run: BLOCKED 20 min: --disk 20 GB (defau
- 2026-12-23 01:16 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2682860-1798008626 on civil-redfish: rc=1 after 8791 s, ended 09:16:51, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_stm_v2__cl55be2264/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_stm_v2__cl55be2264 --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-23 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 01:18 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 89 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:19 PST DIED [hub-coord] ot-run oth-ubuntu-3881004-1798013508 on tolerant-swine: rc=1 after 4072 s, ended 01:19:37, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fw_v2__cl8f84514c/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fw_v2__cl8f84514c --mem 40 --threads 8 -- python3  | class=DESIGN-FAIL cause=DRC_TRUTH markers
- 2026-12-23 01:20 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1078126-1798017502 on loved-redfish: rc=2 after 108 s, ended 09:19:59, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/bind_sy.otrun, cmd: --priority die --mem 80 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN -- bash /srv/opentallas-scratch2/cla | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No 
- 2026-12-23 01:20 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-820262 on renewed-glider: rc=78 after 3 s, ended 09:20:04, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch
- 2026-12-23 01:21 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:21 PST DIED [hub-coord] ot-run oth-ubuntu-1010933-1798015238 on tolerant-swine: rc=1 after 2461 s, ended 01:21:36, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pv39aac7a1/drc_in.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pv39aac7a1 --mem 40 --threads 8 - | class=DESIGN-FAIL cause=DRC_
- 2026-12-23 01:22 PST DIED [hub-coord] ot-run oth-ubuntu-4066238-1798013735 on tolerant-swine: rc=1 after 4020 s, ended 01:22:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cl08d14f0d/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cl08d14f0d --mem 40 --threads 8 | class=DESIGN-FAIL cause=DRC_T
- 2026-12-23 01:22 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1645932-1798016141 on tolerant-swine: rc=1 after 1619 s, ended 01:22:36, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/bind_kvt2_b5rs_i2c.log, cmd: --mem 96 --threads 8 --hosts intel2 --plan-job bind --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind_kv
- 2026-12-23 01:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 87 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:23 PST DIED [hub-coord] ot-run oth-ubuntu-4058607-1798013729 on tolerant-swine: rc=1 after 4071 s, ended 01:23:17, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cldb4efe33/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cldb4efe33 --mem 40 --threads 8 | class=DESIGN-FAIL cause=DRC_T
- 2026-12-23 01:23 PST DIED [S81-OUTLINE-FIT] ot-run otrun-mighty-parakeet-451747 on mighty-parakeet: rc=78 after 4 s, ended 09:23:30 env=wave+6, log /srv/opentallas-scratch3/claude/S81-OUTLINE-FIT/chain_t57c_m9.log, cmd: --mem 64 --threads 12 --dir /srv/opentallas-scratch3/claude/S81-OUTLINE-FIT/kit/t57c_m9/gen/ot_s81sl_leaf__t57 --stage /srv/opentallas-scrat | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13
- 2026-12-23 01:24 PST DIED [hub-coord] ot-run oth-ubuntu-993770-1798015219 on tolerant-swine: rc=1 after 2633 s, ended 01:24:07, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pvcca9ff41/drc_in.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pvcca9ff41 --mem 40 --threads 8 - | class=DESIGN-FAIL cause=DRC_T
- 2026-12-23 01:24 PST DIED [DIE-KV] ot-run otrun-outgoing-giraffe-2919089 on outgoing-giraffe: rc=78 after 2 s, ended 09:24:30, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kr_v8.run, cmd: --hosts epyc8 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x/bench -- env OT_REPO_ROOT=/srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-23 01:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 01:24 PST DIED [S81-OUTLINE-FIT] ot-run otrun-mighty-parakeet-489201 on mighty-parakeet: rc=78 after 4 s, ended 09:24:36 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t57c_m9.log, cmd: --mem 64 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t57c_m9/gen/ot_s81sl_leaf__t57 --stage /srv/opentallas-scrat | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13
- 2026-12-23 01:24 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 10 GB, top writers 4 h: moved 11 GB, CLOSURE-SVC-LO 11 GB, S81-OUTLINE-FIT 11 GB, DIE-HEAD-PIPE 8 GB, S81-DSDV-LIVE 6 GB | epyc7 freed 20 GB, top writers 4 h: scan did not return | epyc8 freed 0 GB, top writers 4 h: SEAM-REVIEW-DB 11 GB, DIE-KV 9 GB, QC-MARKS-SLE 8 GB, QC-MARKS-SLW 2 GB, SIGN-KV2 2 GB | epyc9 freed 0 GB, top write
- 2026-12-23 01:26 PST DIED [QC-REBUILD] ot-run oth-ubuntu-298471-1798017371 on mighty-parakeet: rc=1 after 607 s, ended 09:26:15, log /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a/dt.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a --mem 64 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude/r | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./dt.log: ot-run: DRAIN: epyc13 DRAINING
- 2026-12-23 01:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 9fefb77d3402: RuntimeError: /srv/opentallas-scratch2/claude/rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-23 01:26 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2946195-1798017950 on outgoing-giraffe: rc=1 after 50 s, ended 09:26:37, log /srv/opentallas-scratch3/claude/S81-START-PROVIDER/r360m/solve_m.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc8 --dir /srv/opentallas-scratch3/claude/S81-START-PROVIDER/r360m -- bash /srv/opentallas-scratch3/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./solve_m.otr
- 2026-12-23 01:28 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-2866065-1798017777 on outgoing-giraffe: rc=1 after 340 s, ended 09:28:34, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed__r2/rep/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pv6c2c33ed__r2/rep --mem 48 --threads 8 -- docker run  | class=TOOL-TRACEBACK cause=OT-RUN-
- 2026-12-23 01:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3044147-1798018107 on tolerant-swine: rc=1 after 892 s, ended 01:29:07, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/ndpy_src.ot.log, cmd: --mem 60 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2 -- bash /srv/opentallas-scratch2/claude/S81-DSDV- | class=RAIL-KILL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default)
- 2026-12-23 01:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3044104-1798018107 on tolerant-swine: rc=1 after 895 s, ended 01:29:10, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/ndpy_land.ot.log, cmd: --mem 60 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2 -- bash /srv/opentallas-scratch2/claude/S81-DSDV- | class=RAIL-KILL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default

