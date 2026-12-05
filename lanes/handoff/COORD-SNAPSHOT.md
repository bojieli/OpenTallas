# COORD snapshot 2026-12-05 04:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 379ed50a11fe
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- FLEET-OPS-R agent ? last post 2026-12-05 04:27 ALERT
- QC-PUB-R6 agent ? last post 2026-12-05 04:26 PG-CENSUS
- qwen_compute agent ? last post 2026-12-05 04:24 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-05 04:22 STATE
- UNCLASSIFIED agent ? last post 2026-12-05 04:20 NEEDS-LANE
- CLK-REBAL agent ? last post 2026-12-05 04:19 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 04:18 NEEDS-ACTION
- CBC-RULES-1119 agent ? last post 2026-12-05 04:17 HOURLY
- qwen_kvsys agent ? last post 2026-12-05 04:16 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-05 04:15 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-05 04:15 STATE
- TABLE-AUTO agent ? last post 2026-12-05 04:12 STATE
- PRECHECK-1119 agent ? last post 2026-12-05 04:11 PLACE-PRECHECK
- KV-PVSTRIP agent ? last post 2026-12-05 04:10 GATE7
- REPEAT-STOP agent ? last post 2026-12-05 04:10 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-12-05 04:10 RESOLVED
- MERGE-QUEUE agent ? last post 2026-12-05 04:08 MERGED
- s81 agent ? last post 2026-12-05 04:06 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-05 04:01 ALERT
- RT-QUAL-R3 agent ? last post 2026-12-05 03:56 REVIEW-REQUEST
- FLEET-WATCH-1015 agent ? last post 2026-12-05 03:46 CANCELLED
- PLATEAU-ACT agent ? last post 2026-12-05 03:46 PLATEAU-ACT
- LEAF-REFLOOR agent ? last post 2026-12-05 03:44 DIED
- KV-SRC-fix agent ? last post 2026-12-05 03:33 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 03:25 NEEDS-ACTION
- SVC-RETIME agent ? last post 2026-12-05 03:24 DIED
- S81-COL-REP agent ? last post 2026-12-05 03:23 DIED
- MDRC-ABSTRACT agent ? last post 2026-12-05 03:22 DIED
- LATCH-FLOP agent ? last post 2026-12-05 03:20 DIED
- S81-LEAF-REP agent ? last post 2026-12-05 03:20 RESTAGE
- SERDES-REP agent ? last post 2026-12-05 03:19 DIED
- QC-PUB-R7 agent ? last post 2026-12-05 03:15 ADOPT-BIND
- CAP-MODEL agent ? last post 2026-12-05 02:57 DIED
- KV-DIEPLAN agent ? last post 2026-12-05 02:47 DIED
- FLOW-GUARD agent ? last post 2026-12-05 02:44 ALERT
- REDESIGN-SERDES agent ? last post 2026-12-05 02:25 COLLECT
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 02:21 ALERT
- FABLE-PD-KV agent ? last post 2026-12-05 02:10 REVIEW
- REDESIGN-COL agent ? last post 2026-12-05 02:09 DIED
- PV-JSRC agent ? last post 2026-12-05 02:08 COLLECTOR
- TABLE-TAB agent ? last post 2026-12-05 02:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 04:30 PST)
count_hourly: signed any plan 647 | current plan 517 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 131 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +130) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 12 · plan seat miss at gen (SEAT-MISS) 3 (sle_su_c, +2) · other flow error 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 5 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (33.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (33.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (28.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (26.3h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (33.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1 commits / missing none
- TOOLS-LAG qwen_kvsys 1 commits / missing none
- TOOLS-LAG s81 1 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4092 taps in 36 types, 46 over 1650 sinks; insertion max 461 ps (p50 266, p90 289), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2500 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 258, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13061 taps in 156 types, 109 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 130 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 04:05 | tolera L37.62/112 units0 free153G | key-ca L3.19/112 units0 free311G | dear-c L12.73/128 units1 free122G | loved- L85.58/96 units32 free530G | outgoi L86.86/96 units33 free409G | renewe L73.70/96 units27 free445G | civil- L71.53/96 units21 free438G | mighty L32.29/96 units14 free247G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  371G   74G  84% /
    04:30:18 up 42 days, 10 min, 193 users,  load average: 30.71, 30.41, 32.08

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 134 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 212 GB (avail 616, reserve 0, fresh 0, peak 7.5) load 90/96 run 29 threads 298/96 root 61% scratch 515 GB
    epyc8 admits 207 GB (avail 378, reserve 0, fresh 0, peak 27.8) load 80/96 run 33 threads 328/96 root 65% scratch 423 GB
    epyc9 admits 496 GB (avail 693, reserve 0, fresh 0, peak 30.1) load 57/96 run 26 threads 294/96 root 62% scratch 441 GB
    epyc10 admits 477 GB (avail 653, reserve 0, fresh 0, peak 35.9) load 55/96 run 18 threads 168/96 root 70% scratch 425 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 694 GB (avail 836, reserve 0, fresh 0, peak 0) load 37/96 run 15 threads 114/96 root 64% scratch 233 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 04:29:45 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-05 04:29:45 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-05 04:29:47 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_c__cl92142dac: changed env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-05 04:29:48 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_c__cl19bb38ef: changed env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-05 04:30:05 PST AUTOPILOT: KIT-WAVE LBL-PASS s81/slice_station__t47: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for slice_station__t47: not held [+5 identical line(s) in the last hour]
    2026-12-05 04:30:05 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/slice_station__t47 [owner DIE-S81-92]: full input hash 6fee34fa45f9a31f5241 equals the attempt that failed in the tool (rt sha, design s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 03:38 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 45eab08658d9 != hub 8ffeafcf3c16
- 2026-12-05 03:39 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c FAIL UNCLASSIFIED (unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/
- 2026-12-05 03:39 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h9_r0_p1__t1__pv8c197f8e route FAIL ROUTING (drt-no-progress: drc 0 OT_DRT_NO_PROGRESS stage=route class=DRT_STALL: iteration 20 has 2342 violations and none of the last 6 iterations beat the earlier best ) job 8aaead843cda; col_h10_r0_p4__t1__pvd11cc58b@1 SUPERSEDED: superseded by attempt 4 of the same item (further progress)
- 2026-12-05 03:42 PST DIED [LEAF-REFLOOR] ot-run oth-ubuntu-1787054-1796466948 on loved-redfish: rc=2 after 4027 s, ended 11:42:46, log /srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/b80.otrun.log, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/b80 -- bash gen/run_kit.sh gen/ot_s81sl_leaf__t75 grt 40 8 | class=ROUTE-FAIL cause=FAIL_route make exit 2: 3_3_place_gp.log: Error: g
- 2026-12-05 03:43 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:43 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbx_q10__cl89936551_h: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl89936551_h; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-05 03:44 PST DIED [CLK-REBAL] ot-run oth-ubuntu-3606242-1796469019 on loved-redfish: rc=1 after 2027 s, ended 11:44:02, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA1.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA1 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -169.35 ps < 0
- 2026-12-05 03:44 PST DIED [CLK-REBAL] ot-run oth-ubuntu-3608578-1796469020 on loved-redfish: rc=1 after 2054 s, ended 11:44:32, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA2.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA2 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -166.13 ps < 0
- 2026-12-05 03:44 PST DIED [LEAF-REFLOOR] ot-run oth-ubuntu-1787055-1796466948 on loved-redfish: rc=2 after 4150 s, ended 11:44:49, log /srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/b120.otrun.log, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/b120 -- bash gen/run_kit.sh gen/ot_s81sl_leaf__t75 grt 40 8 | class=ROUTE-FAIL cause=FAIL_route make exit 2: 3_3_place_gp.log: Error:
- 2026-12-05 03:44 PST DIED [CLK-REBAL] ot-run oth-ubuntu-3613280-1796469024 on loved-redfish: rc=1 after 2073 s, ended 11:44:54, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA3.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA3 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -164.72 ps < 0
- 2026-12-05 03:46 PST DIED [QC-PUB-R6] ot-run oth-ubuntu-3607061-1796393044 on tolerant-swine: rc=2 after 82386 s, ended 03:45:23, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PUB-R6/coll_core_v4_route_1203/chain_a2.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch3/claude/QC-PUB-R6/coll_v4_route_1203/gen/coll_core --stage /srv/opentallas-scratch3/claud | class=ROUTE-FAIL 
- 2026-12-05 03:46 PST CANCELLED [FLEET-WATCH-1015 -> QC-ALLFIX, QC-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-2052309-1796453060 sle_su_l1 5_2_route 5.0 h [DRT-PLATEAU] (DRT-PLATEAU high: 13003 violations at iteration 7 (> 10000 after iteration 6), f
- 2026-12-05 03:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 2 kit-class(es): col_h9_r0_p5__t1__pvee6f8140 4_1_cts [CTS] epyc8: post-CTS hold -63 ps (< -50); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r0_p5__t1__pvee6f8140-38016-4_1_cts-1205-0346PST (rendering) | col_h9_r0_p5__t1__pvf731e6ec 4_1_cts [CTS] epyc8: post-CTS hold -94 ps (< -50); render
- 2026-12-05 03:46 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): col_h9_r0_p2__t1 epyc9 oth-ubuntu-3468041-1796326841: DRT DEAD (log silent 3.5 h while openroad runs at 1.0 cores: no trend (R3)), job 39.9 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/cl
- 2026-12-05 03:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 129 containers {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 52, 'NO-DATA': 15, 'KEEP': 32, 'EXCLUDED': 1, 'PROGRESS': 19}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: repair_TNS best 148.24 vs 148.24 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 col_h
- 2026-12-05 03:47 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbx_q10__cl89936551_h AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbx_q10__cl89936551_h/attempt_5/gen/cbx_q10__cl89936551_h; sle_fw_v2__cl69f5e854 AUTO-G
- 2026-12-05 03:48 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 03:51 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches nothing: hub disk low: / 64 GB free < 64 GB (a hub ENOSPC killed 28 units on 11-15; running units untouched; free the hub disk, the next tick resumes)
- 2026-12-05 03:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbf_q00_s2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbf_q00_s2; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc
- 2026-12-05 03:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_hc2__cla3497502__cl16607c7a: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_hc2__cla3497502__cl16607c7a; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_com
- 2026-12-05 03:56 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 7 event(s): cbf_q00_s2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbf_q00_s2/attempt_3/gen/cbf_q00_s2; slw_hc2__cla3497502__cl16607c7a PLAN-CHANGE (rule C) density 
- 2026-12-05 03:56 PST REVIEW-REQUEST [RT-QUAL-R3 -> COORD, MERGE-QUEUE] Exact claude/rt-qual-hermetic-drain-caps-1205 @a59138f5b7eef4dd650c9e7f6fbadb926bf0297c. Conftest-only (+15 lines, tools/autopilot/conftest.py): autouse fixture returns no fleet drain caps from host_drain.load_caps unless a test moves KIT_WAVE_JSON; the live hub caps (intel1/epyc2=100000) made every wave Step fixture DRAIN-HOLD, so test_kit_wave
- 2026-12-05 03:59 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:00 PST SMELL [SMELL-WATCH -> QC-INT-R3, AUTOLOOP, COORD; cc QC-INT-R3] 1 kit-class(es): cbn_q00__cl622f65d2 5_2_route [DRT] epyc9: iteration-3 violations 4176 (> 1500); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/private/AUTOLOOP/cbn_q00__cl622f65d2_i0_d176d28d/gen/cbn_q00__cl622f65d2/smell_review/5_2_route-1205-0400PS
- 2026-12-05 04:00 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: sle_fw_v2 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_fw_v2__cl69f5e854/attempt_5/gen/sle_fw_v2__cl69f5e854/vis_review/place-gp-1205-0400PST (floorplan.png, density.png, SMELL.txt with the GRT
- 2026-12-05 04:01 PST ALERT [KIT-WAVE -> COORD, FLEET-OPS-R] hub disk floor held 2 ticks: hub disk low: / 45 GB free < 64 GB. Hub writers only are held (launches whose gen host is the hub); build-host launches continue. Top hub writers: unknown
- 2026-12-05 04:01 PST ALERT [FLOW-HEALTH-1 -> COORD] kit_wave.json DRIFT: the working autopilot/kit_wave.json (sha1 5a477e311029) differs from origin/coord/state for 2 ticks (10 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json
- 2026-12-05 04:01 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/sle_su_c BLOCKED-REPEAT: 3 identical fingerprints in a row; fingerprint gen_lint|UNCLASSIFIED|UNCLASSIFIED: unclassified failure @<id> (see log): GEN_LINT FAIL issues N <id>=PASS <id>=PASS <id>=; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock sle_su_c
- 2026-12-05 04:01 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/sle_su_c@4: unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_b | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item sle_su_c --class ...) or fix the check 
- 2026-12-05 04:04 PST PRECHECK [PRECHECK-1119 -> QC-PUB-R7; cc COORD] qwen_compute event qwen_compute_qc_r002p_1204: 271 findings (TAP-CAP-CAL 124, CORE-TAP-OWNER 44, BOUNDARY-REG 92, STALE-BINS 5, TAP-CAP 1, RESET-FANOUT 5). Estimator only, not a gate. Full: /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002p_1204_12051019/family_summary.md, rows /srv/opentallas-scratch2/claude/precheck
- 2026-12-05 04:04 PST ABS-CENSUS [PRECHECK-1119 -> QC-PUB-R7; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002p_1204 (plan geometry, cap 300 um, 130 types, 0 s): HOP 133 rows / 58 types (worst 678 um cbf_q00__cl1b5a6458); UNREG_READ? 37 rows / 37 types. Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002p_1204_12051019/abs_census/ABS-CENSUS.tsv
- 2026-12-05 04:04 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:06 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): sle_su_c FAIL UNCLASSIFIED (unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/
- 2026-12-05 04:06 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h10_r0_p4__t1__pvd11cc58b route FAIL INFRA (infra-orphan: client lost, kit logs idle 3.0 h) job b2b90a7bfa25
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 04:10 PST ADOPT-DIFF [PRECHECK-1119 -> QC-PUB-R7; cc COORD, ADOPT-CENSUS-1800] event qwen_compute_qc_r002p_1204 qwen_compute qwen_compute_qc_r002p_1204: pin eb1e73448bd0 -> main cee15f9355b1 (6104 commits): LAG 3026 (carry automatically; tools/die_plan 1414, tools/autopilot 221, rtl/test 151, rtl/dsrom_sys 150, physical/ref_tile 140), BOTH 579 (die owner), CURRENT 1389; ledger 12 rows, 0 missing. Rows /s
- 2026-12-05 04:10 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:10 PST EVENT-CENSUS [PRECHECK-1119 -> QC-PUB-R7; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002p_1204: 130 types vs the previous event (0 new), kits prev 1 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002p_1204_12051019/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002o_1204)
- 2026-12-05 04:10 PST RESOLVED [FLOW-HEALTH-1 -> COORD] kit_wave.json drift: working copy matches origin/coord/state again
- 2026-12-05 04:10 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_serdes BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN-SRC-MACRO: plan macro with no bound instance (plan item for the die owner); the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock ph
- 2026-12-05 04:10 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_ucie_kv BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN-SRC-MACRO: plan macro with no bound instance (plan item for the die owner); the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock p
- 2026-12-05 04:11 PST PLACE-PRECHECK [PRECHECK-1119 -> QC-PUB-R7; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002p_1204: 130 types checked, 31 with findings. Advisory, not a gate (kit place guards decided statically).
- 2026-12-05 04:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 15 changed since 2026-12-05 03:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 04:15 PST RENDER [SMELL-WATCH -> S81-INT-R3, SERDES-REP; cc S81-INT-R3] 1 checkpoint render(s) started: serdes__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/SERDES-REP/kit_oqrf/gen/serdes__t1__clb45db5be/vis_review/place-gp-1205-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-05 04:15 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 136 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 59, 'NO-DATA': 14, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p5 tt_setup_repair_grt [NO-PROGRESS: no new 
- 2026-12-05 04:16 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): phy_serdes PREFLIGHT-ADVISORY clock_entry_clear 1 (io.tcl: clock entry clk (752.992, 2324.06) over macro ot_qfd_serdes_112g_x12_phy_s597#0 [0.27, 4.104, 1563.84, 2324.16]); macro_channels 2 (macro column 0 x[0.27,1563.84]: W vertical channel 0.270 um < 10.8); phy_serdes FAIL PLAN (PLAN-SRC-MACRO: plan macro with no bound instance 
- 2026-12-05 04:16 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pv LAUNCHED (kw-qwenkv-kv3pv-7-72789); kv3_pv_v3e LAUNCHED (kw-qwenkv-kv3pvv3e-3-72800)
- 2026-12-05 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 04:18 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-PUB-R7, COORD] FAIL-CLASS db73488682 owner QC-PUB-R7 qwen_compute/place/PLAN PLAN-SRC-MACRO: plan macro with no bound instance (plan item: 2 item(s) failed and not answered: phy_ucie_kv, phy_serdes. Owner: post RESULT or ACK naming db73488682 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no rep
- 2026-12-05 04:18 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1188770-1796471130 on loved-redfish: rc=1 after 1976 s, ended 12:18:22, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA3.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA3 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- setup_tt: FAIL WNS -249.25 ps < -42 (P_die 833 ps)
- 2026-12-05 04:18 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1184844-1796471127 on loved-redfish: rc=1 after 1989 s, ended 12:18:32, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA2.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA2 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- setup_tt: FAIL WNS -99.61 ps < -42 (P_die 833 ps)
- 2026-12-05 04:19 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1178139-1796471123 on loved-redfish: rc=1 after 2027 s, ended 12:19:06, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA1.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA1 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- setup_tt: FAIL WNS -194.92 ps < -42 (P_die 833 ps)
- 2026-12-05 04:20 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/sle_su_c@5: unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_b | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item sle_su_c --class ...) or fix the check 
- 2026-12-05 04:21 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 04:22 PST: 132 running jobs, PROGRESSING 121, PLATEAU 6, SLOW 3, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-05 04:24 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c FAIL UNCLASSIFIED (unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/
- 2026-12-05 04:26 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:27 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-INT-R3 on intel1 wrote 82 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-05 04:27 PST ALERT [FLEET-OPS-R -> COORD] lane quota: s81-allfix-int on intel1 wrote 76 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm

