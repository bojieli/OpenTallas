# COORD snapshot 2026-12-22 18:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bb81a01d70a8

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 22 live
- KV-WIDE agent ? last post 2026-12-22 18:09 DIED
- FLEET-FIX agent ? last post 2026-12-22 18:03 KEEP-SWEEP
- FLEET-WATCH-1015 agent ? last post 2026-12-22 18:01 NOTICE
- SMELL-WATCH agent ? last post 2026-12-22 18:00 SMELL
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 17:52 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-22 17:52 STATE
- S81-OUTLINE-FIT agent ? last post 2026-12-22 17:51 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 17:48 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 17:46 RESULT
- NOPROG-WATCHDOG agent ? last post 2026-12-22 17:45 STATE
- CLOSURE-SVC-LO agent ? last post 2026-12-22 17:33 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 17:25 NEEDS-ACTION
- FLEET-OPS-R agent ? last post 2026-12-22 17:24 ALERT
- M11-SVC-HI agent ? last post 2026-12-22 17:23 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 17:17 HOURLY
- S81-OVFSTOP-10 agent ? last post 2026-12-22 17:16 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 16:51 DIED
- QC-MARKS-SLW agent ? last post 2026-12-22 16:35 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 16:34 DIED
- QC-REBUILD agent ? last post 2026-12-22 15:39 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-22 15:39 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 15:22 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 18:15 PST)
count_hourly (row 2026-12-22 18:05): signed any plan 641 | current plan 497 | deferred re-sign 23 (head 1, kv 3, qc 13, s81 6) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (284.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (284.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (284.4h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1049.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (284.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (283h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (254.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (215.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (144.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2607 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 3151 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 18:05 | tolera L7.23/112 units0 free267G | loved- L31.23/96 units22 free278G | outgoi L85.88/96 units23 free28G | renewe L50.51/96 units33 free257G | civil- L26.05/96 units15 free140G | mighty L120.97/96 units29 free11G | exact- L44.47/96 units10 free95G | helped L22.40/112 units13 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    18:15:17 up 59 days, 13:55, 166 users,  load average: 11.33, 10.69, 10.09

## ot-run status
    ot-run status: localhost admits 807 GB (avail 936, reserve 0, fresh 0, peak 0) load 11/112 run 3 threads 19/112 root 80% scratch 262 GB
    epyc7 admits 267 GB (avail 432, reserve 0, fresh 0, peak 225.9) load 27/96 run 23 threads 344/96 root 41% scratch 271 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 21 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 321 GB (avail 568, reserve 0, fresh 0, peak 184.7) load 50/96 run 33 threads 419/96 root 69% scratch 253 GB
    epyc10 admits 552 GB (avail 725, reserve 0, fresh 0, peak 271.4) load 33/96 run 15 threads 544/96 root 80% scratch 135 GB
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 7 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc14 admits 701 GB (avail 801, reserve 0, fresh 0, peak 150.8) load 44/96 run 9 threads 459/96 root 21% scratch 92 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 120 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 72 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 18:14 --disk 20 GB (default); epyc13: scratch disk /srv/opent

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 18:15:12 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/svc_hi_dsdv_svc_rs__t4_att: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row svc_hi_dsdv_svc_rs__t4_att is DRAFT: no relaunch / first attempt until it
    2026-12-22 18:15:12 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/svc_hi_dsdv_svc_rs__t4_att: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-12-22 18:15:12 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-22 18:15:12 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-22 18:15:13 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-22 18:15:13 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 15:39 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3211660-1797982041 on outgoing-giraffe: rc=1 after 755 s, ended 23:39:51, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn2/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn2 --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: 
- 2026-12-22 15:41 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3357097-1797980301 on loved-redfish: rc=1 after 3223 s, ended 23:41:37, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: 
- 2026-12-22 15:45 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 kit-class(es): rec check [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 15:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 150 containers {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 105, 'NO-DATA': 29, 'KEEP': 10, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 dsdv_slice_c1x_C__t6 5_2_route [NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S
- 2026-12-22 15:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 15:52 PST: 141 running jobs, PROGRESSING 131, PLATEAU 1, SLOW 4, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 15:54 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-723687-1797983646 on loved-redfish: rc=3 after 13 s, ended 23:54:14, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40/r1/rb/check.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40 --mem 128 --threads 8 -- python3 -I /srv/opentallas-scr | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log
- 2026-12-22 15:59 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (402): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 16:00 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_io_ft_v1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_io_ft_v1_1222131209/gen/kv3_io_ft_v1/vis_review/place-gp-1222-1600PST (floorplan.png, density.png, SMELL.txt with the GRT per
- 2026-12-22 16:11 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3004232-1797984691 on civil-redfish: rc=3 after 6 s, ended 00:11:34, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2 --mem 136 --threads 8 -- python3 - | class=NO-PATTERN cause=OT-RUN-EVIDENC
- 2026-12-22 16:11 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2967421-1797979482 on loved-redfish: rc=2 after 13781 s, ended 00:11:45 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5/otrun_grt.log, cmd: --mem 64 --threads 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5 -- bash -c docker run --rm -u | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_grt.log:
- 2026-12-22 16:15 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_pvso_t2 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the 
- 2026-12-22 16:16 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 16:16 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rul
- 2026-12-22 16:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 16:21 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1474385-1797985300 on loved-redfish: rc=3 after 13 s, ended 00:21:47, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11/r1/rb/check.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11 --mem 128 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: ROUTE_BIN
- 2026-12-22 16:26 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-535381-1797983233 on loved-redfish: rc=1 after 2366 s, ended 00:26:34 env=wave+1, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/rb2.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb2.log: 
- 2026-12-22 16:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 16:30 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (404): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 16:30 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 2 kit-class(es): kv3_hub_Eo 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 11 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_hub_Eo_1222130853/gen/kv3_hub_Eo/smell_review/3_3_place_gp-1222-16
- 2026-12-22 16:31 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5_t1_gen3/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp-1222-1630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-22 16:34 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3007248-1797984699 on civil-redfish: rc=1 after 1366 s, ended 00:34:23, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2/so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69__rd2 --mem 160 --threads 16 -- env OT_A | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./s
- 2026-12-22 16:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3428428-1797937096 on civil-redfish: rc=21 after 49011 s, ended 00:34:59 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t3/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc10 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t3/g | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv_s
- 2026-12-22 16:35 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-3107694-1797984973 on civil-redfish: rc=1 after 1162 s, ended 00:35:33, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v1__cl6357f1cc__pvffd43fdc/rep/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v1__cl6357f1cc__pvffd43fdc/rep --mem 48 --threads 8 -- env OT_LAN | class=DESIGN-FAIL cause=OT-RUN
- 2026-12-22 16:43 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-735476-1797983666 on loved-redfish: rc=1 after 2919 s, ended 00:43:02 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q01__cld9ff4c40 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - 
- 2026-12-22 16:45 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_pt (intel3 None bind, job 81.4 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (3565/3565 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-22 16:46 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 2.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 16:46 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N_1222073708_E1 5_1_grt [SILENT] epyc13: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 22 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT can
- 2026-12-22 16:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-DSDV-DEAD, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t8 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-DSDV-DEAD/dsdv_slice_c1x_C__t8_1222151507/gen/dsdv_slice_c1x_C__t8/vis_review/place-gp-1222-1645PST (floorplan.png, density.png, SMELL.txt with the GRT pe
- 2026-12-22 16:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 113 containers {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 68, 'NO-DATA': 30, 'KEEP': 8, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 dsdv_slice_c1x_C__t6 5_2_route [NO-PROGRESS: drt_violations best 1048 vs 754 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; intel3 kvhubc-hold-hubc-pt-i3 bind [NO
- 2026-12-22 16:45 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_pt (intel3 None bind, job 81.4 h): no new non-iteration log line for 6.0 h (cpu idle: hung); last meaningful line 6.0 h ago (3565/3565 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-22 16:51 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 16:51 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1487687-1797985324 on loved-redfish: rc=1 after 1795 s, ended 00:51:55 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=qwen_c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RU
- 2026-12-22 16:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 16:52 PST: 110 running jobs, PROGRESSING 98, PLATEAU 1, SLOW 6, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-ho
- 2026-12-22 17:00 PST SMELL [SMELL-WATCH -> S81-COLUMNS-1221; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc9: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 17:01 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t3 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T3/kit/gen/svc_lo_dsdv_svc_rs__t3/vis_review/place-gp-1222-1700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-22 17:01 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (408): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 17:15 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_lepe_nh_mus_C__t1 5_1_grt [GRT] epyc9: overflow 23221 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/nhmus_route/gen__s2r1/dsdv_slice_lepe_nh_mus_C__t1/smell_review/5_1_grt-1222-1715PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the str
- 2026-12-22 17:16 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: so_2727170_short_f0b7238ebd GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_io_ft_v1_1222131209/gen/kv3_io_ft_v1/vis_review/grt-1222-1715PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-22 17:16 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1615926-1797965120 on renewed-glider: rc=2 after 23480 s, ended 01:16:34 env=wave+1, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/nhmus_route/gen__s2r1/dsdv_slice_lepe_nh_mus_C__t1.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/nhmus_route/gen__s2r1/dsdv_slice_lepe_nh_mus_C__t1  | cla
- 2026-12-22 17:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 109 containers {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 31, 'KEEP': 7, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 dsdv_slice_c1x_C__t6 5_2_route [NO-PROGRESS: drt_violations best 1024 vs 754 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; intel3 kvhubc-hold-hub
- 2026-12-22 17:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 17:23 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1546614-1797977217 on loved-redfish: rc=2 after 19075 s, ended 01:23:05 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3/otrun_grt.log, cmd: --mem 48 --threads 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3 -- bash -c docker run --rm | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_grt.l
- 2026-12-22 17:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109 on epyc7 wrote 50 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 17:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/slw_su_l0__cl76fb247e signed but not counted for 2.6 h: missing gate merged-GDS DRC (retired record slw_su_l0__cl76fb247e: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-22 17:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 17:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 98 containers {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 56, 'NO-DATA': 27, 'KEEP': 7, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: intel3 kvhubc-hold-hubc-pt-i3 bind [NO-PROGRESS: no new non-iteration log line for 6.8 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (K; intel3 dsdv_slice_lepw_mu_C_
- 2026-12-22 17:31 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-461869-1797980143 on renewed-glider: rc=1 after 11203 s, ended 01:31:51, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574/deck/run.log, cmd: --mem 106 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574/deck -- python3 -I /srv/opentallas-scratch2/ | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_RECOR
- 2026-12-22 17:33 PST DIED [CLOSURE-SVC-LO] ot-run otrun-outgoing-giraffe-1751973 on outgoing-giraffe: rc=78 after 4 s, ended 01:33:36, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-W1-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-W1-35 -- bash /srv/opentallas- | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc8: scr
- 2026-12-22 17:45 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_hub_Wo PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-WIDE/kv3_hub_Wo_1222131002/gen/kv3_hub_Wo/vis_review/place-gp-1222-1745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer
- 2026-12-22 17:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 94 containers {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 51, 'NO-DATA': 27, 'KEEP': 7, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: intel3 kvhubc-hold-hubc-pt-i3 bind [NO-PROGRESS: no new non-iteration log line for 7.0 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (K; intel3 dsdv_slice_lepw_mu_C_
- 2026-12-22 17:46 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191: FAILED: pads: step failed: REFUSED: all 49 supplied rows were skipped, e.g. OT_HEI skip no_site capture u_bound.u_u_e8w.u_view.u_ha/t[5]: 0 of 1 within 20 um (0 setup ends, 49 internal hold ends still open) | timed from /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__cl49d7a23e__pv0a45e1
- 2026-12-22 17:48 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-4099307-1797981868 on loved-redfish: rc=1 after 12364 s, ended 01:48:44, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574/deck/run.log, cmd: --mem 160 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574/deck -- python3 -I /srv/opentallas-scratch2/ | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_RECOR
- 2026-12-22 17:51 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2198260-1797977985 on loved-redfish: rc=21 after 12704 s, ended 01:51:21 env=wave+4, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t3rsp_m11_e7.log, cmd: --mem 48 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3rsp_m11/gen/svc_hi_dsdv_svc_rs__t3_rs -- env | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.lo
- 2026-12-22 17:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 17:52 PST: 89 running jobs, PROGRESSING 78, PLATEAU 1, SLOW 5, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-hos
- 2026-12-22 17:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T13:34:22-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'q
- 2026-12-22 18:00 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5_t1_gen3/gen/svc_hi_dsdv_svc_rs__t1/smell_review/3_5_place_dp-1222-1800PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep
- 2026-12-22 18:01 PST NOTICE [FLEET-WATCH-1015 -> S81-DSDV-LIVE] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: intel3 oth-ubuntu-493175-1797969695 dsdv_slice_lepw_mu_C__t1 (DESIGN-FAIL: overflow 4613 at round 10 > 1000; overflow 697 -> 4017 over 3.2 h; job 6.0 h, 32 GB). Notice only, the watchdog does not cancel: S81-DSDV-LIVE decides (ot-run --cancel <u
- 2026-12-22 18:03 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (411): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1132734-1797971256 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-11434
- 2026-12-22 18:09 PST DIED [KV-WIDE] ot-run oth-ubuntu-3617468-1797989581 on tolerant-swine: rc=2 after 2127 s, ended 18:08:15, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-WIDE/qwen_kvsys_kv3_hub_Wo_1222131034/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor | class=ROUTE-F

