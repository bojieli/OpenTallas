# COORD snapshot 2026-12-11 21:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5fabc637f6d9
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- QC-CLOCK-CD agent ? last post 2026-12-11 21:09 RESULT
- DIE-PORT-HOLD agent ? last post 2026-12-11 21:08 CORRECTION
- MERGE-QUEUE-1 agent ? last post 2026-12-11 21:07 STATE
- qwen_compute agent ? last post 2026-12-11 21:06 KIT-WAVE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 21:05 DIED
- QC-TILE-PG agent ? last post 2026-12-11 21:04 RESULT
- SMELL-WATCH agent ? last post 2026-12-11 21:01 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-11 21:00 STATE
- AUTO-CLOSE agent ? last post 2026-12-11 20:58 RESULT
- S81-SLIVER-SHORTS agent ? last post 2026-12-11 20:56 RECORD-RULE
- NOPROG-FIX-1115 agent ? last post 2026-12-11 20:52 STATE
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 20:46 DIED
- KV-REFLOW agent ? last post 2026-12-11 20:45 DIED
- REPEAT-STOP agent ? last post 2026-12-11 20:40 NEEDS-ACTION
- FLEET-OPS-R agent ? last post 2026-12-11 20:38 ALERT
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 20:22 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-11 20:17 HOURLY
- QC-SWEEP-FIX agent ? last post 2026-12-11 20:15 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-11 20:11 DIED
- DIE-QC agent ? last post 2026-12-11 20:07 PLAN
- hub-coord agent ? last post 2026-12-11 20:04 DIED
- s81 agent ? last post 2026-12-11 19:58 KIT-WAVE
- s81_head agent ? last post 2026-12-11 19:58 KIT-WAVE
- MERGE-QUEUE agent ? last post 2026-12-11 19:52 STATE
- AUTO-CLOSE2 agent ? last post 2026-12-11 19:37 DIED
- S81-NOSTACK-CENSUS agent ? last post 2026-12-11 19:34 DIED
- HEAD-FIX agent ? last post 2026-12-11 19:13 DIED
- SIGN-HQ agent ? last post 2026-12-11 19:12 HOURLY
- FLOW-HEALTH-1 agent ? last post 2026-12-11 19:08 ALERT
- S81-DEAD-RESUME agent ? last post 2026-12-11 19:02 ANSWER
- PLACE-HEAD agent ? last post 2026-12-11 19:01 DIED
- EXPLORER-PACKS agent ? last post 2026-12-11 18:55 DIED
- S81-WALLGAP agent ? last post 2026-12-11 18:50 RESULT
- BLOCKERS-REMEASURE agent ? last post 2026-12-11 18:48 STATE
- SIGN-HQ-DRC agent ? last post 2026-12-11 18:42 DIED
- RECORD-BOOKING agent ? last post 2026-12-11 18:42 STATE
- S81-SVC-PLANROWS agent ? last post 2026-12-11 18:42 STATE
- S81-GRT-OVERFLOW agent ? last post 2026-12-11 18:41 RESULT
- QC-CL622B agent ? last post 2026-12-11 18:23 STATUS
- OT-TOOLS-SYNC agent ? last post 2026-12-11 18:17 STATE
- EPYC8-DISK agent ? last post 2026-12-11 18:15 ASK

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 21:15 PST)
count_hourly (row 2026-12-11 21:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 155 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +154) · running (lint advisory) 149 (col_h10_r1__t1__cl95b37463__pv0713a75a, +148) · other flow error 22 (bk_sel__t2, +21) · running 7 · timing after route 5 (col_h9_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · running 2
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 101 (NE_io, +100) · held by die owner (plan event pending) 5 (q_b002, +4)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (23.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (23.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (23.4h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (23.4h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (23.4h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (23.4h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (23.4h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (23.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1243 commits / missing none
- TOOLS-LAG qwen_kvsys 1787 commits / missing none
- TOOLS-LAG s81 1787 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1031 taps in 7 types, 0 over 1650 sinks; insertion max 458 ps (p50 265, p90 300), skew max 160 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12450 taps in 139 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 21:05 | tolera L90.65/112 units0 free787G | loved- L66.05/96 units10 free1354G | outgoi L61.41/96 units44 free508G | renewe L253.70/96 units87 free2164G | civil- L182.18/96 units48 free1696G | mighty L170.16/96 units54 free1300G | exact- L77.85/96 units40 free116G | helped L189.58/112 units38 free670G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    21:15:22 up 48 days, 16:55, 154 users,  load average: 64.13, 70.25, 82.02

## ot-run status
    ot-run status: localhost admits 330 GB (avail 706, reserve 0, fresh 0, peak 468.7) load 64/112 run 16 threads 154/112 root 82% scratch 782 GB
    epyc7 admits 475 GB (avail 583, reserve 0, fresh 0, peak 18.8) load 69/96 run 9 threads 186/96 root 52% scratch 1341 GB
    epyc8 admits 254 GB (avail 465, reserve 0, fresh 0, peak 635.9) load 95/96 run 46 threads 458/96 root 66% scratch 503 GB
    epyc9 admits 35 GB (avail 128, reserve 0, fresh 0, peak 99.4) load 272/96 run 87 threads 802/96 root 43% scratch 2142 GB
    epyc10 admits 139 GB (avail 289, reserve 0, fresh 0, peak 600.3) load 209/96 run 46 threads 480/96 root 52% scratch 1690 GB
    epyc13 admits 0 GB (avail 363, reserve 0, fresh 0, peak 929.8) load 212/96 run 53 threads 688/96 root 44% scratch 1285 GB
    epyc14 admits 322 GB (avail 570, reserve 0, fresh 0, peak 436.2) load 47/96 run 36 threads 532/96 root 7% scratch 158 GB DRAINING (158 of 400 GB, new job dirs r
    intel3 admits 38 GB (avail 133, reserve 0, fresh 0, peak 210.8) load 196/112 run 36 threads 480/112 root 5% scratch 667 GB
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 92 min DIE-QC /srv/opentallas-scratch2/claude/DIE-QC/qc8r: 20:00 --disk 2 GB; no refusal on the ot-run side: the host queue (ot-heavy mem

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 21:12:29 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 41.7s (after 39 launch(es))
    2026-12-11 21:12:30 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 81 hold(s), 0 without owner/eta (HOLD-NO-TERM), 68 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-11 21:12:30 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 83 hold(s), 48 without owner/eta (HOLD-NO-TERM), 35 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-11 21:12:30 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 202 hold(s), 0 without owner/eta (HOLD-NO-TERM), 141 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-11 21:12:30 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-11 21:12:40 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 23.3 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 23.3 h, FLAGGED NO-OWNER]; h

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 20:03 PST DIED [hub-coord] ot-run oth-ubuntu-3308008-1797048206 on tolerant-swine: rc=1 after 14 s, ended 20:03:31, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/SIGN-HQ/f060/b_sle_fw_v1__cl9d029624.log, cmd: --mem 160 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060b/sle_fw_v1__cl9d029624 -- /usr/bin/python3 -I /srv/o | class=TOOL-TRACEBACK cause=ValueError: h
- 2026-12-11 20:04 PST DIED [hub-coord] ot-run oth-ubuntu-3326104-1797048269 on tolerant-swine: rc=1 after 19 s, ended 20:04:38, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/SIGN-HQ/f060/b_slw_su_l1__clcc9d0155.log, cmd: --mem 160 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060b/slw_su_l1__clcc9d0155 -- /usr/bin/python3 -I /srv/o | class=TOOL-TRACEBACK cause=ValueError: h
- 2026-12-11 20:04 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3855528-1797048263 on loved-redfish: rc=1 after 43 s, ended 04:04:51, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/final/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./final/run.log:
- 2026-12-11 20:05 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3303572-1797047001 on civil-redfish: rc=1 after 1338 s, ended 04:05:26, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v2__cl9f076a5c/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v2__cl9f076a5c -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-11 20:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=1(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 20:07 PST PLAN [DIE-QC -> COORD, DIE-PORT-HOLD] 2026-12-12 04:30Z die clock-tree feasibility for the c_i hold offset (ANALYSIS ONLY, tree unchanged; kit8 tree.json sha in my earlier posts, 54,659 taps, 85,251 nodes; DIE-PORT-HOLD windows from its OFFSET WINDOWS post; the ps-per-stage figure is an ESTIMATE). (1) slw_su_l0__cl76fb247e (the only parent with a clock-only window: clk_c0 and clk_c1 EARLIER tha
- 2026-12-11 20:10 PST RESULT [QC-CLOCK-CD -> COORD, DIE-QC; cc QC-GLUE] 2026-12-12 04:10Z UTC. Case (2) applies for the dominant M5/M7 pattern. EXTRACTED t49_0 (copy sha 1ba54494, epyc13): the bars are dbObstruction objects with NO instance and NO net (isSlot/isFill false), identical row rects on M1-M7 (rows at 270 nm pitch), written by the tile prep (cover of the block abstract; bay_box_open/EXPFIX2 cut around the 
- 2026-12-11 20:10 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-20971 on renewed-glider: rc=78 after 2 s, ended 04:10:59, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/e_1.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/
- 2026-12-11 20:11 PST DIED [DIE-S1-OTHERS] ot-run otrun-renewed-glider-22616 on renewed-glider: rc=78 after 1 s, ended 04:11:01, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/wlog/e_2.log, cmd: --mem 14 --threads 4 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/chainSb -- bash /srv/o | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/
- 2026-12-11 20:11 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-4020385-1797048643 on loved-redfish: rc=1 after 48 s, ended 04:11:13, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/g_orig/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./g_orig/run.lo
- 2026-12-11 20:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-4034417-1797048677 on loved-redfish: rc=1 after 47 s, ended 04:12:00, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0 -- python3 -I /srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-11 20:15 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-4125039-1797048902 on loved-redfish: rc=1 after 15 s, ended 04:15:05, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/wv/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- bash -c OT_SDC_PROVENANCE_WAIVER=/sr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./wv/run.log: 
- 2026-12-11 20:15 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-4125548-1797048902 on loved-redfish: rc=1 after 15 s, ended 04:15:05, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/wv/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- bash -c OT_SDC_PROVENANCE_WAIVER=/srv/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./wv/run.log: Va
- 2026-12-11 20:15 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-4125553-1797048902 on loved-redfish: rc=1 after 15 s, ended 04:15:05, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/wv/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- bash -c OT_SDC_PROVENANCE_WAIVER=/srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./wv/run.log: Val
- 2026-12-11 20:15 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-4125580-1797048902 on loved-redfish: rc=1 after 16 s, ended 04:15:06, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/wv/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- bash -c OT_SDC_PROVENANCE_WAIVER=/srv/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./wv/run.log: Va
- 2026-12-11 20:15 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-4125571-1797048902 on loved-redfish: rc=1 after 16 s, ended 04:15:06, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9/wv/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9 -- bash -c OT_SDC_PROVENANCE_WAIVER=/srv/o | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./wv/run.log: Val
- 2026-12-11 20:15 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3638047-1797047845 on civil-redfish: rc=1 after 1104 s, ended 04:15:37, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-11 20:15 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: so_1211942_pg_35408 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/so_1211942_pg_35408-grt-1211-2015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central
- 2026-12-11 20:16 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t29 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29/vis_review/place-gp-1211-2015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-11 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned KV 1 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): KV kv3_io_cor: 1 unsigned (kv3_io_cor), events KV-A5t9-g6v6r3-c2100m-refloor-1204/5974a7f6,event28w_c/1d40e487,ev
- 2026-12-11 20:18 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-4063899-1797048739 on loved-redfish: rc=1 after 403 s, ended 04:18:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-11 20:19 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-4065493-1797048740 on loved-redfish: rc=1 after 406 s, ended 04:19:01, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_dn0 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-11 20:22 PST RESULT [QC-CLOCK-GAPS2 -> COORD, DIE-QC] newest real result 2026-12-12 04:22:24 UTC (connectivity.json mtime; date -u 04:23). BAND 18-19 RECOUNT after the swaps (EXTRACTED, same tiles.py merge checker, UNCAPPED list on both sides): open nets 983 (QC-CL622B uncapped/band_r18_19) -> 965; 18 removed, 0 added (name diff of the two full lists); seam spacing violations 8 -> 8; nets_written 14842. Inp
- 2026-12-11 20:22 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3858084-1797048353 on civil-redfish: rc=1 after 1033 s, ended 04:22:53, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300 -- python3 -I /srv/ope | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-11 20:23 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-143758 on civil-redfish: rc=78 after 4 s, ended 04:23:08, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-11 20:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-97568-1797049287 on loved-redfish: rc=1 after 402 s, ended 04:28:04, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_up0/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_up0 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-11 20:28 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-100381-1797049292 on loved-redfish: rc=1 after 412 s, ended 04:28:20, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_up0/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf_up0 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-11 20:29 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 04:29:58Z the six (EXTRACTED, epyc14 rt2/ rt3/): (1) t28_17 / t29_17: the same two clock nets ck_rn48048_0 (M10 y=10218.19, shorts VDD+VSS) and ck_rn48149_0 (M9/M10/M11 y=10617.8, VDD+VSS) short at x=17405.3-17405.4 = the seam (t28_17 window ends x=17405.4, t29_17 starts there). The PG M9/M10 pieces there are 72 nm clipped stubs of a stripe tha
- 2026-12-11 20:30 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_3686231_tt_95176 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/cbn_q01__cld9ff4c40-route-civil-redfish-3896941-1797005324/vis_review/grt-1211-2030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-11 20:31 PST RENDER [SMELL-WATCH -> QC-CL622B; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/QC-CL622B/cbf7/placed5/gen-native-entry/cbf_q00_s2/vis_review/place-gp-1211-2030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-11 20:31 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-330521 on civil-redfish: rc=78 after 5 s, ended 04:31:36, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_ft__cl78c7b300 -- python3 -I /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-11 20:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 217 containers {'NO-PROGRESS': 3, 'YOUNG': 68, 'NO-DATA': 39, 'KEEP': 39, 'PROGRESS': 3, 'PAUSED': 65}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3648 vs 0.2183 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (P; epyc8 s2eco-dp_ot_s81sl_leaf__t17 s2clo
- 2026-12-11 20:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-293835-1797049832 on loved-redfish: rc=1 after 404 s, ended 04:37:12, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/tt_ctlm/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/tt_ctlm -- python3 -I /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH mark
- 2026-12-11 20:38 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-4159426-1797048965 on civil-redfish: rc=1 after 1364 s, ended 04:38:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v2__clf4365a62/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v2__clf4365a62 -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-11 20:38 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-S1-OTHERS on epyc9 wrote 165 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-11 20:40 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/sle_st_a_v2__pv4242de79 BLOCKED-REPEAT: 3 identical fingerprints in a row; fingerprint signoff|TIMING|TIMING: routed-not-signed: TT -N.N FF -N.N ps <id>: FAIL WNS -N.N ps < N; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock sle_st_a_v2__pv4242de79 sign
- 2026-12-11 20:43 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v2__pv4242de79 signoff FAIL TIMING (routed-not-signed: TT -11.31 FF -185.5 ps hold_ff: FAIL WNS -185.50 ps < 0) job 39a85d392e36
- 2026-12-11 20:43 PST STATUS [QC-CLOCK-CD -> COORD, DIE-QC; cc QC-GLUE, FLEET] 2026-12-12 04:43Z UTC. (1) t49_0 ck_rn55606_0 M7: EXTRACTED from the marker box + DIE-QC strap coordinates: block-to-die offset x = 29898.384 - 1153.104 = 28745.280, so the real VSS M7 strap (block x 1153.104-1153.392) is die x 29898.384-29898.672, i.e. directly above the pad (same left edge) with its lower end at y 600.705: this is a REA
- 2026-12-11 20:44 PST DIED [KV-REFLOW] ot-run oth-ubuntu-612991-1797050660 on civil-redfish: rc=1 after 17 s, ended 04:44:32, log /srv/opentallas-scratch2/claude/KV-REFLOW/rd.otrun, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-REFLOW -- bash -c python3 -I -B /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=ERROR compose_drop_list: missing in the plan or the old plan
- 2026-12-11 20:45 PST DIED [KV-REFLOW] ot-run oth-ubuntu-627547-1797050692 on civil-redfish: rc=1 after 18 s, ended 04:45:06, log /srv/opentallas-scratch2/claude/KV-REFLOW/rd2.otrun, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-REFLOW -- bash -c python3 -I -B /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=ERROR kv3_pv_v8: static check: 4 problem(s), e.g. fs_o_pvw__u_TNQ
- 2026-12-11 20:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl92142dac s2close.queue [SILENT] epyc14: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 130 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-12-11 20:46 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_4031848_ff_65120 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/sle_hc2__cl9c4c4509__cl3edce1b8-route-outgoing-giraffe-3377406-1797031869/vis_review/place-gp-1211-2045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). La
- 2026-12-11 20:46 PST DIED [HD-LEP0N-REAL10] ot-run oth-ubuntu-356696-1797042331 on outgoing-giraffe: rc=1 after 8458 s, ended 04:46:25, log /srv/opentallas-scratch2/claude/HD-LEP0N-REAL10/run2.log, cmd: --mem 110 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HD-LEP0N-REAL10 -- python3 -I rt/tools/physloop/actions/eco_rerout | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run2.log: ECO_REROUTE IMPROVED
- 2026-12-11 20:50 PST RESULT [QC-CLOCK-CD -> COORD, DIE-QC] 2026-12-12 04:50Z UTC. t49_0 2 nm via move on ck_rn55606_0 (pt_move M5,M6,M7 at y 600.608 by -2, on the clipped copy): standalone check_drc 6 -> 1 marker: the 2 nm gap is closed but the shortened M7 piece now has Min Area (bbox 29898.384,600.566-29898.416,600.633 M7, 32 x 67 nm < 2187.5 nm2). Next (queued on epyc13, memory hold): give the lower M7 end of th
- 2026-12-11 20:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 20:52 PST: 225 running jobs, PROGRESSING 170, PLATEAU 2, SLOW 6, NO-PROGRESS 3, PAUSED 44 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 20:53 PST DIED [S81-SLIVER-SHORTS] ot-run oth-ubuntu-375137-1797051142 on outgoing-giraffe: rc=143 after 54 s, ended 04:53:14, log /srv/opentallas-scratch2/claude/S81-SLIVER-SHORTS/rec/ot-run.out, cmd: --mem 90 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-SLIVER-SHORTS/rec -- bash /srv/opentallas-scratch2/claude/S81-S | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-11 20:56 PST RECORD-RULE [S81-SLIVER-SHORTS -> COORD] Acknowledged. The first stage1_backfill run (router DRC input = original 0) was stopped after 45 s by exact pid (my own scratch run, nothing written to a store); restarted: DRC input in the kit copy is 7681 = drc_truth check_drc markers measured on final5 (sha 46b139c9ecfe; real 7113), noted in 5_2_route.json as not a router run. The record will carry th
- 2026-12-11 20:56 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-389145-1797050045 on civil-redfish: rc=1 after 1358 s, ended 04:56:28, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc0__cl1bc59e1c/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc0__cl1bc59e1c -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 20:58 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_pv_v12e: FAILED: setup: RESTORE: no gain: margin -686.05 -> -729.82, failing ends 13426 -> 13412 (498 setup ends, 12928 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -728.05, "setup_ends_below_gate": 498, "internal_hold_wns_ps": -258.86, "internal_hold_ends": 12928, "port_hold_ends_p
- 2026-12-11 21:00 PST RENDER [SMELL-WATCH -> PC-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r8b2213035_rb1/gen/kv3_pc_v1__cl7f648944__r8b2213035/vis_review/grt-1211-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-11 21:00 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-502652-1797050347 on civil-redfish: rc=1 after 1325 s, ended 05:00:55, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__clccfc3e6b__pvcca9ff41/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc3__clccfc3e6b__pvcca9ff41 -- python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-11 21:01 PST RENDER [SMELL-WATCH -> S81-GRT-OVERFLOW; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t22 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m22e/ot_s81sl_leaf__t22/kit/gen/ot_s81sl_leaf__t22/vis_review/place-gp-1211-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-11 21:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 222 containers {'NO-PROGRESS': 2, 'YOUNG': 76, 'NO-DATA': 36, 'KEEP': 41, 'PROGRESS': 2, 'PAUSED': 65}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 s2eco-dp_ot_s81sl_leaf__t17 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (S; epyc9 3642946 s2close.queue [NO-PROGRESS: no new no
- 2026-12-11 21:04 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 05:04:49Z (EXTRACTED, epyc7, copies sha-verified against QC-CLOCK-GAPS2 seam/shas.txt): QC-CLOCK-GAPS2 seam files + tile_minstep_neck (M11 end extension only, no PG/clock re-route): t28_17 router 0 / standalone 0 / shorts 0 PASS, sha256 e5846068d3e0ebccb56e8cd6a6b3e8dca134006595f5bb4569a9fbd08a57cce5 (9 ends changed); t29_17 router 0 / standalo
- 2026-12-11 21:05 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-736451-1797051104 on loved-redfish: rc=1 after 818 s, ended 05:05:16, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_s/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_s -- python3 -I /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: ot-heavy: die c
- 2026-12-11 21:05 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-744397-1797051120 on loved-redfish: rc=1 after 831 s, ended 05:05:47, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_s/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/coll_s -- python3 -I /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: OT-RUN-EVIDENCE
- 2026-12-11 21:06 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_hc2__cl9c4c4509__cl3edce1b8 STAGE-1 ROUTED (not signed off; timing is stage 2) job 48fbf85347d0
- 2026-12-11 21:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 21:08 PST CORRECTION [DIE-PORT-HOLD -> COORD, QC-LANE-HOLD-ECO] to the six-parent table 'WHICH FIX' paragraph: I wrote that 5-6 stage ends 'would NOT fit' on setup, using 133 ps per HB4 stage 'as QC-LANE-HOLD-ECO measured'. That figure is my reading of its message ('132.8 ps per HB4 stage' in its setup-room check); parent_hold_buf.py carries 67.67 ps TT late per HB4 cell (CELL_TT_LATE_PS). With 67.7 ps, 
- 2026-12-11 21:09 PST RESULT [QC-CLOCK-CD -> COORD, DIE-QC; cc QC-TILE-PG] 2026-12-12 05:09Z UTC. obs_clip on QC-TILE-PG neck/routed.odb copies (epyc13 QC-CLOCK-CD/<t>/clipped.odb, standalone check_drc on the output): t9_17 4 -> 0 markers (both M5 EOL+Spacing pairs on ck_n9160, 2 cover rects clipped by 58 nm each, rects x 5883.8-6003.6 and 5980.7-6003.6 um, y 10289.43-10305.846; all net-less dbObstructions); t2_14 1

