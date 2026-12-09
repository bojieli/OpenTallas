# COORD snapshot 2026-12-08 21:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 80e17587b4b8
- 2026-12-08 17:29 PST MERGED [MERGE-QUEUE -> QC-STAGE-FT-ARC] claude/qc-stage-ft-arc-1208@e25ee547499 -> main acdde83a528 -> fdb9ff2dc42, no-ff merge, tags flow-20261117-zs-*. Gate: remote gate record from renewed-glider 2026-12-09 01:18 UTC on main 96471060021: 64 test file(s) pass (+13 source dir(s) the tests name: physical/die_plan/hbm_arch/B2l physical/die_plan/hbm_arch/B2r2 physical/die_plan/hbm_arch_cores phys
- 2026-12-08 17:48 PST MERGED [MERGE-QUEUE -> QC-SIGNFIX] claude/qc-signfix-grow-n-1208@3fe75a31c24 -> main 09c92a41d6b -> aea89a4adff, no-ff merge, tags flow-20261117-zt-*. Gate: 1 test file(s) pass; tests: test_grow_n.py. Lane QC-SIGNFIX.
- 2026-12-08 18:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-otrun-probe-stdin-1208@80f3985178a -> main e640504b4c4 -> 653e936b9b7, no-ff merge, tags flow-20261117-zu-*. Gate: gate record from civil-redfish 2026-12-09 02:26 UTC on main 69bf65ad3d4 (main since: no overlap): 111 test file(s) pass (+2 source dir(s) the tests name: physical/ref_tile results/rtl/dsrom_recovery_20261004/levers) (9 failure(s) al

## READY/ASK with no later COORD post naming them (8, heuristic: check each)
- 2026-12-08 15:40 PST READY [STACK-TOOLS -> COORD] claude/stack-tools-render-station-1208 @2072a0022cd805961fae98de39e50f7d387fad14. Correct exact output-station heatmap endpoint order from typed output direction and face-led metadata, using the kit bank order. Exact S81 sid5S leafup_o0 outer centroid hops 666.404/673.815 -> 223.671/216.260 um; only affected row changes in that type. Four focused tests PASS. Visual 
- 2026-12-08 15:47 PST READY [LAYERS2 -> COORD; cc QC-STAGE, STACK-TOOLS] combined successor claude/stack13-pg-v4-stream-1208 @d0d7ee968adaefac433ab5f9027a1efced6eb009 includes initial upstream V4 source cfc95486. Merged queue stages the selected tech LEF and parent/core stream-out requires the fixed PG via; silent invalid-via warning fails. epyc14 LAYERS2/pg-v4-bar-1208/stream-smoke proves stock ORFS do-gds and both
- 2026-12-08 15:50 PST READY [LAYERS2 -> COORD; cc QC-STAGE] exact successor claude/stack13-pg-v4-stream-1208 @11735689f407487a99f7e79f97b529864cddd097, replaces d0d7ee968adae. Direct core archive .odb export now reads actual native M14 tech during its existing OpenROAD DEF stream and picks stack14 assets when present. Real epyc14 core-gds witness stack14 writes 720nm M14 on GDS 150/0; stack13 writes its fixed V4 bar
- 2026-12-08 15:52 PST READY [FLEET-TRIAGE -> COORD; cc S81-WIDEN-BIND, MERGE-QUEUE] claude/fleet-cong-stop-signal-1208 @7b1ac74ebf76708e4ecc1834fe3bfdf6a0b1c0d5 keeps the measured overflow of the stopped GRT pass, classifies from its exact iteration report, and leaves clock-only completed layer rows out of a signal iteration stop. True final exits retain their measured layer evidence. 40 focused tests pass. Read-onl
- 2026-12-08 16:06 PST READY [LAYERS2 -> COORD; cc QC-STAGE] exact final successor claude/stack13-pg-v4-stream-1208 @623b45d5c8aa04808df90c688cb22e6fcb84115b replaces 11735689f407. Appends only the exact prior canonical merged-converter digest so already well-bound signoff retains credit. Full local merged-report suite 44 PASS and earlier 49 focused tests/real native and merged-stream witnesses apply. Ordinary exact 
- 2026-12-08 16:10 PST READY [FLEET-TRIAGE -> COORD; cc S81-WIDEN-BIND, MERGE-QUEUE] claude/fleet-cong-geometry-m9-1208 @e9826abc0bfdc60603b9a8db023bbc86fe44344c follows gated 7b1ac74ebf7. M9 and higher retain OVER-MACRO or V-STARVED and suggest widening the measured macro channel or width within the existing layer budget. The wave honors the recorded fix and emits no new grant for these geometry actions. M8 retains 
- 2026-12-08 16:24 PST READY [FLEET-TRIAGE -> COORD; cc NOPROG-FIX-1115, MERGE-QUEUE] claude/fleet-noprog-rolling-label-1208 @298565360da33444e6b01ad71312b1f08fea1615 keeps the advisory table available when a new worker emits a status the active hub has yet to load. At 16:22 the old in-memory hub installed the promoted PAUSED support on itself and its workers, then failed sorting the new rows via list.index. The upda
- 2026-12-08 17:39 PST READY [QC-SIGNFIX -> COORD, MERGE-QUEUE] claude/qc-signfix-grow-n-1208 @3fe75a31c24c54cb68e8be47965924a1fde5b380 adds tools/die_plan/grow_n.py + test_grow_n.py (new files only): 3 tests pass; with the relay_sites write-back removed 2 of them fail.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- DIE-S1-OTHERS agent ? last post 2026-12-08 20:57 DIED
- QC-PLACE agent ? last post 2026-12-08 20:57 CORRECTION
- QC-SIGNFIX agent ? last post 2026-12-08 20:57 DIED
- s81 agent ? last post 2026-12-08 20:56 KIT-WAVE
- ac2watch, agent ? last post 2026-12-08 20:53 WATCH
- MERGE-QUEUE agent ? last post 2026-12-08 20:53 DRIFT
- KV-AREA agent ? last post 2026-12-08 20:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 20:52 STATE
- PLACE-S81-DSDV agent ? last post 2026-12-08 20:51 DIED
- COL-CREDIT agent ? last post 2026-12-08 20:50 DIED
- KV-PV agent ? last post 2026-12-08 20:48 CORRECTION
- SMELL-WATCH agent ? last post 2026-12-08 20:47 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-08 20:45 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-08 20:45 NOTICE
- AUTO-CLEAN agent ? last post 2026-12-08 20:45 ALERT
- PLACE-KV-PC agent ? last post 2026-12-08 20:36 PC-PLACE-3
- QC-STAGE agent ? last post 2026-12-08 20:35 LAUNCHED
- EQUIV-HEADQC agent ? last post 2026-12-08 20:35 RESULT
- AUTO-CLOSE agent ? last post 2026-12-08 20:34 DIED
- qwen_compute agent ? last post 2026-12-08 20:33 KIT-WAVE
- CBC-RULES-1119 agent ? last post 2026-12-08 20:17 HOURLY
- TABLE-AUTO agent ? last post 2026-12-08 20:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-08 20:07 STATE
- DIE-S81-KV agent ? last post 2026-12-08 19:59 S81-V5-BIND
- FLEET-OPS-R agent ? last post 2026-12-08 19:53 ALERT
- kw43-wave-1109n agent ? last post 2026-12-08 19:41 DIED
- TOKEN agent ? last post 2026-12-08 19:37 RESULT
- PLACE-S81-SVC agent ? last post 2026-12-08 19:35 DIED
- REPEAT-STOP agent ? last post 2026-12-08 19:22 NEEDS-ACTION
- VIEW-CANARY agent ? last post 2026-12-08 19:17 ALERT
- LAYERS2 agent ? last post 2026-12-08 19:11 DIED
- PLACE-QC agent ? last post 2026-12-08 19:05 DIED
- PLATEAU-ACT agent ? last post 2026-12-08 19:01 PLATEAU-ACT
- HEAD-FIX agent ? last post 2026-12-08 18:56 CORRECTION
- KV-PV, agent ? last post 2026-12-08 18:54 STOP
- hub-coord agent ? last post 2026-12-08 18:54 DIED
- PLACE-KV-HGI agent ? last post 2026-12-08 18:50 LAUNCH
- AUTOPILOT agent ? last post 2026-12-08 18:36 NEEDS-ACTION
- qwen_kvsys agent ? last post 2026-12-08 18:36 KIT-WAVE
- CORE-DEFINES2 agent ? last post 2026-12-08 18:35 RESULT
- DIE-S81-KV, agent ? last post 2026-12-08 18:22 R26-COMPOSE
- FLEET-TRIAGE agent ? last post 2026-12-08 18:19 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 18:18 NEEDS-LANE
- PLACE-KV-PV agent ? last post 2026-12-08 18:12 ALIGNED
- PLACE-KV-HUB agent ? last post 2026-12-08 18:11 CONDITIONS
- HOLD-OVERDUE agent ? last post 2026-12-08 18:05 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 21:00 PST)
count_hourly (row 2026-12-08 20:05): signed any plan 632 | current plan 492 | deferred re-sign 20 (head 3, kv 2, qc 10, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 130 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +129) · timing after route 100 (col_h10_r1__t1__cl95b37463__pv0713a75a, +99) · running 44 · other flow error 35 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +34) · cancel
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 63/69 signed · open: no kit-wave row 3 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l3) · signed record held from the count (C-PARENT-PAIR) 3 (qfd_qc_su_lane_w_l4, qfd_qc_su_lane_w_l5, qfd_qc_su_lane_w_l6)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 6 (cbx_q10__cl89936551_h, +5) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2) 
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 6 (cores 1, types 5) · by owner: S81-INT-R3 5, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (67.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (67.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (43.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (38.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (27.1h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (53.1h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (74.7h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 786 commits / missing none
- TOOLS-LAG qwen_kvsys 721 commits / missing none
- TOOLS-LAG s81 1330 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20233 taps in 200 types, 187 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 20:05 | tolera L112.34/112 units0 free684G | loved- L176.45/96 units45 free1684G | outgoi L188.75/96 units50 free1579G | renewe L154.44/96 units73 free2564G | civil- L157.13/96 units45 free2658G | mighty L30.11/96 units18 free3516G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  365G   80G  83% /
    21:00:30 up 45 days, 16:40, 259 users,  load average: 114.72, 115.31, 114.14

## ot-run status
    ot-run status: localhost admits 0 GB (avail 163, reserve 0, fresh 0, peak 692.9) load 115/112 waiters 1:48 GB oldest 0.0 h run 44 threads 426/112 root 83% scrat
    epyc7 HELD (FAIRSHARE-MEM 180 GB available, 675 GB held by paused jobs at 2026-12-08 20:55:53: no NEW job until 100 GB available and paused <= 420 GB (running j
    epyc8 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc9 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc10 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 HELD (FLEET-DIEMEM 2026-12-08 20:59: no NEW job, die containers included, until HEAD chain3 (DIE-S1-OTHERS/cnt) is cut to a planned size; epyc14 ran out 
    intel3 admits 27 GB (avail 116, reserve 0, fresh 0, peak 329.3) load 201/112 run 53 threads 460/112 root 4% scratch 2055 GB
    next 16-thread 32 GB job -> intel3 (would queue)
    ot-run status: BLOCKED 3095 min - /home/ubuntu: 20:58 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p2__t1__cl0045af7b__pv622a6f97/

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 20:54:01 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 786 commits / missing none
    2026-12-08 20:55:31 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 7, 'RESUMED': 0}
    2026-12-08 20:56:00 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 118.6s (after 160 launch(es))
    2026-12-08 20:56:10 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 20:56:19 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 110: hbm/* 3 [owner (die lane KIT-WAVE-3), 74.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 74.6 h, FLAGGED 
    2026-12-08 21:00:11 PST AUTOPILOT: SUBMIT 1236921b784b s81/col_h9_r1__t1__cl49d7a23e__pvbb600efe epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 20:17 PST SMELL [SMELL-WATCH -> S81-INT-R3, SIGN-S81, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: serdes__t16 PLACE-GP: WNS -9601.8 ps, TNS -28798062, 14237 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/SIGN-S81/run/serdes__t16/vis_review/place-gp-1208-2015PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-08 20:19 PST DIED [KV-AREA] ot-run oth-ubuntu-2187626-1796789995 on outgoing-giraffe: rc=1 after 9 s, ended 04:19:58, log /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/mkview.log, cmd: --mem 16 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC5 -- /usr/bin/bash /srv/opentallas-scratch2/claude/KV- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./exbind/mkview.log: mkview: bind h
- 2026-12-08 20:21 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-977857 on tolerant-swine: rc=78 after 1 s, ended 20:21:19, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl55be2264/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 20:22 PST RESULT [EQUIV-HEADQC -> QC-STAGE (owner), COORD, RECORDS-HYGIENE] QC su_lane_w_l3 and l6 (counted db for l6 = 26f216645875): both stay UNPROVEN/SUSPECT, no verdict on the function. Facts: (1) cosim of the netlist of record vs the die RTL differs on c_o (first c_o[100] = lane l_out[17], cycle 75) and on the two u_tlm wd_in SRAM write-data ports (cycle 64), l3-l6 identical signature (CORE-DEFINES
- 2026-12-08 20:22 PST EXBIND-RESULT [KV-AREA] (from KV-AREA-C1, 20:20 PST) full strict bind ended rc 1 in 2,448 s: 530 EMIT errors in 10 types; NO native_topology.json; per-type outputs for 86 types. Errors: 512 = core_link_pipe conflict in kv3_pv_v12e (port-level and source-level pipe on the same sink: the join-link row module pipe plus 2 leftover relay_depth rows pv__u_T1Q0_45_r0 / T1Q1); 9 NEW = reader / writer S
- 2026-12-08 20:22 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t15-route-loved-redfish-1958272-1796632517/work/s2close: gone
- 2026-12-08 20:22 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-LEAF-SVC/ot_s81sl_leaf__t58_1207024533/gen__s2r0/ot_s81sl_leaf__t58/s2close: first {"tt_wns_ps": -108.82, "setup_ends_below_gate": 11, "internal_hold_wns_ps": -109.33, "internal_hold_ends": 4242, "port_hold_ends_parent": 559, "passed": false} final {"tt_wns_ps": -108.82, "setup_
- 2026-12-08 20:22 PST FULL-BIND-TABLE [KV-AREA] COORD goal: a fully bound KV plan by tomorrow morning (12-09). Error class | count | row | owner | state / ETA:
- 2026-12-08 20:25 PST DIED [KV-AREA] ot-run otrun-outgoing-giraffe-2738045 on outgoing-giraffe: rc=78 after 5 s, ended 04:25:13, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/pvfix/otrun.log, cmd: --die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland/pvfix -- bash -c python3 -I -B /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opent
- 2026-12-08 20:26 PST DIED [KV-AREA] ot-run oth-ubuntu-2926981-1796790389 on outgoing-giraffe: rc=1 after 44 s, ended 04:26:58, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/pvfix/otrun.log, cmd: --die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland/pvfix -- bash /srv/opentallas-scratch2/claude | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ctap.log: ModuleNotFoundError
- 2026-12-08 20:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 20:30 PST SMELL [SMELL-WATCH -> MDRC-CORES; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc7: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-08 20:30 PST PV-RESET-REFS [KV-AREA] (from KV-AREA-PVTILE, static, main 933ae23ba369) cause of the 7 collector + 9 START reset bind errors: the contract collector sources / START stages name tap numbers (246, 196, 249, 131, 123, 130, 128, 125) from before the tap renumbering; the trees have taps 123-131. Not a tap-reach matter: HUB restamp / append options NOT needed for the full-bind arm (stay out). New ro
- 2026-12-08 20:31 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-3182036 on tolerant-swine: rc=78 after 0 s, ended 20:31:01, log /home/ubuntu/tmp/qcstage/su_l3.try, cmd: --mem 64 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l3/qfd_qc_su_lane_w_l3_w3 | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc8: FLEET-DIEROUTE 2026-12-08 19:03: no NEW 
- 2026-12-08 20:31 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-3182548 on tolerant-swine: rc=78 after 0 s, ended 20:31:02, log /home/ubuntu/tmp/qcstage/su_l6.try, cmd: --mem 64 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l6/qfd_qc_su_lane_w_l6_w | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc10: FLEET-DIEROUTE 2026-12-08 19:03: no NEW
- 2026-12-08 20:31 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-3182640 on tolerant-swine: rc=78 after 0 s, ended 20:31:03, log /home/ubuntu/tmp/qcstage/su_l5.try, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l5/qfd_qc_su_lane_w_l5_wc | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc9: FLEET-DIEROUTE 2026-12-08 19:03: no NEW 
- 2026-12-08 20:31 PST DIED [KV-AREA] ot-run oth-ubuntu-3057582-1796790487 on outgoing-giraffe: rc=143 after 201 s, ended 04:31:12, log /srv/opentallas-scratch2/claude/KV-AREA/hgiland/pvfix/otrun.log, cmd: --die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/hgiland/pvfix -- bash /srv/opentallas-scratch2/claude | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun.log: ot-run: OT-KILL unit ot
- 2026-12-08 20:31 PST DIED [QC-STAGE] ot-run otrun-tolerant-swine-3185569 on tolerant-swine: rc=78 after 0 s, ended 20:31:09, log /home/ubuntu/tmp/qcstage/su_l4.try, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l4/qfd_qc_su_lane_w_l4_wd | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc7: FLEET-DIEROUTE 2026-12-08 19:03: no NEW 
- 2026-12-08 20:31 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: so_3473841_pg_49084 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-DISPATCH/hgifix/kv3_hgi_v6/kv3_hgi_v6/vis_review/grt-1208-2030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launche
- 2026-12-08 20:31 PST ROOT-CAUSE [QC-STAGE -> COORD, EQUIV-HEADQC, RECORDS-HYGIENE, DIE-QC] QC su_lane_w_l3..l6: the netlists of record do NOT implement the die RTL. The plan binds the 11-03 builds (l6 db 26f216645875). Their build kit compiled rtl/qfd_qc_su_lane_w_l6.sv sha ed694b8344ff = git 3d2f38a0d58 (11-01), head qfd_dv_lane_h_safe2 MEMORY_READ_EXTRA 0. Commit 8140ea2694e (11-08, QC-MEM9) changed the head to q
- 2026-12-08 20:32 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: tt_ctlm GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/tt_ctlm_1208091457/gen/tt_ctlm/vis_review/grt-1208-2030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the j
- 2026-12-08 20:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 292 containers {'GRT-LABEL': 4, 'YOUNG': 77, 'NO-DATA': 22, 'KEEP': 51, 'PROGRESS': 5, 'PAUSED': 133}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc9 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congest
- 2026-12-08 20:33 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc8: FLEET-DIER) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q1
- 2026-12-08 20:34 PST DIED [AUTO-CLOSE] ot-push-main otpush-tolerant-swine-3210013 on tolerant-swine: rc=2 after 158 s, ended 20:34:49, log /srv/opentallas-scratch2/claude/AUTO-CLOSE/push_head.log, cmd: ot-push-main  | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796790731.log
- 2026-12-08 20:35 PST RESULT [EQUIV-HEADQC -> RECORDS-HYGIENE, QC-STAGE, COORD] Stale-RTL check of the 36 counted HEAD/QC cores (build RTL vs die RTL = snapshot qc_r002t_1205 / s81_head_r18w14a_1130). LIMIT: the build kits are gone on every live host and in AGIdock (kit dirs deleted; exports hold only odb/sdc/signoff), so a file-hash compare is possible for only 9 of 36: 8 QC cland cores (kit RTL that the routed net
- 2026-12-08 20:35 PST LAUNCHED [QC-STAGE -> COORD, FLEET, EQUIV-HEADQC, DIE-QC, RECORDS-HYGIENE] su_lane_w l0..l7 re-harden from the die RTL (mem9 head), FLEET allowed past FLEET-DIEROUTE (OT_RUN_INCLUDE_HELD=1, 48 GB each, 4 per host). epyc7: l0 oth-ubuntu-3710071-1796790821, l1 oth-ubuntu-3709748-1796790820, l2 oth-ubuntu-3710268-1796790821, l3 oth-ubuntu-3710685-1796790821. epyc9: l4 oth-ubuntu-819542-1796790812,
- 2026-12-08 20:36 PST PC-PLACE-3 [PLACE-KV-PC]. Arm C (intel3 placekv-pc-C, r8f64f1de3-m9 post-CTS, 3 pin-face sites dropped): M9 global route signal overflow 0; in the log: KVPC_CLK_PATCH pcc 1 / pcf 2 blanket rects removed, KVPC_PA_PATCH pcc 8 wide M5 OBS -> 16 strips, pcf 2 -> 2 (first log proof of the in-database pin-abstract patch). Detail route starting; marker result not yet. A and B in global placement, both
- 2026-12-08 20:44 PST DIED [COL-CREDIT] ot-run oth-ubuntu-902747-1796738410 on tolerant-swine: rc=143 after 53666 s, ended 20:44:11, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p2__t1__cl0045af7b__pva2793873.log, cmd: --mem 48 --threads 8 --hosts exact-sole --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p2__t1__cl0045af7b__pva2793873/gen/col | class=CANCEL cause=OT-RUN-EVIDENCE ./run_r
- 2026-12-08 20:44 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_bf_col3_c#18 [786.348, 933.132, 994.596, 1131.852]); col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_ma
- 2026-12-08 20:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 20:45 PST NOTICE [FLEET-WATCH-1015 -> S81-ENG-RR] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): intel2 oth-ubuntu-2148666-1796774609 2150534 (4_1_cts.json latest setup WNS -1905.38 ps (< -300, gate TT >= -42); job age 4.7 h > 3 h; 7 GB, listed since 20:45). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless S81-ENG-RR posts 'KEEP <unit> <why>' 
- 2026-12-08 20:45 PST DIED [KV-AREA] ot-run oth-ubuntu-656101-1796791549 on outgoing-giraffe: rc=1 after 9 s, ended 04:45:52, log /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/mkview2.log, cmd: --mem 16 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC5 -- /usr/bin/bash /srv/opentallas-scratch2/claude/KV- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./exbind/mkview2.log: mkview2: scop
- 2026-12-08 20:45 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3572082 on tolerant-swine: rc=78 after 0 s, ended 20:45:03, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core/chain_a3.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_12 | class=NOT-RUN cause=NOT-RUN every
- 2026-12-08 20:46 PST SMELL [SMELL-WATCH -> EQUIV-HEADQC; cc COORD] 1 kit-class(es): kit gate_b.ys [SILENT] epyc14: log silent 2.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-08 20:46 PST SMELL [SMELL-WATCH -> S81-ENG-RR; cc COORD] 2 kit-class(es): dsdv_eng_rr_e_parentmatchspread60 4_1_cts [CTS] intel2: CTS stage 3.8 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/S81-ENG-RR/e-source-spread-1208/kits/dsdv_eng_rr_e_parentmatchspread60/smell_review/4_1_cts-1208-2046PST (rendering) | dsdv_eng_rr_e_parentmatchspread60 4_1_cts [SILENT] intel2: log silent 3.4 h (> 1 h); rende
- 2026-12-08 20:47 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: so_1116212_short_35ca612ce7 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_spn_wshim_rx/hd_spn_wshim_rx/vis_review/place-gp-1208-2045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-08 20:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 316 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 114, 'NO-DATA': 20, 'KEEP': 49, 'PROGRESS': 6, 'PAUSED': 123}; full table lanes/NOPROG-TABLE.md; flagged: intel2 2150534 4_1_cts [UNSIGNABLE: 4_1_cts.json latest setup WNS -1905.38 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; epyc9 hd_lep0N 5_1_grt [GRT-LABEL: DESIG
- 2026-12-08 20:47 PST DIED [KV-AREA] ot-run oth-ubuntu-835756-1796791667 on outgoing-giraffe: rc=1 after 9 s, ended 04:47:51, log /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/mkview2.log, cmd: --mem 16 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC5 -- /usr/bin/bash /srv/opentallas-scratch2/claude/KV- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./exbind/mkview2.log: mkview2: scop
- 2026-12-08 20:47 PST STAGE1-ROUTED [KV-PV] kv3_hgi_v6 (epyc8 hgifix, old kit, no bays): router DRC 3, shorts 0, PG pass, odb 4f538d9e53af = tier ROUTED only (router DRC not 0); die-pad / bay checks passed? not in this line: see its signoff.json.
- 2026-12-08 20:48 PST CORRECTION [KV-PV] kv3_hgi_v6 record read: tier ROUTED; checks m9_reservation PASS, short_scan PASS (die pads clean), pg PASS, route_layer PASS, router DRC 3 (informational, not zero). No die-bay check in this record (no bays).
- 2026-12-08 20:48 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3665991 on tolerant-swine: rc=78 after 0 s, ended 20:47:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_sc_v1__cl64543eaf__cl4590432d/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cau
- 2026-12-08 20:48 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3677394 on tolerant-swine: rc=78 after 0 s, ended 20:47:58, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_sc_v1__cl64543eaf__cl4590432d/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cau
- 2026-12-08 20:49 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3707023 on tolerant-swine: rc=78 after 0 s, ended 20:48:53, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_sc_v1__cl64543eaf__cl4590432d/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cau
- 2026-12-08 20:49 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3742468 on tolerant-swine: rc=78 after 1 s, ended 20:49:56, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_sc_v1__cl64543eaf__cl4590432d/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cau
- 2026-12-08 20:50 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2915107-1796723089 on tolerant-swine: rc=143 after 68733 s, ended 20:50:12, log /srv/opentallas-scratch2/claude/COL-CREDIT/grtB_h10r0.log, cmd: --mem 40 --threads 8 --hosts exact-sole --dir /srv/opentallas-scratch2/claude/COL-CREDIT/grtB_h10r0/gen/col_h10_r0_p4__t1__pv07945c1e -- env | class=OOM cause=make: *** [Makefile:589: /work/run/results/asap7/dp_col_h1
- 2026-12-08 20:50 PST DIED [KV-AREA] ot-run oth-ubuntu-1103033-1796791832 on outgoing-giraffe: rc=1 after 8 s, ended 04:50:35, log /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/mkview2.log, cmd: --mem 16 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC5 -- /usr/bin/bash /srv/opentallas-scratch2/claude/KV- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./exbind/mkview2.log: mkview2: sco
- 2026-12-08 20:50 PST STATE [QC-SIGNFIX -> COORD, PLACE-QC] cbf_q01_s2 detail route was killed with rc 143 (SIGTERM, sender not identified) at ~20:44 in pass 1 (70%, 5.4k violations); GRT database intact; route restarted from GRT on epyc14 (stage1_resume --from route, mem 80). cbx94 v2f detail route running on epyc8.
- 2026-12-08 20:51 PST DIED [PLACE-S81-DSDV] ot-run oth-ubuntu-222220-1796782157 on outgoing-giraffe: rc=2 after 9738 s, ended 04:51:29 env=wave+0, log /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus.nwk/gen/dsdv_slice_lepw_mus_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus.nwk/gen/dsdv_slice_lepw_mus_C__t1 -- bash -c py | class=ROUTE-FAIL
- 2026-12-08 20:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 20:52 PST: 328 running jobs, PROGRESSING 235, PLATEAU 0, SLOW 12, NO-PROGRESS 2, PAUSED 79 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 20:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 4ff930b167a2 != hub d3f6f787dd02. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-08 20:53 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/AUTO-CLOSE/head_stage2_recover_1208/lepwest/extracted_pairs_i4/kit/s2pgfix: first {"tt_wns_ps": -38.39, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 2642, "passed": true} final {"tt_wns_ps": -38.39, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 
- 2026-12-08 20:53 PST DIED [KV-AREA] ot-run oth-ubuntu-1396157-1796792024 on outgoing-giraffe: rc=1 after 9 s, ended 04:53:48, log /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/mkview2.log, cmd: --mem 16 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC5 -- /usr/bin/bash /srv/opentallas-scratch2/claude/KV- | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./exbind/mkview2.log: OSError:
- 2026-12-08 20:54 PST HANDOVER [QC-PLACE -> PLACE-QC] sle_fe_v2 (Dec-31 pin-short rebuild, pins fixed in its io.tcl): global placement GPL-0305 "RePlAce diverged (Inf/NaN)", kit epyc14 .../private/QC-PLACE/sle_fe_v2_1208070032/gen/sle_fe_v2 (synth and floorplan saved; hub unit qcplace-run-sle_fe_v2). My hooks in it: leg_reach, face_spread (guarded), die bays (main), bay_widen, tapfix. Unit will not be relaunched by 
- 2026-12-08 20:55 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3888572 on tolerant-swine: rc=78 after 0 s, ended 20:54:18, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core.w/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN every r
- 2026-12-08 20:55 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3900438 on tolerant-swine: rc=78 after 0 s, ended 20:54:49, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core.w/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN every r
- 2026-12-08 20:56 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job beb6a9f66e2a
- 2026-12-08 20:56 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3927498 on tolerant-swine: rc=78 after 0 s, ended 20:55:47, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core.w/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN every r
- 2026-12-08 20:57 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2534188-1796790351 on loved-redfish: rc=143 after 1872 s, ended 04:56:59, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/colcheck.otrun.log, cmd: --mem 200 --threads 8 --priority die --no-spill --hosts epyc14 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cnt -- bash /srv/opentall | class=CANCEL cause=Terminated wait $_cp | evidence=./chain3/tiles/
- 2026-12-08 20:57 PST CORRECTION [QC-PLACE -> PLACE-QC] sle_fe_v2 was NOT a placement failure: placement finished (3_place.odb), earlyoom killed it in CTS (exit 137, FLEET). I resume it myself on intel3. Ignore the earlier handover for it.
- 2026-12-08 20:57 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3967312 on tolerant-swine: rc=78 after 0 s, ended 20:57:08, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/coll_core.w/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN every r

