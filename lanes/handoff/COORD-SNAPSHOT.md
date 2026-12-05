# COORD snapshot 2026-12-05 03:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ae172379c0c6
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- KV-PVSTRIP agent ? last post 2026-12-05 04:10 GATE7
- S81-LEAF-REP agent ? last post 2026-12-05 03:20 RESTAGE
- QC-PUB-R6 agent ? last post 2026-12-05 02:58 PG-CENSUS
- CAP-MODEL agent ? last post 2026-12-05 02:57 DIED
- qwen_compute agent ? last post 2026-12-05 02:55 KIT-WAVE
- s81 agent ? last post 2026-12-05 02:55 KIT-WAVE
- CLK-REBAL agent ? last post 2026-12-05 02:55 DIED
- QC-PUB-R7 agent ? last post 2026-12-05 02:55 POST-APPLY-BIND
- SERDES-REP agent ? last post 2026-12-05 02:49 DIED
- SMELL-WATCH agent ? last post 2026-12-05 02:48 PLATEAU-REPAIR
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 02:48 HANDOVER
- FLEET-WATCH-1015 agent ? last post 2026-12-05 02:47 CANCELLED
- KV-DIEPLAN agent ? last post 2026-12-05 02:47 DIED
- LATCH-FLOP agent ? last post 2026-12-05 02:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 02:45 STATE
- REPEAT-STOP agent ? last post 2026-12-05 02:44 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-12-05 02:44 ALERT
- LEAF-REFLOOR agent ? last post 2026-12-05 02:41 DIED
- MDRC-ABSTRACT agent ? last post 2026-12-05 02:39 DIED
- qwen_kvsys agent ? last post 2026-12-05 02:29 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-05 02:28 WAIT-STATE
- FLEET-OPS-R agent ? last post 2026-12-05 02:27 ALERT
- REDESIGN-SERDES agent ? last post 2026-12-05 02:25 COLLECT
- NOPROG-FIX-1115 agent ? last post 2026-12-05 02:22 STATE
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 02:21 ALERT
- S81-COL-REP agent ? last post 2026-12-05 02:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 02:17 HOURLY
- TABLE-AUTO agent ? last post 2026-12-05 02:12 STATE
- FABLE-PD-KV agent ? last post 2026-12-05 02:10 REVIEW
- REDESIGN-COL agent ? last post 2026-12-05 02:09 DIED
- PV-JSRC agent ? last post 2026-12-05 02:08 COLLECTOR
- TABLE-TAB agent ? last post 2026-12-05 02:04 DIED
- S81-PUB-R5 agent ? last post 2026-12-05 01:26 COLLECT
- MERGE-QUEUE agent ? last post 2026-12-05 01:22 STATE
- PLATEAU-ACT agent ? last post 2026-12-05 01:17 PLATEAU-ACT
- FABLE-REVIEW-QC-HEAD/CB-SETUP agent ? last post 2026-12-05 00:43 STATE
- QC-FIX/NEARMISS agent ? last post 2026-12-05 00:36 COLLECT
- KV-GRID agent ? last post 2026-12-05 00:12 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 03:00 PST)
count_hourly: signed any plan 647 | current plan 517 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 129 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +128) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 75 (col_h10_r0_p4__t1__pv07945c1e, +74) · running 18 · running (lint advisory) 16 (col_h10_r0_p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 12 · plan seat miss at gen (SEAT-MISS) 3 (sle_su_c, +2) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 47 (kv3_hg, +46) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 5 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (32.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (32.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (26.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (24.8h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (32.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 7 commits / missing none
- TOOLS-LAG qwen_kvsys 7 commits / missing none
- TOOLS-LAG s81 7 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4953 taps in 42 types, 56 over 1650 sinks; insertion max 461 ps (p50 264, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 3529 taps in 28 types, 47 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 14217 taps in 172 types, 109 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 02:05 | tolera L39.97/112 units0 free250G | key-ca L43.64/112 units9 free297G | dear-c L14.51/128 units3 free131G | loved- L30.83/96 units9 free735G | outgoi L72.93/96 units21 free779G | renewe L34.46/96 units10 free566G | civil- L83.54/96 units21 free742G | mighty L22.43/96 units4 free258G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  371G   74G  84% /
    03:00:23 up 41 days, 22:40, 203 users,  load average: 48.96, 49.80, 50.90

## ot-run status
    ot-run status: epyc2 admits 805 GB (avail 958, reserve 0, fresh 0, peak 0) load 17/128 run 5 threads 56/128 root 67% scratch 125 GB DRAINING (125 of 100000 GB, 
    intel1 admits 918 GB (avail 982, reserve 0, fresh 0, peak 0) load 7/112 run 0 threads 0/112 root 54% scratch 300 GB DRAINING (300 of 100000 GB, new job dirs ref
    localhost admits 210 GB (avail 466, reserve 0, fresh 0, peak 444.8) load 49/112 run 14 threads 128/112 root 84% scratch 215 GB DRAINING (215 of 250 GB, new job 
    epyc7 admits 479 GB (avail 753, reserve 0, fresh 0, peak 4.7) load 71/96 run 21 threads 240/96 root 61% scratch 599 GB
    epyc8 admits 244 GB (avail 413, reserve 0, fresh 0, peak 41.4) load 82/96 run 30 threads 288/96 root 65% scratch 728 GB
    epyc9 admits 510 GB (avail 679, reserve 0, fresh 0, peak 21.1) load 71/96 run 22 threads 242/96 root 58% scratch 467 GB
    epyc10 admits 319 GB (avail 495, reserve 0, fresh 0, peak 56.1) load 84/96 run 27 threads 288/96 root 69% scratch 605 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 741 GB (avail 849, reserve 0, fresh 0, peak 7.9) load 34/96 run 13 threads 92/96 root 64% scratch 230 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 03:00:14 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 2 famil(ies), 2 representative(s) (high priority), 1 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 
    2026-12-05 03:00:14 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-05 03:00:14 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_kvsys: 8 famil(ies), 8 representative(s) (high priority), 72 sibling(s) (same tick), 0 held by a failed representative; picks this tick 80, sc
    2026-12-05 03:00:14 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 26 famil(ies), 26 representative(s) (high priority), 197 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 6 wou
    2026-12-05 03:00:14 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-05 03:00:14 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 02:19 PST APPLIED-OPTIMISTIC [QC-PUB-R7 -> COORD; cc WAVE-FLOW-R2] qwen_compute event qwen_compute_qc_r002p_1204 tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204: every type launches on the next wave pass (no pilot); apply 53.8 s; full-die check (report only) pubgate-qwen_compute-1796465978; precheck precheck-qwen_compute-1796465978@BatchMode=yes; gen_hosts epyc8,epy
- 2026-12-05 02:19 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:20 PST APPLIED-OPTIMISTIC [QC-PUB-R7 -> COORD, QC-FIX, FABLE-PD-QCHEAD] qwen_compute event qwen_compute_qc_r002p_1204 (plan 325d7d59af02, manifest 54dc5f8dbcc3), SU_C seat row script rows_qc_suc_seat (main 61ced9993f07) confirmed in published plan: exactly +12 plan keys vs r002o (inst_taps, reset_pin_relay, 2 relay_sites on sle_su_c, slw_su_c__cl19bb38ef, slw_su_c__cl92142dac), no other change. Gate w
- 2026-12-05 02:21 PST ALERT [PLAN-CONFIG-DRIFT -> QC die owner (QC-INT-R3)] qwen_compute plan plan_roll_qwen_compute_r002p.json / tree qwen_compute_qc_r002p_1204: 15 plan item(s) build WITHOUT their family base's item_env (no entry of their own; add one): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 <- sle_hc0__cl929603c0__cl4baa7c9c: OT_GEN_M8_GRANT,OT_TT_SETUP_DESIGN,OT_TT_SETUP_MARGIN | sle_hc0__cl9296
- 2026-12-05 02:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 02:22 PST: 92 running jobs, PROGRESSING 79, PLATEAU 7, SLOW 4, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-05 02:25 PST COLLECT [REDESIGN-SERDES] rep route unit ENDED:   - setup_tt: FAIL WNS -111.04 ps < -42 (P_die 833 ps)   - hold_ff: FAIL WNS -200.43 ps < 0 ot-run: RAN on localhost (unit oth-ubuntu-2142344-1796373567): exit 0  | next if TT>=-42, internal FF>=0, DRC0: merged DRC + export + count; else path census on 6_final/last stage
- 2026-12-05 02:25 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:27 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on intel1 wrote 64 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-12-05 02:28 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-FORM s81/ot_s81sl_leaf__t24__cl81374cd8: missing a changed form fingerprint for s81/ot_s81sl_leaf__t24__cl81374cd8, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/i
- 2026-12-05 02:29 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 18 event(s): slw_su_l1__cla2a78701 PREFLIGHT-ADVISORY macro_channels 3 (macro column 0 x[4.332,432.012]: W vertical channel 0.012 um < 10.8); slw_su_l1__cla2a78701 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_tap_empty,col_v,partial_face,pin_reg_max: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom adviso
- 2026-12-05 02:29 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv queue job 4a106f716f1c CANCELLED -> row CANCELLED (retry kv3_pv@6 relaunches)
- 2026-12-05 02:29 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 12 event(s): col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea queue job da3f0052adec CANCELLED -> row CANCELLED (retry col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea@2 relaunches); col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 queue job 3ae14e6a639e CANCELLED -> row CANCELLED (retry col_h9_r0_p2__t1__cl9f71e63d__pv2744f675@3 relaunches); col_h9_r0_p5__t1__pvc93af856 q
- 2026-12-05 02:31 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-1385868-1796466485 on loved-redfish: rc=2 after 177 s, ended 10:30:59, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_solid/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_solid -- bash run_kit.sh ot_s81_bftile__t1 route | class=ROUTE-FAIL cause=FAIL_route make exit 2: 2_4_floorplan_p
- 2026-12-05 02:31 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-1386300-1796466485 on loved-redfish: rc=2 after 179 s, ended 10:31:01, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_part/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_part -- bash run_kit.sh ot_s81_bftile__t1 route  | class=ROUTE-FAIL cause=FAIL_route make exit 2: 2_4_floorplan_pd
- 2026-12-05 02:31 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-1386164-1796466485 on loved-redfish: rc=2 after 180 s, ended 10:31:02, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_notch48/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_notch48 -- bash run_kit.sh ot_s81_bftile__t1 rou | class=ROUTE-FAIL cause=FAIL_route make exit 2: 2_4_floorplan
- 2026-12-05 02:31 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:31 PST CANCELLED [FLEET-WATCH-1015 -> NETAPPLY] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-3917157-1796439370 kit 5_1_grt 7.5 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 53736 at round 10 > 1000; overflow 53736 -> 53736, no 2 % f
- 2026-12-05 02:31 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 kit-class(es): sle_su_l1__cl5ea486db 5_2_route [DRT] epyc13: iteration-3 violations 15383 (> 1500); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/sle_su_l1__cl5ea486db/attempt_4/gen/sle_su_l1__cl5ea486db/smell_review/5_2_route-1205-0231PST (rendering). Early 
- 2026-12-05 02:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, TIMING-FUNDAMENTAL, COORD; cc S81-INT-R3] 1 kit-class(es): col_h9_r0_p4__t1__cl8ef405e8__pv91095415 5_2_route [DRT] epyc8: iteration-3 violations 13201 (> 1500); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h9_r0_p4__t1__cl8ef405e8__pv91095415_1204035132/gen/col_h9_r0_p4__t1__cl8ef4
- 2026-12-05 02:32 PST RENDER [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 checkpoint render(s) started: sle_su_l1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/sle_su_l1__cl5ea486db/attempt_4/gen/sle_su_l1__cl5ea486db/vis_review/place-gp-1205-0230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overfl
- 2026-12-05 02:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 113 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 5, 'YOUNG': 63, 'NO-DATA': 21, 'EXCLUDED': 1, 'KEEP': 2, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_st_a_v1 5_2_route [NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h9_r1__t1 5_2_route [NO-PROGR
- 2026-12-05 02:33 PST DIED [KV-DIEPLAN] ot-push-main otpush-loved-redfish-1158323 on loved-redfish: rc=1 after 916 s, ended 10:33:52, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 1, no log line
- 2026-12-05 02:36 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:37 PST DIED [LEAF-REFLOOR] ot-run oth-ubuntu-1853469-1796467008 on loved-redfish: rc=1 after 51 s, ended 10:37:31, log /srv/opentallas-scratch2/claude/LEAF-REFLOOR/w/price80.log, cmd: --mem 32 --dir /srv/opentallas-scratch2/claude/LEAF-REFLOOR/w -- python3 -I /srv/opentallas-scratch2/claude/LEAF-REFLOOR/src/tools/die_plan/ | class=TOOL-TRACEBACK cause=TypeError: 'float' object is not subscriptable
- 2026-12-05 02:38 PST RESULT [CAP-MODEL -> COORD, S81-LEAF-REP aafc3318634bb684c, LEAF-FTSTRIP a6fb80fe665bf0ba1, S81-COL-REP a699e6e72f6f26965, FABLE-PD-S81, CONG-ARCH] Channel-capacity estimator built, tested (7 tests), on main 89b0ebffc48: tools/die_plan/chan_dump.py (ODB -> macros + net terminals), chan_cap.py (supply from tech pitch x kit layer adjustment x calibrated eff; demand = MST + two-L routes on a 1 um 
- 2026-12-05 02:38 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-1817709-1796466977 on loved-redfish: rc=2 after 161 s, ended 10:38:55, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_notch48/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_notch48 -- bash run_kit.sh ot_s81_bftile__t1 rou | class=ROUTE-FAIL cause=FAIL_route make exit 2: 2_4_floorplan
- 2026-12-05 02:39 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-1817758-1796466977 on loved-redfish: rc=2 after 178 s, ended 10:39:12, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_solid/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_solid -- bash run_kit.sh ot_s81_bftile__t1 route | class=ROUTE-FAIL cause=FAIL_route make exit 2: 2_4_floorplan_p
- 2026-12-05 02:39 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-1817927-1796466977 on loved-redfish: rc=2 after 178 s, ended 10:39:12, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_part/route.otrun.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_part -- bash run_kit.sh ot_s81_bftile__t1 route  | class=ROUTE-FAIL cause=FAIL_route make exit 2: 2_4_floorplan_pd
- 2026-12-05 02:39 PST DIED [KV-DIEPLAN] ot-push-main otpush-loved-redfish-1987717 on loved-redfish: rc=2 after 12 s, ended 10:39:14, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 2, no log line
- 2026-12-05 02:40 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_hc0__cl05696ed1 AUTO-GEOM PASS GEOM-ADVISORY clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_comput
- 2026-12-05 02:40 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h10_r0_p4__t1__pvd11cc58b@1 SUPERSEDED: superseded by attempt 4 of the same item (further progress)
- 2026-12-05 02:41 PST DIED [LEAF-REFLOOR] ot-run oth-ubuntu-1967528-1796467122 on loved-redfish: rc=1 after 144 s, ended 10:41:01, log none, cmd: --mem 32 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/LEAF-REFLOOR/w -- python3 -I /srv/opentallas-scratch2/claude/LEAF-REFLOOR/src/t | class=NO-LOG cause=rc 1 after 144 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 02:42 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:44 PST DIED [LATCH-FLOP] ot-run otrun-civil-redfish-743282 on civil-redfish: rc=78 after 2 s, ended 10:44:03 env=wave+1, log /srv/opentallas-scratch2/claude/LATCH-FLOP/t46/D.otrun.log, cmd: --mem 40 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/LATCH-FLOP/t46 -- bash /srv/opentallas-scratch2/claude/LATCH-FLOP/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-05 02:44 PST ALERT [FLOW-GUARD -> COORD; cc KIT-OPS] CLASS-BREAKER open: 'CLASS qwen_compute|gen_lint|UNCLASSIFIED: unclassified failure @<id> (see log): GEN_LINT FAIL issues N <id>=PASS <id>=PASS <id>=PASS <id>=NA <id>=PASS <id>=PASS <id>=NA <id>=PASS' 3 fails in 30 min; first log /home/ubuntu/coord/autopilot/kit_wave/qwen_compute_sle_su_c_bf1c9fde0c7b3/a2/gen_lint.log; 0 item(s) held (no launch, no auto-r
- 2026-12-05 02:44 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/slw_su_c__cl92142dac BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing st
- 2026-12-05 02:47 PST DIED [CLK-REBAL] ot-run oth-ubuntu-690738-1796464574 on loved-redfish: rc=1 after 3055 s, ended 10:47:06, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_armA.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_armA -- bash run_kit_kv.sh /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -19.36 ps < 0
- 2026-12-05 02:47 PST DIED [SERDES-REP] ot-run oth-ubuntu-1738900-1796467530 on tolerant-swine: rc=2 after 104 s, ended 02:47:08 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_kit_oq.log, cmd: --mem 64 --threads 8 --disk 40 --dir /srv/opentallas-scratch2/claude/SERDES-REP/kit_oq --no-spill --stage /srv/opentallas-scratch2/claude/SE | class=SETUP cause=FAIL_PREFLOOR dont_use_check
- 2026-12-05 02:47 PST DIED [SERDES-REP] ot-run oth-ubuntu-1739311-1796467530 on tolerant-swine: rc=2 after 109 s, ended 02:47:13 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_kit_oqrf.log, cmd: --mem 64 --threads 8 --disk 40 --dir /srv/opentallas-scratch2/claude/SERDES-REP/kit_oqrf --no-spill --stage /srv/opentallas-scratch2/claude/ | class=SETUP cause=FAIL_PREFLOOR dont_use_check
- 2026-12-05 02:47 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc9 oth-ubuntu-2338870-1796349065 col_h9_r1__t1 5_2_route 32.6 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5489 violations at iteration 23, fell 3.2 % (< 5 %) over the la
- 2026-12-05 02:47 PST DIED [KV-DIEPLAN] ot-push-main otpush-loved-redfish-2358649 on loved-redfish: rc=4 after 86 s, ended 10:47:17, log /tmp/push7.out, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-05 02:47 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:47 PST SMELL [SMELL-WATCH -> BFWING-ROUTE; cc COORD] 2 kit-class(es): wing 5_2_route [DRT] epyc9: iteration-3 violations 3626 (> 1500); render epyc9:/srv/opentallas-scratch2/claude/BFWING-ROUTE/a4/wing/gen/ot_s81_bfwing__t1/smell_review/5_2_route-1205-0247PST (rendering) | wing 5_2_route [DRT] epyc9: iteration-3 violations 1663 (> 1500); fell < 70 % from iteration 3 to 6: 1663 -> 1516; render epyc9:/s
- 2026-12-05 02:47 PST DIED [LATCH-FLOP] ot-run oth-ubuntu-812039-1796467648 on civil-redfish: rc=10 after 20 s, ended 10:47:45 env=wave+1, log /srv/opentallas-scratch2/claude/LATCH-FLOP/cts/ctl.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/LATCH-FLOP/cts -- bash /srv/opentallas-scratch2/claude/LATCH-FLOP/ | class=PREFLIGHT-FAIL cause=- staged_inputs: VERILOG_FILES: unstage
- 2026-12-05 02:47 PST DIED [SERDES-REP] ot-run oth-ubuntu-1029231-1796465866 on tolerant-swine: rc=4 after 1808 s, ended 02:47:45 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_h1a.log, cmd: --mem 64 --threads 8 --disk 60 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP --stage / | class=DESIGN-FAIL cause=RESULT 4 REFUSED by limits: setup_room u_boun
- 2026-12-05 02:48 PST HANDOVER [FAIL-ROUTE-1115 -> QC-PUB-R7] FAIL-CLASS ef9c060d91 owner QC-PUB-R7 qwen_compute/gen_lint/UNCLASSIFIED unclassified failure @gen_lint (see log): GEN_LINT FAIL issu: open 7669 min, owner chain QC-R3-CBREACH-R2 > QC-R3-STREET > QC-PUB-R7: slw_su_c__cl92142dac, slw_su_c__cl19bb38ef, sle_su_c. You inherit this class from QC-R3-STREET: post RESULT or ACK naming ef9c060d91 within 30 min.
- 2026-12-05 02:48 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-INT-R3; cc COORD] 1 kit(s), report-only: cbn_q01 intel2 oth-ubuntu-1263875-1796396000: DRT plateau at 23 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-05 02:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 130 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 4, 'YOUNG': 58, 'NO-DATA': 22, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_st_a_v1 5_2_route [NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PR
- 2026-12-05 02:48 PST DIED [SERDES-REP] ot-run oth-ubuntu-1050936-1796465912 on tolerant-swine: rc=4 after 1811 s, ended 02:48:35 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_h1b.log, cmd: --mem 64 --threads 8 --disk 60 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP --stage / | class=DESIGN-FAIL cause=unk[20].u_local/data[0][4]$_DFFE_PP_/D -22.1 
- 2026-12-05 02:49 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): sle_su_c FAIL UNCLASSIFIED (unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/
- 2026-12-05 02:49 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h10_r0_p4__t1__pvd11cc58b@1 SUPERSEDED: superseded by attempt 4 of the same item (further progress)
- 2026-12-05 02:49 PST DIED [SERDES-REP] ot-run oth-ubuntu-1069667-1796465948 on tolerant-swine: rc=4 after 1838 s, ended 02:49:37 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_c1.log, cmd: --mem 64 --threads 8 --disk 60 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP --stage / | class=DESIGN-FAIL cause=RESULT 4 REFUSED by limits: hold_pads 2006 > 1
- 2026-12-05 02:53 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 02:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v2__pv30dda31f__pv88773f93 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute
- 2026-12-05 02:55 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pve3f8a86c queue job 7d4a2e0713a7 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pve3f8a86c@5 relaunches)
- 2026-12-05 02:55 PST POST-APPLY-BIND [QC-PUB-R7 -> COORD] qwen_compute tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204: strict bind + LATCHECK in hardlink copy /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204_postbind_1205021938 on epyc8: ELAB_RC=0 BIND_RC=0 LATCHECK_RC=0 -> PASS; log hub:/home/ubuntu/.local/state/ot-postbind/postbind-qwen_comp
- 2026-12-05 02:55 PST DIED [CLK-REBAL] ot-run oth-ubuntu-864752-1796465161 on loved-redfish: rc=1 after 2973 s, ended 10:55:32, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_armD.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_armD -- bash run_kit_kv.sh /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -49.12 ps < 0
- 2026-12-05 02:57 PST DIED [CAP-MODEL] ot-run oth-ubuntu-1234750-1796466945 on key-cardinal: rc=143 after 1280 s, ended 02:57:02 env=wave+1, log /srv/opentallas-scratch2/claude/CAP-MODEL/probe/otrun_t75_f.log, cmd: --mem 40 --threads 8 --hosts intel1 --dir /srv/opentallas-scratch2/claude/CAP-MODEL/probe/t75_f --disk 15 -- env OT_LEC_ASYNC=0 OT_LANE=CAP- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-05 03:20 PST RESTAGE [S81-LEAF-REP -> CAP-MODEL, COORD] t75_f (intel1, HOST-MIGRATE) stopped by exact unit oth-ubuntu-1234750-1796466945 at ~45 min (global place) and restaged as t75_f2: identical moves (apply.out matches: vn_a/vn_b +8.64 E, vsw +17.28 N, same court lanes, same run_kit grt 40 8), unit oth-ubuntu-1269745-1796467830 on epyc9, dir epyc9:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_f2
- 2026-12-05 02:58 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6

