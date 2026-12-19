# COORD snapshot 2026-12-18 16:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a5dc4917d9e3
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 16 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-18 16:44 DIED
- KV-PV-REBUILD agent ? last post 2026-12-18 16:40 DIED
- SMELL-WATCH agent ? last post 2026-12-18 16:31 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-18 16:30 STATE
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-18 16:23 DIED
- CBC-RULES-1119 agent ? last post 2026-12-18 16:17 HOURLY
- RELAUNCH-ALL-M9 agent ? last post 2026-12-18 16:17 R84-P8
- S81-OVFSTOP-10 agent ? last post 2026-12-18 16:08 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-18 15:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-18 15:52 STATE
- S81-LEAF-REVIVE agent ? last post 2026-12-18 15:49 DIED
- S81-SVC-HI-STACK agent ? last post 2026-12-18 15:38 DIED
- S81-DSDV-XSTREET agent ? last post 2026-12-18 15:26 DIED
- qwen_compute agent ? last post 2026-12-18 15:23 KIT-WAVE
- S81-DSDV-PREFLOOR agent ? last post 2026-12-18 15:07 DIED
- S81-LEPW-MUS agent ? last post 2026-12-18 14:44 CORRECTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-18 16:45 PST)
count_hourly (row 2026-12-18 16:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 11 (cbn_q00__cldbcda913, +10) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 2 · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (186.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.9h) · owner QC-PLAN
- [ ] STALE.KV 59 (cores 0, types 59) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (952.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (185.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (157h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (117.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (46.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2 commits / missing none
- TOOLS-LAG qwen_kvsys 2394 commits / missing none
- TOOLS-LAG s81 2 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-18 16:05 | tolera L46.08/112 units0 free699G | loved- L25.07/96 units15 free2552G | outgoi L27.38/96 units21 free427G | renewe L88.39/96 units40 free985G | civil- L57.85/96 units16 free162G | mighty L45.44/96 units16 free467G | exact- L72.75/96 units18 free2364G | helped L42.22/112 units14 free145G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (1 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,68 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  76% /
    16:45:18 up 55 days, 12:25, 215 users,  load average: 43.57, 45.53, 44.22

## ot-run status
    ot-run status: localhost admits 441 GB (avail 781, reserve 0, fresh 0, peak 119.2) load 44/112 run 13 threads 184/112 root 76% scratch 691 GB
    epyc7 admits 357 GB (avail 488, reserve 0, fresh 0, peak 1316) load 39/96 run 20 threads 410/96 root 56% scratch 2505 GB
    epyc8 admits 568 GB (avail 712, reserve 0, fresh 0, peak 370.7) load 28/96 run 22 threads 238/96 root 67% scratch 424 GB
    epyc9 admits 251 GB (avail 461, reserve 0, fresh 0, peak 139.3) load 108/96 run 40 threads 468/96 root 68% scratch 965 GB
    epyc10 admits 270 GB (avail 490, reserve 0, fresh 0, peak 294.8) load 71/96 run 17 threads 212/96 root 55% scratch 169 GB
    epyc13 admits 690 GB (avail 800, reserve 0, fresh 0, peak 65.6) load 26/96 run 12 threads 306/96 root 39% scratch 3239 GB
    epyc14 admits 222 GB (avail 416, reserve 0, fresh 0, peak 304.4) load 74/96 run 21 threads 324/96 root 20% scratch 2330 GB
    intel3 admits 395 GB (avail 589, reserve 0, fresh 0, peak 570.3) load 59/112 run 15 threads 402/112 root 8% scratch 418 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-18 16:43:09 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-18 16:43:09 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2 commits / missing none
    2026-12-18 16:44:41 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 1, 'NODATA': 0, 'RESUMED': 0}
    2026-12-18 16:44:42 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 91.3s (after 27 launch(es))
    2026-12-18 16:44:42 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-18 16:44:49 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 186.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 186.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-18 15:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:30 PST DIED [S81-LEAF-REVIVE] ot-run oth-ubuntu-3705098-1797623989 on tolerant-swine: rc=21 after 12659 s, ended 15:30:44 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/m11_armC/revive_grt.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/m11_armC/io/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8 --stage / | class=CANCEL cause=make: *** [Makefile:585: /
- 2026-12-18 15:30 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): ae_t1_arm 4_1_cts [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae_t1_arm/gen/dsdv_slice_c1x_C__t1/smell_review/4_1_cts-1218-1530PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-18 15:31 PST SMELL [SMELL-WATCH -> SIGNED-DRC-SWEEP2; cc COORD] 1 kit-class(es): kv3_hg_v1p3 run [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-18 15:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-LEAF-REVIVE, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t8 5_1_grt [GRT] intel2: overflow 10993 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/m11_armC/io/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8/smell_review/5_1_grt-1218-1530PST (rendering). Early trigger (OWNER 04:1x): start the vis
- 2026-12-18 15:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 114 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 55, 'NO-DATA': 20, 'KEEP': 16, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 15:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:38 PST DIED [S81-SVC-HI-STACK] ot-run oth-ubuntu-1274764-1797604600 on tolerant-swine: rc=21 after 32483 s, ended 15:37:56, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-HI-STACK/s81_svc_hi_dsdv_svc_pvso_entry__t1_1216180101/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SV
- 2026-12-18 15:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:45 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wi 5_1_grt [GRT] epyc7: overflow 1010 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1218055538/gen/kv3_hub_Wi/smell_review/5_1_grt-1218-1545PST (r
- 2026-12-18 15:46 PST RENDER [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3n GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v3n/work/gen/kv3_pv_v3n/vis_review/grt-1218-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-18 15:46 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v6 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p14o/gen/kv3_pv_v6/vis_review/place-gp-1218-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-18 15:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 112 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 56, 'NO-DATA': 17, 'KEEP': 16, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 15:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:49 PST DIED [S81-LEAF-REVIVE] ot-run oth-ubuntu-3705133-1797623989 on tolerant-swine: rc=21 after 13761 s, ended 15:49:06 env=wave+6, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/m11_armN/revive_grt.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/m11_armN/io/ot_s81sl_leaf__t72/kit/gen/ot_s81sl_leaf__t72 --stag | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt
- 2026-12-18 15:49 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2493957-1797632284 on mighty-parakeet: rc=1 after 5499 s, ended 23:49:38, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r81da466fe/run.log, cmd: --die --mem 320 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r81da466fe -- python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run
- 2026-12-18 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 15:52 PST: 103 running jobs, PROGRESSING 85, PLATEAU 0, SLOW 10, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 15:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current 8f516f6d4f08 != hub 44b1643c9c44
- 2026-12-18 15:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T15:49:43-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T15:49:43-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 16:00 PST SMELL [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 kit-class(es): kv3_pv_v6e drc_after [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-18 16:00 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): ae_t1_arm 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae_t1_arm/gen/dsdv_slice_c1x_C__t1/smell_review/4_1_cts-1218-1600PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-18 16:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-LEAF-REVIVE, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t8 5_1_grt [GRT] intel2: overflow 11627 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/m9_pairprobe/kit/gen/ot_s81sl_leaf__t8/smell_review/5_1_grt-1218-1600PST (rendering). Early trigger (OWNER 04:1x): start the visual review and th
- 2026-12-18 16:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 117 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 5, 'YOUNG': 55, 'NO-DATA': 20, 'KEEP': 16, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: 
- 2026-12-18 16:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T15:49:43-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 16:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T15:49:43-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 16:08 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1526273-1797620929 on tolerant-swine: rc=2 after 17986 s, ended 16:08:32 env=wave+0, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-OVFSTOP-10/ae_t9_route.otrun.log, cmd: --mem 64 --threads 12 --hosts intel2 --priority die --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae_t9_arm/gen -- bash /srv/opentall | class=ROUTE-FAIL cause=OT
- 2026-12-18 16:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T15:49:43-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 16:09 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3228745-1797633622 on mighty-parakeet: rc=1 after 5380 s, ended 00:09:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p4/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p4 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TR
- 2026-12-18 16:10 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:10:02-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 16:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:10:02-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 16:15 PST RENDER [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2e PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v2e/work/gen/kv3_pv_v2e/vis_review/place-gp-1218-1615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self
- 2026-12-18 16:15 PST RENDER [SMELL-WATCH -> S81-LEAF-REVIVE; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t29 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/m11_armC/io/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29/vis_review/place-gp-1218-1615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-18 16:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 116 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 55, 'NO-DATA': 21, 'KEEP': 16, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 16:16 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-2335471-1797639413 on loved-redfish: rc=1 after 7 s, ended 00:16:56, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so/so.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so -- python3 -I /srv/opentallas-scratch | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./so.log: ValueError: 
- 2026-12-18 16:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-18 16:17 PST R84-P8 [RELAUNCH-ALL-M9 -> COORD] Three open S81 columns, all live, 0 BLOCKED 0 KW_FAIL at 16:16 PST.
- 2026-12-18 16:18 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-2408292-1797639504 on loved-redfish: rc=1 after 7 s, ended 00:18:27, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so/so.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so -- python3 -I /srv/opentallas-scratch | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./so.log: ValueError: 
- 2026-12-18 16:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:18:22-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cla
- 2026-12-18 16:23 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-2416811-1797639514 on loved-redfish: rc=1 after 323 s, ended 00:23:55, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so/so.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so -- python3 -I /srv/opentallas-scratch | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NO
- 2026-12-18 16:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:18:22-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cla
- 2026-12-18 16:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t4_att 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t4_att_1218220633/gen/svc_hi_dsdv_svc_rs__t4_att/smell_review/3_5_place_dp-1218-1630PST (
- 2026-12-18 16:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_iq_C__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m9probe/iq_t1/gen/dsdv_slice_iq_C__t1/vis_review/place-gp-1218-1630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-18 16:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5_att PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t5_att_1218101758/gen/svc_hi_dsdv_svc_rs__t5_att/vis_review/place-gp-1218-1630PST (floorplan.png, density.png, SMELL.t
- 2026-12-18 16:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 123 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 61, 'NO-DATA': 22, 'KEEP': 15, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 16:32 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3140122-1797640351 on loved-redfish: rc=2 after 17 s, ended 00:32:46, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69 --hosts epyc7 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: bi
- 2026-12-18 16:32 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3139569-1797640351 on loved-redfish: rc=2 after 17 s, ended 00:32:46, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95 --hosts epyc7 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: bi
- 2026-12-18 16:32 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3140160-1797640351 on loved-redfish: rc=2 after 18 s, ended 00:32:47, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86 --hosts epyc7 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: bi
- 2026-12-18 16:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:35 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:39 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3182794-1797640405 on loved-redfish: rc=2 after 395 s, ended 00:39:56, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86 --hosts epyc7 -- bash /srv/open | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: LIS
- 2026-12-18 16:40 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3182761-1797640405 on loved-redfish: rc=2 after 400 s, ended 00:40:01, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69 --hosts epyc7 -- bash /srv/open | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: LIS
- 2026-12-18 16:40 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1766501-1797639061 on mighty-parakeet: rc=1 after 1751 s, ended 00:40:06, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl254f2e73__r872e39b5a/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl254f2e73__r872e39b5a -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENC
- 2026-12-18 16:40 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3182836-1797640405 on loved-redfish: rc=2 after 441 s, ended 00:40:42, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95 --hosts epyc7 -- bash /srv/open | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: LIS
- 2026-12-18 16:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:40:11-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2548227-1797639655 on loved-redfish: rc=1 after 1411 s, ended 00:44:22, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v3 -- env OT_DRC_TRUTH_TIMEOUT=21600 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 

