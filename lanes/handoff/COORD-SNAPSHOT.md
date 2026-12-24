# COORD snapshot 2026-12-24 12:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ebd5accbd577

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- SIGN-QC-SLE agent ? last post 2026-12-24 11:58 DIED
- QC-REBUILD agent ? last post 2026-12-24 11:57 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 11:55 DIED
- FLEET-FIX agent ? last post 2026-12-24 11:54 FLEET-FIX
- S81-DIE-KIT agent ? last post 2026-12-24 11:54 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 11:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 11:52 STATE
- CLOSURE-SVC-LO agent ? last post 2026-12-24 11:49 DIED
- SMELL-WATCH agent ? last post 2026-12-24 11:48 SMELL
- AUTO-CLOSE agent ? last post 2026-12-24 11:46 RESULT
- QC-SLW-PROOF agent ? last post 2026-12-24 11:43 DIED
- private agent ? last post 2026-12-24 11:40 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 11:35 DIED
- SIGN-KV2 agent ? last post 2026-12-24 11:34 DIED
- M11-SVC-HI agent ? last post 2026-12-24 11:31 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 11:30 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 11:26 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 11:23 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 11:20 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-24 11:17 HOURLY
- SIGN-HEAD agent ? last post 2026-12-24 11:13 DIED
- WS-DISK agent ? last post 2026-12-24 11:12 FLEET-FIX
- MERGE-QUEUE-1 agent ? last post 2026-12-24 11:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 11:07 STATE
- qwen_compute agent ? last post 2026-12-24 11:03 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-24 10:58 NEEDS-ACTION
- S81-DSDV-DEAD agent ? last post 2026-12-24 10:51 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 10:51 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 10:47 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 10:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 10:45 STATE
- PHY-BRIDGE agent ? last post 2026-12-24 10:42 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 10:41 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 10:34 RESOLVED
- S81-DSDV-LIVE agent ? last post 2026-12-24 10:29 DIED
- hub-coord agent ? last post 2026-12-24 10:26 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 10:25 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 10:11 DIED
- DIE-QC2 agent ? last post 2026-12-24 09:54 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 09:50 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 09:38 DIED
- TOOLFIX agent ? last post 2026-12-24 09:38 DIED
- SPREAD-TOOL-V agent ? last post 2026-12-24 09:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 09:25 NEEDS-ACTION
- DRC-TRUTH-POOL agent ? last post 2026-12-24 09:20 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 09:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 09:06 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 12:00 PST)
count_hourly (row 2026-12-24 11:33): signed any plan 648 | current plan 499 | deferred re-sign 24 (kv 3, qc 15, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 58 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (326.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (326.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (326.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 52 (cores 2, types 50) · by owner: KV-WAITBIND-R1 15, OPUS-FIX-KV-PV-R7 14, OPUS-FIX-KV-HGI-R6 10, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1091.6h) · owner FAM-KV-HROOT-R1
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (326.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (324.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (296.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (256.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (185.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3622 commits / missing none
- TOOLS-LAG qwen_kvsys 3622 commits / missing none
- TOOLS-LAG s81 3622 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 11:05 | tolera L142.26/112 units0 free188G | loved- L112.07/96 units22 free754G | outgoi L107.33/96 units29 free376G | renewe L78.32/96 units24 free411G | civil- L96.82/96 units31 free673G | mighty L97.83/96 units27 free444G | exact- L127.37/96 units24 free447G | helped L218.18/112 units38 free125G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    12:00:27 up 61 days,  7:40, 248 users,  load average: 143.62, 147.16, 149.68

## ot-run status
    ot-run status: localhost admits 67 GB (avail 300, reserve 0, fresh 0, peak 178.2) load 144/112 waiters 1:64 GB oldest 0.0 h run 32 threads 987/112 root 91% scra
    epyc7 admits 0 GB (avail 223, reserve 196.3, fresh 0, peak 9.3) load 113/96 waiters 2:18 GB oldest 0.0 h run 33 threads 615/96 root 65% scratch 697 GB
    epyc8 admits 65 GB (avail 174, reserve 0, fresh 0, peak 201.2) load 105/96 waiters 6:232 GB oldest 0.2 h run 37 threads 431/96 root 73% scratch 293 GB
    epyc9 admits 36 GB (avail 211, reserve 0, fresh 0, peak 338.3) load 103/96 waiters 4:118 GB oldest 0.1 h run 32 threads 467/96 root 66% scratch 339 GB
    epyc10 admits 57 GB (avail 162, reserve 0, fresh 0, peak 311.6) load 109/96 waiters 1:48 GB oldest 0.0 h run 41 threads 404/96 root 66% scratch 615 GB
    epyc13 admits 51 GB (avail 305, reserve 152.9, fresh 0, peak 53.3) load 163/96 run 42 threads 539/96 root 61% scratch 391 GB
    epyc14 admits 98 GB (avail 225, reserve 0, fresh 0, peak 157.8) load 154/96 waiters 4:217 GB oldest 0.1 h run 30 threads 675/96 root 66% scratch 387 GB
    intel3 admits 82 GB (avail 201, reserve 0, fresh 0, peak 99) load 159/112 run 38 threads 938/112 root 69% scratch 264 GB
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 11:58:37 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4814 (every 3, rt tools:053e32): last measurement reused
    2026-12-24 11:59:48 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-RESUME qwen_compute/slw_su_c__cl92142dac renewed-glider: QUEUED private-visual-resume-f3a05f3d5fd2447050487829
    2026-12-24 11:59:48 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 1}
    2026-12-24 11:59:48 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 63.0s (after 25 launch(es))
    2026-12-24 11:59:50 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 12:00:03 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 326.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 326.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 11:23 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2246259-1798139992 on tolerant-swine: rc=1 after 205 s, ended 11:23:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8_tap_bounded/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s8_tap_bounded -- env OT_AUTO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 11:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6185 min, rt/current b49c400d3c82: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 11:25 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2266065-1798140010 on tolerant-swine: rc=1 after 299 s, ended 11:25:05, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_coll_fold_slice/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_coll_fold_slice -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 11:25 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-499328-1798137258 on loved-redfish: rc=1 after 3049 s, ended 19:25:01, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t40__cl1ea9de02/so.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t40__cl1ea9de02 --mem 32 --threads 8 -- env OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN |
- 2026-12-24 11:25 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3877466-1798137272 on mighty-parakeet: rc=124 after 3047 s, ended 19:25:11, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t4A/run.log, cmd: --mem 36 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t4A -- timeout 3000 docker run --rm  | class=TIMEOUT cause=timeout (rc 124) | evidence=./run.
- 2026-12-24 11:26 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2106851-1798140337 on civil-redfish: rc=1 after 43 s, ended 19:26:17, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w/bind10/bind10.out, cmd: --mem 64 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w --hosts epyc10 --strict-host --no-spill -- bash /srv/openta | class=SETUP cause=OT-RUN-EVIDENCE ./bind10/bind.log: FileNotF
- 2026-12-24 11:26 PST DIED [private] ot-run oth-ubuntu-3641928-1798120484 on outgoing-giraffe: rc=1 after 19913 s, ended 19:26:32 env=wave+0, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_ctl_goldenTT_DO_NOT_COUNT/so.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_ctl_goldenTT_DO_NOT_COUNT --mem 6 | class=DESIGN-FAIL 
- 2026-12-24 11:27 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-3475996-1798140462 on outgoing-giraffe: rc=3 after 18 s, ended 19:27:50, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/slice_station__t47.otrun, cmd: --mem 40 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./log/slice_station__t
- 2026-12-24 11:28 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2616242-1798140383 on tolerant-swine: rc=1 after 102 s, ended 11:28:00, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w537_w_s10/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w537_w_s10 -- env OT_AUTO_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - 
- 2026-12-24 11:28 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-691197-1798137913 on tolerant-swine: rc=1 after 2589 s, ended 11:28:16, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/sc2/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/sc2/run2 --mem 90 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-P | class=DESIGN-FAIL cause=- hold_ff: NOT RUN
- 2026-12-24 11:28 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-959769-1798140516 on mighty-parakeet: rc=3 after 9 s, ended 19:28:40, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_BK/r1/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_BK --mem 63 --threads 8 -- python3 -I /srv/opentallas-scratch3/c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: ROUT
- 2026-12-24 11:28 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2323034-1798140053 on tolerant-swine: rc=1 after 482 s, ended 11:28:50, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_ctl_repair4_leaf/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_ctl_repair4_leaf -- env OT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-24 11:29 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2086401-1798139764 on tolerant-swine: rc=1 after 813 s, ended 11:29:32, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_order_BK/run.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_order_BK --hosts intel2 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-24 11:29 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2089557-1798139768 on tolerant-swine: rc=1 after 833 s, ended 11:29:55, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_order_ctl/run.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_order_ctl --hosts intel2 -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-24 11:30 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1639796-1798139598 on renewed-glider: rc=1 after 1052 s, ended 19:30:45, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit4n_v2e/chain_cut.log, cmd: --mem 110 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit4n_v2e -- env PIPE_RT=/srv/opentallas-scratch2/claude/rt/94f87d1af061  | class=DESIGN-FAIL cause=PIPE 2026-12-24T19:14:09Z overflo
- 2026-12-24 11:30 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2006347-1798140648 on loved-redfish: rc=127 after 13 s, ended 19:30:51, log none, cmd: --mem 24 -- docker run --rm -v /srv/opentallas-scratch2/claude/M11-SVC-HI:/w -v /srv/opentallas-scratch2/claude/KV-PV-REBUILD/placements_kee | class=SETUP cause=command could not start (rc 127) | evidence=./.local/state/ot-deaths.log: 1798140617 mem 255 ./.local/state/ot-de
- 2026-12-24 11:30 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2207482-1798140608 on loved-redfish: rc=127 after 64 s, ended 19:30:56, log none, cmd: --mem 24 -- docker run --rm -v /srv/opentallas-scratch2/claude/M11-SVC-HI:/w -e ODB=/w/t5_33.odb -e OUT=/w/t5_33_off.xy openroad/orfs:asap7l | class=SETUP cause=command could not start (rc 127) | evidence=./.local/state/ot-deaths.log: 1798140613 mem 281 ./.local/state/ot-de
- 2026-12-24 11:31 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t4 3_5_place_dp [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t4min/kit/gen/svc_lo_dsdv_svc_rs__t4/smell_review/3_5_place_dp-1224-1131PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now
- 2026-12-24 11:31 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2397164-1798140664 on loved-redfish: rc=127 after 12 s, ended 19:31:11, log none, cmd: --hosts epyc7 --strict-host --mem 24 -- docker run --rm -v /srv/opentallas-scratch2/claude/M11-SVC-HI:/w -v /srv/opentallas-scratch2/claude/ | class=SETUP cause=command could not start (rc 127) | evidence=./.local/state/ot-deaths.log: 1798140633 mem 250 ./.local/state/ot-de
- 2026-12-24 11:31 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2627863-1798140390 on tolerant-swine: rc=1 after 318 s, ended 11:31:44, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w2104_s_s34/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sle_cland_w2104_s_s34 -- env OT_AUTO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 11:31 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 11:32 PST SMELL [SMELL-WATCH -> S81-WIDE-A4; cc COORD] 1 kit-class(es): arm_leperfs2 1_1_yosys_canonicalize [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 11:33 PST RENDER [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] 1 checkpoint render(s) started: slw_st_a_v2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb5run1/gen/slw_st_a_v2__clf4365a62/vis_review/place-gp-1224-1130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-24 11:34 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2329274-1798140061 on tolerant-swine: rc=1 after 819 s, ended 11:34:34, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_order_ctlw/run.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_order_ctlw --hosts intel2 -- python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-24 11:35 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1803986-1798130625 on civil-redfish: rc=1 after 10299 s, ended 19:35:21, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_c1x_C__t6/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_c1x_C__t6 --mem 48 --threads 8 -- docker run --rm --network non | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.
- 2026-12-24 11:38 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 19:38Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 11:39 PST DIED [QC-REBUILD] ot-run otrun-tolerant-swine-3332647 on tolerant-swine: rc=78 after 4 s, ended 11:39:02 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-24 11:40 PST DIED [private] ot-run oth-ubuntu-2633450-1798140395 on tolerant-swine: rc=1 after 813 s, ended 11:40:04, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/q01ts/trace.log, cmd: --mem 60 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/q01ts -- bash /srv/opentallas-s | class=TOOL-TRACEBACK cause=Error: trace.tcl, 221 can't read "_DFF_P_":
- 2026-12-24 11:42 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1306176-1798138607 on renewed-glider: rc=1 after 2770 s, ended 19:42:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/iqf__t1/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/iqf__t1 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIG | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_
- 2026-12-24 11:43 PST FLEET-FIX [FLEET-FIX -> COORD] 19:43Z epyc9 scratch2 free 373.8 GB (+13.4 GB/h since watch start); epyc8 scratch2 free 311 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 11:43 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-2904525-1798140730 on tolerant-swine: rc=143 after 698 s, ended 11:43:43, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/sc2/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/sc2/run3 --mem 90 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-P | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 11:43 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3489637-1798141347 on tolerant-swine: rc=1 after 96 s, ended 11:43:58, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/sle_cland_w517_n_200/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/sle_cland_w517_n_200 -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc:
- 2026-12-24 11:44 PST DIED [S81-DIE-KIT] ot-run otrun-outgoing-giraffe-3792530 on outgoing-giraffe: rc=78 after 6 s, ended 19:43:59, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/svc_hi_dsdv_svc_rs__t4.otrun, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-24 11:44 PST DIED [S81-DIE-KIT] ot-run otrun-renewed-glider-2243666 on renewed-glider: rc=78 after 5 s, ended 19:44:00, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/ot_s81sl_leaf__t73.otrun, cmd: --mem 17 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-24 11:44 PST DIED [S81-DIE-KIT] ot-run otrun-civil-redfish-2640063 on civil-redfish: rc=78 after 4 s, ended 19:44:01, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/slice_station__t7__cl945bc067.otrun, cmd: --mem 17 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-24 11:44 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3375290-1798141196 on tolerant-swine: rc=1 after 264 s, ended 11:44:15 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco1.log: ot-heavy: 
- 2026-12-24 11:46 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): armb_t7z 1_1_yosys_canonicalize [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 11:46 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_bb_phy_ES_3__2: PASS: extracted TT setup 69.02 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 69.02, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 3, "passed": true} | final {"tt_wns_ps": 69.02, "setup_ends_below_gate": 0, "inte
- 2026-12-24 11:46 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2824510-1798141435 on loved-redfish: rc=3 after 176 s, ended 19:46:45, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t51/rb.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t51/rb --mem 64 --threads 8 -- python3 -I /srv/op | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom dd1ff9
- 2026-12-24 11:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDV-LIVE, COORD; cc S81-INT-R3] 1 kit-class(es): armb_lepz 1_1_yosys_canonicalize [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.t
- 2026-12-24 11:47 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1466): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 11:47 PST RENDER [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc8/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1224-1145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-24 11:48 PST SMELL [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_st_a_v2__clf4365a62 PLACE-GP: WNS -630.1 ps, TNS -55915, 192 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb5run1/gen/slw_st_a_v2__clf4365a62/vis_review/place-gp-1224-1130PST. Early trigger: start the structural fix now; the kit keeps r
- 2026-12-24 11:49 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-2572584-1798140972 on loved-redfish: rc=1 after 778 s, ended 19:48:59, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry2.log, cmd: --mem 200 --threads 16 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry2.log: KIT_PREFLIGHT: 725 failures (not
- 2026-12-24 11:49 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1547858-1798130218 on civil-redfish: rc=2 after 11538 s, ended 19:49:09 env=wave+6, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_v9c/place_own.out, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_v9c/kit/gen/svc_lo_dsdv_svc_rs__t2 --stage /srv/ope | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-24 11:51 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3832015-1798141791 on tolerant-swine: rc=1 after 94 s, ended 11:51:21, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_3_rtG/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_3_rtG -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: 
- 2026-12-24 11:51 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3835082-1798141794 on tolerant-swine: rc=1 after 96 s, ended 11:51:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w537_s_s10_1_rtG/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w537_s_s10_1_rtG -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: 
- 2026-12-24 11:51 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3846220-1798141805 on tolerant-swine: rc=1 after 98 s, ended 11:51:38, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_2_rtG/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w515_s_s10_2_rtG -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: 
- 2026-12-24 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 11:52 PST: 267 running jobs, PROGRESSING 260, PLATEAU 0, SLOW 4, NO-PROGRESS 3, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 11:52 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3936407-1798141930 on tolerant-swine: rc=3 after 45 s, ended 11:52:48, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl66b71008/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl66b71008/rb --mem 64 --threads 8 -- pytho | class=NO-PATTERN cause=ROUTE_BIND REFUSE
- 2026-12-24 11:53 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-538656-1798139522 on mighty-parakeet: rc=1 after 2485 s, ended 19:53:23, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_su_l0_cl1e_SLW/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_su_l0_cl1e_SLW/run --mem 38 --threads 8 --max-wait 21600 - | class=NO-PATTERN cause=ot-run: io pressure full avg60: ep
- 2026-12-24 11:53 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1632001-1798141960 on mighty-parakeet: rc=1 after 76 s, ended 19:53:48 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco1.log: ot-heavy: 
- 2026-12-24 11:53 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3096811-1798141915 on loved-redfish: rc=3 after 127 s, ended 19:53:56, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d/rb.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d/rb --mem 64 --threads 8 -- python | class=NO-PATTERN cause=ROUTE_BIND REFUSE
- 2026-12-24 11:54 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 19:54Z: MemAvailable 204 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 11:54 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3853205-1798141811 on tolerant-swine: rc=1 after 249 s, ended 11:54:15, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1574_e_s26_rtG/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1574_e_s26_rtG -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: 
- 2026-12-24 11:54 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-3918571-1798141687 on outgoing-giraffe: rc=3 after 1635 s, ended 19:54:47, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/slice_station__t46.otrun, cmd: --mem 40 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 G
- 2026-12-24 11:55 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3847648-1798141806 on tolerant-swine: rc=1 after 327 s, ended 11:55:28, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sta_region_nb0_h17_n7_s8_bt3_rtG/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sta_region_nb0_h17_n7_s8_bt3_rtG --  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-24 11:55 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3424327-1798141252 on tolerant-swine: rc=1 after 907 s, ended 11:55:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/qfd_dv_s5_red2_leaf/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/qfd_dv_s5_red2_leaf -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc:
- 2026-12-24 11:57 PST DIED [QC-REBUILD] ot-run oth-ubuntu-8745-1798142255 on tolerant-swine: rc=4 after 9 s, ended 11:57:39 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco1.log: RESULT 4 REFUSED
- 2026-12-24 11:58 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2620072-1798138159 on outgoing-giraffe: rc=1 after 4183 s, ended 19:58:58, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_slw_sc_v1_cl645_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_slw_sc_v1_cl645_GOLDEN_SIGNOFF_PENDING/run --mem 38 --threa | class=NO-PATTERN cause=ot-run: 

