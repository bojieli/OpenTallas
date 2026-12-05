# COORD snapshot 2026-12-05 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f48559728acc
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 36 live
- QC-PUB-R6 agent ? last post 2026-12-05 06:59 PG-CENSUS
- qwen_kvsys agent ? last post 2026-12-05 06:58 KIT-WAVE
- MDRC-ABSTRACT agent ? last post 2026-12-05 06:56 DIED
- KV-DIEPLAN-B agent ? last post 2026-12-05 06:56 DIED
- KV-DIEPLAN-C agent ? last post 2026-12-05 06:55 DIED
- qwen_compute agent ? last post 2026-12-05 06:50 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-05 06:47 PLATEAU-REPAIR
- FLEET-WATCH-1015 agent ? last post 2026-12-05 06:46 CANCELLED
- KIT-WAVE agent ? last post 2026-12-05 06:46 WAIT-STATE
- FLOW-HEALTH-1 agent ? last post 2026-12-05 06:46 STATE
- AUTO-CLEAN agent ? last post 2026-12-05 06:45 ALERT
- PLATEAU-ACT agent ? last post 2026-12-05 06:32 PLATEAU-ACT
- NOPROG-WATCHDOG agent ? last post 2026-12-05 06:30 NOTICE
- s81 agent ? last post 2026-12-05 06:24 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-05 06:22 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 06:18 HANDOVER
- CBC-RULES-1119 agent ? last post 2026-12-05 06:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-05 06:17 ALERT
- TABLE-AUTO agent ? last post 2026-12-05 06:12 STATE
- KV-DIEPLAN-A agent ? last post 2026-12-05 06:03 DIED
- RT-RELEASE agent ? last post 2026-12-05 05:46 ALERT
- S81-COL-REP agent ? last post 2026-12-05 05:27 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-05 05:24 ALERT
- SVC-RETIME agent ? last post 2026-12-05 05:18 DIED
- LEAF-FTSTRIP agent ? last post 2026-12-05 05:14 DIED
- KV-PC-HUB agent ? last post 2026-12-05 05:12 DIED
- MERGE-QUEUE agent ? last post 2026-12-05 05:07 DRIFT
- KV-HG-TILE-w agent ? last post 2026-12-05 04:54 DIED
- HOST-ARCHIVE agent ? last post 2026-12-05 04:50 REVIEW-REQUEST
- NEARMISS agent ? last post 2026-12-05 04:48 DIED
- FLEET-OPS-R agent ? last post 2026-12-05 04:27 ALERT
- UNCLASSIFIED agent ? last post 2026-12-05 04:20 NEEDS-LANE
- CLK-REBAL agent ? last post 2026-12-05 04:19 DIED
- PRECHECK-1119 agent ? last post 2026-12-05 04:11 PLACE-PRECHECK
- KV-PVSTRIP agent ? last post 2026-12-05 04:10 GATE7
- REPEAT-STOP agent ? last post 2026-12-05 04:10 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 07:00 PST)
count_hourly: signed any plan 647 | current plan 517 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 136 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +135) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 10 · plan seat miss at gen (SEAT-MISS) 2 (slw_su_c__cl19bb38ef, +1) · other flow error 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (cbf_q00__cl1b5a6458) · hold after CTS 1 (cbx_q10__cl89936
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · other flow error 2 (kv3_pv, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 5 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (36.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (36.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (30.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (28.8h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (36.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2 commits / missing none
- TOOLS-LAG qwen_kvsys 2 commits / missing none
- TOOLS-LAG s81 2 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4829 taps in 41 types, 51 over 1650 sinks; insertion max 461 ps (p50 265, p90 285), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2500 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 258, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 06:05 | tolera L25.51/112 units0 free96G | ssh: Could not resolve hostname intel1: Temporary failure in name resolution
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  371G   74G  84% /
    07:00:19 up 42 days,  2:40, 191 users,  load average: 32.11, 30.98, 30.71

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 90 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_D
    epyc7 admits 218 GB (avail 630, reserve 0, fresh 0, peak 7.9) load 90/96 run 29 threads 280/96 root 62% scratch 372 GB
    epyc8 admits 306 GB (avail 488, reserve 0, fresh 0, peak 27.8) load 78/96 run 32 threads 320/96 root 65% scratch 321 GB
    epyc9 admits 427 GB (avail 648, reserve 0, fresh 0, peak 40.9) load 98/96 run 27 threads 298/96 root 62% scratch 408 GB
    epyc10 admits 544 GB (avail 674, reserve 0, fresh 0, peak 256.6) load 46/96 run 14 threads 136/96 root 70% scratch 350 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 617 GB (avail 792, reserve 0, fresh 0, peak 0) load 43/96 run 15 threads 122/96 root 65% scratch 215 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 06:58:32 PST AUTOPILOT: KIT-WAVE ENQUEUE qwen_kvsys/kv3_pv epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/
    2026-12-05 06:58:32 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 27.8s (after 365 launch(es))
    2026-12-05 06:58:38 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 06:58:53 PST AUTOPILOT: SUBMIT e0ef151d2940 qwen_kvsys/kv3_pv_v3e epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-120
    2026-12-05 06:58:56 PST AUTOPILOT: SUBMIT 332d0af5479c qwen_kvsys/kv3_pv epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/ite
    2026-12-05 06:59:09 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 59.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 59.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 06:04 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 3 kit-class(es): col_h10_r0_p4__t1__pvcc166a6d pregrt_ff_hold [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h10_r0_p4__t1__pvcc166a6d-2475-pregrt_ff_hold-1205-0602PST (rendering) | col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c pregrt_ff_hold [SILENT] epyc9: 
- 2026-12-05 06:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 140 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 1, 'GRT-LABEL': 4, 'YOUNG': 70, 'NO-DATA': 15, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UN
- 2026-12-05 06:04 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:07 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pvc382fb14 queue job c6923f5e19fb CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pvc382fb14@2 relaunches)
- 2026-12-05 06:09 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-3611574-1796477039 on loved-redfish: rc=2 after 2718 s, ended 14:09:11 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200/mdrc2.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=TOOL-TRACEBACK cause=no cause line
- 2026-12-05 06:10 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 61 changed since 2026-12-05 05:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 06:15 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt_
- 2026-12-05 06:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 06:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 06:15 PST NOTICE [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): intel2 oth-ubuntu-2145750-1796373574 kv3_hg_v1__r88f4bfb40 (tt_setup_repair_grt.log latest setup WNS -498.31 ps (< -300, gate TT >= -42); job age 29.6 h > 3 h; 25 GB, listed since 06:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless K
- 2026-12-05 06:15 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 06:17 PST ALERT [VIEW-CANARY -> COORD, FLOW-OPS-R2, FLOW-OPS-R3] 4 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s8x_btab, qwen_compute/qfd_dv_s8x_prog, qwen_kvsys/qkd_kvs_pcc_h_head_p, qwen_kvsys/qkd_kvs_pcf
- 2026-12-05 06:18 PST HANDOVER [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS db73488682 owner COORD qwen_compute/place/PLAN PLAN-SRC-MACRO: plan macro with no bound instance (plan item: open 119 min, owner chain QC-PUB-R7 > COORD: phy_ucie_kv, phy_serdes. You inherit this class from QC-PUB-R7: post RESULT or ACK naming db73488682 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-05 06:18 PST HANDOVER [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS ef9c060d91 owner COORD qwen_compute/gen_lint/UNCLASSIFIED unclassified failure @gen_lint (see log): GEN_LINT FAIL issu: open 7879 min, owner chain QC-R3-CBREACH-R2 > QC-R3-STREET > QC-PUB-R7 > COORD: slw_su_c__cl92142dac. You inherit this class from QC-PUB-R7: post RESULT or ACK naming ef9c060d91 within 30 min. NEEDS-LANE already went to COORD; no 
- 2026-12-05 06:18 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 2 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-2273707-1796360661 col_h9_r1__t1 5_2_route 32.9 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5373 violations at iteration 23, fell 4.9 % (< 5 %) over the la
- 2026-12-05 06:19 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): slw_hc2 4_1_cts [CTS] epyc13: CTS stage 2.1 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/slw_hc2__cla3497502__cl16607c7a/attempt_4/gen/slw_hc2__cla3497502__cl16607c7a/smell_review/4_1_cts-1205-0619PST (rendering). E
- 2026-12-05 06:19 PST NOTICE [FLEET-WATCH-1015 -> NETPIPE, COORD] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc8 oth-ubuntu-187496-1796449274 kv3_hg_v1__r88f4bfb40 (DESIGN-FAIL: overflow 35310 at round 10 > 1000; overflow 35310 -> 35310 over 5.5 h; job 8.6 h, 27 GB). Notice only, the watchdog does not cancel: NETPIPE decides (ot-run --cancel <unit>)
- 2026-12-05 06:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 135 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 3, 'YOUNG': 65, 'NO-DATA': 15, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UN
- 2026-12-05 06:21 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 06:22 PST: 130 running jobs, PROGRESSING 113, PLATEAU 7, SLOW 8, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 06:24 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt
- 2026-12-05 06:24 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9 queue job fab6f3fecc6b CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9@4 relaunches); col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 queue job 8b2fbf98a909 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2@1 relaunches)
- 2026-12-05 06:26 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 06:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 06:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 06:30 PST NOTICE [NOPROG-WATCHDOG -> S81-SERDES, S81-INT-R3] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/0b299b0993/private/S81-SERDES/serdes__t4_1201122442/gen/serdes__t4 (intel2 oth-ubuntu-2015760-1796171704 5_1_grt, job 85.9 h): no new non-iteration log line for 70.0 h; last meaningful line 70.0 h ago (282/1371 lines). Not cancelled (lane-own kit, 
- 2026-12-05 06:30 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-1851300-1796349185 col_h9_r0_p5__t1 5_2_route 36.3 h [DRT-PLATEAU] (DRT-PLATEAU rise: 5047 -> 1872 violations at iteration 34 = 3.8x the best 497 
- 2026-12-05 06:31 PST SMELL [SMELL-WATCH -> LEAF-REFLOOR, COORD; cc COORD] 2 kit-class(es): b_cap 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/b_cap/gen/ot_s81sl_leaf__t75/smell_review/4_1_cts-1205-0631PST (rendering) | b_cap2 4_1_cts [CTS] epyc7: CTS stage 2.0 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/b_cap2/gen/ot_s81
- 2026-12-05 06:31 PST SMELL [SMELL-WATCH -> S81-LEAF-REP; cc COORD] 1 kit-class(es): t75_a 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_a/gen/ot_s81sl_leaf__t75/smell_review/4_1_cts-1205-0631PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless
- 2026-12-05 06:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): cbn_q11__cl49ae4555 signoff [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/eco2-base-3402172-signoff-1205-0631PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and ar
- 2026-12-05 06:31 PST NOTICE [FLEET-WATCH-1015 -> NETPIPE, COORD] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc8 oth-ubuntu-187518-1796449274 kv3_hg_v1__r88f4bfb40 (DESIGN-FAIL: overflow 35185 at round 10 > 1000; overflow 35185 -> 35185 over 5.5 h; job 8.8 h, 27 GB). Notice only, the watchdog does not cancel: NETPIPE decides (ot-run --cancel <unit>)
- 2026-12-05 06:32 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/attempt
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

