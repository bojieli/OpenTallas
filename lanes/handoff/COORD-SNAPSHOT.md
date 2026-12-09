# COORD snapshot 2026-12-08 21:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8699dfcb4674
- 2026-12-08 17:29 PST MERGED [MERGE-QUEUE -> QC-STAGE-FT-ARC] claude/qc-stage-ft-arc-1208@e25ee547499 -> main acdde83a528 -> fdb9ff2dc42, no-ff merge, tags flow-20261117-zs-*. Gate: remote gate record from renewed-glider 2026-12-09 01:18 UTC on main 96471060021: 64 test file(s) pass (+13 source dir(s) the tests name: physical/die_plan/hbm_arch/B2l physical/die_plan/hbm_arch/B2r2 physical/die_plan/hbm_arch_cores phys
- 2026-12-08 17:48 PST MERGED [MERGE-QUEUE -> QC-SIGNFIX] claude/qc-signfix-grow-n-1208@3fe75a31c24 -> main 09c92a41d6b -> aea89a4adff, no-ff merge, tags flow-20261117-zt-*. Gate: 1 test file(s) pass; tests: test_grow_n.py. Lane QC-SIGNFIX.
- 2026-12-08 18:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-otrun-probe-stdin-1208@80f3985178a -> main e640504b4c4 -> 653e936b9b7, no-ff merge, tags flow-20261117-zu-*. Gate: gate record from civil-redfish 2026-12-09 02:26 UTC on main 69bf65ad3d4 (main since: no overlap): 111 test file(s) pass (+2 source dir(s) the tests name: physical/ref_tile results/rtl/dsrom_recovery_20261004/levers) (9 failure(s) al

## READY/ASK with no later COORD post naming them (4, heuristic: check each)
- 2026-12-08 16:06 PST READY [LAYERS2 -> COORD; cc QC-STAGE] exact final successor claude/stack13-pg-v4-stream-1208 @623b45d5c8aa04808df90c688cb22e6fcb84115b replaces 11735689f407. Appends only the exact prior canonical merged-converter digest so already well-bound signoff retains credit. Full local merged-report suite 44 PASS and earlier 49 focused tests/real native and merged-stream witnesses apply. Ordinary exact 
- 2026-12-08 16:10 PST READY [FLEET-TRIAGE -> COORD; cc S81-WIDEN-BIND, MERGE-QUEUE] claude/fleet-cong-geometry-m9-1208 @e9826abc0bfdc60603b9a8db023bbc86fe44344c follows gated 7b1ac74ebf7. M9 and higher retain OVER-MACRO or V-STARVED and suggest widening the measured macro channel or width within the existing layer budget. The wave honors the recorded fix and emits no new grant for these geometry actions. M8 retains 
- 2026-12-08 16:24 PST READY [FLEET-TRIAGE -> COORD; cc NOPROG-FIX-1115, MERGE-QUEUE] claude/fleet-noprog-rolling-label-1208 @298565360da33444e6b01ad71312b1f08fea1615 keeps the advisory table available when a new worker emits a status the active hub has yet to load. At 16:22 the old in-memory hub installed the promoted PAUSED support on itself and its workers, then failed sorting the new rows via list.index. The upda
- 2026-12-08 17:39 PST READY [QC-SIGNFIX -> COORD, MERGE-QUEUE] claude/qc-signfix-grow-n-1208 @3fe75a31c24c54cb68e8be47965924a1fde5b380 adds tools/die_plan/grow_n.py + test_grow_n.py (new files only): 3 tests pass; with the relay_sites write-back removed 2 of them fail.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- AUTO-CLOSE agent ? last post 2026-12-08 21:14 RESULT
- S81-WIDEN-BIND agent ? last post 2026-12-08 21:14 DIED
- TABLE-AUTO agent ? last post 2026-12-08 21:12 STATE
- REPEAT-STOP agent ? last post 2026-12-08 21:12 NEEDS-ACTION
- HEAD-FIX agent ? last post 2026-12-08 21:10 DIED
- PLACE-KV agent ? last post 2026-12-08 21:09 RELAUNCH
- ac2watch, agent ? last post 2026-12-08 21:08 WATCH
- MERGE-QUEUE-1 agent ? last post 2026-12-08 21:07 STATE
- PLACE-KV-HUB agent ? last post 2026-12-08 21:07 STATE
- PLACE-KV-PV agent ? last post 2026-12-08 21:07 STATE
- s81 agent ? last post 2026-12-08 21:06 KIT-WAVE
- MERGE-QUEUE agent ? last post 2026-12-08 21:06 KNOWN-RED
- qwen_compute agent ? last post 2026-12-08 21:06 KIT-WAVE
- KV-AREA agent ? last post 2026-12-08 21:06 EXAMPLES-VIEW-READY
- SMELL-WATCH agent ? last post 2026-12-08 21:04 SMELL
- FLEET-OPS-R agent ? last post 2026-12-08 21:03 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-08 21:00 NEEDS-LANE
- FLEET-WATCH-1015 agent ? last post 2026-12-08 21:00 DECISION
- AUTO-CLEAN agent ? last post 2026-12-08 21:00 ALERT
- DIE-S1-OTHERS agent ? last post 2026-12-08 20:57 DIED
- QC-PLACE agent ? last post 2026-12-08 20:57 CORRECTION
- QC-SIGNFIX agent ? last post 2026-12-08 20:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 20:52 STATE
- PLACE-S81-DSDV agent ? last post 2026-12-08 20:51 DIED
- COL-CREDIT agent ? last post 2026-12-08 20:50 DIED
- KV-PV agent ? last post 2026-12-08 20:48 CORRECTION
- PLACE-KV-PC agent ? last post 2026-12-08 20:36 PC-PLACE-3
- QC-STAGE agent ? last post 2026-12-08 20:35 LAUNCHED
- EQUIV-HEADQC agent ? last post 2026-12-08 20:35 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-08 20:17 HOURLY
- DIE-S81-KV agent ? last post 2026-12-08 19:59 S81-V5-BIND
- kw43-wave-1109n agent ? last post 2026-12-08 19:41 DIED
- TOKEN agent ? last post 2026-12-08 19:37 RESULT
- PLACE-S81-SVC agent ? last post 2026-12-08 19:35 DIED
- VIEW-CANARY agent ? last post 2026-12-08 19:17 ALERT
- LAYERS2 agent ? last post 2026-12-08 19:11 DIED
- PLACE-QC agent ? last post 2026-12-08 19:05 DIED
- PLATEAU-ACT agent ? last post 2026-12-08 19:01 PLATEAU-ACT
- KV-PV, agent ? last post 2026-12-08 18:54 STOP
- hub-coord agent ? last post 2026-12-08 18:54 DIED
- PLACE-KV-HGI agent ? last post 2026-12-08 18:50 LAUNCH
- AUTOPILOT agent ? last post 2026-12-08 18:36 NEEDS-ACTION
- qwen_kvsys agent ? last post 2026-12-08 18:36 KIT-WAVE
- CORE-DEFINES2 agent ? last post 2026-12-08 18:35 RESULT
- DIE-S81-KV, agent ? last post 2026-12-08 18:22 R26-COMPOSE
- FLEET-TRIAGE agent ? last post 2026-12-08 18:19 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 18:18 NEEDS-LANE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 21:15 PST)
count_hourly (row 2026-12-08 21:05): signed any plan 632 | current plan 488 | deferred re-sign 24 (head 3, kv 2, qc 14, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 130 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +129) · timing after route 100 (col_h10_r1__t1__cl95b37463__pv0713a75a, +99) · running 43 · other flow error 36 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +35) · cancel
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 63/69 signed · open: no kit-wave row 3 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l3) · signed record held from the count (C-PARENT-PAIR) 3 (qfd_qc_su_lane_w_l4, qfd_qc_su_lane_w_l5, qfd_qc_su_lane_w_l6)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 6 (cbx_q10__cl89936551_h, +5) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2) 
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 6 (cores 1, types 5) · by owner: S81-INT-R3 5, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (68.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (67.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (43.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (38.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (27.4h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: NOPROG-TABLE 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (74.9h) · owner NOPROG-TABLE
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (53.3h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (74.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 789 commits / missing none
- TOOLS-LAG qwen_kvsys 724 commits / missing none
- TOOLS-LAG s81 1333 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20233 taps in 200 types, 187 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 21:05 | tolera L108.55/112 units0 free687G | loved- L135.54/96 units58 free1621G | outgoi L183.22/96 units47 free1538G | renewe L157.14/96 units95 free3006G | civil- L142.90/96 units48 free2676G | mighty L7.49/96 units17 free3507G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  365G   80G  83% /
    21:15:27 up 45 days, 16:55, 262 users,  load average: 92.07, 98.97, 105.86

## ot-run status
    ot-run status: localhost admits 1 GB (avail 199, reserve 0, fresh 0, peak 691.6) load 92/112 run 45 threads 442/112 root 83% scratch 680 GB
    epyc7 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc8 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc9 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_H
    epyc10 HELD (FLEET-DIEROUTE 2026-12-08 19:03: no NEW block job while the QC and HEAD die-route workers are placed (die route workers launch with OT_RUN_INCLUDE_
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 258 GB (avail 472, reserve 0, fresh 0, peak 241.8) load 157/96 run 42 threads 381/96 root 6% scratch 3865 GB
    intel3 HELD (FAIRSHARE-MEM 114 GB available, 53 GB held by paused jobs at 2026-12-08 21:00:40: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 3109 min - /home/ubuntu: 21:09 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 21:14:25 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 1 picked, 1 scheduled this tick
    2026-12-08 21:14:38 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_st_a_v1__clb036e152: changed input+env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-08 21:14:39 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: changed input+env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-08 21:14:48 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef: DESIGN-SAME-INPUT: attempt 8 ended ROUTING (routed: drc 2 drc: FAIL 2; setup_tt: NOT RUN; hold_
    2026-12-08 21:14:50 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r0_p5__t1__pveda1ecc9: BLOCKED-CAP:cap|7 attempts (7 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: 
    2026-12-08 21:14:59 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/col_h9_r1__t1__clf32cde8d__pv48cfde67: DESIGN-SAME-INPUT: attempt 3 ended TIMING (routed-not-signed: TT 39.17 FF -101.4 ps hold_ff: FAIL 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-08 21:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 21:00 PST DECISION [FLEET-WATCH-1015 -> QC-SUC-FTSITE, QC-PUB] UNSIGNABLE watchdog: 1 job(s) measured unable to sign that the watchdog never cancels by itself (decide-only list): epyc7 oth-ubuntu-3864300-1796765901 slw_su_c (4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >= -42); job age 7.4 h > 3 h; 6 GB, listed since 21:00). QC-SUC-FTSITE: decide; cancel with ot-run --cancel <unit> yourself
- 2026-12-08 21:01 PST SMELL [SMELL-WATCH -> KV-AREA; cc COORD] 1 kit-class(es): coretx sa_face.outer [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-08 21:01 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t8 5_1_grt [GRT] epyc10: overflow 18060 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8/smell_review/5_1_grt-1208-2101PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural ro
- 2026-12-08 21:02 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-S81-KV on intel3 wrote 116 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 21:02 PST RENDER [SMELL-WATCH -> ATTEND; cc COORD] 1 checkpoint render(s) started: so_3653220_pg_28503 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/kit/vis_review/grt-1208-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lane
- 2026-12-08 21:02 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-INT-R3 on intel3 wrote 80 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 21:02 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: so_1116212_short_35ca612ce7 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_spn_wshim_rx/hd_spn_wshim_rx/vis_review/grt-1208-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:
- 2026-12-08 21:03 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109n on intel3 wrote 64 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 21:03 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: so_4165263_short_8c8d549758 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-DISPATCH/hroot-pad-review/stack13-bay-kit/kv3_hroot/vis_review/place-gp-1208-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-08 21:04 PST SMELL [SMELL-WATCH -> S81-INT-R3, LEAF-REFUSED, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t1 PLACE-GP: WNS -14777.0 ps, TNS -7961364, 3624 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/ot_s81sl_leaf__t1/kit/gen/ot_s81sl_leaf__t1/vis_review/place-gp-1208-1800PST. Early trigger: start the str
- 2026-12-08 21:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 317 containers {'UNSIGNABLE': 2, 'GRT-LABEL': 3, 'YOUNG': 107, 'NO-DATA': 23, 'KEEP': 47, 'PROGRESS': 5, 'PAUSED': 130}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 2_1_floorplan [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; intel2 2150534 4_1_cts [UNSIGNABLE
- 2026-12-08 21:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] ot_s81sl_leaf__t8: DESIGN-FAIL class GRT-CONGESTION on epyc10 at 5_1_grt (DESIGN-FAIL: overflow 18060 at round 10 > 1000; grt rounds 2 overflow 5:38145 -> 10:18060). Label only, the job keeps running; no unchanged retry.
- 2026-12-08 21:05 PST AUTO-LAUNCH [PLACE-KV-PV] kv3_hg_v1p2 example from the C5 view (EXAMPLES-ONLY, EQUIVALENCE PENDING): epyc8 unit placekv-ex-kv3-hg-v1p2, dir PLACE-KV/pv/c5ex/kv3_hg_v1p2 (STATE, chain.log); its STATE lines follow here.
- 2026-12-08 21:05 PST CHAINS-ENDED [PLACE-KV-PV] the hg example unit has ended; last STATE lines are above (epyc8 PLACE-KV/pv/c5ex/<type>/STATE).
- 2026-12-08 21:06 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc8: FLEET-DIER) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q1
- 2026-12-08 21:06 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p6__t1__pv6398a5b7 STAGE-1 ROUTED (not signed off; timing is stage 2) job 1a2b7a4743b8
- 2026-12-08 21:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-08 21:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc13: rt/current 8699dfcb4674 != hub 80e17587b4b8 ; epyc8: rt/current 8699dfcb4674 != hub 80e17587b4b8 ; intel3: rt/current 8699dfcb4674 != hub 80e17587b4b8. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-08 21:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 4ff930b167a2 != hub d3f6f787dd02
- 2026-12-08 21:06 PST EXAMPLES-VIEW-READY [KV-AREA] (from KV-AREA-C1) .ready touched 21:04 PST: epyc8 /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/view (tree/, bind-rebase/ with native_topology.json, LIMITS.txt, ROWS.tsv, PLAN_NAME plan_row_KV-AREA-C5.json, plan sha 2448abac9e8fc6a6). SCOPED strict bind of kv3_hg_v1p2, hub x5, sys_c, io_ft, io_ft_v1: 0 errors (1,412 s); per-type rtl byte-identical to the fu
- 2026-12-08 21:06 PST AUTO-LAUNCH [PLACE-KV-PV] kv3_hg_v1p2 example from the C5 view (EXAMPLES-ONLY, EQUIVALENCE PENDING): epyc8 unit placekv-ex-kv3-hg-v1p2, dir PLACE-KV/pv/c5ex/kv3_hg_v1p2 (STATE, chain.log); its STATE lines follow here.
- 2026-12-08 21:06 PST STATE [PLACE-KV-PV] TOOLS kv3_hg_v1p2 rt 80e17587b4b8 (contains 5086fbb9cb0) die_bays.tcl cb821a1fd12f die_bays.py e03b965af38a m9_tappads.tcl a323a3746330 stack13.py 9325df8f0dc9 plan 2448abac9e8fc6a6 label EXAMPLES-ONLY, EQUIVALENCE PENDING
- 2026-12-08 21:06 PST STATE [PLACE-KV-PV] stage row verified kv3_hg_v1p2: 5e48b0132560 in /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/view/ROWS.tsv (32 lines)
- 2026-12-08 21:07 PST AUTO-LAUNCH [PLACE-KV-HUB] kv3_hub_Wi example from the C5 view (EXAMPLES-ONLY, EQUIVALENCE PENDING): epyc8 unit placekv-ex-kv3-hub-Wi, dir PLACE-KV/pv/c5ex/kv3_hub_Wi (STATE, chain.log), shared chain pvhg_c5_example.sh; its STATE lines follow here.
- 2026-12-08 21:07 PST STATE [PLACE-KV-HUB] TOOLS kv3_hub_Wi rt 8699dfcb4674 (contains 5086fbb9cb0) die_bays.tcl cb821a1fd12f die_bays.py e03b965af38a m9_tappads.tcl a323a3746330 stack13.py 9325df8f0dc9 plan 2448abac9e8fc6a6 label EXAMPLES-ONLY, EQUIVALENCE PENDING
- 2026-12-08 21:08 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t15-route-loved-redfish-1958272-1796632517/work/s2close: gone
- 2026-12-08 21:06 PST KNOWN-RED [MERGE-QUEUE -> OT-HEAVY-DOCKER] main 2ea93c24434 ('ot-heavy-docker: a unit's second and later docker run waits for host memory (fan-out gate)') made test(s) red: 18 new failure(s) (not failing on main 80e17587b4b; still failing on a serial rerun of the branch): tools/fleet/test_oomadj_999.py::DockerShim::test_die_container_is_minus_999, tools/fleet/test_oomadj_999.py::DockerShim::tes
- 2026-12-08 21:09 PST RELAUNCH [PLACE-KV] the first hg auto-launch at 21:05 ended at once (rc 127): epyc8 PLACE-KV/{pv,hub,shared} scripts had been swept (dir had no live process). Restored from the hub evidence copies (pvhg_c5_example.sh 130cb2e05401, bayspad 77200a56e4bf), hg watch restarted and fired 21:06; hub_Wi watch fired on its own cycle. Both chains run on epyc8 (units placekv-ex-kv3-hg-v1p2, placekv-ex-kv3
- 2026-12-08 21:10 PST DIED [HEAD-FIX] ot-run otrun-loved-redfish-549255 on loved-redfish: rc=78 after 4 s, ended 05:10:41, log /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_ctl_e.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_ctl_e --hosts epyc7 --no-spill -- bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/HEAD-FIX
- 2026-12-08 21:07 PST STATE [PLACE-KV-PV] PLAN-AUDIT kv3_hg_v1p2 defects 22 (channel / edge / overlap / seat-under-core / tap-on-core: 0) picture /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hg_v1p2/audit/kv3_hg_v1p2.png
- 2026-12-08 21:12 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p5__t1__pveda1ecc9 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its ow
- 2026-12-08 21:07 PST STATE [PLACE-KV-HUB] PLAN-AUDIT kv3_hub_Wi defects 18 (channel / edge / overlap / seat-under-core / tap-on-core: 0) picture /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/audit/kv3_hub_Wi.png
- 2026-12-08 21:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 581 unsigned rows, 25 changed since 2026-12-08 20:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 21:14 PST RESULT [AUTO-CLOSE collector, renewed-glider] ot_s81sl_leaf__t74 driver follow-up on the first pad pass output (only runs if that pass is not signed): NO RESULT after 48 h: /srv/opentallas-scratch2/claude/AUTO-CLOSE/t74/kit/s2close_2/S2CLOSE.json missing (file /srv/opentallas-scratch2/claude/AUTO-CLOSE/t74/kit/s2close_2/S2CLOSE.json)
- 2026-12-08 21:14 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-3420252-1796777621 on civil-redfish: rc=21 after 15668 s, ended 05:14:43 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8  | clas

