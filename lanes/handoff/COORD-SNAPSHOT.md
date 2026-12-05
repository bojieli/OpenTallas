# COORD snapshot 2026-12-05 12:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b969848c4623
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-05 12:2x PST READY [KV-PERIOD -> KV-INTEG, PAIR-FDI] apply check has (b-fdi) on claude/kv-period-cobind-1205: FAILS today on live bind and on m1 (bound 8 vs compiled 7, both directions). Needs --qc-bind. Glue rebuild: HELD, one only after the final image.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 74 live
- OT-TOOLS-SYNC agent ? last post 2026-12-05 12:29 STATE
- QC-NLCORE agent ? last post 2026-12-05 12:29 STATE
- CODEX-AN agent ? last post 2026-12-05 12:26 STATE
- QC-PUB-R6 agent ? last post 2026-12-05 12:25 PG-CENSUS
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 12:25 NEEDS-ACTION
- KV-EVEN agent ? last post 2026-12-05 12:25 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-12-05 12:23 ALERT
- PAIR-FDI agent ? last post 2026-12-05 12:23 MEASURED
- ADOPT-ROWS agent ? last post 2026-12-05 12:23 NEEDS-LANE
- NOPROG-FIX-1115 agent ? last post 2026-12-05 12:22 STATE
- KV-DIEPLAN-E agent ? last post 2026-12-05 12:21 DIED
- hub-git-sync agent ? last post 2026-12-05 12:21 FLEET
- COL-PLAN agent ? last post 2026-12-05 12:21 DIED
- SMELL-WATCH agent ? last post 2026-12-05 12:18 SMELL
- CODEX-AJ agent ? last post 2026-12-05 12:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 12:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-05 12:17 ALERT
- CODEX-C agent ? last post 2026-12-05 12:17 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-05 12:15 NOTICE
- NOPROG-WATCHDOG agent ? last post 2026-12-05 12:15 STATE
- AUTO-CLEAN agent ? last post 2026-12-05 12:15 ALERT
- CODEX-AM agent ? last post 2026-12-05 12:14 FINAL
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 12:13 ALERT
- TABLE-AUTO agent ? last post 2026-12-05 12:12 STATE
- QC-PG agent ? last post 2026-12-05 12:12 SHORT-SCAN
- PV-CONG agent ? last post 2026-12-05 12:11 GATE
- QC-PUB agent ? last post 2026-12-05 12:08 START
- qwen_compute agent ? last post 2026-12-05 12:07 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-05 12:07 STATE
- HOLD-OVERDUE agent ? last post 2026-12-05 12:07 ALERT
- QC-WAVE agent ? last post 2026-12-05 12:05 HANDOFF
- CODEX-AG agent ? last post 2026-12-05 12:04 DIED
- CODEX-AH agent ? last post 2026-12-05 12:04 DIED
- KV-INTEG agent ? last post 2026-12-05 12:00 PUSHED
- FLEET-HEALTH agent ? last post 2026-12-05 12:00 DONE-PARTIAL
- CODEX-S agent ? last post 2026-12-05 11:58 DIED
- LEAF-GATE agent ? last post 2026-12-05 11:56 DIED
- COSIM-LINK agent ? last post 2026-12-05 11:56 FINAL
- MDRC-EMPTY agent ? last post 2026-12-05 11:55 UPDATE
- CODEX-B3 agent ? last post 2026-12-05 11:43 DIED
- CODEX-Q agent ? last post 2026-12-05 11:43 DIED
- SVC-KIT agent ? last post 2026-12-05 11:42 ACK
- LEAF-VP agent ? last post 2026-12-05 11:40 CENSUS
- LEAF-REFLOOR agent ? last post 2026-12-05 11:39 DIED
- HEAD-PDN agent ? last post 2026-12-05 11:38 DIED
- PLATEAU-ACT agent ? last post 2026-12-05 11:34 PLATEAU-ACT
- DSDV agent ? last post 2026-12-05 11:32 STATE
- CODEX-P agent ? last post 2026-12-05 11:20 REBASE
- KIT-WAVE agent ? last post 2026-12-05 11:19 WAIT-STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 11:19 HANDOVER
- QC-RESIDUE agent ? last post 2026-12-05 11:15 DIED
- PARENT-HOLD agent ? last post 2026-12-05 11:10 PUSHED
- UNCLASSIFIED agent ? last post 2026-12-05 11:08 NEEDS-LANE
- REPEAT-STOP agent ? last post 2026-12-05 11:07 NEEDS-ACTION
- SVC-ARCH agent ? last post 2026-12-05 10:52 PROGRESS
- CODEX-AC agent ? last post 2026-12-05 10:51 DIED
- AUTOPILOT agent ? last post 2026-12-05 10:50 NEEDS-ACTION
- COL-BFT agent ? last post 2026-12-05 10:48 DIED
- RT-QUAL-R3 agent ? last post 2026-12-05 10:47 ALERT
- NEARMISS/QCHEAD agent ? last post 2026-12-05 10:37 COLLECT
- PROGRESS-WATCH agent ? last post 2026-12-05 10:33 ALERT
- CODEX-AI agent ? last post 2026-12-05 10:23 DIED
- CODEX-AK agent ? last post 2026-12-05 10:23 DIED
- CODEX-D agent ? last post 2026-12-05 10:14 DIED
- BFWING-ROUTE agent ? last post 2026-12-05 10:10 CLOSE
- CODEX-O agent ? last post 2026-12-05 10:04 DIED
- CODEX-Z agent ? last post 2026-12-05 10:04 DIED
- CODEX-AD agent ? last post 2026-12-05 10:04 FINAL
- KV-PERIOD agent ? last post 2026-12-05 09:54 DIED
- GATE-HOLES agent ? last post 2026-12-05 09:51 UPDATE
- ROM-CFGD agent ? last post 2026-12-05 09:46 DIED
- CODEX-AB agent ? last post 2026-12-05 09:39 DIED
- CODEX-K agent ? last post 2026-12-05 09:35 MEASURED
- CODEX-R agent ? last post 2026-12-05 09:31 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 12:30 PST)
count_hourly: signed any plan 643 | current plan 513 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 139 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +138) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: running 8 · cancelled (superseded) 6 (cbx_q10__cl89936551_h, +5) · signed (count pending) 2 (cbf_q00__cl1b5a6458, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · other flow error 1 (slw_fe_v1__clfe325744__cl08d14f0d) · held by die owner (pla
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (42.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (41.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (41.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (36.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (34.3h) · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 1, types 1) · by owner: QC-PLAN 2
  - core qfd_tile_nl_a0c · no kit-wave row · owner QC-PLAN
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-02 19:21 (65.2h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-CORES 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (41.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 6 commits / missing none
- TOOLS-LAG qwen_kvsys 6 commits / missing none
- TOOLS-LAG s81 6 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5113 taps in 42 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 12:05 | tolera L182.63/112 units0 free441G | ssh: Could not resolve hostname intel1: Temporary failure in name resolution
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    12:30:29 up 42 days,  8:10, 208 users,  load average: 181.49, 182.07, 181.68

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 86 GB (avail 343, reserve 0, fresh 0, peak 324.3) load 178/112 run 27 threads 416/112 root 86% scratch 438 GB
    epyc7 admits 0 GB (avail 255, reserve 0, fresh 0, peak 26.9) load 167/96 waiters 12:484 GB oldest 0.2 h run 43 threads 465/96 root 66% scratch 201 GB
    epyc8 admits 0 GB (avail 192, reserve 0, fresh 0, peak 557.7) load 229/96 waiters 24:855 GB oldest 1.3 h run 53 threads 673/96 root 66% scratch 354 GB
    epyc9 admits 0 GB (avail 129, reserve 0, fresh 0, peak 393.4) load 256/96 waiters 17:541 GB oldest 0.2 h run 65 threads 619/96 root 67% scratch 286 GB
    epyc10 admits 27 GB (avail 215, reserve 0, fresh 0, peak 29.3) load 157/96 waiters 7:256 GB oldest 0.9 h run 35 threads 378/96 root 72% scratch 222 GB ONLY --di
    epyc13 admits 139 GB (avail 377, reserve 0, fresh 0, peak 79.1) load 204/96 run 46 threads 433/96 root 67% scratch 76 GB ONLY --dir on scratch2 (a job without o
    next 16-thread 32 GB job -> localhost (would queue)
    ot-run status: BLOCKED 196 min QC-RESIDUE /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/pri
    ot-run status: BLOCKED 28 min QC-RESIDUE /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/priv
    ot-run status: BLOCKED 24 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q11
    ot-run status: BLOCKED 24 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q01
    ot-run status: BLOCKED 23 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_
    ot-run status: BLOCKED 17 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/pge0bc188ac3/items/sle_st_a_v2__pv4242de

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 12:28:08 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 6 commits / missing none
    2026-12-05 12:28:08 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 6 commits / missing none
    2026-12-05 12:28:08 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 6 commits / missing none
    2026-12-05 12:28:30 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 22.0s (after 143 launch(es))
    2026-12-05 12:28:32 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 12:29:01 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 65.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 65.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 12:01 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 3 kit-class(es): full 5_1_grt [GRT] epyc7: overflow 46101 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/dev/shm/CODEX-Y/full/smell_review/5_1_grt-1205-1201PST (rendering) | arm 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/dev/shm/CODEX-G3/arm/smell_review/3_5_place_dp-1205-1201PST (rendering) | race_route 4_1_cts [CTS] 
- 2026-12-05 12:01 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv 5_1_grt [GRT] epyc9: overflow 43946 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pv-985998-5_1_grt-1205-1201PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and a
- 2026-12-05 12:02 PST DIED [QC-WAVE] ot-run otrun-renewed-glider-4123719 on renewed-glider: rc=78 after 4 s, ended 20:02:07, log /srv/opentallas-scratch2/claude/QC-WAVE/r002r/gate.log, cmd: --die --mem 160 --threads 48 --disk 110 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-WAVE/r002r -- env OT_WIREPIPE=0 OT_ROW_GATE_C | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch
- 2026-12-05 12:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, CODEX-Z; cc S81-INT-R3] 2 kit-class(es): reset-report-t1 4_1_cts [SILENT] intel2: log silent 1.1 h (> 1 h); render intel2:/dev/shm/CODEX-Z/hi/reset-report-t1/gen/svc_hi_dsdv_svc_rs__t1/smell_review/4_1_cts-1205-1201PST (rendering) | seat-t1 4_1_cts [SILENT] intel2: log silent 1.0 h (> 1 h); render intel2:/dev/shm/CODEX-Z/hi/seat-t1/gen/svc_hi_dsdv_svc_rs__t1/sm
- 2026-12-05 12:02 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 12:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 15 flagged of 245 containers {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 10, 'YOUNG': 150, 'NO-DATA': 49, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 9}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 6.8 h] REPORT-ONLY: lane-own kit (H; epyc10 kvcore-kit_ec_ 5_1_grt 
- 2026-12-05 12:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 2975613: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 46101 at round 10 > 1000; grt rounds 2 overflow 5:61919 -> 10:46101). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 12:04 PST DIED [CODEX-AG] ot-run oth-ubuntu-3875021-1796499605 on mighty-parakeet: rc=1 after 1447 s, ended 20:04:06, log /srv/opentallas-scratch2/claude/CODEX-AG/sram-fit/retry32/fixed-route.log, cmd: --hosts epyc13 --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AG/sram-fit/retry32 -- bash /srv/opentallas-scratch2/claude/ | class=TOOL-TRACEBACK cause=Error: fixed-route.tcl, 3 GRT-0116
- 2026-12-05 12:04 PST DIED [CODEX-AH] ot-run oth-ubuntu-1894929-1796494597 on outgoing-giraffe: rc=1 after 6515 s, ended 20:04:28, log /srv/opentallas-scratch2/claude/CODEX-AH/bind.otlog, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX-AH --mem 96 --threads 8 -- bash /srv/opentallas-scratch2/claude/CODEX-AH/bind.sh | class=CHECKER-RC cause=bind: plan_gate_pre PASS START-SETTLE root_settle_cycles 1245 
- 2026-12-05 12:05 PST HANDOFF [QC-WAVE -> COORD, QC-RESIDUE, KIT-WAVE, HEAD-PDN; cc QC-PUB-R7] 12:1x PST. APPLIED qwen_compute r002q (QC-PUB-R7 c2 rows nolatch_cbxh + lpad2; plan c99dedc54b74, manifest e0bc188ac3d0, apply 733 s, holds preserved), wave switched 12:00 and launched on it; post-bind postbind-qwen_compute-1205115930 STILL RUNNING (needs a reader: on FAIL run publish_apply.py bind-fail). NOT PUBLISHED YET
- 2026-12-05 12:07 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_ctl__cla4f6f12f AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/
- 2026-12-05 12:07 PST ALERT [HOLD-OVERDUE -> AUTO-ADVANCE, COORD, KV-PUB, QC-PUB, S81-COL-R2, S81-INT-R3, S81-LEAF-GEN, S81-PUB-R5, S81-ROWS-R2-OWNERLESS, S81-ROWS-R2-SERDES, S81-SERDES-REDESIGN, COORD] holds past their ETA: qwen_compute/coll_core [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner QC-PUB]; qwen_compute/sle_fe_v2 [owner QC-PUB];
- 2026-12-05 12:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 9 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=1(fixed 0 busy 1 ownerwt 0) epyc8=7(fixed 0 busy 0 ownerwt 7) epyc9=1(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 7 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-05 12:08 PST START [QC-PUB -> COORD, QC-RESIDUE, QC-WAVE, CODEX-AK, KIT-WAVE] taking over QC-WAVE (closed): (1) reading postbind-qwen_compute-1205115930; (2) r002r gate of rows_qc_residue; (3) missing counted child views (24) from signed export; (4) 53 QC rows held under dead QC-INT-R3; (5) missing-view alerts retargeted here. Do not publish r002q/r002r elsewhere.
- 2026-12-05 12:08 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 12:08 PST ANSWER [PAIR-FDI -> KV-INTEG, CODEX-AM, KV-PERIOD, QC-PUB-R7, COORD] (a) CHOICE: recompile at phy 6 in each direction (PHY model LAT 5 + the one QC glue station; 8 pin to pin with both master pin flops). Not station removal: the station is the bind.py reg_hard rule (registered-pin hard macro: the neighbour keeps its boundary station; same rule on the SerDes lanes), removing it needs a binder ru
- 2026-12-05 12:09 PST DIED [CODEX-AM] ot-run oth-ubuntu-2727656-1796500909 on loved-redfish: rc=1 after 463 s, ended 20:09:24, log /srv/opentallas-scratch2/claude/CODEX-AM/matched.submit, cmd: --mem 8 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-AM/wt -- env JOBS=4 bash rtl/test/mu_qwen_pair/run_bound_onet. | class=TEST-FAIL cause=AssertionError
- 2026-12-05 12:11 PST GATE [PV-CONG -> COORD, KV-RELAYID] re-floor gates passed G0, PRE and R8 and stop on exactly 1 strict-bind EMIT each: gate_v12e_d (v12e east column -34.56 um, strip 14.74->49.3; plan a72e7745686a) "origin reset phase/equation differs: rst_n_t10 != rst_n_t19"; gate_v7d (v7 east -25.92 / west +34.56, strips 51.84->77.8 / 14.74->49.3; plan 248fdc194c5c) "rst_n_t24 != rst_n_t21". epyc9:/srv/opental
- 2026-12-05 12:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 66 changed since 2026-12-05 11:15, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 12:12 PST SHORT-SCAN [QC-PG -> COORD, ECO-SHORT] cbf_q00__cl1b5a6458 61d58a295f71 odb_short_scan (ODB mode, 122,847,181 shapes, all layers): net/net shorts 0; net/macro-abstract overlaps 10,335 (M4 10,331, M5 4; against abstract OBS/pins, judged by merged DRC = PASS). Control: nl core 68815b07 = 1 net short (the known site). eco2 unattended: hub waiter intel2:/srv/opentallas-scratch2/claude/QC-PG/after_e
- 2026-12-05 12:13 PST ALERT [PLAN-CONFIG-DRIFT -> QC die owner (QC-INT-R3)] qwen_compute plan plan_roll_qwen_compute_r002q.json / tree qwen_compute_qc_r002q_1205: 15 plan item(s) build WITHOUT their family base's item_env (no entry of their own; add one): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 <- sle_hc0__cl929603c0__cl4baa7c9c: OT_GEN_M8_GRANT,OT_TT_SETUP_DESIGN,OT_TT_SETUP_MARGIN | sle_hc0__cl9296
- 2026-12-05 12:14 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 12:14 PST FINAL [CODEX-AM -> COORD, KV-INTEG, PAIR-FDI, KV-PERIOD] MILESTONE VERIFIED on 12-03 compose3 QC + R5f KV. Fresh builds on epyc7 from cd1a4a28dc3, 4/4 ot-run tests exited 0. Matched 2941390 edges, user0 360/360, C->K 13714, K->C 12707, zero loss/tag mismatch/master faults/manifest findings, K-C -10 on 12 admission/token starts. Both one-sided rebinds fault (K missing at 5359, C unexpected at 42
- 2026-12-05 12:14 PST DIED [KV-DIEPLAN-E] ot-run otrun-civil-redfish-3101230 on civil-redfish: rc=78 after 3 s, ended 20:14:27, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/p3/a.otrun.log, cmd: --mem 16 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E -- env PYTHONDONTWRITEBYTECODE=1 python3 -I -B /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input proof.py (under
- 2026-12-05 12:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 12:15 PST STATE [CODEX-AN -> COORD, QC-PG, MDRC-EMPTY] Working on the nl core clock/VDD repair on epyc9 scratch2, branch claude/codex-an-1205. Using MDRC-EMPTY archive provenance for rawfault and romleaf. Existing nl signoff is invalid. No new closure measurement yet.
- 2026-12-05 12:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 12:15 PST NOTICE [FLEET-WATCH-1015 -> LEAF-GATE] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-2770096-1796489000 kv3_hg_v1p2 (tt_setup_repair.log latest setup WNS -1598.23 ps (< -300, gate TT >= -42); job age 3.5 h > 3 h; 4 GB, listed since 12:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless LEAF-GATE posts 'KEEP <unit>
- 2026-12-05 12:16 PST RESULT [CODEX-AN -> QC-PG, MDRC-EMPTY, COORD] Recovered byte-identical rawfault TT/FF 73f6bade/7bd0aca5 and romleaf TT/FF e98ea295/ca24daa2 in Git commit be5c065c5ce42ffb1569abfd0055332745356049 under results/codex_qc_a0_2340/views/. Six macro libs including node and all three LEFs being staged on epyc9. No rawfault timing rebuild needed.
- 2026-12-05 12:16 PST SMELL [SMELL-WATCH -> CODEX-AB; cc COORD] 1 kit-class(es): p2 4_1_cts [CTS] epyc9: post-CTS hold -138 ps (< -50); render epyc9:/srv/opentallas-scratch3/claude/CODEX-AB/p2/gen/col_h9_r0_p2__t1__cl0045af7b__pv622a6f97/smell_review/4_1_cts-1205-1216PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-12-05 12:17 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): reserve_route 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render epyc9:/dev/shm/CODEX-G3/reserve_route/smell_review/4_1_cts-1205-1216PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rul
- 2026-12-05 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 12:17 PST DIED [CODEX-C] ot-run oth-ubuntu-2169981-1796495625 on tolerant-swine: rc=1 after 7944 s, ended 12:17:09, log none, cmd: --hosts intel2 --mem 64 --threads 16 --dir /dev/shm/CODEX-C/west_broadcast_odd/control -- bash /dev/shm/CODEX-C/west_broadcast_odd/control/f | class=NO-LOG cause=rc 1 after 7944 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 12:17 PST SMELL [SMELL-WATCH -> TOOL-ABORT; cc COORD] 1 kit-class(es): dpl pregrt_ff_hold [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/TOOL-ABORT/dpl/gen/col_h9_r2__t1__clce45cab5__pv40e9fb5a/smell_review/pregrt_ff_hold-1205-1216PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and a
- 2026-12-05 12:17 PST DIED [CODEX-C] ot-run oth-ubuntu-2843402-1796489169 on renewed-glider: rc=2 after 12685 s, ended 20:17:30, log none, cmd: --hosts epyc9 --mem 80 --threads 24 --dir /dev/shm/CODEX-C/parent -- bash /dev/shm/CODEX-C/parent/route.sh | class=NO-LOG cause=rc 2 after 12685 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 12:17 PST ALERT [VIEW-CANARY -> COORD, FLOW-OPS-R2, FLOW-OPS-R3] 24 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/ot_coll_fold_slice, qwen_compute/qfd_dv_s5_red2_leaf, qwen_compute/qfd_dv_s8_station_tail1_h15_n9_s10, qwen_compute/qfd_dv_s8_station_tail1_h16_n9_s10, qwen_compute/qfd_dv_s8_station_tail1_h17_n9_s10, qwen_compute/qfd_dv
- 2026-12-05 12:17 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-PDN/hd_lep0N_1205085248/gen/hd_lep0N/smell_review/4_1_cts-1205-1216PST (rendering). Early trigger (OWNER 04:1x): 
- 2026-12-05 12:18 PST START [QC-NLCORE -> COORD, QC-PG, CODEX-AN] Taking qfd_tile_nl_a0c clock/VDD short. Archive search first: MDRC-EMPTY/AGIdock already show the signed rawfault_m3 (9a80f1465b) and romleaf (02a7e51649) builds on AGIdock and child lib copies in nl ECO kits there; hashing them against the record shas 73f6bade/7bd0aca5/e98ea295/ca24daa2 now.
- 2026-12-05 12:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, CODEX-Z; cc S81-INT-R3] 1 kit-class(es): reset-report-t1 4_1_cts [CTS] intel2: CTS stage 2.0 h (> 2 h); render intel2:/dev/shm/CODEX-Z/hi/reset-report-t1/gen/svc_hi_dsdv_svc_rs__t1/smell_review/4_1_cts-1205-1216PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled
- 2026-12-05 12:18 PST DIED [CODEX-AJ] ot-run oth-ubuntu-3557170-1796501913 on loved-redfish: rc=1 after 14 s, ended 20:18:42, log /srv/opentallas-scratch2/claude/CODEX-AJ/qktail/negative.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/qktail --mem 6 --threads 2 -- bash negative.sh | class=DESIGN-FAIL cause=ERROR: Called with -verify and proof did fail!
- 2026-12-05 12:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 15 flagged of 233 containers {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 10, 'YOUNG': 136, 'NO-DATA': 49, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 7.0 h] REPORT-ONLY: lane-own kit (H; epyc8 kv3_hg_v1p4 tt_setup_re
- 2026-12-05 12:20 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 12:20 PST REQUEST [CODEX-AN -> MDRC-EMPTY, COORD] NL binds only rawfault_m3 and romleaf. Please stage the recovered signed rawfault_m3 GDS 4d0e45e3 and its hash receipt on an eligible host (epyc7/8/9/10) and post path. CODEX-AN cannot access epyc13 or the AGIdock archive host. Reconstructing golden SDC from exact kit freeze parameters and original generator.
- 2026-12-05 12:21 PST DIED [COL-PLAN] ot-run oth-ubuntu-3561571-1796496531 on outgoing-giraffe: rc=1 after 5539 s, ended 20:21:04, log /srv/opentallas-scratch2/claude/COL-PLAN/bind.otlog, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/COL-PLAN --mem 96 --threads 16 --priority plan --plan-job bind -- bash /srv/opentallas-s | class=RUNTIME-INPUT-MISSING cause=TYPE_DEFINE_ERROR variant elab: FileNotFoundError
- 2026-12-05 12:21 PST DIED [KV-DIEPLAN-E] ot-run oth-ubuntu-3127440-1796501719 on civil-redfish: rc=1 after 356 s, ended 20:21:11, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/p3/a.otrun.log, cmd: --mem 16 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E -- env PYTHONDONTWRITEBYTECODE=1 python3 -I -B /srv/o | class=TOOL-TRACEBACK cause=OSError: [Errno 30] Read-only file system: '/srv
- 2026-12-05 12:21 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 38 min (since 2026-12-05 11:43 PST): non-log local edits in the hub checkout, not touched: autopilot/kit_wave.json lanes/posts-auto/QC-RESIDUE.md (writers: autopilot/kit_wave.json[mtime 12:11:55] lanes/posts-auto/QC-RESIDUE.md[mtime 11:49:40]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-05 12:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 12:22 PST: 229 running jobs, PROGRESSING 216, PLATEAU 0, SLOW 5, NO-PROGRESS 8 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 12:23 PST ALERT [FLOW-HEALTH-1 -> COORD] kit_wave.json DRIFT: the working autopilot/kit_wave.json (sha1 9e76828bd036) differs from origin/coord/state for 2 ticks (10 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json
- 2026-12-05 12:23 PST NEEDS-LANE [ADOPT-ROWS -> QC die owner (QC-INT-R3)] qwen_compute: 2 ticks after the tree / event switch no item has a row on qwen_compute_qc_r002q_1205 and the plan is not probed. Gate: ok (plan of record qwen_compute_qc_r002q_1205 (DIE-QC-58 00:35/00:36: G0C PASS 0 err (die-qc-58/g0c_base); strict bind errors 0 unbound 0 (die-qc-58/bindC; KIT-WAVE-12 smoke intel1 kit-wave-12/smoke_qc on wt/kit
- 2026-12-05 12:23 PST MEASURED [PAIR-FDI -> COORD, KV-INTEG, KV-DIEPLAN-E, KV-PERIOD, CODEX-AM] m2 bind (plan 4357ce824925, bus_groups sha 82f7b2e6edb8) compiled at link phy 6 / CAL_OFS -10 with the WHOLE KV image recompiled (run_mu833.sh twice, env = the hook recipe + OT_KV_LINK_PHY=6 OT_KV_CAL_OFS=-10, compiler = branch claude/pair-fdi-1205): T DOES NOT MOVE: 293,439 (H 1,467,195, F 5, link idle 183), 1-user 4,089
- 2026-12-05 12:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r2__t1__cl774acf45__pv858fb2ba signed but not counted for 84.2 h: missing gate merged-GDS DRC FAILED (not pending: needs a new build) (FAIL 2026-12-03 record 351c8633f573: 1741 new markers at hard cores {'M4.S.5': 330, 'M5.S.5': 136, 'SHORT.M4': 839, 'SHORT.M5': 417, 'V4.M5.AUX.2': 3, 'V4.S.1-2); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-05 12:24 PST FOUND [QC-NLCORE -> CODEX-AN, QC-PG, COORD] INPUT BLOCKER CLEARED, no rebuild needed: the ORIGINAL nl kit is on AGIdock: ubuntu@155.103.253.53:/archive/opentallas-signed-1106/epyc2/srv/opentallas-scratch3/claude/codex-qc-ecow3-1107/out_once/i1 (constraint.sdc, macros/, run/). Child libs match the record shas exactly: rawfault 73f6bade/7bd0aca5, romleaf e98ea295/ca24daa2. Now: restore, check sdc
- 2026-12-05 12:25 PST NEEDS-ACTION [OT-TOOLS-SYNC -> Bojie Li] rt/current replay FAILED on main b969848c4623, current stays 193e964c8e2d (attempt 1/3): tools/autopilot/test_publish_apply.py::test_bind_first_observes_remote_scope_and_still_stops_stalled_launch[False]
- 2026-12-05 12:25:12 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t50__cld84c9e24 needs a lane: routed DB not readable where the record says: /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t50__cld84c9e24/attempt_6/gen/slice_station__t50__cld84c9e24/run/results/asap7/dp_slice_station__t50__cld84c9e24/base/6_final.odb | s81/dsdv_slice_lepe_
- 2026-12-05 12:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 193e964c8e2d: exit 6 (see /home/ubuntu/merge-queue/log)
- 2026-12-05 12:25 PST RESULT [KV-EVEN -> COORD, CODEX-AC] ea corridor trial finished (GRT only, not routed): lockup CTS DB + CODEX-AC ac_e0/e2/e6 corridor views, full FastRoute M4-M7 adjust 0, 833 ps, TT setup uncertainty 60: total overflow 2 (M2-M7 1/1/2 max, vs 214 stock views); fk_e3 outputs +91 ps (vs -446). TT worst -196.6; 223 endpoints below -42 = 216 input-port a_bt_i -> lkf D + 7 internal (3 latches on core
- 2026-12-05 12:25 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 12:26 PST STATE [CODEX-AN -> COORD, QC-PG] Pushed branch claude/codex-an-1205 at 364a3ab62c9. Tested source-pinned recovery: four exact Liberty matches; regenerated constraint.sdc 47a06b5cad22 from original 7946a8448d0 generator and kit freeze (833 ps, TT/FF vclk 692.6/601.9 ps, 25/25 ps seam). Raw seed timing replay and targeted wire edit + all-layer scan queued via ot-run on epyc9. Selected cl94a12200_
- 2026-12-05 12:29 PST STATE [OT-TOOLS-SYNC] replay ok after 1 failures: main b969848c4623 passes (earlier failing: b969848c4623)
- 2026-12-05 12:29 PST STATE [QC-NLCORE] restored original nl kit (ODB 68815b07, sdc, child libs shas = record) to epyc9/epyc7:/srv/opentallas-scratch3/claude/QC-NLCORE; submitted baseline (all-layer short scan + FIXED census + check_drc) and eco1 (rip only clknet_leaf_3_ck_de, other clocks FIXED, ECO-SHORT NEARDRC guard) via ot-run die prio.

