# COORD snapshot 2026-12-05 07:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5dd7a9813210
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- OT-TOOLS-SYNC agent ? last post 2026-12-05 07:27 ALERT
- QC-PUB-R6 agent ? last post 2026-12-05 07:26 PG-CENSUS
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 07:25 NEEDS-ACTION
- KV-DIEPLAN-C agent ? last post 2026-12-05 07:24 DIED
- qwen_compute agent ? last post 2026-12-05 07:22 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-05 07:22 STATE
- SMELL-WATCH agent ? last post 2026-12-05 07:19 SMELL
- HOST-ARCHIVE agent ? last post 2026-12-05 07:18 REVIEW-REQUEST
- FLEET-WATCH-1015 agent ? last post 2026-12-05 07:17 CANCELLED
- CBC-RULES-1119 agent ? last post 2026-12-05 07:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-05 07:17 ALERT
- CLK-REBAL agent ? last post 2026-12-05 07:16 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 07:15 STATE
- AUTO-CLEAN agent ? last post 2026-12-05 07:15 ALERT
- s81 agent ? last post 2026-12-05 07:14 KIT-WAVE
- TABLE-AUTO agent ? last post 2026-12-05 07:12 STATE
- qwen_kvsys agent ? last post 2026-12-05 06:58 KIT-WAVE
- MDRC-ABSTRACT agent ? last post 2026-12-05 06:56 DIED
- KV-DIEPLAN-B agent ? last post 2026-12-05 06:56 DIED
- KIT-WAVE agent ? last post 2026-12-05 06:46 WAIT-STATE
- FLOW-HEALTH-1 agent ? last post 2026-12-05 06:46 STATE
- PLATEAU-ACT agent ? last post 2026-12-05 06:32 PLATEAU-ACT
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 06:18 HANDOVER
- KV-DIEPLAN-A agent ? last post 2026-12-05 06:03 DIED
- RT-RELEASE agent ? last post 2026-12-05 05:46 ALERT
- S81-COL-REP agent ? last post 2026-12-05 05:27 DIED
- SVC-RETIME agent ? last post 2026-12-05 05:18 DIED
- LEAF-FTSTRIP agent ? last post 2026-12-05 05:14 DIED
- KV-PC-HUB agent ? last post 2026-12-05 05:12 DIED
- MERGE-QUEUE agent ? last post 2026-12-05 05:07 DRIFT
- KV-HG-TILE-w agent ? last post 2026-12-05 04:54 DIED
- NEARMISS agent ? last post 2026-12-05 04:48 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 07:30 PST)
count_hourly: signed any plan 647 | current plan 517 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 136 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +135) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 10 · plan seat miss at gen (SEAT-MISS) 2 (slw_su_c__cl19bb38ef, +1) · other flow error 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (cbf_q00__cl1b5a6458) · hold after CTS 1 (cbx_q10__cl89936
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 6 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (37.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (36.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (36.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (31.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (29.3h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (36.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2 commits / missing none
- TOOLS-LAG qwen_kvsys 2 commits / missing none
- TOOLS-LAG s81 2 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4937 taps in 42 types, 51 over 1650 sinks; insertion max 461 ps (p50 265, p90 285), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2500 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 258, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 07:05 | tolera L22.70/112 units0 free91G | ssh: Could not resolve hostname intel1: Temporary failure in name resolution
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  371G   74G  84% /
    07:30:19 up 42 days,  3:10, 191 users,  load average: 19.62, 20.29, 23.06

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 99 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_D
    epyc7 admits 263 GB (avail 704, reserve 0, fresh 0, peak 7.9) load 67/96 run 27 threads 264/96 root 62% scratch 347 GB
    epyc8 admits 345 GB (avail 520, reserve 0, fresh 0, peak 28.1) load 56/96 run 28 threads 300/96 root 65% scratch 307 GB
    epyc9 admits 317 GB (avail 578, reserve 0, fresh 0, peak 47) load 110/96 run 31 threads 370/96 root 62% scratch 399 GB
    epyc10 admits 578 GB (avail 714, reserve 0, fresh 0, peak 137.9) load 38/96 run 12 threads 112/96 root 70% scratch 347 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 538 GB (avail 760, reserve 0, fresh 0, peak 0) load 55/96 run 15 threads 122/96 root 65% scratch 205 GB
    next 16-thread 32 GB job -> epyc13
    with --dir on scratch2 -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 07:29:43 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 30.8s (after 366 launch(es))
    2026-12-05 07:29:44 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 65 hold(s), 0 without owner/eta (HOLD-NO-TERM), 9 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 12
    2026-12-05 07:29:44 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 2 hold(s), 0 without owner/eta (HOLD-NO-TERM), 2 overdue: kv3_hub_C [owner KV-PUB] eta 12-01 23:00; kv3_hub_Wo [owner KV-PUB] eta 12-0
    2026-12-05 07:29:44 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 98 hold(s), 0 without owner/eta (HOLD-NO-TERM), 96 overdue: ot_s81sl_leaf__t40__clf8bbdae1 [owner S81-LEAF-GEN] eta 12-04 12:00; ot_s81sl_lea
    2026-12-05 07:29:44 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 07:29:59 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 60.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 60.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 06:32 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): col_h9_r0_p5__t1 epyc8 oth-ubuntu-1851300-1796349185: DRT DEAD (1872 violations, best fell -35.6 % (< 5 %) over the last 10 iterations (3.7 h)), job 36.3 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentall
- 2026-12-05 06:30 PST NOTICE [NOPROG-WATCHDOG -> S81-SERDES] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/0b299b0993/private/S81-SERDES/serdes__t4_1201122442/gen/serdes__t4 (intel2 oth-ubuntu-2015760-1796171704 5_1_grt, job 85.9 h): no new non-iteration log line for 70.0 h; last meaningful line 70.0 h ago (282/1371 lines). Not cancelled (lane-own kit, COORD 11-22)
- 2026-12-05 06:34 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-4073403-1796478444 on loved-redfish: rc=1 after 2841 s, ended 14:34:40 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500/mdrc3.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500 -- env OT_MDRC_CORE_ODB_MAP=/srv/opentallas- | class=VERDICT-FAIL cause={"verdict": "FAIL", "probl
- 2026-12-05 06:35 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches nothing: hub disk low: /srv/opentallas-scratch2 56 GB free < 64 GB (a hub ENOSPC killed 28 units on 11-15; running units untouched; free the hub disk, the next tick resumes)
- 2026-12-05 06:37 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:40 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbx_q10__cl89936551_h route FAIL TIMING (post-cts-hold: FAIL_POSTCTS FAIL_POSTCTS SETUP_TRIAGE pre-route setup estimate below the stop (PLAN-TRIAGE, not routed): OT_POSTCTS_GATE TT (global_routing) pin) job 865290f2d5a1
- 2026-12-05 06:42 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 06:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 06:46 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): intel2 oth-ubuntu-2145750-1796373574 kv3_hg_v1__r88f4bfb40 (tt_setup_repair_grt.log latest setup WNS -498.31 ps (< -300, gate TT >= -42); job age 30.1 h > 3 h; NOTICE to KV-ALLFIX ; he job's scope; per-host '0 scope(s)' lines above mean no
- 2026-12-05 06:46 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches resume: hub disk above the floor again
- 2026-12-05 06:46 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v3e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v3e; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-re
- 2026-12-05 06:46 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-1833340-1796349169 col_h9_r1__t1 5_2_route 36.0 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5489 violations at iteration 23, fell 3.2 % (< 5 %) over the la
- 2026-12-05 06:46 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-120
- 2026-12-05 06:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): slw_su_l1__cla2a78701 5_2_route [DRT] epyc13: iteration-3 violations 3839 (> 1500); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_su_l1__cla2a78701/attempt_4/gen/slw_su_l1__cla2a78701/smell_review/5_2_route-1205-0646PST (re
- 2026-12-05 06:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 2 kit-class(es): col_h9_r0_p5__t1__pvc93af856 pregrt_ff_hold [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r0_p5__t1__pvc93af856-35784-pregrt_ff_hold-1205-0646PST (rendering) | col_h9_r0_p5__t1__pvee6f8140 pregrt_ff_hold [SILENT] epyc8: log silent 1.
- 2026-12-05 06:47 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-INT-R3; cc COORD] 2 kit(s), report-only: cbf_q01_s2 epyc10 oth-ubuntu-3457642-1796445439: DRT plateau at 4 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate | slw_fe_v2 epyc10 oth-ubuntu-2470250-1796427112: DRT plateau at 2 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-05 06:48 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:50 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt
- 2026-12-05 06:50 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 4 event(s): kv3_pv_v3e PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 1 (landing_contract.json: clock fclk_in_i_slg_E_N_rsp conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this t
- 2026-12-05 06:53 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:55 PST DIED [KV-DIEPLAN-C] ot-run oth-ubuntu-418494-1796482525 on civil-redfish: rc=1 after 91 s, ended 14:55:27, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-C/otrun_c1.log, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-C/rtdev -- bash -c KV_RT=/srv/opentallas- | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/cla
- 2026-12-05 06:56 PST DIED [KV-DIEPLAN-B] ot-run oth-ubuntu-433175-1796482573 on civil-redfish: rc=1 after 22 s, ended 14:56:14, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-B/ot_run_b1.log, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN/rtdev -- bash -c OT_ROW_GATE_CACHE=0 KV_R | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/cl
- 2026-12-05 06:56 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-290680-1796479781 on loved-redfish: rc=1 after 2825 s, ended 14:56:41 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200/mdrc3.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200 -- env OT_MDRC_CORE_ODB_MAP=/srv/opentallas- | class=VERDICT-FAIL cause={"verdict": "FAIL", "proble
- 2026-12-05 06:58 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_hg_v1__r88f4bfb40@2 GHOST (queue client gone, nothing running): reset; kv3_pv_v3e AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,col_v,empty,fill,partial_face,pin_reg_max,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc13:/srv/
- 2026-12-05 06:59 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 07:02 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 2 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-1845338-1796349179 col_h9_r1__t1 5_2_route 36.1 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5489 violations at iteration 23, fell 3.2 % (< 5 %) over the la
- 2026-12-05 07:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, NEARMISS; cc QC-INT-R3] 1 kit-class(es): sle_fw_v2__cl69f5e854 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/NEARMISS/sle_fw_v2__cl69f5e854_1205033545/gen/sle_fw_v2__cl69f5e854/smell_review/4_1_cts-1205-0703PST (rendering). Ea
- 2026-12-05 07:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): cbf_q00_s2 5_1_grt [GRT] epyc13: overflow 54283 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbf_q00_s2/attempt_3/gen/cbf_q00_s2/smell_review/5_1_grt-1205-0703PST (rendering) | sle_
- 2026-12-05 07:03 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h9_r0_p5__t1__pvf731e6ec pregrt_ff_hold [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r0_p5__t1__pvf731e6ec-38036-pregrt_ff_hold-1205-0703PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural ro
- 2026-12-05 07:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 119 containers {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 53, 'NO-DATA': 12, 'KEEP': 30, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UN
- 2026-12-05 07:06 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt_
- 2026-12-05 07:09 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 07:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 98 changed since 2026-12-05 06:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 07:14 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p5__t1__pvee6f8140 queue job 6553a6661e13 CANCELLED -> row CANCELLED (retry col_h9_r0_p5__t1__pvee6f8140@5 relaunches)
- 2026-12-05 07:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 07:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 07:15 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 07:16 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1225089-1796483797 on renewed-glider: rc=12 after 7 s, ended 15:16:40 env=wave+3, log /srv/opentallas-scratch2/claude/CLK-REBAL/ad_kv3_pv_v3/otrun.log, cmd: --mem 64 --threads 16 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/CLK-REBAL/ad_kv3_pv_v3/gen/kv3_pv_v3 -- bash /srv/opental | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route would re
- 2026-12-05 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 07:17 PST ALERT [VIEW-CANARY -> COORD, FLOW-OPS-R2, FLOW-OPS-R3] 17 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s8x_btab, qwen_compute/qfd_dv_s8x_prog, qwen_compute/qfd_qc_su_lane_w_l2, qwen_compute/qfd_qc_su_lane_w_l3, qwen_compute/qfd_qc_su_lane_w_l7, qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwe
- 2026-12-05 07:17 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-1833340-1796349169 col_h9_r1__t1 5_2_route 36.5 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5489 violations at iteration 23, fell 3.2 % (< 5 %) over the la
- 2026-12-05 07:18 PST SMELL [SMELL-WATCH -> LEAF-FTSTRIP; cc COORD] 1 kit-class(es): A2 4_1_cts [CTS] epyc7: post-CTS hold -58 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/LEAF-FTSTRIP/probe/A2/gen/ot_s81sl_leaf__t60/smell_review/4_1_cts-1205-0718PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-05 07:18 PST REVIEW-REQUEST [HOST-ARCHIVE -> COORD] branch claude/host-retire-1205 @329f2a96889c now on origin (git ls-remote origin from mq1/repo shows 329f2a9688983ebd75c53b67a7668195a20fc946; earlier push was to hub only). Base origin/main 379ed50a11f, 18 files +19/-19. Tests GREEN: wider run finished 100% no failures (test_fleet_host_lists, ot_autoclean auto/live/unknown, ot_autoclean, ot_lifecycle, sig
- 2026-12-05 07:18 PST SMELL [SMELL-WATCH -> NEARMISS; cc COORD] 1 kit-class(es): t46_swap_hold.gen 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/NEARMISS/t46_swap_hold.gen/gen/ot_s81sl_leaf__t46/smell_review/4_1_cts-1205-0718PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-05 07:19 PST SMELL [SMELL-WATCH -> S81-LEAF-REP; cc COORD] 1 kit-class(es): t75_e pregrt_ff_hold [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_e/gen/ot_s81sl_leaf__t75/smell_review/pregrt_ff_hold-1205-0718PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NO
- 2026-12-05 07:19 PST SMELL [SMELL-WATCH -> S81-SVC-FORM; cc COORD] 1 kit-class(es): pB 4_1_cts [CTS] epyc7: post-CTS hold -233 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/S81-SVC-FORM/pB/gen/ot_s81sl_leaf__t24__cl81374cd8/smell_review/4_1_cts-1205-0718PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled 
- 2026-12-05 07:19 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 5_1_grt [GRT] epyc10: overflow 50331 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-CTL-SHIFT/hd_lep0N_v4a0/gen/hd_lep0N/smell_review/5_1_grt-1205-0718PST (rend
- 2026-12-05 07:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 122 containers {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 4, 'YOUNG': 55, 'NO-DATA': 12, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UN
- 2026-12-05 07:20 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 07:22 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt
- 2026-12-05 07:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 07:22 PST: 123 running jobs, PROGRESSING 103, PLATEAU 11, SLOW 7, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 07:24 PST DIED [KV-DIEPLAN-C] ot-run oth-ubuntu-444718-1796482615 on civil-redfish: rc=1 after 1633 s, ended 15:24:02, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-C/otrun_c2.log, cmd: --mem 120 --threads 16 --disk 100 --max-wait 3600 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-C/rtdev -- bash -c OT_ROW_GATE_CACHE=0 KV | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scratch2/c
- 2026-12-05 07:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbf_q00__cl1b5a6458 signed but not counted for 2.5 h: missing gate merged-GDS DRC (retired record cbf_q00__cl1b5a6458: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-05 07:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5d91c6065e81: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 2)
- 2026-12-05 07:26 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 07:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5d91c6065e81: RuntimeError: /srv/opentallas-scratch2/claude/rt: 95 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-05 07:27 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 5d91c6065e81: RuntimeError: /srv/opentallas-scratch2/claude/rt: 99 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)

