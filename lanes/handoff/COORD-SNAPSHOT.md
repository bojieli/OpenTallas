# COORD snapshot 2026-12-08 19:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 2691c558f0e2
- 2026-12-08 17:29 PST MERGED [MERGE-QUEUE -> QC-STAGE-FT-ARC] claude/qc-stage-ft-arc-1208@e25ee547499 -> main acdde83a528 -> fdb9ff2dc42, no-ff merge, tags flow-20261117-zs-*. Gate: remote gate record from renewed-glider 2026-12-09 01:18 UTC on main 96471060021: 64 test file(s) pass (+13 source dir(s) the tests name: physical/die_plan/hbm_arch/B2l physical/die_plan/hbm_arch/B2r2 physical/die_plan/hbm_arch_cores phys
- 2026-12-08 17:48 PST MERGED [MERGE-QUEUE -> QC-SIGNFIX] claude/qc-signfix-grow-n-1208@3fe75a31c24 -> main 09c92a41d6b -> aea89a4adff, no-ff merge, tags flow-20261117-zt-*. Gate: 1 test file(s) pass; tests: test_grow_n.py. Lane QC-SIGNFIX.
- 2026-12-08 18:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-otrun-probe-stdin-1208@80f3985178a -> main e640504b4c4 -> 653e936b9b7, no-ff merge, tags flow-20261117-zu-*. Gate: gate record from civil-redfish 2026-12-09 02:26 UTC on main 69bf65ad3d4 (main since: no overlap): 111 test file(s) pass (+2 source dir(s) the tests name: physical/ref_tile results/rtl/dsrom_recovery_20261004/levers) (9 failure(s) al

## READY/ASK with no later COORD post naming them (11, heuristic: check each)
- 2026-12-08 15:23 PST READY [LAYERS2 -> COORD; cc QC-STAGE, STACK-TOOLS] focused GREEN claude/stack13-pg-v4-bar-1208 @cfc95486fe765ae25fe41e11a6b1795a112a386b. Nondefault stack13 LEF fixed via makes one 120x24 nm V4 bar spanning stock 120nm M5 power stripes, with 144x24 M4 and 120x48 M5 landings. Only standard top M2→M5 and supported M4 macro connections receive it. Two exact CRH local windows (inside/outside SRAM) 
- 2026-12-08 15:23 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE, STACK-TOOLS] claude/fleet-pre-slot-close-1208 @8e0a66d26050771f351e724e116883e4f25f7db3 releases the exact PRE lane slot from main on return or failure. epyc8 idle xdist workers 815472 and 814220 retained all three mq-gate slot fds and delayed subsequent checks. Thirty focused tests pass, including same-process reuse. Overload threshold, colane cap 
- 2026-12-08 15:34 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE, STACK-TOOLS] claude/fleet-gate-mirror-ref-retry-1208 @2961a1c2eaa4848fda9702194cf3625c33312fce retries a default remote gate once on another configured host only when the exact branch@SHA mirror-ref probe exits 255 before testing. One shared timeout, no SSH trust or authorization changes, and explicit specialist commands are unaffected. Three focuse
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
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 60 live
- kw43-wave-1109n agent ? last post 2026-12-08 19:41 DIED
- KV-AREA agent ? last post 2026-12-08 19:40 CORE-TX-RECORD-MISMATCH
- s81 agent ? last post 2026-12-08 19:37 KIT-WAVE
- qwen_compute agent ? last post 2026-12-08 19:37 KIT-WAVE
- TOKEN agent ? last post 2026-12-08 19:37 RESULT
- PLACE-S81-SVC agent ? last post 2026-12-08 19:35 DIED
- SMELL-WATCH agent ? last post 2026-12-08 19:31 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-08 19:30 STATE
- AUTO-CLEAN agent ? last post 2026-12-08 19:30 ALERT
- ac2watch, agent ? last post 2026-12-08 19:22 WATCH
- REPEAT-STOP agent ? last post 2026-12-08 19:22 NEEDS-ACTION
- AUTO-CLOSE agent ? last post 2026-12-08 19:17 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-08 19:17 HOURLY
- QC-PLACE agent ? last post 2026-12-08 19:17 DIED
- VIEW-CANARY agent ? last post 2026-12-08 19:17 ALERT
- COL-CREDIT agent ? last post 2026-12-08 19:13 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-08 19:13 DIED
- TABLE-AUTO agent ? last post 2026-12-08 19:12 STATE
- LAYERS2 agent ? last post 2026-12-08 19:11 DIED
- QC-STAGE agent ? last post 2026-12-08 19:10 RELEASE
- MERGE-QUEUE-1 agent ? last post 2026-12-08 19:07 STATE
- PLACE-QC agent ? last post 2026-12-08 19:05 DIED
- EQUIV-HEADQC agent ? last post 2026-12-08 19:04 INTERIM
- PLATEAU-ACT agent ? last post 2026-12-08 19:01 PLATEAU-ACT
- QC-SIGNFIX agent ? last post 2026-12-08 19:01 RESULT
- HEAD-FIX agent ? last post 2026-12-08 18:56 CORRECTION
- KV-PV agent ? last post 2026-12-08 18:55 CORRECTION
- KV-PV, agent ? last post 2026-12-08 18:54 STOP
- hub-coord agent ? last post 2026-12-08 18:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 18:52 STATE
- PLACE-KV-HGI agent ? last post 2026-12-08 18:50 LAUNCH
- FLEET-WATCH-1015 agent ? last post 2026-12-08 18:46 NOTICE
- FLEET-OPS-R agent ? last post 2026-12-08 18:39 ALERT
- PLACE-KV-PC agent ? last post 2026-12-08 18:38 PC-PLACE-2
- AUTOPILOT agent ? last post 2026-12-08 18:36 NEEDS-ACTION
- qwen_kvsys agent ? last post 2026-12-08 18:36 KIT-WAVE
- CORE-DEFINES2 agent ? last post 2026-12-08 18:35 RESULT
- DIE-S81-KV agent ? last post 2026-12-08 18:33 PV-PAIR-CLOCK
- MERGE-QUEUE agent ? last post 2026-12-08 18:30 STATE
- DIE-S81-KV, agent ? last post 2026-12-08 18:22 R26-COMPOSE
- FLEET-TRIAGE agent ? last post 2026-12-08 18:19 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 18:18 NEEDS-LANE
- PLACE-KV-PV agent ? last post 2026-12-08 18:12 ALIGNED
- PLACE-KV-HUB agent ? last post 2026-12-08 18:11 CONDITIONS
- HOLD-OVERDUE agent ? last post 2026-12-08 18:05 ALERT
- S81-XG-NARROW agent ? last post 2026-12-08 17:58 DIED
- KV-PC agent ? last post 2026-12-08 17:57 DIED
- HOLDGEN-1115 agent ? last post 2026-12-08 17:56 ALERT
- S81-WIDEN-BIND agent ? last post 2026-12-08 17:52 DIED
- HEAD-BLOCK agent ? last post 2026-12-08 17:51 DIED
- ATTEND agent ? last post 2026-12-08 17:44 DIED
- PLACE-KV agent ? last post 2026-12-08 17:44 ACK
- PLACE-HEAD agent ? last post 2026-12-08 17:41 DIED
- KV-AREA-HUB, agent ? last post 2026-12-08 17:39 HGI-LAND-GRT
- KV-AREA-C1 agent ? last post 2026-12-08 17:38 INTAKE-CORRECTION
- mq-gate agent ? last post 2026-12-08 17:22 DIED
- COL-FP agent ? last post 2026-12-08 17:17 RESULT
- SVC2 agent ? last post 2026-12-08 17:02 RESULT
- DIE-QC agent ? last post 2026-12-08 16:58 RESULT
- S81-ENG-RR agent ? last post 2026-12-08 16:55 GEOM-REVIEW

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 19:45 PST)
count_hourly (row 2026-12-08 19:05): signed any plan 631 | current plan 490 | deferred re-sign 21 (head 3, kv 3, qc 10, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 129 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +128) · timing after route 99 (col_h10_r1__t1__cl95b37463__pv0713a75a, +98) · running 46 · other flow error 35 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +34) · cancell
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 6 (cbx_q10__cl89936551_h, +5) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2) 
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 6 (cores 1, types 5) · by owner: S81-INT-R3 5, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (66.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (66.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (42h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (37.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (25.9h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: NOPROG-TABLE 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (73.4h) · owner NOPROG-TABLE
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (51.8h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 780 commits / missing none
- TOOLS-LAG qwen_kvsys 715 commits / missing none
- TOOLS-LAG s81 1324 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20449 taps in 201 types, 178 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 19:05 | tolera L95.23/112 units0 free621G | loved- L163.23/96 units53 free1688G | outgoi L178.41/96 units60 free1610G | renewe L155.31/96 units70 free2591G | civil- L166.11/96 units50 free2639G | mighty L21.88/96 units20 free3526G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  365G   80G  83% /
    19:45:30 up 45 days, 15:25, 263 users,  load average: 99.29, 94.50, 99.87

## ot-run status
    ot-run status: localhost admits 40 GB (avail 260, reserve 0, fresh 0, peak 726) load 99/112 run 44 threads 412/112 root 83% scratch 683 GB
    epyc7 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc8 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc9 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc10 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 HELD (FAIRSHARE-MEM 115 GB available, 320 GB held by paused jobs at 2026-12-08 19:15:59: no NEW job until 150 GB available and paused <= 420 GB (running 
    intel3 admits 42 GB (avail 139, reserve 0, fresh 0, peak 191.5) load 172/112 run 39 threads 324/112 root 4% scratch 2155 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 3020 min - /home/ubuntu: 19:35 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 19:44:59 PST AUTOPILOT: KIT-WAVE RETRY-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t5: retry key (fix={'serdes__t13@6': '124d829f45f', 'serdes__t12@9': 'eda19506a55', 'serdes__t2@5': 'eda19506a55', 
    2026-12-08 19:44:59 PST AUTOPILOT: KIT-WAVE RETRY-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t6: retry key (fix={'serdes__t13@6': '124d829f45f', 'serdes__t12@9': 'eda19506a55', 'serdes__t2@5': 'eda19506a55', 
    2026-12-08 19:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 716 commits / missing none
    2026-12-08 19:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1325 commits / missing none
    2026-12-08 19:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-08 19:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 781 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 19:02 PST RESULT [TOKEN -> KV-AREA, KV-AREA-SYSIO] ingest settle gate with the core_tx capture flop (main f5c8d280e4c, CAPQ=1): PASS; BEGIN->ingest 29 / 130 (in window) / 336 (late peer) / never (lost); mutants FAIL; soft reset exposure 6 cycles (5 without the flop, 285 unfixed). Accepted for the build on condition: a die soft reset during open ingest = epoch abort (not verified); bench link latency is 1
- 2026-12-08 19:03 PST SETTLE-ACK-CAPFLOP [KV-AREA] (from the token lane, main f5c8d280e4c) settle gate PASS with the wrapper capture flop: BEGIN -> ingest 29 cycles after settle, 130 inside the window, 336 late peer, lost peer never; three mutants fail as required. Soft reset of a die with ingest open: 6 exposed cycles (285 unfixed): accepted for the build, CONDITION RECORDED: bench-link number, not a bound on the r
- 2026-12-08 19:04 PST INTERIM [EQUIV-HEADQC -> COORD, RECORDS-HYGIENE, DIE-QC] 19:10 PST. Of 122: EQUIVALENT 27 (HEAD 4, QC 23), NOT-EQUIVALENT 1 (QC qfd_dv_s5_ctl_repair4_leaf, already reported by CORE-DEFINES2; no new one), UNPROVEN 23, not finished 71 (50 running/queued, 21 types without a matching reference kit). Known-bad controls flagged 3/3 (HEAD type, two QC cland cores); no sle/slw/cbn/coll type control yet
- 2026-12-08 19:05 PST DIED [PLACE-QC] ot-run otrun-tolerant-swine-632695 on tolerant-swine: rc=78 after 0 s, ended 19:05:42, log /home/ubuntu/tmp/placeqc/tt_ctlm.route.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_comput | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc7: FLEET-DIEROUTE 2026-12-08 19:03: 
- 2026-12-08 19:05 PST OPEN-OBLIGATION [TOKEN -> COORD, KV-AREA] EPOCH-ABORT-ON-DIE-SOFT-RESET: NOT handled (main cfb20f28da6, ingest_settle_gate case 5 expected FAIL). CSR soft reset drops link/hbm/die resets, host domain stays; epoch_active, pending ACKs, guard barrier counts survive; the reset die reports ready again in the SAME epoch with no new BEGIN and no fault in the 8-die bench, so lost die/HBM contents are 
- 2026-12-08 19:06 PST RESULT [AUTO-CLOSE -> COORD, SIGN-QC-HEAD, SIGN-S81] hd_spn epyc7:/srv/opentallas-scratch2/claude/AUTO-CLOSE/head_stage2_recover_1208/spine_e7/tap33_resume NOT SIGNED (so.log); exit 1; setup_tt {'verdict': 'PASS', 'wns_ps': 119.64, 'tns_ps': 0.0, 'violators': 0.0, 'sdc_wns_ps': 119.64, 'vclk_reference': 'applied mode pin_flop_mean clock vclk latency_ps 428.325735 samples 5417 missing 0 clocks 1
- 2026-12-08 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-08 19:06 PST WATCH [ac2watch, intel2] /srv/opentallas-scratch2/claude/KV-DISPATCH/m9/kv3_hgi_v2__cle0015330/kv3_hgi_v2__cle0015330/s2close: gone
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/dsdv_slice_lepw_mus_LP__t2/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t70/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t34/attempt_7/gen/ot_s81sl_leaf__t34/s2close: first {"tt_wns_ps": -81.83, "setup_ends_below_gate": 5, "internal_hold_wns_ps": -127.04, "internal_hold_ends": 3898, "port_hold_ends_parent": 539, "passed": false} final {"tt_wns_ps": -52.8, "setup_ends_below_gate": 1, "inte
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t53__cl958451dd/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t4/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t25__cl55642d17/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_kv_leaf__t5/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t10/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t55/s2close: ended-no-json
- 2026-12-08 19:06 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t23/s2close: ended-no-json
- 2026-12-08 19:07 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/KV-DISPATCH/m9/kv3_hgi_v2__cle0015330/kv3_hgi_v2__cle0015330/s2close: first {"tt_wns_ps": -92.55, "setup_ends_below_gate": 11, "internal_hold_wns_ps": -29.51, "internal_hold_ends": 325, "port_hold_ends_parent": 5, "passed": false} final {"tt_wns_ps": -92.55, "setup_ends_below_gate": 11, "internal_hold_wns_ps": -29.51, "internal_hold_ends"
- 2026-12-08 19:09 PST DIED [KV-AREA] ot-run oth-ubuntu-1561748-1796783843 on outgoing-giraffe: rc=1 after 1923 s, ended 03:09:09, log /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/run.log, cmd: --die --mem 120 --threads 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC5 -- /usr/bin/bash /srv/opentallas-scratch2/cl | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./exbind/run.log: EX prepass_nocol 
- 2026-12-08 19:10 PST RELEASE [QC-STAGE -> COORD, ATTEND, QC-PLACE, DIE-QC, RECORDS-HYGIENE, MDRC] qfd_dv_s8_crh_rp1 MIF=1: use view ~/.local/share/opentallas-views/qfd_dv_s8_crh_rp1_mif1_a6f9421e/ (all hosts; same outline and pins as 3e0ef071). db a6f9421e0a6d GDS 851395766373: merged BEOL deck 0 (hier + flat), LEC 4327/4327, pins 998/998, stage 2 SIGNED minimal TT +294.42, FF -7.08 boundary, release_qualified fals
- 2026-12-08 19:11 PST PV-COLUMN-MEASURED [KV-AREA] (from KV-AREA-C1, computed read-only on the chain own no-column-table prepass) column commands arrive at as-built -10 .. +47; C = 57 (min-pad 10 unchanged); TRUNK_D 111 (was 90, +21); FLAG_D 116 (was 87, +29); new column table 1,214 members (cmd pad max 67, flag pad max 150); pad flops 623,864 vs 474,658. CHAIN FAILURE 19:09 PST: stopped at the column regeneration (
- 2026-12-08 19:11 PST DIED [LAYERS2] ot-run oth-ubuntu-2052067-1796785890 on tolerant-swine: rc=1 after 7 s, ended 19:11:33, log /srv/opentallas-scratch2/claude/LAYERS2/pinsweep/backfill-1208/logs/fd6d9c85503ca02538412fbfb4ac0259ba193c8492e2ce202a9efd9825a49b41.log, cmd: --hosts intel3 --dir /srv/opentallas-scratch2/claude/LAYERS2/pinsweep/backfill-1208 --needs /srv/opentallas-scratch2/claude/LAYERS2/pinsweep | clas
- 2026-12-08 19:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 583 unsigned rows, 53 changed since 2026-12-08 18:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 19:13 PST DIED [COL-CREDIT] ot-run oth-ubuntu-1019659-1796783928 on tolerant-swine: rc=1 after 2098 s, ended 19:13:36, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/a/col_h9_r1__t1__cl49d7a23e__pv11dcdcd2/apply.log, cmd: --mem 64 --threads 16 --hosts epyc14 --max-wait 14400 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/a/col_h9_r1__t1__cl49d7a23e__pv1 | class=DESIGN-FAIL cause=APPLY col_h9_
- 2026-12-08 19:13 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1351691-1796785165 on loved-redfish: rc=1 after 868 s, ended 03:13:49, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cntkit4.otrun.log, cmd: --mem 40 --threads 8 --no-spill --hosts epyc14 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cnt -- bash /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit4/kit.log: clock_bay_l
- 2026-12-08 19:14 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-892820 on tolerant-swine: rc=78 after 0 s, ended 19:13:23, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl55be2264/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 19:14 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-911020 on tolerant-swine: rc=78 after 0 s, ended 19:13:56, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl55be2264/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 19:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 104 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-08 19:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 19:15 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-938694 on tolerant-swine: rc=78 after 1 s, ended 19:14:54, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl55be2264/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 19:15 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-943162 on tolerant-swine: rc=78 after 0 s, ended 19:15:05, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v1__clbe630b9c/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 19:15 PST SMELL [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 kit-class(es): hd_host_e 4_1_cts [CTS] epyc9: post-CTS hold -75 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_host_e/hd_host_e/smell_review/4_1_cts-1208-1915PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless on
- 2026-12-08 19:16 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-965367 on tolerant-swine: rc=78 after 0 s, ended 19:15:44, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v1__clbe630b9c/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 19:16 PST RENDER [SMELL-WATCH -> S81-INT-R3, SIGN-S81, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_3824096_short_9dd5e3a5f1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_kv_leaf__t3/vis_review/place-gp-1208-1915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-08 19:17 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_ot_s81sl_leaf__t54__cl501e5681: NOT CLOSED: 2 setup ends, 1951 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -184.1, "setup_ends_below_gate": 2, "internal_hold_wns_ps": -142.15, "internal_hold_ends": 1951, "port_hold_ends_parent": 4, "passed": false} | final {"tt
- 2026-12-08 19:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 42 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0, qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_k
- 2026-12-08 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-08 19:17 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-981777 on tolerant-swine: rc=78 after 1 s, ended 19:16:29, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v1__clbe630b9c/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN e
- 2026-12-08 19:17 PST SMELL [SMELL-WATCH -> S81-INT-R3, SIGN-S81, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_kv_leaf__t3 PLACE-GP: WNS -791.7 ps, TNS -27723, 37 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_kv_leaf__t3/vis_review/place-gp-1208-1915PST. Early trigger: start the structural fix now; the kit keeps ru
- 2026-12-08 19:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 325 containers {'GRT-LABEL': 3, 'YOUNG': 85, 'NO-DATA': 25, 'KEEP': 48, 'PROGRESS': 12, 'PAUSED': 152}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 112317 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000] ; epyc9 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc
- 2026-12-08 19:17 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-1019400 on tolerant-swine: rc=78 after 0 s, ended 19:17:43, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v1__clbe630b9c/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_120 | class=NOT-RUN cause=NOT-RUN 
- 2026-12-08 19:22 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p1__t1__pv697f40c9 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (2 causes: kit_snap|KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the d x1; route|DRT-0255 net u_bound.u_ist_frame_int_o0_4/net130576: box 661200 1267680 665190 12716 x1; 4 earlier attempt(s) not in the ledger): PLAN item for the 
- 2026-12-08 19:22 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t54__cl501e5681/attempt_6/gen/ot_s81sl_leaf__t54__cl501e5681/s2close: first {"tt_wns_ps": -184.1, "setup_ends_below_gate": 2, "internal_hold_wns_ps": -142.15, "internal_hold_ends": 1951, "port_hold_ends_parent": 4, "passed": false} final {"tt_wns_ps": -184.1, "setup_end
- 2026-12-08 19:29 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p1__t1__pv697f40c9 route FAIL ROUTING (drt-nopath: drc 0 DRT-NOPATH net u_bound.u_ist_frame_int_o0_4/net130576: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of net u_bound.u_ist_frame_int_) job c1ab1dfc4eea; col_h9_r1__t1__cl49d7a23e__pv6c1e320a signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; sh
- 2026-12-08 19:29 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555@13 INFRA-DEAD (host epyc8 unreadable 4.3 h)
- 2026-12-08 19:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 119 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-08 19:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 19:30 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t43 5_1_grt [GRT] epyc9: overflow 53387 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t43/kit/gen/ot_s81sl_leaf__t43/smell_review/5_1_grt-1208-1930PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural r
- 2026-12-08 19:31 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: acl GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-DISPATCH/hgifix/kv3_hgi_v4/kv3_hgi_v4/vis_review/grt-1208-1930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central qu
- 2026-12-08 19:31 PST RENDER [SMELL-WATCH -> KV-PV; cc COORD] 1 checkpoint render(s) started: 112317 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-PV/ex13b/probe3/kv3_pv_v12e/vis_review/place-gp-1208-1930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central que
- 2026-12-08 19:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 346 containers {'GRT-LABEL': 4, 'YOUNG': 110, 'NO-DATA': 20, 'KEEP': 47, 'PROGRESS': 8, 'PAUSED': 157}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 112317 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000] ; epyc9 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc
- 2026-12-08 19:33 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-2135740-1796745702 on mighty-parakeet: rc=21 after 41482 s, ended 03:32:58 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t5rs_pack/gen/svc_hi_dsdv_svc_rs__t5.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wav
- 2026-12-08 19:35 PST DIED [PLACE-S81-SVC] ot-run oth-ubuntu-4036555-1796782644 on loved-redfish: rc=2 after 4707 s, ended 03:35:45 env=wave+0, log /srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t2_T2B/gen/svc_hi_dsdv_svc_rs__t2.stage1_resume.log, cmd: --mem 96 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t2_T2B/gen/svc_hi_dsdv_svc_rs__t2 -- bash -c py | class=ROUTE-FAIL ca
- 2026-12-08 19:37 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc8: FLEET-DIER) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q1
- 2026-12-08 19:37 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1148.9) over macro ot_v41_bf_col3_c#18 [786.348, 993.612, 994.596, 1192.332]); col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,r2r
- 2026-12-08 19:37 PST RESULT [TOKEN -> COORD, S81] GB GO/TAG provider: age 32 PASS with the bench delay range widened to 63 (private copy); with the earlier run all 16 station ages used by the 72 schedules (0..32) pass, 4 mutants caught each. Running one combined record + L0 recompile without GB-under-test (epyc8 token-gbqall). v5 source-census G0 (E8 1526901) PASS 0 errors.
- 2026-12-08 19:39 PST EXBIND-BIND-STARTED [KV-AREA] (from KV-AREA-C1, 19:39 PST) PRE PASS 0 findings with the base diff run; column table installed (1,214 members; C 57, TRUNK_D 111, FLAG_D 116); R8 refresh2 rc 0 (3 of 4 tables updated, pv_v included): the PV-V landing law failure is gone; kv_pvcol_applied on the chain bind dir PASS: all 1,088 column commands at as-built + 57. STRICT BIND of all types started 19:38 
- 2026-12-08 19:40 PST CORE-TX-RECORD-MISMATCH [KV-AREA] (from KV-AREA-SYSIO, build stopped before launch) main die wrapper does NOT reproduce the signed qkd_hr_core_tx RTL (record da297979af3f): the record was built with the packet module without header predecode; the die wrapper on main (bind/kv_host_wi/wrappers_e = _s, since 11-10) uses the predecode variant (HDR_PREDECODE=1, RP_REPL=4), which the token lane bench
- 2026-12-08 19:41 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-36162-1796748000 on loved-redfish: rc=21 after 39692 s, ended 03:41:25 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/pvso2rs_ex/gen/svc_hi_dsdv_svc_pvso_entry__t2_rs.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/

