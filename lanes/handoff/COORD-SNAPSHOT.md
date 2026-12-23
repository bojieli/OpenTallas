# COORD snapshot 2026-12-23 02:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: baf835de550f

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- SIGN-QC-SLW agent ? last post 2026-12-23 02:44 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 02:40 DIED
- KV-PV-REBUILD agent ? last post 2026-12-23 02:39 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 02:37 STATUS
- MERGE-QUEUE agent ? last post 2026-12-23 02:37 STATE
- S81-START-PROVIDER agent ? last post 2026-12-23 02:37 DIED
- KV-HGI-WIDE agent ? last post 2026-12-23 02:33 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 02:33 DIED
- SMELL-WATCH agent ? last post 2026-12-23 02:32 SMELL
- M11-SVC-HI agent ? last post 2026-12-23 02:31 DIED
- QC-REBUILD agent ? last post 2026-12-23 02:29 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 02:28 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 02:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 02:25 NEEDS-ACTION
- KV-WIDE agent ? last post 2026-12-23 02:20 DIED
- FLEET-FIX agent ? last post 2026-12-23 02:18 KEEP-SWEEP
- CBC-RULES-1119 agent ? last post 2026-12-23 02:17 HOURLY
- DIE-HEAD agent ? last post 2026-12-23 02:17 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 02:16 DIED
- SIGN-HEAD agent ? last post 2026-12-23 02:16 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 02:12 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 02:12 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 02:08 INFO
- TRUTH-RECHECK agent ? last post 2026-12-23 02:04 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-23 02:04 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 01:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 01:53 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-23 01:52 ALERT
- S81-GROWTH-PLAN agent ? last post 2026-12-23 01:43 DIED
- hub-git-sync agent ? last post 2026-12-23 01:35 FLEET
- QC-MARKS-SLW agent ? last post 2026-12-23 01:28 DIED
- hub-coord agent ? last post 2026-12-23 01:24 DIED
- DIE-KV agent ? last post 2026-12-23 01:24 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 01:07 DIED
- KIT-WAVE agent ? last post 2026-12-23 01:05 WAIT-STATE
- HEAD-LEP0N agent ? last post 2026-12-23 00:53 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 00:30 STATE
- QC-START agent ? last post 2026-12-23 00:13 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 00:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 02:45 PST)
count_hourly (row 2026-12-23 02:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (292.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (292.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (292.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (292.9h) · owner QC-PLAN
- [ ] STALE.KV 58 (cores 0, types 58) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1058.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (292.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (291.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (263h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (223.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (152.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2826 commits / missing none
- TOOLS-LAG qwen_kvsys 3370 commits / missing none
- TOOLS-LAG s81 3370 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 02:05 | tolera L157.06/112 units0 free147G | loved- L181.58/96 units34 free95G | outgoi L46.66/96 units19 free52G | renewe L36.21/96 units29 free39G | civil- L23.86/96 units12 free41G | mighty L43.12/96 units9 free42G | exact- L51.35/96 units17 free32G | helped L127.80/112 units27 free57G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  357G   88G  81% /
    02:45:23 up 59 days, 22:25, 271 users,  load average: 177.99, 195.31, 192.38

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 110 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 67 GB (avail 178, reserve 0, fresh 0, peak 397.1) load 154/96 waiters 14:875 GB oldest 1.5 h run 49 threads 487/96 root 74% scratch 94 GB
    epyc8 admits 391 GB (avail 658, reserve 0, fresh 0, peak 209.7) load 92/96 run 30 threads 1025/96 root 70% scratch 169 GB
    epyc9 admits 364 GB (avail 635, reserve 0, fresh 0, peak 224.7) load 54/96 run 34 threads 362/96 root 71% scratch 63 GB DRAINING (63 of 90 GB, new job dirs refu
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 43 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 admits 759 GB (avail 857, reserve 0, fresh 0, peak 511) load 81/96 run 16 threads 358/96 root 77% scratch 114 GB
    epyc14 admits 445 GB (avail 577, reserve 0, fresh 0, peak 364.7) load 57/96 run 15 threads 328/96 root 74% scratch 197 GB
    intel3 admits 98 GB (avail 226, reserve 0, fresh 0, peak 432) load 120/112 run 24 threads 641/112 root 74% scratch 61 GB DRAINING (61 of 90 GB, new job dirs ref
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 631 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 121 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 02:36 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 28 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 02:37 --disk 20 GB (default); no refusal on the ot-run s

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 02:43:18 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 177.5s (after 29 launch(es))
    2026-12-23 02:43:20 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-23 02:43:20 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-23 02:43:20 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-23 02:43:20 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 02:43:33 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 292.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 292.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 01:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (7 new): epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current 9fefb77d3402 != hub 1af85f51f0e7 ; epyc13 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc13: rt/current 9fefb77d3402 != hub 1af85
- 2026-12-23 01:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 3d792fa702db != hub 9fefb77d3402 ; epyc9: rt/current f4dd972f2d23 != hub 9fefb77d3402
- 2026-12-23 01:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 01:52 PST: 136 running jobs, PROGRESSING 127, PLATEAU 0, SLOW 3, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 01:56 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4186890-1798019687 on tolerant-swine: rc=2 after 138 s, ended 01:56:55, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c e | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERR
- 2026-12-23 01:59 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2676067-1798017356 on outgoing-giraffe: rc=1 after 2611 s, ended 09:59:24, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctl_pv38/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctl_pv38 --mem 84 --threads 16 -- en | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-23 02:00 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 1 kit-class(es): f5 signoff [SILENT] intel3: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 57 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h 
- 2026-12-23 02:03 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2708270-1798019872 on loved-redfish: rc=1 after 964 s, ended 10:03:37, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/dt.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 48 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dt.log: subprocess.CalledProc
- 2026-12-23 02:03 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2056297-1798018976 on loved-redfish: rc=137 after 1254 s, ended 10:03:43, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes3/r1/route.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes3 --mem 64 --threads 8 -- docker run --rm --network none --memory 64g | class=OOM cause=mory on loved-redfish: SIMPLE_PEAK: MemAvailable 94 -
- 2026-12-23 02:04 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2659652-1798019789 on loved-redfish: rc=137 after 483 s, ended 10:04:26, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-23 02:04 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3295199-1798008096 on loved-redfish: rc=137 after 12179 s, ended 10:04:32, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p6C/otrun.log, cmd: --mem 95 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/p6C -- /srv/opentallas-scratch2/claude/S81-COLUMNS | class=OOM cause=OT-RUN-EVIDENCE ./otrun.log: [INFO DRT-0267] cpu
- 2026-12-23 02:05 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T00:08:30-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 02:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14: rt/current 3d792fa702db != hub 00121af1783e ; epyc7: rt/current 1af85f51f0e7 != hub 00121af1783e ; epyc9: rt/current f4dd972f2d23 != hub 00121af1783e. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 02:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current 9fefb77d3402 != hub 1af85f51f0e7 ; epyc13 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc13: rt/current 9fefb77d3402 != hub 1af85f51f0e7 ; epyc14: rt/current 3d792fa702db != hub 1af85f51f0e7 ; epy
- 2026-12-23 02:08 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 28 GB, top writers 4 h: CLOSURE-SVC-LO 18 GB, S81-OUTLINE-FIT 16 GB, QC-REBUILD 10 GB, SIGN-QC-SLW 10 GB, S81-DSDV-LIVE 9 GB | epyc7 freed 20 GB, top writers 4 h: kw43-wave-1109 58 GB, DIE-HEAD 48 GB, CLOSURE-SVC-LO 22 GB, M11-SVC-HI 20 GB, S81-OUTLINE-FIT 17 GB | epyc8 freed 0 GB, top writers 4 h: QC-MARKS-SLE 17 GB, SEAM-REVIEW-
- 2026-12-23 02:09 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2546643-1798019626 on loved-redfish: rc=2 after 955 s, ended 10:09:34, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB2/ot-run.log, cmd: --mem 200 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB2 --hosts epyc7 | class=DESIGN-FAIL cause=ot-run: ADM
- 2026-12-23 02:09 PST DIED [QC-REBUILD] ot-run oth-ubuntu-324121-1798017449 on mighty-parakeet: rc=3 after 3137 s, ended 10:09:42, log /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/dt_cl1a/rb --mem 100 --threads 8 -- python3 -I /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./check.log: ot-run: DRAIN: epyc1
- 2026-12-23 02:09 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-541897-1798020471 on tolerant-swine: rc=2 after 140 s, ended 02:09:58, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c e | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERRO
- 2026-12-23 02:12 PST DIED [DIE-HEAD] ot-run oth-ubuntu-3169920-1798020571 on loved-redfish: rc=1 after 153 s, ended 10:11:58, log /srv/opentallas-scratch2/claude/DIE-HEAD/prof/prof3_mesh.out, cmd: --mem 90 --threads 1 --disk 1 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PYTHONDONTWRITEBYTECODE=1 p | class=TOOL-TRACEBACK cause=ValueError: hd_mesh: bay (29376, 236520) has no cle
- 2026-12-23 02:12 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3155302-1798020547 on loved-redfish: rc=139 after 2613 s, ended 10:12:06, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/repw.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 48 --threads 8 -- docker run --rm -v /srv/opentallas-scratch2/cl | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./dt.log: OT-RUN-EVIDE
- 2026-12-23 02:12 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-3521783 on tolerant-swine: rc=78 after 4 s, ended 02:11:46, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/kit --hosts epyc8 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SET
- 2026-12-23 02:12 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-380404-1798014394 on tolerant-swine: rc=1 after 6364 s, ended 02:12:36, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/dts.ot.log, cmd: --mem 70 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2 -- bash /srv/opentallas-scratch2/claude/S81-DSDV- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_src/run.log: DRC_TRUTH marke
- 2026-12-23 02:15 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-3634127 on civil-redfish: rc=78 after 4 s, ended 10:15:55, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/plan6p/remap.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/plan6p --mem 32 -- python3 -I /srv/opentallas-scratch2/claude/rt/4 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-23 02:16 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2964323-1798020302 on loved-redfish: rc=1 after 1266 s, ended 10:16:00, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e4/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e4 --mem 48 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: DRC
- 2026-12-23 02:16 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): die_plan pws [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 02:16 PST DIED [S81-OUTLINE-FIT] ot-run otrun-tolerant-swine-889206 on tolerant-swine: rc=78 after 9 s, ended 02:16:39 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t57c_m9.log, cmd: --mem 64 --threads 12 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t57c_m9/gen/ot_s81sl_leaf__t57 --stage /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /srv/open
- 2026-12-23 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 02:17 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pws_pv41r pws [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 02:17 PST DIED [DIE-HEAD] ot-run otrun-loved-redfish-3477215 on loved-redfish: rc=78 after 6 s, ended 10:17:39, log /srv/opentallas-scratch2/claude/DIE-HEAD/prof/prof5_ctle.out, cmd: --mem 60 --threads 1 --disk 1 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PYTHONDONTWRITEBYTECODE=1 p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input ../real5/views/hd_
- 2026-12-23 02:18 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (521): oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-11247
- 2026-12-23 02:20 PST DIED [KV-WIDE] ot-run oth-ubuntu-3546439-1798021153 on loved-redfish: rc=1 after 90 s, ended 10:20:38, log /srv/opentallas-scratch2/claude/KV-WIDE/sta_ft/insp/out2.txt, cmd: --hosts epyc7 --mem 12 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-WIDE/sta_ft/insp -- bash run.sh | class=TOOL-TRACEBACK cause=Error: insp.tcl, 15 ORD-0047
- 2026-12-23 02:21 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-1108551 on tolerant-swine: rc=78 after 5 s, ended 02:21:44, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_t1x/g0.log, cmd: --mem 24 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_t1x -- python3 -I -B /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratc
- 2026-12-23 02:21 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-1108552 on tolerant-swine: rc=78 after 5 s, ended 02:21:44, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_base/g0.log, cmd: --mem 24 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/g0_base -- python3 -I -B /srv/opentallas-s | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scrat
- 2026-12-23 02:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current 3d792fa702db != hub 4376fb79761c ; epyc9: rt/current f4dd972f2d23 != hub 4376fb79761c. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 02:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 3d792fa702db != hub 00121af1783e ; epyc7: rt/current 1af85f51f0e7 != hub 00121af1783e ; epyc9: rt/current f4dd972f2d23 != hub 00121af1783e
- 2026-12-23 02:23 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3237912-1798020671 on loved-redfish: rc=2 after 750 s, ended 10:23:35, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB3/ot-run.log, cmd: --mem 200 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18armB3 --hosts epyc7 | class=DESIGN-FAIL cause=ot-run: ADM
- 2026-12-23 02:23 PST REPORT [CLOSURE-SVC-LO] 10:23Z.
- 2026-12-23 02:24 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1726516-1798021415 on mighty-parakeet: rc=1 after 57 s, ended 10:24:28, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e/probe.out, cmd: --hosts epyc13 --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e -- docker run --rm --memory 4g -v /srv/opentallas-s | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attribute 'dbT
- 2026-12-23 02:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_su_l1__cl5ea486db signed but not counted for 2.8 h: missing gate merged-GDS DRC (retired record sle_su_l1__cl5ea486db: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 02:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/dsfd_su_t_rxsb signed but not counted for 2.0 h: missing gate flow tag (record has no src_commit / flow_tag) (intel1:/srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsfd_su_t_rxsb_c/signoff/signoff.json SIGNED-NO-TAG | epyc8:/srv/opentallas-scratch2/claude/ds85-ch); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-23 02:25 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-4175559-1798021291 on outgoing-giraffe: rc=1 after 265 s, ended 10:25:53, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn4e_8/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn4e_8 --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/o | class=DESIGN-FAIL cause=DRC_TRUTH markers 1797 class_a 1303
- 2026-12-23 02:25 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1775019-1798021548 on mighty-parakeet: rc=1 after 9 s, ended 10:25:53, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e/probe.out, cmd: --hosts epyc13 --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e -- docker run --rm --memory 4g -v /srv/opentallas-s | class=TOOL-TRACEBACK cause=ValueError: embedded null byte
- 2026-12-23 02:28 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3537877-1798020628 on civil-redfish: rc=1 after 3513 s, ended 10:28:46, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/slw_st_a_v1__clfc5867a6__pvdf8e5ca4/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 --mem 32 --threads 8 -- env OT_LAN | class=RAIL-KILL cause=OT-RUN-E
- 2026-12-23 02:29 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3981242-1798019424 on tolerant-swine: rc=1 after 2377 s, ended 02:29:55, log /srv/opentallas-scratch2/claude/QC-REBUILD/cla/so0/run.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cla/so0 --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_HEAVY_STAGE=2 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - hold_ff: FAIL WNS -49.0
- 2026-12-23 02:30 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1838845-1798021637 on mighty-parakeet: rc=139 after 187 s, ended 10:30:20, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e/probe.out, cmd: --hosts epyc13 --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e -- docker run --rm --memory 4g -v /srv/opentallas-s | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 02:31 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 2 kit-class(es): pws_clbeo pws [SILENT] epyc8: log silent 1.4 h (> 1 h); render no-odb-yet | repaired pws [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-
- 2026-12-23 02:31 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-1853153 on renewed-glider: rc=78 after 4 s, ended 10:31:09 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1r/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t1r/gen  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-23 02:31 PST SMELL [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 kit-class(es): dt_cl1a dt [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 02:32 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-WIDE, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Eo 4_1_cts [CTS] epyc7: CTS stage 3.6 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 75 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the uns
- 2026-12-23 02:33 PST DIED [QC-REBUILD-2] ot-run oth-ubuntu-1995049-1798021872 on mighty-parakeet: rc=1 after 134 s, ended 10:33:22, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/tq19/ot.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/tq19 --mem 64 --threads 4 -- bash /srv/opentallas-scratch2/claude/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ot.log: [ERROR ORD-0054
- 2026-12-23 02:33 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1928527-1798021765 on mighty-parakeet: rc=139 after 262 s, ended 10:33:43, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e/probe.out, cmd: --hosts epyc13 --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/v3e -- docker run --rm --memory 4g -v /srv/opentallas-s | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 02:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T02:12:37-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 02:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current 3d792fa702db != hub 6ecf2b69a0cd. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 02:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 3d792fa702db != hub 4376fb79761c ; epyc9 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc9: rt/current f4dd972f2d23 != hub 4376fb79761c
- 2026-12-23 02:37 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2323140-1798019322 on loved-redfish: rc=1 after 2949 s, ended 10:37:46, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach/solve_m360.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach -- env TOOLS=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./s
- 2026-12-23 02:37 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1973991-1798022271 on renewed-glider: rc=12 after 10 s, ended 10:37:54 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6/svclortl_resume_cts.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6/kit/gen/svc_lo_dsdv_svc_rs__t6 --hosts epyc9 -- | class=NO-PATTERN cause=RESYNTH-G
- 2026-12-23 02:38 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-728844 on tolerant-swine: rc=78 after 4 s, ended 02:38:10, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/kit --hosts epyc8 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETU
- 2026-12-23 02:39 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3863835-1798021621 on loved-redfish: rc=2 after 746 s, ended 10:39:20, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18bpN/ot-run.log, cmd: --mem 200 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18v4ne_c5_v4ne_clands/bind_p18bpN --hosts epyc7 - | class=DESIGN-FAIL cause=ot-run: ADMIT
- 2026-12-23 02:39 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-1839444 on tolerant-swine: rc=78 after 4 s, ended 02:39:03, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/kit --hosts epyc8 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SET
- 2026-12-23 02:40 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-1902946 on tolerant-swine: rc=78 after 0 s, ended 02:40:21, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6c/kit --hosts epyc8 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN NOT-RUN-REPEAT SET
- 2026-12-23 02:44 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1625969-1798016113 on tolerant-swine: rc=1 after 7186 s, ended 02:44:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/ctl/slw_fw_v3/so_orig.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/ctl/slw_fw_v3 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN-QC | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.log: - drc: NO

