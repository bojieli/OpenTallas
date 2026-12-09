# COORD snapshot 2026-12-09 11:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 027ed9d9a416
- 2026-12-09 02:57 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BASHENV] claude/fleet-shim-bashenv-1209@e6aaf08d461 -> main 5adc790751c -> c6352d73e46, no-ff merge, tags flow-20261117-zv-*. Gate: remote gate record from civil-redfish 2026-12-09 10:56 UTC on main 5adc790751c: 2 test file(s) pass (1 failure(s) also fail on main: baseline); tests: test_auto_clean.py test_terminated_hosts.py. Lane FLEET-SHIM-BASHENV.
- 2026-12-09 03:11 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@4be7cfdcdc5 -> main c6352d73e46 -> 1882b0c8dff, no-ff merge, tags flow-20261117-zw-*. Gate: remote gate record from renewed-glider 2026-12-09 11:11 UTC on main c6352d73e46: 29 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm physical/die_plan/hbm_arch_cores physical/die_plan/qwen_compute
- 2026-12-09 03:55 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@738abab1cb0 -> main 1882b0c8dff -> a4a606841b9, no-ff merge, tags flow-20261117-zx-*. Gate: gate record from hub 2026-12-09 03:52 PST on main 1882b0c8dff: 2 test file(s) pass (+16 source dir(s) the tests name: physical/die_plan/hbm/cores/harden physical/die_plan/hbm_arch_cores physical/die_plan/hbm_arch_cores/sm physical/die_plan

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 30 live
- REPEAT-STOP agent ? last post 2026-12-09 11:29 NEEDS-ACTION
- SMELL-WATCH agent ? last post 2026-12-09 11:18 SMELL
- CBC-RULES-1119 agent ? last post 2026-12-09 11:17 HOURLY
- s81 agent ? last post 2026-12-09 11:17 KIT-WAVE
- qwen_compute agent ? last post 2026-12-09 11:17 KIT-WAVE
- HEAD-FIX agent ? last post 2026-12-09 11:17 DIED
- COL-FP agent ? last post 2026-12-09 11:17 DIED
- ac2watch, agent ? last post 2026-12-09 11:16 WATCH
- NOPROG-WATCHDOG agent ? last post 2026-12-09 11:15 NOTICE
- TABLE-AUTO agent ? last post 2026-12-09 11:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-09 11:07 STATE
- AUTO-CLOSE agent ? last post 2026-12-09 11:05 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-09 10:52 STATE
- STACK-TOOLS agent ? last post 2026-12-09 10:52 STATE
- S81-SERDES2 agent ? last post 2026-12-09 10:40 WATCH
- FLEET-OPS-R agent ? last post 2026-12-09 10:38 ALERT
- MERGE-QUEUE agent ? last post 2026-12-09 10:37 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-09 10:28 NEEDS-LANE
- S81-XG-NARROW agent ? last post 2026-12-09 10:24 DIED
- PLACE-S81-DSDV agent ? last post 2026-12-09 10:18 DIED
- PLACE-KV-HUB agent ? last post 2026-12-09 10:11 STATE
- kw43-wave-1109n agent ? last post 2026-12-09 10:02 DIED
- PLACE-KV agent ? last post 2026-12-09 09:50 DIED
- s81_head agent ? last post 2026-12-09 09:47 KIT-WAVE
- DIE-S81-KV agent ? last post 2026-12-09 09:43 T2ATT-C-ROW
- OT-TOOLS-SYNC agent ? last post 2026-12-09 09:19 ALERT
- VIEW-CANARY agent ? last post 2026-12-09 09:17 ALERT
- FLOW-CANARY-R2 agent ? last post 2026-12-09 09:00 VERDICT
- PLACE-KV-HGI agent ? last post 2026-12-09 08:43 STATE
- KV-AREA agent ? last post 2026-12-09 08:40 FT-RESEAT-ROW

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-09 11:30 PST)
count_hourly (row 2026-12-09 11:05): signed any plan 635 | current plan 478 | deferred re-sign 37 (head 3, kv 2, qc 27, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 143 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +142) · timing after route 105 (col_h10_r1__t1__cl95b37463__pv0713a75a, +104) · other flow error 46 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +45) · cancelled (superse
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · signed (count pending) 1 (hd_serdes) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 4 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l2, +1)
- [ ] FAIL.QC.TYPES 93/126 signed · kit rows: held by die owner (plan event pending) 12 (cbx_q10__cl94a12200_h, +11) · cancelled (superseded) 8 (cbf_q00_s2, +7) · running 5 · running (lint advisory) 1 (coll_core)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 7 (cores 1, types 6) · by owner: S81-INT-R3 6, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (89.2h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (82.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (82.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (57.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (52.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (41.6h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (67.6h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (89.2h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 850 commits / missing none
- TOOLS-LAG qwen_kvsys 1394 commits / missing none
- TOOLS-LAG s81 1394 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 766 taps in 5 types, 5 over 1650 sinks; insertion max 457 ps (p50 266, p90 282), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 21388 taps in 214 types, 229 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-09 11:05 | tolera L129.87/112 units0 free610G | loved- L161.70/96 units54 free1524G | outgoi L193.76/96 units49 free1550G | renewe L177.19/96 units57 free3570G | civil- L156.13/96 units38 free2961G | mighty L1.84/96 units14 free3613G | exact- L174.97/96 units62 free2006G | helped L124.70/112 units31 free2069G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  355G   90G  80% /
    11:30:26 up 46 days,  7:10, 190 users,  load average: 94.92, 95.56, 101.05

## ot-run status
    ot-run status: localhost admits 69 GB (avail 304, reserve 0, fresh 0, peak 389.9) load 95/112 run 26 threads 258/112 root 80% scratch 932 GB
    epyc7 admits 246 GB (avail 453, reserve 0, fresh 0, peak 389) load 184/96 waiters 1:73 GB oldest 46.3 h run 53 threads 510/96 root 55% scratch 1593 GB
    epyc8 admits 188 GB (avail 364, reserve 0, fresh 0, peak 459.7) load 200/96 waiters 1:49 GB oldest 46.2 h run 49 threads 452/96 root 70% scratch 1564 GB
    epyc9 admits 261 GB (avail 476, reserve 0, fresh 0, peak 356.2) load 172/96 waiters 1:66 GB oldest 40.5 h run 53 threads 586/96 root 46% scratch 3642 GB
    epyc10 admits 299 GB (avail 469, reserve 0, fresh 0, peak 649.7) load 116/96 run 33 threads 346/96 root 54% scratch 2969 GB
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 126 GB (avail 269, reserve 0, fresh 0, peak 142.9) load 174/96 run 58 threads 474/96 root 7% scratch 1965 GB
    intel3 admits 341 GB (avail 600, reserve 0, fresh 0, peak 233) load 87/112 run 33 threads 400/112 root 4% scratch 2059 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-09 11:29:22 PST AUTOPILOT: KIT-WAVE REPEAT-STOP s81/col_h9_r0_p1__t1__pvf9acce4c: BLOCKED-CAP:cap|13 attempts (13 failed attempts in plan event 33aebeb712 (one cause: route|DRT-0255 net u_boun
    2026-12-09 11:29:51 PST AUTOPILOT: KIT-WAVE SUBSTEP-1 epyc10: 9 sub-step ODBs, 2.3 GB removed in 5 terminal attempts (kit_wave_substep_prune.tsv)
    2026-12-09 11:30:24 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-09 11:30:24 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE intel3 qwen_kvsys: package /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204: import bind_elab; import bind_po
    2026-12-09 11:30:24 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE intel3 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_ban
    2026-12-09 11:30:24 PST AUTOPILOT: KIT-WAVE SRC-LINK qwen_kvsys: intel3: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/tree -> /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_re

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-09 10:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 264 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 122, 'NO-DATA': 22, 'KEEP': 36, 'PROGRESS': 16, 'PAUSED': 65}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 qfd_qc_su_lane_w_l6_w3b7dc5 5_1_grt [NO-PROGRESS: repair_Viol best 81 vs 81 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (Q; epyc10 hd_lep0N 5_1_grt [G
- 2026-12-09 10:15 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l6/qfd_qc_su_lane_w_l6_w3b7dc5 (epyc9 oth-ubuntu-819546-1796790812 5_1_grt, job 13.7 h): repair_Viol best 81 vs 81 before window: < 2 % in 6 h; repair_Viol best 81 last 81 rows 68 | before-window best 81, window best 81. Not cancelled (lane-own kit, COORD 11-
- 2026-12-09 10:18 PST DIED [S81-XG-NARROW] ot-run oth-ubuntu-1974214-1796839713 on tolerant-swine: rc=2 after 571 s, ended 10:18:00, log /srv/opentallas-scratch2/claude/S81-XG-NARROW/log/gen3.log, cmd: --mem 16 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-XG-NARROW/wt3 -- bash /srv/opentallas-scratch2/claude/S81-XG-N | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scrat
- 2026-12-09 10:18 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 1eaa36ee76 s81_head/place/PLAN plan geometry / site @place: FAIL_route make exit N: N_N_pla: 1 item(s), no RESULT/ACK from COORD in 30 min: hd_st_n3_transit. COORD: start or assign a lane for this class; this relay does not repeat (class 1eaa36ee76).
- 2026-12-09 10:18 PST DIED [PLACE-S81-DSDV] ot-run oth-ubuntu-1389391-1796831159 on loved-redfish: rc=2 after 9166 s, ended 18:18:27 env=wave+0, log /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.spnh/gen/dsdv_slice_lepe_mu_C__t1.launch2.log, cmd: --priority die --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.spnh/gen/dsdv_slice_lepe_mu_C__t1 | class=TOOL-TRACEBACK caus
- 2026-12-09 10:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current e42ec662881d != hub 755b864ee0ae. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-09 10:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) 
- 2026-12-09 10:24 PST DIED [S81-XG-NARROW] ot-run oth-ubuntu-2881156-1796840331 on tolerant-swine: rc=2 after 317 s, ended 10:24:05, log /srv/opentallas-scratch2/claude/S81-XG-NARROW/log/gen3.log, cmd: --mem 16 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-XG-NARROW/wt3 -- bash /srv/opentallas-scratch2/claude/S81-XG-N | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scrat
- 2026-12-09 10:28 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 1eaa36ee76 s81_head/place/PLAN plan geometry / site @place: FAIL_route make exit N: N_N_pla: 1 item(s), no RESULT/ACK from COORD in 40 min: hd_st_n3_transit. COORD: start or assign a lane for this class; this relay does not repeat (class 1eaa36ee76).
- 2026-12-09 10:29 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_kv3_pc_v1__cl4ea58a5c__r877307f5d: NOT CLOSED: 4514 setup ends, 3782 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -596.62, "setup_ends_below_gate": 4514, "internal_hold_wns_ps": -459.86, "internal_hold_ends": 3782, "port_hold_ends_parent": 597, "passed": false} |
- 2026-12-09 10:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_c 4_1_cts [CTS] intel2: CTS stage 2.0 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_su_c-2885082-4_1_cts-1209-1030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-09 10:31 PST WATCH [ac2watch, intel2] /srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r877307f5d/gen/kv3_pc_v1__cl4ea58a5c__r877307f5d/s2close: first {"tt_wns_ps": -596.62, "setup_ends_below_gate": 4514, "internal_hold_wns_ps": -459.86, "internal_hold_ends": 3782, "port_hold_ends_parent": 597, "passed": false} final {"tt_wns_ps": -596.62, "setup_ends_below_gate": 4514, "internal_hold_wns_ps"
- 2026-12-09 10:31 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t30/attempt_7/gen__s2r0/ot_s81sl_leaf__t30/s2close: first {"tt_wns_ps": 7.92, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -112.42, "internal_hold_ends": 2799, "port_hold_ends_parent": 563, "passed": false} final {"tt_wns_ps": 8.52, "setup_ends_below_gate": 0, "i
- 2026-12-09 10:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES2, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: serdes__t3 PLACE-GP: WNS -23871.4 ps, TNS -24244028, 17410 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_wstage/gen/serdes__t3/vis_review/place-gp-1209-1000PST. Early trigger: start the structural fix now; 
- 2026-12-09 10:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 245 containers {'GRT-LABEL': 2, 'YOUNG': 104, 'NO-DATA': 20, 'KEEP': 36, 'PROGRESS': 16, 'PAUSED': 67}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc7 svc_hi_dsdv_svc_rs__t2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 18073 at round 1
- 2026-12-09 10:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current e42ec662881d != hub 755b864ee0ae
- 2026-12-09 10:38 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109n on epyc9 wrote 33 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-09 10:40 PST WATCH [S81-SERDES2 timer] padeco2-t2 unit=inactive |padeco2-t12 unit=inactive |t3-route |t14-pmagap 0 |t14-stg 5_3_fillcell.log 1 |t15a212-record 1 0 |t3-redo unit=active stage=3_place.odb fail=0 ||
- 2026-12-09 10:43 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r1__t1__clf32cde8d__pv48cfde67 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1__
- 2026-12-09 10:45 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l4/qfd_qc_su_lane_w_l4_wd7e00f (epyc9 oth-ubuntu-819542-1796790812 5_1_grt, job 14.2 h): repair_Viol best 174 vs 174 before window: < 2 % in 6 h; repair_Viol best 174 last 174 rows 3 | before-window best 174, window best 174. Not cancelled (lane-own kit, COOR
- 2026-12-09 10:46 PST SMELL [SMELL-WATCH -> PLACE-KV; cc COORD] 1 kit-class(es): kv3_pv_v12e 3_3_place_gp [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v12e/work/gen/kv3_pv_v12e/smell_review/3_3_place_gp-1209-1046PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NO
- 2026-12-09 10:46 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/HEAD-FIX/done9/hd_st_n3_turn/s2close: first {"tt_wns_ps": 180.44, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -54.54, "internal_hold_ends": 10, "port_hold_ends_parent": 5176, "passed": false} final {"tt_wns_ps": 180.55, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 5176,
- 2026-12-09 10:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_ctl__cla4f6f12f 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_ctl__cla4f6f12f-3315838-4_1_cts-1209-1046PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits
- 2026-12-09 10:47 PST RENDER [SMELL-WATCH -> PLACE-KV; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-KV/hgi/v1c42/kv3_hgi_v1__cl42bc8b12/vis_review/place-gp-1209-1045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched
- 2026-12-09 10:47 PST RENDER [SMELL-WATCH -> PLACE-S81-DSDV; cc COORD] 1 checkpoint render(s) started: dsdv_slice_lepw_mus_C__t1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus-nar-east-1209/gen/dsdv_slice_lepw_mus_C__t1/vis_review/place-gp-1209-1045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-09 10:47 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t43 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st43-court/ot_s81sl_leaf__t43/kit/gen/ot_s81sl_leaf__t43/vis_review/place-gp-1209-1045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-09 10:48 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-PC, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r877307f5d/gen__s2r0/kv3_pc_v1__cl4ea58a5c__r877307f5d/vis_review/place-gp-1209-1045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log ther
- 2026-12-09 10:48 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-PC, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl4ea58a5c PLACE-GP: WNS -866.1 ps, TNS -5117, 2 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r877307f5d/gen__s2r0/kv3_pc_v1__cl4ea58a5c__r877307f5d/vis_review/place-gp-1209-1045PST. Early trigger:
- 2026-12-09 10:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 239 containers {'NO-PROGRESS': 1, 'YOUNG': 106, 'NO-DATA': 18, 'KEEP': 37, 'PROGRESS': 17, 'PAUSED': 60}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 qfd_qc_su_lane_w_l4_wd7e00f 5_1_grt [NO-PROGRESS: repair_Viol best 174 vs 174 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (Q
- 2026-12-09 10:45 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l4/qfd_qc_su_lane_w_l4_wd7e00f (epyc9 oth-ubuntu-819542-1796790812 5_1_grt, job 14.2 h): repair_Viol best 174 vs 174 before window: < 2 % in 6 h; repair_Viol best 174 last 174 rows 3 | before-window best 174, window best 174. Not cancelled (lane-own kit, COOR
- 2026-12-09 10:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-09 10:52 PST: 206 running jobs, PROGRESSING 158, PLATEAU 12, SLOW 11, NO-PROGRESS 2, PAUSED 23 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-09 10:52 PST STATE [STACK-TOOLS -> COORD; cc DIE-QC] M8 cover opening built and measured on t13_20 (ot-run only): real M8 metal of signed block dbs (real_m8.py, 0 PG, signal wires only) replaces the coarse 270 nm cover rects (m8_open.py, bloat 40 nm). Fresh check_drc before->after: Short 186->11 (M8 179->4), Metal Spacing 115->57, Min Step/Rect Only/EOL/Cut Spacing unchanged, no new class; ODB short scan 0-
- 2026-12-09 10:53 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r1__t1__clf32cde8d__pv63f488e9 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1__
- 2026-12-09 10:53 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 STAGE-1 ROUTED (not signed off; timing is stage 2) job 186d25c236c7
- 2026-12-09 11:00 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l1/qfd_qc_su_lane_w_l1_w0e61bf (epyc7 oth-ubuntu-3095316-1796806481 5_1_grt, job 10.1 h): repair_Viol best 158 vs 158 before window: < 2 % in 6 h; repair_Viol best 158 last 158 rows 25 | before-window best 158, window best 158. Not cancelled (lane-own kit, CO
- 2026-12-09 11:01 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_st_a_v1 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c2-grt-1209-1100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-09 11:01 PST SMELL [SMELL-WATCH -> PLACE-KV; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_hgi_v1__cl42bc8b12 PLACE-GP: WNS -554.5 ps, TNS -1057, 2 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/PLACE-KV/hgi/v1c42/kv3_hgi_v1__cl42bc8b12/vis_review/place-gp-1209-1045PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-09 11:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 241 containers {'NO-PROGRESS': 1, 'YOUNG': 103, 'NO-DATA': 23, 'KEEP': 41, 'PROGRESS': 13, 'PAUSED': 60}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 qfd_qc_su_lane_w_l1_w0e61bf 5_1_grt [NO-PROGRESS: repair_Viol best 158 vs 158 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (Q
- 2026-12-09 11:00 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l1/qfd_qc_su_lane_w_l1_w0e61bf (epyc7 oth-ubuntu-3095316-1796806481 5_1_grt, job 10.1 h): repair_Viol best 158 vs 158 before window: < 2 % in 6 h; repair_Viol best 158 last 158 rows 25 | before-window best 158, window best 158. Not cancelled (lane-own kit, CO
- 2026-12-09 11:05 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_tt_ctlm: NOT CLOSED: 334 setup ends, 7374 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -287.72, "setup_ends_below_gate": 334, "internal_hold_wns_ps": -168.03, "internal_hold_ends": 7374, "port_hold_ends_parent": 87, "passed": false} | final {"tt_wns_ps": -287.72, 
- 2026-12-09 11:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-09 11:08 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 STAGE-2 LAUNCHED (timing pass of the ROUTED kit)
- 2026-12-09 11:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 586 unsigned rows, 12 changed since 2026-12-09 10:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-09 11:15 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l0/qfd_qc_su_lane_w_l0_we96f11 (epyc7 oth-ubuntu-3095642-1796806481 5_1_grt, job 10.3 h): repair_Viol best 147 vs 147 before window: < 2 % in 6 h; repair_Viol best 147 last 147 rows 134 | before-window best 147, window best 147. Not cancelled (lane-own kit, C
- 2026-12-09 11:16 PST SMELL [SMELL-WATCH -> SIGN-QC-HEAD; cc COORD] 1 kit-class(es): hd_host_e s2close.queue14 [SILENT] epyc14: log silent 3.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_host_e/hd_host_e/smell_review/s2close.queue14-1209-1116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NO
- 2026-12-09 11:16 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/slw_fw_v3-route-loved-redfish-1739722-1796558516/work/s2close: gone
- 2026-12-09 11:16 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/tt_ctlm_1208091457/gen/tt_ctlm/s2close: first {"tt_wns_ps": -287.72, "setup_ends_below_gate": 334, "internal_hold_wns_ps": -168.03, "internal_hold_ends": 7374, "port_hold_ends_parent": 87, "passed": false} final {"tt_wns_ps": -287.72, "setup
- 2026-12-09 11:16 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t41 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st41-court/ot_s81sl_leaf__t41/kit/gen/ot_s81sl_leaf__t41/vis_review/place-gp-1209-1115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-09 11:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-09 11:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: tt_ctlm PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/tt_ctlm_1208091457/gen__s2r0/tt_ctlm/vis_review/place-gp-1209-1115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, wr
- 2026-12-09 11:17 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_su_c__cl19bb38ef PREFLIGHT-ADVISORY clock_entry_clear 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_channels 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_pin_grid 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 27
- 2026-12-09 11:17 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h9_r0_p5__t1__pvc6e5797f STAGE-1 ROUTED (not signed off; timing is stage 2) job 41698a8989d8; col_h9_r0_p5__t1__pvc6e5797f STAGE-2 LAUNCHED (timing pass of the ROUTED kit)
- 2026-12-09 11:17 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2591314-1796830608 on renewed-glider: rc=2 after 13250 s, ended 19:17:32, log /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_mesh_c.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_mesh_c --hosts epyc9 --no-spill -- env ORIG_ODB=/srv/opentall | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./route.log: [ERROR DRT-1231] 
- 2026-12-09 11:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: so_2166507_ff_71433 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q11__cl49ae4555/attempt_19/gen/cbn_q11__cl49ae4555/vis_review/place-gp-1209-1115PST (floorplan.png, density.png, SMELL.txt
- 2026-12-09 11:17 PST DIED [COL-FP] ot-run oth-ubuntu-654268-1796834447 on tolerant-swine: rc=143 after 9438 s, ended 11:17:52, log /srv/opentallas-scratch2/claude/COL-FP/route_col_h9_r1__t1__cl49d7a23e__pv3a0a8b60_exact-sole.log, cmd: --mem 40 --threads 8 --hosts exact-sole --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-F | class=CANCEL cause=SIGTERM (rc 143): can
- 2026-12-09 11:18 PST SMELL [SMELL-WATCH -> PLACE-S81-DSDV; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepw_mus_C__t1 PLACE-GP: WNS -12033.5 ps, TNS -22319784, 15342 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus-nar-east-1209/gen/dsdv_slice_lepw_mus_C__t1/vis_review/place-gp-1209-1045PST. Early trigger: start the structural fi
- 2026-12-09 11:18 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t43 PLACE-GP: WNS -7289.8 ps, TNS -8947395, 9069 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st43-court/ot_s81sl_leaf__t43/kit/gen/ot_s81sl_leaf__t43/vis_review/place-gp-1209-1045PST. Early trigger: start the structural fix
- 2026-12-09 11:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 236 containers {'NO-PROGRESS': 1, 'YOUNG': 106, 'NO-DATA': 27, 'KEEP': 38, 'PROGRESS': 13, 'PAUSED': 51}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 qfd_qc_su_lane_w_l0_we96f11 5_1_grt [NO-PROGRESS: repair_Viol best 147 vs 147 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (Q
- 2026-12-09 11:15 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l0/qfd_qc_su_lane_w_l0_we96f11 (epyc7 oth-ubuntu-3095642-1796806481 5_1_grt, job 10.3 h): repair_Viol best 147 vs 147 before window: < 2 % in 6 h; repair_Viol best 147 last 147 rows 134 | before-window best 147, window best 147. Not cancelled (lane-own kit, C
- 2026-12-09 11:29 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p1__t1__pvf9acce4c BLOCKED-CAP: 13 failed attempts in plan event 33aebeb712 (one cause: route|DRT-0255 net u_bound.u_ist_frame_int_o0_4/net130414: box 653220 1247730 657210 1251720; 12 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|13 attempts; the wave launches it again only when one of its own input

