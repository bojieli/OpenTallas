# COORD snapshot 2026-12-05 06:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f48559728acc
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- qwen_compute agent ? last post 2026-12-05 06:15 KIT-WAVE
- TABLE-AUTO agent ? last post 2026-12-05 06:12 STATE
- QC-PUB-R6 agent ? last post 2026-12-05 06:10 PG-CENSUS
- MDRC-ABSTRACT agent ? last post 2026-12-05 06:09 DIED
- s81 agent ? last post 2026-12-05 06:07 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-05 06:04 SMELL
- KV-DIEPLAN-A agent ? last post 2026-12-05 06:03 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-05 06:02 CANCELLED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 06:00 STATE
- AUTO-CLEAN agent ? last post 2026-12-05 06:00 ALERT
- RT-RELEASE agent ? last post 2026-12-05 05:46 ALERT
- PLATEAU-ACT agent ? last post 2026-12-05 05:31 PLATEAU-ACT
- S81-COL-REP agent ? last post 2026-12-05 05:27 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-05 05:24 ALERT
- NOPROG-FIX-1115 agent ? last post 2026-12-05 05:22 STATE
- SVC-RETIME agent ? last post 2026-12-05 05:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 05:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-05 05:17 ALERT
- LEAF-FTSTRIP agent ? last post 2026-12-05 05:14 DIED
- KV-PC-HUB agent ? last post 2026-12-05 05:12 DIED
- KIT-WAVE agent ? last post 2026-12-05 05:11 WAIT-STATE
- MERGE-QUEUE agent ? last post 2026-12-05 05:07 DRIFT
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 04:58 NEEDS-LANE
- KV-HG-TILE-w agent ? last post 2026-12-05 04:54 DIED
- HOST-ARCHIVE agent ? last post 2026-12-05 04:50 REVIEW-REQUEST
- NEARMISS agent ? last post 2026-12-05 04:48 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-05 04:40 STATE
- qwen_kvsys agent ? last post 2026-12-05 04:32 KIT-WAVE
- FLEET-OPS-R agent ? last post 2026-12-05 04:27 ALERT
- UNCLASSIFIED agent ? last post 2026-12-05 04:20 NEEDS-LANE
- CLK-REBAL agent ? last post 2026-12-05 04:19 DIED
- PRECHECK-1119 agent ? last post 2026-12-05 04:11 PLACE-PRECHECK
- KV-PVSTRIP agent ? last post 2026-12-05 04:10 GATE7
- REPEAT-STOP agent ? last post 2026-12-05 04:10 NEEDS-ACTION
- RT-QUAL-R3 agent ? last post 2026-12-05 03:56 REVIEW-REQUEST
- LEAF-REFLOOR agent ? last post 2026-12-05 03:44 DIED
- KV-SRC-fix agent ? last post 2026-12-05 03:33 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 03:25 NEEDS-ACTION
- LATCH-FLOP agent ? last post 2026-12-05 03:20 DIED
- S81-LEAF-REP agent ? last post 2026-12-05 03:20 RESTAGE
- SERDES-REP agent ? last post 2026-12-05 03:19 DIED
- QC-PUB-R7 agent ? last post 2026-12-05 03:15 ADOPT-BIND

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 06:15 PST)
count_hourly: signed any plan 647 | current plan 517 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 134 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +133) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 12 · plan seat miss at gen (SEAT-MISS) 2 (slw_su_c__cl19bb38ef, +1) · other flow error 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · held by die owner (plan event pending) 1 (coll_core) · placed, route held 1 (sle_ct
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 5 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (35.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (35.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (30h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (28.1h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (35.3h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2 commits / missing none
- TOOLS-LAG qwen_kvsys 2 commits / missing none
- TOOLS-LAG s81 2 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4537 taps in 39 types, 46 over 1650 sinks; insertion max 461 ps (p50 265, p90 285), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2500 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 258, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13110 taps in 157 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 06:05 | tolera L25.51/112 units0 free96G | ssh: Could not resolve hostname intel1: Temporary failure in name resolution
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  371G   74G  84% /
    06:15:19 up 42 days,  1:55, 196 users,  load average: 28.51, 29.97, 31.50

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 92 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_D
    epyc7 admits 227 GB (avail 647, reserve 0, fresh 0, peak 7) load 125/96 run 32 threads 300/96 root 62% scratch 378 GB
    epyc8 admits 309 GB (avail 473, reserve 0, fresh 0, peak 27.8) load 76/96 run 33 threads 328/96 root 65% scratch 368 GB
    epyc9 admits 398 GB (avail 622, reserve 0, fresh 0, peak 45.7) load 49/96 run 27 threads 302/96 root 62% scratch 436 GB
    epyc10 admits 491 GB (avail 655, reserve 0, fresh 0, peak 21.3) load 44/96 run 15 threads 128/96 root 70% scratch 371 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 540 GB (avail 705, reserve 0, fresh 0, peak 132.3) load 61/96 run 17 threads 130/96 root 65% scratch 222 GB
    next 16-thread 32 GB job -> epyc9
    with --dir on scratch2 -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 06:12:35 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_c__cl92142dac: changed env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-05 06:12:36 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_c__cl19bb38ef: changed env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-05 06:14:43 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 823 (every 3, rt tools:fa1419): last measurement reused
    2026-12-05 06:14:59 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 16.1s (after 363 launch(es))
    2026-12-05 06:15:00 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 06:15:15 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 58.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 58.9 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 05:18 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-3495993-1796476682 on loved-redfish: rc=2 after 13 s, ended 13:18:10 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200/mdrc.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=SETUP cause={"verdict": "ERROR", "problems": ["m
- 2026-12-05 05:18 PST DIED [SVC-RETIME] ot-run oth-ubuntu-110659-1796469861 on loved-redfish: rc=1 after 6834 s, ended 13:18:13, log /srv/opentallas-scratch2/claude/SVC-RETIME/selrt_run.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SVC-RETIME/wt2 -- bash -c cd /srv/opentallas-scratch2/claude/SVC-R | class=DESIGN-FAIL cause=SELRT_PROG_VERDICT FAIL (m mismatches=0, ml MISSED, mq M
- 2026-12-05 05:18 PST SMELL [SMELL-WATCH -> LATCH-FLOP; cc COORD] 1 kit-class(es): swapB 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/LATCH-FLOP/cts/swapB/smell_review/4_1_cts-1205-0518PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignabl
- 2026-12-05 05:19 PST SMELL [SMELL-WATCH -> S81-COL-REP; cc COORD] 1 kit-class(es): arm200 5_2_route [DRT] epyc8: fell < 70 % from iteration 3 to 6: 303 -> 237; render epyc8:/srv/opentallas-scratch2/claude/S81-COL-REP/arm200/ot_s81_bfwing__t1/smell_review/5_2_route-1205-0518PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT c
- 2026-12-05 05:19 PST SMELL [SMELL-WATCH -> S81-LEAF-REP; cc COORD] 1 kit-class(es): t75_b 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); post-CTS hold -82 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_b/gen/ot_s81sl_leaf__t75/smell_review/4_1_cts-1205-0518PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runnin
- 2026-12-05 05:19 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): cbn_q01__cldd6ea846 5_2_route [SILENT] intel2: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 92 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-05 05:20 PST RENDER [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 checkpoint render(s) started: sle_su_l1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_l1__cl5ea486db/attempt_5/gen/sle_su_l1__cl5ea486db/vis_review/place-gp-1205-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overfl
- 2026-12-05 05:21 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 05:21 PST DIED [KV-DIEPLAN-A] ot-run oth-ubuntu-3302205-1796476909 on civil-redfish: rc=1 after 93 s, ended 13:21:53, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-A/run.out, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN/rtdev -- bash -c bash /srv/opentallas-scr | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/claude/
- 2026-12-05 05:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 05:22 PST: 142 running jobs, PROGRESSING 119, PLATEAU 7, SLOW 14, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 05:22 PST DIED [KV-DIEPLAN-A] ot-run oth-ubuntu-3325721-1796476976 on civil-redfish: rc=1 after 92 s, ended 13:22:58, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-A/run.out, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN/rtdev -- bash -c bash /srv/opentallas-scr | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/claude/
- 2026-12-05 05:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5d91c6065e81: RuntimeError: /srv/opentallas-scratch2/claude/rt: 95 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-05 05:25 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt
- 2026-12-05 05:25 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h9_r1__t1__cl49d7a23e__pv58f6356d queue job 4ba52eaa3776 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pv58f6356d@3 relaunches); serdes__t3 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job 784e908ad196
- 2026-12-05 05:26 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 05:26 PST DIED [S81-COL-REP] ot-run oth-ubuntu-828003-1796477203 on outgoing-giraffe: rc=12 after 4 s, ended 13:26:45, log /srv/opentallas-scratch2/claude/S81-COL-REP/noobs/route.otrun.log, cmd: --hosts epyc8 --mem 32 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-REP/noobs -- bash run_kit.sh ot_s81_bfwing__t1 route 32 16 | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route would rebuild f
- 2026-12-05 05:27 PST DIED [S81-COL-REP] ot-run oth-ubuntu-841897-1796477236 on outgoing-giraffe: rc=12 after 5 s, ended 13:27:18, log /srv/opentallas-scratch2/claude/S81-COL-REP/noobs/route.otrun.log, cmd: --hosts epyc8 --mem 32 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-COL-REP/noobs -- bash run_kit.sh ot_s81_bfwing__t1 route 32 16 | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route would rebuild f
- 2026-12-05 05:28 PST DIED [KV-DIEPLAN-A] ot-run oth-ubuntu-3380539-1796477172 on civil-redfish: rc=1 after 240 s, ended 13:28:42, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-A/run.out, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN/rtdev -- bash -c OT_ROW_GATE_CACHE=0 bash | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/claude
- 2026-12-05 05:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 05:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 05:30 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc7 oth-ubuntu-2320139-1796349079 col_h9_r1__t1 5_2_route 35.2 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4699 violations at iteration 29, fell 3.8 % (< 5 %) over the la
- 2026-12-05 05:30 PST SMELL [SMELL-WATCH -> LEAF-REFLOOR; cc COORD] 1 kit-class(es): c120 3_3_place_gp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/c120/gen/ot_s81sl_leaf__t75/smell_review/3_3_place_gp-1205-0530PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT canc
- 2026-12-05 05:31 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): col_h9_r1__t1 epyc8 oth-ubuntu-3710768-1796148683: DRT flat but low (5 violations, best fell 0.0 % (< 5 %) over the last 10 iterations (16.3 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm Q
- 2026-12-05 05:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 145 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 68, 'NO-DATA': 17, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 19}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UNS
- 2026-12-05 05:32 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 05:33 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt
- 2026-12-05 05:35 PST DIED [KV-DIEPLAN-A] ot-run oth-ubuntu-3477275-1796477546 on civil-redfish: rc=1 after 246 s, ended 13:35:02, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-A/run.out, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN/rtdev -- bash -c OT_ROW_GATE_CACHE=0 bash | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/claude
- 2026-12-05 05:37 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 05:43 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 05:43 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt_
- 2026-12-05 05:44 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2785603-1796474860 on loved-redfish: rc=2 after 3428 s, ended 13:44:45 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500/mdrc.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=TOOL-TRACEBACK cause=no cause line
- 2026-12-05 05:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 05:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 05:46 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-2273707-1796360661 col_h9_r1__t1 5_2_route 32.4 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5373 violations at iteration 23, fell 4.9 % (< 5 %) over the la
- 2026-12-05 05:46 PST ALERT [RT-RELEASE -> FLEET-OPS-R; cc COORD] qualification of rt f48559728acc could not run 3 times (INFRA, not a commit's fault: candidate copy to epyc2,epyc7,epyc10,epyc13 failed); rt/current stays 5d91c6065e81. RT/f48559728acc.qual.json; `ot-tools-sync requalify f48559728acc` after the fix.
- 2026-12-05 05:46 PST SMELL [SMELL-WATCH -> S81-LEAF-REP; cc COORD] 1 kit-class(es): t75_d 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_d/gen/ot_s81sl_leaf__t75/smell_review/4_1_cts-1205-0546PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless
- 2026-12-05 05:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): slw_fe_v1__clfe325744__cl08d14f0d 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_fe_v1__clfe325744__cl08d14f0d/attempt_3/gen/slw_fe_v1__clfe325744__cl08d14f0d/smell_review/4_1_c
- 2026-12-05 05:46 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-4044786-1796478373 on loved-redfish: rc=2 after 38 s, ended 13:46:47 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500/verdict2.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500 -- env OT_MDRC_CORE_ODB_MAP=/srv/opentallas- | class=TOOL-TRACEBACK cause=no cause line
- 2026-12-05 05:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 141 containers {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 68, 'NO-DATA': 16, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UN
- 2026-12-05 05:48 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 05:51 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p2__t1__cl0045af7b__pva2793873 route FAIL INFRA (infra-stopped: exit 137, no OOM line in the run logs: stopped from outside) job 718c4c25bb7c
- 2026-12-05 05:59 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 05:59 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt
- 2026-12-05 05:59 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p5__t1__pv8995e794 queue job bb078f0e3acb CANCELLED -> row CANCELLED (retry col_h9_r0_p5__t1__pv8995e794@3 relaunches)
- 2026-12-05 06:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 06:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 06:02 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc7 oth-ubuntu-2320139-1796349079 col_h9_r1__t1 5_2_route 35.7 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4699 violations at iteration 29, fell 3.8 % (< 5 %) over the la
- 2026-12-05 06:02 PST SMELL [SMELL-WATCH -> S81-LEAF-REP; cc COORD] 2 kit-class(es): t75_c2 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_c2/gen/ot_s81sl_leaf__t75/smell_review/4_1_cts-1205-0602PST (rendering) | t75_f2 4_1_cts [CTS] epyc9: CTS stage 2.3 h (> 2 h); post-CTS setup -126 ps (< -100); post-CTS hold -77 ps (< -50); render epyc9:/srv/opent
- 2026-12-05 06:03 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-CTL-SHIFT/hd_lep0N_v4a0/gen/hd_lep0N/smell_review/4_1_cts-1205-0602PST (rendering). Early trigger (OWNER 04:1x)
- 2026-12-05 06:03 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 kit-class(es): sle_su_l1__cl5ea486db 5_1_grt [GRT] epyc13: overflow 3437 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_l1__cl5ea486db/attempt_5/gen/sle_su_l1__cl5ea486db/smell_review/5_1_grt-1205-0602PST (re
- 2026-12-05 06:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): sle_fw_v2__cl69f5e854 4_1_cts [CTS] epyc13: CTS stage 2.0 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_fw_v2__cl69f5e854/attempt_5/gen/sle_fw_v2__cl69f5e854/smell_review/4_1_cts-1205-0602PST (rendering). Early t
- 2026-12-05 06:03 PST DIED [KV-DIEPLAN-A] ot-run oth-ubuntu-3552890-1796477891 on civil-redfish: rc=1 after 1629 s, ended 14:03:50, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-A/run.out, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN/rtdev -- bash -c OT_ROW_GATE_CACHE=0 bash | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/claud
- 2026-12-05 06:04 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 3 kit-class(es): col_h10_r0_p4__t1__pvcc166a6d pregrt_ff_hold [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h10_r0_p4__t1__pvcc166a6d-2475-pregrt_ff_hold-1205-0602PST (rendering) | col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c pregrt_ff_hold [SILENT] epyc9: 
- 2026-12-05 06:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 140 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 1, 'GRT-LABEL': 4, 'YOUNG': 70, 'NO-DATA': 15, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UN
- 2026-12-05 06:04 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:07 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pvc382fb14 queue job c6923f5e19fb CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pvc382fb14@2 relaunches)
- 2026-12-05 06:09 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-3611574-1796477039 on loved-redfish: rc=2 after 2718 s, ended 14:09:11 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200/mdrc2.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=TOOL-TRACEBACK cause=no cause line
- 2026-12-05 06:10 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 61 changed since 2026-12-05 05:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 06:15 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt_

