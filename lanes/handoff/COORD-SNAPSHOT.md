# COORD snapshot 2026-12-23 01:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 03c4199c6a5a

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 27 live
- OT-TOOLS-SYNC agent ? last post 2026-12-23 01:13 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-23 01:12 STATUS
- DIE-KV agent ? last post 2026-12-23 01:12 DIED
- M11-SVC-HI agent ? last post 2026-12-23 01:10 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 01:09 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 01:07 STATE
- SIGN-QC-SLE agent ? last post 2026-12-23 01:07 DIED
- KIT-WAVE agent ? last post 2026-12-23 01:05 WAIT-STATE
- KV-HGI-WIDE agent ? last post 2026-12-23 01:04 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 01:03 STATUS
- KV-PV-REBUILD agent ? last post 2026-12-23 01:03 DIED
- SMELL-WATCH agent ? last post 2026-12-23 01:02 RENDER
- SIGN-HEAD agent ? last post 2026-12-23 00:55 DIED
- TRUTH-RECHECK agent ? last post 2026-12-23 00:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 00:53 STATE
- HEAD-LEP0N agent ? last post 2026-12-23 00:53 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 00:52 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 00:48 DIED
- FLEET-FIX agent ? last post 2026-12-23 00:43 KEEP-SWEEP
- S81-START-PROVIDER agent ? last post 2026-12-23 00:42 DIED
- hub-coord agent ? last post 2026-12-23 00:41 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 00:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 00:30 STATE
- QC-DRC-CLASS agent ? last post 2026-12-23 00:25 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 00:17 HOURLY
- QC-START agent ? last post 2026-12-23 00:13 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 00:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 01:15 PST)
count_hourly (row 2026-12-23 00:05): signed any plan 643 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 122 (kv 17, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (291.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (291.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (291.4h) · owner S81-INT-R3
- [ ] STALE.KV 62 (cores 0, types 62) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 20, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1056.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (291.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (290h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (261.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (151.2h) · owner OPUS-FIX-KV-PV-R7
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
    01:15:22 up 59 days, 20:55, 222 users,  load average: 124.07, 137.32, 133.34

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 90 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 91 GB (avail 215, reserve 0, fresh 0, peak 588.7) load 99/96 waiters 21:881 GB oldest 0.7 h run 38 threads 591/96 root 41% scratch 274 GB
    epyc8 admits 708 GB (avail 803, reserve 0, fresh 0, peak 166.6) load 46/96 run 18 threads 573/96 root 68% scratch 64 GB DRAINING (64 of 90 GB, new job dirs refu
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 44 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 31 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 admits 875 GB (avail 939, reserve 0, fresh 0, peak 361.6) load 7/96 run 7 threads 310/96 root 73% scratch 59 GB DRAINING (59 of 90 GB, new job dirs refus
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 33 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 137 GB (avail 285, reserve 0, fresh 0, peak 575.3) load 120/112 waiters 1:40 GB oldest 0.0 h run 35 threads 698/112 root 49% scratch 58 GB DRAININ
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 541 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 31 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 01:15 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 01:14:31 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/dsdv_slice_c1x_C__t7: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row dsdv_slice_c1x_C__t7 is DRAFT: no relaunch / first attempt until its family row
    2026-12-23 01:14:31 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-23 01:14:31 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/svc_hi_dsdv_svc_rs__t4_att: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-12-23 01:14:31 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-23 01:14:31 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-23 01:14:33 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4573 (every 3, rt tools:38a69a): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 00:19 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2047870-1798009204 on renewed-glider: rc=1 after 5373 s, ended 08:19:24, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_stm_v1__clbe630b9c/r1/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_stm_v1__clbe630b9c --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE pyt | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v
- 2026-12-23 00:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc14 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc14: rt/current 3d792fa702db != hub c2956ecde282 ; epyc8: rt/current bb81a01d70a8 != hub c2956ecde282 ; epyc9: rt/current eb7a23ed14ad != hub c2956ecde282 ; intel3: rt/current c3760c3e0fba 
- 2026-12-23 00:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current cc48b441ab2d != hub 3d792fa702db ; epyc8: rt/current bb81a01d70a8 != hub 3d792fa702db ; epyc9: rt/current eb7a23ed14ad != hub 3d792fa702db ; intel3: rt/current c3760c3e0fba != hub 3d792fa702db
- 2026-12-23 00:25 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1596888-1798008253 on renewed-glider: rc=1 after 6093 s, ended 08:25:42, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passesH/sle_st_a_v1__cl989804f6__cl18eece69/run.out, cmd: --mem 56 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passesH/sle_st_a_v1__cl989804f6__cl18eece69 - | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-23 00:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 139 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'NO-DATA': 42, 'YOUNG': 85, 'KEEP': 6, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: intel3 kvhubc-hold-hubc-pt-i3 bind [NO-PROGRESS: no new non-iteration log line for 13.8 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (K
- 2026-12-23 00:32 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-4118545-1798014375 on renewed-glider: rc=1 after 1490 s, ended 08:32:45, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn3/r1/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn3 --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/open | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: ot-
- 2026-12-23 00:35 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T00:08:30-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 00:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current 3d792fa702db != hub d8d91d6ad2bd. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 00:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 3d792fa702db != hub c2956ecde282 ; epyc8 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc8: rt/current bb81a01d70a8 != hub c2956ecde282 ; epyc9 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc9: rt/current eb7a23ed14ad != hub c2956ecde282 ; intel3 
- 2026-12-23 00:40 PST DIED [hub-coord] ot-run oth-ubuntu-3872326-1798013496 on tolerant-swine: rc=1 after 1720 s, ended 00:40:13, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pvcca9ff41/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pvcca9ff41 --mem 40 --threads 8 - | class=DESIGN-FAIL cause=DRC_TRU
- 2026-12-23 00:40 PST DIED [hub-coord] ot-run oth-ubuntu-3872699-1798013496 on tolerant-swine: rc=1 after 1742 s, ended 00:40:35, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pv39aac7a1/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pv39aac7a1 --mem 40 --threads 8 - | class=DESIGN-FAIL cause=DRC_TRU
- 2026-12-23 00:41 PST DIED [hub-coord] ot-run oth-ubuntu-3872535-1798013496 on tolerant-swine: rc=1 after 1811 s, ended 00:41:44, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc2__cla3497502__cldc737267/drc.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc2__cla3497502__cldc737267 --mem 40 --threads 8 - | class=DESIGN-FAIL cause=DRC_TRU
- 2026-12-23 00:42 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2907323-1798013581 on loved-redfish: rc=1 after 1755 s, ended 08:42:12, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach/solve_r300g.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach -- env TOOLS=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./
- 2026-12-23 00:42 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2985925-1798013740 on loved-redfish: rc=1 after 1633 s, ended 08:42:49, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach/solve_r340g.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach -- env TOOLS=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./
- 2026-12-23 00:43 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (482): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-11327
- 2026-12-23 00:43 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4105 min, rt/current f4dd972f2d23: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 00:43 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-875670-1798015031 on tolerant-swine: rc=1 after 411 s, ended 00:43:58, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/bind_kvt2_b5rs_i2.log, cmd: --mem 96 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/claude/S81-OUTLIN | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind_kvt2_
- 2026-12-23 00:48 PST DIED [KV-HGI-WIDE] ot-run otrun-civil-redfish-1670580 on civil-redfish: rc=78 after 301 s, ended 08:48:22, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/gate/gate_hgi3.log, cmd: --die --mem 48 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind/tree_cl -- /usr/bin/python3 -I /srv/opentallas-scratch3/claude/rt-data | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /srv
- 2026-12-23 00:48 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2630259-1798008504 on civil-redfish: rc=1 after 7213 s, ended 08:48:33, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3 --mem 64 --threads 8 -- env OT_LANE=QC | class=DESIGN-FAIL cause=OT-RUN-EVI
- 2026-12-23 00:49 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-4136270 on renewed-glider: rc=78 after 1340 s, ended 08:49:51, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scr
- 2026-12-23 00:51 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-360367 on renewed-glider: rc=78 after 5 s, ended 08:51:28 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/a1dk2/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/a1dk2/ge | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9:
- 2026-12-23 00:52 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-24333-1798015925 on loved-redfish: rc=139 after 11 s, ended 08:52:14, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 00:52 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-4189163-1798015873 on loved-redfish: rc=139 after 71 s, ended 08:52:21, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 00:52 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-37488 on loved-redfish: rc=78 after 2 s, ended 08:52:27, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg/fetch/qfd_dv_s8x_vmr-4
- 2026-12-23 00:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current 3d792fa702db != hub a26c271c904d ; epyc9: rt/current f4dd972f2d23 != hub a26c271c904d. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 00:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 3d792fa702db != hub d8d91d6ad2bd
- 2026-12-23 00:52 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1225540-1798015537 on tolerant-swine: rc=1 after 426 s, ended 00:52:39, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/bind_kvt2_b5rs_i2b.log, cmd: --mem 96 --threads 8 --hosts intel2 --plan-job bind --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind_kvt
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

