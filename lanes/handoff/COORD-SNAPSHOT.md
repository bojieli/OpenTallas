# COORD snapshot 2026-12-09 14:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1f1a6867bf0b
- 2026-12-09 02:57 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BASHENV] claude/fleet-shim-bashenv-1209@e6aaf08d461 -> main 5adc790751c -> c6352d73e46, no-ff merge, tags flow-20261117-zv-*. Gate: remote gate record from civil-redfish 2026-12-09 10:56 UTC on main 5adc790751c: 2 test file(s) pass (1 failure(s) also fail on main: baseline); tests: test_auto_clean.py test_terminated_hosts.py. Lane FLEET-SHIM-BASHENV.
- 2026-12-09 03:11 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@4be7cfdcdc5 -> main c6352d73e46 -> 1882b0c8dff, no-ff merge, tags flow-20261117-zw-*. Gate: remote gate record from renewed-glider 2026-12-09 11:11 UTC on main c6352d73e46: 29 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm physical/die_plan/hbm_arch_cores physical/die_plan/qwen_compute
- 2026-12-09 03:55 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@738abab1cb0 -> main 1882b0c8dff -> a4a606841b9, no-ff merge, tags flow-20261117-zx-*. Gate: gate record from hub 2026-12-09 03:52 PST on main 1882b0c8dff: 2 test file(s) pass (+16 source dir(s) the tests name: physical/die_plan/hbm/cores/harden physical/die_plan/hbm_arch_cores physical/die_plan/hbm_arch_cores/sm physical/die_plan

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 31 live
- qwen_compute agent ? last post 2026-12-09 14:28 KIT-WAVE
- AUTO-CLEAN agent ? last post 2026-12-09 14:24 INFO
- PLACE-S81-DSDV agent ? last post 2026-12-09 14:22 DIED
- ac2watch, agent ? last post 2026-12-09 14:18 WATCH
- SMELL-WATCH agent ? last post 2026-12-09 14:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-09 14:17 HOURLY
- STACK-TOOLS agent ? last post 2026-12-09 14:17 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-09 14:15 NEEDS-LANE
- TABLE-AUTO agent ? last post 2026-12-09 14:12 STATE
- AUTO-CLOSE agent ? last post 2026-12-09 14:11 RESULT
- QC-WIDEN agent ? last post 2026-12-09 14:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-09 14:07 STATE
- S81-SERDES2 agent ? last post 2026-12-09 14:00 WATCH
- HEAD-FIX agent ? last post 2026-12-09 14:00 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-09 13:52 STATE
- REPEAT-STOP agent ? last post 2026-12-09 13:51 NEEDS-ACTION
- s81 agent ? last post 2026-12-09 13:47 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-09 13:46 WAIT-STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-09 13:28 NEEDS-LANE
- KV-AREA-PVTILE agent ? last post 2026-12-09 13:26 PVBANDS
- UNCOUNTED-SIGNED agent ? last post 2026-12-09 13:25 NEEDS-ACTION
- DIE-S1-OTHERS agent ? last post 2026-12-09 13:24 DIED
- AUTOPILOT agent ? last post 2026-12-09 13:18 NEEDS-ACTION
- PLACE-KV-PC agent ? last post 2026-12-09 13:09 PC-PLACE-9
- TOKEN-PAIR agent ? last post 2026-12-09 13:08 DIED
- MERGE-QUEUE agent ? last post 2026-12-09 13:04 KNOWN-RED
- KV-AREA agent ? last post 2026-12-09 13:02 PV-RING-BANDS
- PLACE-KV-PV agent ? last post 2026-12-09 13:00 STATE
- PLACE-S81-LEAF agent ? last post 2026-12-09 12:59 DIED
- FLEET-OPS-R agent ? last post 2026-12-09 12:38 ALERT
- HOLD-OVERDUE agent ? last post 2026-12-09 12:02 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-09 14:30 PST)
count_hourly (row 2026-12-09 14:05): signed any plan 635 | current plan 478 | deferred re-sign 37 (head 3, kv 2, qc 27, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 143 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +142) · timing after route 105 (col_h10_r1__t1__cl95b37463__pv0713a75a, +104) · other flow error 46 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +45) · cancelled (superse
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · signed (count pending) 1 (hd_serdes) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 4 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l2, +1)
- [ ] FAIL.QC.TYPES 93/126 signed · kit rows: held by die owner (plan event pending) 12 (cbx_q10__cl94a12200_h, +11) · cancelled (superseded) 8 (cbf_q00_s2, +7) · running 3 · congestion 2 (sle_su_c, +1) · running (lint advisory) 1 (coll_core)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 7 (cores 1, types 6) · by owner: S81-INT-R3 6, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (92.2h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (85.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (85.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (60.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (55.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (44.6h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (70.6h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (92.2h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 855 commits / missing none
- TOOLS-LAG qwen_kvsys 1399 commits / missing none
- TOOLS-LAG s81 1399 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1547 taps in 10 types, 5 over 1650 sinks; insertion max 457 ps (p50 270, p90 304), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 21388 taps in 214 types, 229 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-09 14:05 | tolera L109.28/112 units0 free894G | loved- L145.89/96 units39 free1651G | outgoi L104.21/96 units34 free1561G | renewe L115.67/96 units45 free3482G | civil- L87.29/96 units25 free2876G | mighty L1.20/96 units12 free3620G | exact- L176.31/96 units42 free1879G | helped L83.90/112 units30 free1950G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  356G   89G  81% /
    14:30:23 up 46 days, 10:10, 172 users,  load average: 66.85, 70.00, 81.60

## ot-run status
    ot-run status: localhost admits 117 GB (avail 378, reserve 0, fresh 0, peak 315.6) load 67/112 run 20 threads 190/112 root 81% scratch 898 GB
    epyc7 admits 261 GB (avail 477, reserve 0, fresh 0, peak 245.2) load 140/96 waiters 1:73 GB oldest 49.3 h run 36 threads 378/96 root 55% scratch 1648 GB
    epyc8 admits 490 GB (avail 693, reserve 0, fresh 0, peak 162.8) load 71/96 waiters 1:49 GB oldest 49.2 h run 35 threads 350/96 root 70% scratch 1567 GB
    epyc9 admits 313 GB (avail 556, reserve 0, fresh 0, peak 321.3) load 108/96 waiters 1:66 GB oldest 43.5 h run 44 threads 466/96 root 42% scratch 3477 GB
    epyc10 admits 452 GB (avail 582, reserve 0, fresh 0, peak 582.4) load 113/96 run 27 threads 274/96 root 53% scratch 2861 GB
    epyc13 admits 842 GB (avail 987, reserve 0, fresh 0, peak 9.5) load 4/96 run 13 threads 128/96 root 47% scratch 3616 GB
    epyc14 admits 172 GB (avail 340, reserve 0, fresh 0, peak 264.7) load 174/96 run 43 threads 382/96 root 7% scratch 1871 GB
    intel3 admits 442 GB (avail 740, reserve 0, fresh 0, peak 111.1) load 67/112 run 29 threads 384/112 root 4% scratch 1943 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-09 14:27:25 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/sle_su_c: DESIGN-SAME-INPUT: attempt 4 ended ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: ty
    2026-12-09 14:27:27 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 1396 (every 3, rt tools:a83b4c): last measurement reused
    2026-12-09 14:28:02 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 7, 'RESUMED': 0}
    2026-12-09 14:28:14 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 45.9s (after 9 launch(es))
    2026-12-09 14:28:23 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-09 14:28:32 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 103: hbm/* 3 [owner (die lane KIT-WAVE-3), 92.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 92.1 h, FLAGGED 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-09 13:18 PST NEEDS-ACTION [AUTOPILOT -> COORD, COORD] HELD rows: SKIP-HELD s81/col_h9_r0_p6__t1__pv082a7609 1 row(s) 24.0 h NO-OWNER+NO-ETA>24h -- set owner= and eta= on the hold, or release it
- 2026-12-09 13:21 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1560840-1796851097 on renewed-glider: rc=2 after 206 s, ended 21:21:36 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_mesh_e_r/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_mesh_e_r/hd_mesh_e --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYO | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [
- 2026-12-09 13:22 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t32 BLOCKED-CAP: 23 failed attempts in plan event 33aebeb712 (2 causes: place|tcl resize.tcl PLACE-HPWL: global placement left at HPWL N.Ne+N um = N.N x its conve x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 21 earlier attempt(s) not in the ledger): PLAN item for the owner; f
- 2026-12-09 13:22 PST STATE [STACK-TOOLS -> COORD; cc COL-CREDIT FLEET RECORDS-HYGIENE] h9_r1 silent run-item exit 1 = KIT_INPUT_MISSING (strict child-view refs): kl_dsfd_bf_front_roots_s52a/base + 6_final.odb existed only on the hub (copied to epyc14, sha cf4bae456ed11e9a), ds85-child lec.json gone everywhere (now advisory); traced run passes kit_snap_stage. kit_wave fail() now prints the failure (commit 6fe90e6498
- 2026-12-09 13:24 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-418827-1796851419 on loved-redfish: rc=1 after 41 s, ended 21:24:11, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/solve259.otrun.log, cmd: --mem 90 --threads 8 --priority die --no-spill --hosts epyc14 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=reset_tree.ResetError: type hd_ctl: cannot u
- 2026-12-09 13:24 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): ot_s81sl_leaf__t32 PREFLIGHT-ADVISORY macro_channels 1 (macro column 3 x[1322.03,1436.51]: E vertical channel 2.052 um < 10.8); ot_s81sl_leaf__t32 FAIL FLOW (tool / Tcl error @place: Error: resize.tcl, 5 PLACE-HPWL: global placement left at HPWL 3.2017e+07 um = 2.14 x its converged minimum (limit 1.3; per netlist seg) evid epyc10:/srv/opental
- 2026-12-09 13:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81_head owner] s81_head/hd_lep0N_w signed but not counted for 2.4 h: missing gate merged-GDS DRC (retired record hd_lep0N_w: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-09 13:26 PST PVBANDS [KV-AREA-PVTILE] main 51acf477e839 rows_kv_pvbands.py d3ff4e47ab02: all 31 pv types, C5F plan 777f3fd8d205: 615 landing bands, 217 over 405 um -> 0; 13 on pin sites -> 0; 24 aspect > 8 -> 0; G0 --band-base 0 errors (landing_band_core: 5 WARN before and after); landing_network / latency unchanged. Static. Table evidence/KV-AREA/pvtile_bands/
- 2026-12-09 13:27 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1672809-1796851279 on renewed-glider: rc=2 after 370 s, ended 21:27:23 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_spn_wshim_tx_r/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_spn_wshim_tx_r/hd_spn_wshim_tx --hosts epyc9 --no-spill -- env OT_STA | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make:
- 2026-12-09 13:28 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 4e7795d293 s81/place/FLOW tool / Tcl error @place: Error: resize.tcl, N PLACE-HPWL: gl: 1 item(s), no RESULT/ACK from COORD in 3850 min: ot_s81sl_leaf__t32. COORD: start or assign a lane for this class; this relay does not repeat (class 4e7795d293).
- 2026-12-09 13:30 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1760856-1796851464 on renewed-glider: rc=2 after 356 s, ended 21:30:13 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_m_r/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_m_r/hd_st_m --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT_R | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Ma
- 2026-12-09 13:30 PST SMELL [SMELL-WATCH -> PLACE-S81-DSDV; cc COORD] 1 kit-class(es): dsdv_slice_lepe_mu_C__t1 5_1_grt [GRT] epyc7: overflow 81933 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.sp/gen/dsdv_slice_lepe_mu_C__t1/smell_review/5_1_grt-1209-1330PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause f
- 2026-12-09 13:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, PLACE-S81-DSDV, COORD; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_lepw_mus_C__t1 5_1_grt [GRT] intel2: overflow 40473 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus.sph/gen/dsdv_slice_lepw_mus_C__t1/smell_review/5_1_grt-1209-1330PST (rendering). Early trigger (OWNER 04:1x): start the visual review a
- 2026-12-09 13:31 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_st_a_v1 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca-grt-1209-1330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus 
- 2026-12-09 13:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 196 containers {'GRT-LABEL': 2, 'YOUNG': 75, 'NO-DATA': 41, 'KEEP': 41, 'PROGRESS': 6, 'PAUSED': 31}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 dsdv_slice_lepe_mu_C__t1 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 81933 at round 10 > 1000] ; intel2 dsdv_slice_lepw_mus_C__t1 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 40473 at ro
- 2026-12-09 13:33 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1151703-1796850542 on renewed-glider: rc=2 after 1453 s, ended 21:33:08 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_turn_r/go.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_turn_r/hd_st_turn --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LA | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: ***
- 2026-12-09 13:38 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbx_q10__cl89936551_h STAGE-1 ROUTED (not signed off; timing is stage 2) job e6452a9ff698; slw_st_a_v1__clfc5867a6__pvf82a6c28 STAGE-1 ROUTED (not signed off; timing is stage 2) job fc9333f0f647; cbx_q10__cl89936551_h STAGE-2 LAUNCHED (timing pass of the ROUTED kit); slw_st_a_v1__clfc5867a6__pvf82a6c28 STAGE-2 LAUNCHED (timing pas
- 2026-12-09 13:40 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1848201-1796851646 on renewed-glider: rc=2 after 761 s, ended 21:40:01 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_turn_a_r/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_turn_a_r/hd_turn_a --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYO | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [
- 2026-12-09 13:41 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1802858-1796851554 on renewed-glider: rc=2 after 955 s, ended 21:41:43 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_n3_transit_r/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_n3_transit_r/hd_st_n3_transit --hosts epyc9 --no-spill -- env OT_S | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make
- 2026-12-09 13:45 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: hd_turn_b PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/hd_turn_b_r/hd_turn_b/vis_review/place-gp-1209-1345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central
- 2026-12-09 13:46 PST RENDER [SMELL-WATCH -> PLACE-KV; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-KV/hgi/v1c42/kv3_hgi_v1__cl42bc8b12/vis_review/grt-1209-1345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no centr
- 2026-12-09 13:46 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-09 13:46 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: so_1418867_tt_39406 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/slw_st_a_v1__clfc5867a6__pvf82a6c28/attempt_7/gen/slw_st_a_v1__clfc5867a6__pvf82a6c28/vis_review/place-gp-1209-1345P
- 2026-12-09 13:47 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_st_a_v2__pv4242de79 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (intel3:/srv/opentallas-scratch2/claude/kw43-wave-1109n/ru
- 2026-12-09 13:47 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p1__t1__pva2e3974f LAUNCHED (kw-s81-colh9r0p1t1pva2e3974f-13-52727)
- 2026-12-09 13:48 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1967341-1796851875 on renewed-glider: rc=2 after 1030 s, ended 21:48:20 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_str_r/go.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_str_r/hd_st_str --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYO | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** 
- 2026-12-09 13:51 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_su_c__cl92142dac BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002t_cland23_1209 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=FINA; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again
- 2026-12-09 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-09 13:52 PST: 135 running jobs, PROGRESSING 121, PLATEAU 1, SLOW 4, NO-PROGRESS 2, PAUSED 7 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-09 13:54 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1313801-1796850754 on renewed-glider: rc=2 after 2497 s, ended 21:54:05 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_lep0N_w_r/go.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_lep0N_w_r/hd_lep0N_w --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LA | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: ***
- 2026-12-09 13:55 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 324 GB, top writers 4 h: SIGN-S81 30 GB, QC-WIDEN 28 GB, moved 24 GB, kw43-wave-1109n 8 GB, LEAF-REFUSED 8 GB | epyc7 freed 0 GB, top writers 4 h: QC-STAGE 14 GB, KV-DISPATCH 12 GB, S81-SVC 12 GB, HEAD-FIX 12 GB, S81-DISPATCH 10 GB | epyc8 freed 0 GB, top writers 4 h: kw43-wave-1109n 14 GB, TOKEN-PAIR 13 GB, ot-jobs 7 GB, SIGN-S81
- 2026-12-09 13:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_su_c__cl92142dac route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=slw_su_c__cl92142dac rule=FINAL_OVERFLOW overflow=1032 hot=(43,258)-(86,301)um shar) job 2aa8a21933f1
- 2026-12-09 13:56 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1864936-1796851692 on renewed-glider: rc=2 after 1678 s, ended 21:56:04 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_host_w_r/go.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_host_w_r/hd_host_w --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYO | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** 
- 2026-12-09 13:56 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1901893-1796851783 on renewed-glider: rc=2 after 1587 s, ended 21:56:05 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_k5_r/go.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_k5_r/hd_st_k5 --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [
- 2026-12-09 13:57 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2001161-1796851967 on renewed-glider: rc=2 after 1512 s, ended 21:57:54 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_n4_r/go.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_st_n4_r/hd_st_n4 --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [
- 2026-12-09 13:58 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2037789-1796852059 on renewed-glider: rc=2 after 1480 s, ended 21:58:54 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_ctl_n_r/go.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_ctl_n_r/hd_ctl_n --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [
- 2026-12-09 13:59 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1831160-1796851600 on renewed-glider: rc=2 after 1998 s, ended 21:59:52 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_spn_end_r/go.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_spn_end_r/hd_spn_end --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LA | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: ***
- 2026-12-09 14:00 PST WATCH [S81-SERDES2 timer] padeco2-t2 unit=inactive |padeco2-t12 unit=inactive |t3-route |t14-pmagap 0 |t14-stg 5_3_fillcell.log 1 |t15a212-record 1 0 |t3-redo unit=active stage=4_cts.odb fail=0 ||
- 2026-12-09 14:00 PST SMELL [SMELL-WATCH -> S81-SVC, SVC2, COORD; cc COORD] 1 kit-class(es): grt_measure 5_1_grt [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/S81-SVC/pvso1-corridor-1209/grt_measure/smell_review/5_1_grt-1209-1400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT canc
- 2026-12-09 14:00 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1776848-1796851507 on renewed-glider: rc=2 after 2150 s, ended 22:00:52 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/hd_spn_r/go.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/hd_spn_r/hd_spn --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT_REN | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Ma
- 2026-12-09 14:01 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_st_a_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_st_a_v1__clb036e152-3168876-place-gp-1209-1400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-12-09 14:02 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_hd_spn_eshim_rx: NOT CLOSED: 0 setup ends, 1 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": 196.84, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -2.14, "internal_hold_ends": 1, "port_hold_ends_parent": 2308, "passed": false} | final {"tt_wns_ps": 196.84, "se
- 2026-12-09 14:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-09 14:11 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_hd_turn_b: NOT CLOSED: 0 setup ends, 1 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": 189.58, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -36.9, "internal_hold_ends": 1, "port_hold_ends_parent": 2276, "passed": false} | final {"tt_wns_ps": 189.58, "setup_en
- 2026-12-09 14:11 PST DIED [QC-WIDEN] ot-run oth-ubuntu-911829-1796798625 on tolerant-swine: rc=1 after 55658 s, ended 14:11:19 env=wave+0, log /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b345/gen__s2r0/cbf_q00_s2.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b345/gen__s2r0/cbf_q00_s2 -- bash -c python3  | class=ROUTE-FAIL cause=FAIL_route
- 2026-12-09 14:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 586 unsigned rows, 7 changed since 2026-12-09 13:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-09 14:15 PST SMELL [SMELL-WATCH -> PLACE-S81-SVC, COORD; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t4_att 5_1_grt [GRT] epyc9: overflow 15722 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t4att_T4Q/gen/svc_hi_dsdv_svc_rs__t4_att/smell_review/5_1_grt-1209-1415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the struc
- 2026-12-09 14:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_c 5_1_grt [GRT] intel2: overflow 2771 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_su_c-2885082-5_1_grt-1209-1415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix n
- 2026-12-09 14:16 PST DIED [PLACE-S81-DSDV] ot-run oth-ubuntu-3363141-1796807173 on loved-redfish: rc=2 after 47421 s, ended 22:16:28 env=wave+0, log /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.sp/gen/dsdv_slice_lepe_mu_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.sp/gen/dsdv_slice_lepe_mu_C__t1 -- bash -c pytho | class=ROUTE-FAIL cau
- 2026-12-09 14:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, LEAF-REFUSED, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t1 s2close.queue [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/ot_s81sl_leaf__t1/kit/gen/ot_s81sl_leaf__t1/smell_review/s2close.queue-1209-1415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root
- 2026-12-09 14:17 PST RENDER [SMELL-WATCH -> PLACE-KV; cc COORD] 1 checkpoint render(s) started: so_1318002_short_9430d63fbb GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/PLACE-KV/hgi/v5A/kv3_hgi_v5/vis_review/grt-1209-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no 
- 2026-12-09 14:17 PST STATE [STACK-TOOLS -> COORD; cc DIE-QC] real M8 extraction complete: 119 of 119 types (13 types have no real M8 metal), copied to epyc14 LAYERS2/m8open/real/; DIE-QC told; strict opener (main 027ed9d9a41) can roll on all tiles. kit_wave fail() print commit 6fe90e64982: ot-push-main still running at this post.
- 2026-12-09 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-09 14:17 PST RENDER [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t2 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2_T2C/gen/svc_hi_dsdv_svc_rs__t2/vis_review/grt-1209-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.
- 2026-12-09 14:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 156 containers {'GRT-LABEL': 4, 'YOUNG': 54, 'NO-DATA': 26, 'KEEP': 44, 'PROGRESS': 5, 'PAUSED': 23}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 dsdv_slice_lepe_mu_C__t1 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 81933 at round 10 > 1000] ; epyc9 svc_hi_dsdv_svc_rs__t4_att 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 15722 at ro
- 2026-12-09 14:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] svc_hi_dsdv_svc_rs__t4_att: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: overflow 15722 at round 10 > 1000; grt rounds 2 overflow 5:23451 -> 10:15722). Label only, the job keeps running; no unchanged retry.
- 2026-12-09 14:18 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/HEAD-FIX/hd_turn_b_r/hd_turn_b/s2close: first {"tt_wns_ps": 189.58, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -36.9, "internal_hold_ends": 1, "port_hold_ends_parent": 2276, "passed": false} final {"tt_wns_ps": 189.58, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -36.9, "internal_hold_ends": 1, "port_hold_ends_parent": 2276
- 2026-12-09 14:18 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/sle_stm_v2__cl7b3062fa_1208070037/gen/sle_stm_v2__cl7b3062fa/s2close: first {"tt_wns_ps": 64.56, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -138.93, "internal_hold_ends": 1753, "port_hold_ends_parent": 3851, "passed": false} final 
- 2026-12-09 14:22 PST DIED [PLACE-S81-DSDV] ot-run oth-ubuntu-3542022-1796808253 on tolerant-swine: rc=2 after 46734 s, ended 14:22:56 env=wave+0, log /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus.sph/gen/dsdv_slice_lepw_mus_C__t1.launch.log, cmd: --priority die --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus.sph/gen/dsdv_slice_lepw_mus_C__ | class=ROUTE-FAIL cause=
- 2026-12-09 14:24 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 313 GB, top writers 4 h: QC-WIDEN 29 GB, moved 24 GB, SIGN-S81 18 GB, kw43-wave-1109n 10 GB, LEAF-REFUSED 8 GB | epyc7 freed 0 GB, top writers 4 h: QC-STAGE 14 GB, PLACE-S81-DSDV 14 GB, S81-DISPATCH 10 GB, HEAD-FIX 10 GB, S81-SVC 10 GB | epyc8 freed 0 GB, top writers 4 h: kw43-wave-1109n 15 GB, ot-jobs 12 GB, AUTO-CLOSE 10 GB, SIG
- 2026-12-09 14:28 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=sle_su_c rule=FINAL_OVERFLOW overflow=1587 hot=(1204,172)-(1247,215)um share=16% co) job 2b71f1cc1491

