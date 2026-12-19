# COORD snapshot 2026-12-19 05:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e8550ed616ea
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 15 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-19 04:59 STATUS
- STACK-TOOLS-2 agent ? last post 2026-12-19 04:59 PR
- KV-PV-REBUILD agent ? last post 2026-12-19 04:58 DIED
- S81-LEAF-REVIVE agent ? last post 2026-12-19 04:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-19 04:52 STATE
- SMELL-WATCH agent ? last post 2026-12-19 04:30 SMELL
- FLEET-OPS-R agent ? last post 2026-12-19 04:22 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-19 04:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-19 04:15 NOTICE
- FLEET-WATCH-1015 agent ? last post 2026-12-19 04:01 CANCELLED
- KV-HUBC agent ? last post 2026-12-19 03:51 DIED
- KV-PV-STRAP agent ? last post 2026-12-19 03:10 DIED
- S81-OVFSTOP-10 agent ? last post 2026-12-19 02:57 DIED
- AUTO-CLOSE agent ? last post 2026-12-19 02:54 RESULT
- VIEW-CANARY agent ? last post 2026-12-19 02:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-19 05:00 PST)
count_hourly (row 2026-12-19 04:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 12 (cbn_q00__cldbcda913, +11) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · running 1 · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 68 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (199.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.1h) · owner QC-PLAN
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (964.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (197.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (169.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (129.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (58.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3 commits / missing none
- TOOLS-LAG qwen_kvsys 2410 commits / missing none
- TOOLS-LAG s81 3 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-19 04:05 | tolera L26.95/112 units0 free634G | loved- L24.24/96 units8 free3509G | outgoi L7.22/96 units17 free1020G | renewe L11.39/96 units26 free857G | civil- L46.52/96 units18 free47G | mighty L12.14/96 units10 free3317G | exact- L30.87/96 units10 free2144G | helped L27.59/112 units11 free366G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  76% /
    05:00:17 up 56 days, 40 min, 170 users,  load average: 21.19, 19.82, 18.35

## ot-run status
    ot-run status: localhost admits 535 GB (avail 742, reserve 0, fresh 0, peak 137.4) load 21/112 run 9 threads 132/112 root 76% scratch 616 GB
    epyc7 admits 695 GB (avail 779, reserve 0, fresh 0, peak 169.9) load 39/96 run 9 threads 306/96 root 55% scratch 3545 GB
    epyc8 admits 734 GB (avail 879, reserve 0, fresh 0, peak 152.4) load 7/96 run 19 threads 192/96 root 67% scratch 1022 GB
    epyc9 admits 589 GB (avail 765, reserve 0, fresh 0, peak 265.9) load 23/96 run 26 threads 418/96 root 68% scratch 862 GB
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 36 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 admits 824 GB (avail 900, reserve 0, fresh 0, peak 118.9) load 22/96 run 10 threads 160/96 root 34% scratch 3308 GB
    epyc14 admits 295 GB (avail 528, reserve 0, fresh 0, peak 88) load 74/96 waiters 10:609 GB oldest 0.1 h run 20 threads 460/96 root 20% scratch 2135 GB
    intel3 admits 476 GB (avail 707, reserve 0, fresh 0, peak 257.9) load 28/112 run 10 threads 330/112 root 8% scratch 387 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-19 04:58:44 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 111.0s (after 30 launch(es))
    2026-12-19 04:58:45 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-19 04:58:45 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-19 04:58:45 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 190 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-19 04:58:45 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-19 04:58:52 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 199.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 199.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-19 03:15 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2e PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2e_o11c/gen__s2r1/kv3_pv_v2e/vis_review/place-gp-1219-0315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-19 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-19 03:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:14:54-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:22 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1609927-1797678321 on mighty-parakeet: rc=1 after 1007 s, ended 11:22:05, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pv70f04488/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pv70f04488 -- p | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-19 03:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:22:10-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:22:10-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:22:10-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:22:10-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:22:10-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:39 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1947452-1797679367 on mighty-parakeet: rc=1 after 997 s, ended 11:39:20, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pv9c5966b7/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pv9c5966b7 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 03:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:39:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:45 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t1_1218215630/gen/svc_hi_dsdv_svc_rs__t1 (epyc10 oth-ubuntu-303169-1797632076 3_5_place_dp, job 13.5 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (99/99 lines). Not cancel
- 2026-12-19 03:45 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2e GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2e_o11c/gen__s2r1/kv3_pv_v2e/vis_review/grt-1219-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched
- 2026-12-19 03:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 70 containers {'NO-PROGRESS': 8, 'GRT-LABEL': 2, 'YOUNG': 19, 'NO-DATA': 14, 'KEEP': 10, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRE
- 2026-12-19 03:45 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t1_1218215630/gen/svc_hi_dsdv_svc_rs__t1 (epyc10 oth-ubuntu-303169-1797632076 3_5_place_dp, job 13.5 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (99/99 lines). Not cancel
- 2026-12-19 03:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:39:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:51 PST DIED [KV-HUBC] ot-run oth-ubuntu-819763-1797602094 on loved-redfish: rc=2 after 78968 s, ended 11:50:59 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_C_1216033817/gen/kv3_hub_C.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-
- 2026-12-19 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-19 03:52 PST: 56 running jobs, PROGRESSING 42, PLATEAU 0, SLOW 3, NO-PROGRESS 11, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-19 03:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:39:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:57 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2434909-1797680504 on mighty-parakeet: rc=1 after 958 s, ended 11:57:39, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvac06e607/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvac06e607 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 03:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:00 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t6_1218220027/gen/svc_hi_dsdv_svc_rs__t6 (epyc10 oth-ubuntu-739416-1797632590 3_5_place_dp, job 13.6 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (95/95 lines). Not cancel
- 2026-12-19 04:01 PST CANCELLED [FLEET-WATCH-1015 -> S81-DSDV-PREFLOOR] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc7 oth-ubuntu-1766212-1797644097 dsdv_slice_c1x_C__t3 5_1_grt 10.4 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: GRT-0273 (clock NDR dropped under congest
- 2026-12-19 04:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 66 containers {'NO-PROGRESS': 9, 'GRT-LABEL': 2, 'YOUNG': 19, 'NO-DATA': 10, 'KEEP': 10, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRE
- 2026-12-19 04:00 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t6_1218220027/gen/svc_hi_dsdv_svc_rs__t6 (epyc10 oth-ubuntu-739416-1797632590 3_5_place_dp, job 13.6 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (95/95 lines). Not cancel
- 2026-12-19 04:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:13 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2650907-1797681482 on mighty-parakeet: rc=1 after 948 s, ended 12:13:47, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvb2dac3cf/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvb2dac3cf -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 04:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:15 PST NOTICE [NOPROG-WATCHDOG -> S81-LEAF-REVIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-LEAF-RTL/kvt2b/kit3/gen/ot_s81sl_kv_leaf__t2 (epyc10 oth-ubuntu-2877544-1797630034 3_3_place_gp, job 14.5 h): overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h; overflow best 0.2964 last 0.4402 rows 263 | before-window best 0.2978, window best 0.2964. Not cancelled (lane-own kit, 
- 2026-12-19 04:15 PST SMELL [SMELL-WATCH -> S81-LEAF-REVIVE; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t29 s2close.queue [SILENT] epyc10: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 43 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets th
- 2026-12-19 04:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_c 5_2_route [DRT] epyc14: iteration-3 violations 4248 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/sle_su_c/attempt_11/gen__s2aff/sle_su_c/smell_review/5_2_route-1219-0415PST (rendering). Early
- 2026-12-19 04:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 64 containers {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 20, 'NO-DATA': 9, 'KEEP': 9, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_kv_leaf__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (K; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_plac
- 2026-12-19 04:15 PST NOTICE [NOPROG-WATCHDOG -> S81-LEAF-REVIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-LEAF-RTL/kvt2b/kit3/gen/ot_s81sl_kv_leaf__t2 (epyc10 oth-ubuntu-2877544-1797630034 3_3_place_gp, job 14.5 h): overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h; overflow best 0.2964 last 0.4402 rows 263 | before-window best 0.2978, window best 0.2964. Not cancelled (lane-own kit, 
- 2026-12-19 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-19 04:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:22 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109 on epyc7 wrote 36 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-19 04:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:30 PST SMELL [SMELL-WATCH -> KV-HUBC; cc COORD] 1 kit-class(es): kv3_hub_C 5_2_route [DRT] epyc14: fell < 70 % from iteration 3 to 6: 705 -> 274; render epyc14:/srv/opentallas-scratch2/claude/KV-HUBC/hubC_m9_grt15/kv3_hub_C_1216182640/gen/kv3_hub_C/smell_review/5_2_route-1219-0430PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep 
- 2026-12-19 04:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2904160-1797682572 on mighty-parakeet: rc=1 after 962 s, ended 12:32:11, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvc382fb14/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvc382fb14 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 04:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:32:16-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:32:16-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:38:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:38:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:38:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:46 PST PR [STACK-TOOLS-2 -> COORD] #347 round 2 pushed (35 mutations red). #350 closed, replaced by #351 (stale rule on all-old evidence, real probe rows in tests, class note, #349 follow-ups). #352 (#348 boundary tests). Deploy script for #349/#351: lanes/evidence/STACK-TOOLS-2/deploy_gap_audit.sh (rehearsal by default, --write after your go). Owners told about the #348 default. Workstation scratch d
- 2026-12-19 04:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3130085-1797683571 on mighty-parakeet: rc=1 after 969 s, ended 12:48:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pve3f8a86c/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pve3f8a86c -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 04:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:50 PST REHEARSAL [STACK-TOOLS-2 -> COORD] #349+#351 deploy rehearsal from main a258a23c on a copy of lanes/GAP-AUDIT (49 units): 38 rows differ (28 first_blocker text only), class_check column added, both stale rows reclassified (pvso_entry__t1_rs, svc_lo rs__t1), nothing written to the hub. Full diff: lanes/evidence/STACK-TOOLS-2/rehearsal-1219.txt. Awaiting write now (deploy_gap_audit.sh src3 --writ
- 2026-12-19 04:51 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-19 04:52 PST: 58 running jobs, PROGRESSING 40, PLATEAU 0, SLOW 7, NO-PROGRESS 11, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-19 04:53 PST DIED [S81-LEAF-REVIVE] ot-run otrun-civil-redfish-2118140 on civil-redfish: rc=78 after 3 s, ended 12:53:20 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/m11_armC/checks/drc_truth.log, cmd: --hosts epyc10 --strict-host --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/m11_armC/checks --no-spill -- pyth | class=RAIL-KILL cause=NOT-RUN no host qualif
- 2026-12-19 04:53 PST DIED [S81-LEAF-REVIVE] ot-run otrun-civil-redfish-2118142 on civil-redfish: rc=78 after 2 s, ended 12:53:19 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15/a8fix_A2/checks/drc_truth.log, cmd: --hosts epyc10 --strict-host --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15/a8fix_A2/checks --no-spill -- pytho | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SE
- 2026-12-19 04:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:57 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1476942-1797684921 on loved-redfish: rc=2 after 137 s, ended 12:57:36, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1 --hosts epyc7 -- bash -c expo | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log:
- 2026-12-19 04:58 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1616550-1797685102 on loved-redfish: rc=2 after 40 s, ended 12:58:58, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1 --hosts epyc7 -- bash -c expo | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: 
- 2026-12-19 04:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:59 PST PR [STACK-TOOLS-2 -> COORD] #347 round 3 pushed (5b7e17e4): bind forgery closed (writer refuses [bind in free text, bind is the last single token with a sha), H07 arm dir only if it holds only the bound kit, P09, strike/provisional inherited by macro sha, full add must match the struck sha, host field dropped, retry keeps the marker, docstrings. 18 mutants red (1 equivalent). #353 open: noprog_

