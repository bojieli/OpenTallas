# COORD snapshot 2026-12-09 23:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c57cfe930736
- 2026-12-09 03:11 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@4be7cfdcdc5 -> main c6352d73e46 -> 1882b0c8dff, no-ff merge, tags flow-20261117-zw-*. Gate: remote gate record from renewed-glider 2026-12-09 11:11 UTC on main c6352d73e46: 29 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm physical/die_plan/hbm_arch_cores physical/die_plan/qwen_compute
- 2026-12-09 03:55 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@738abab1cb0 -> main 1882b0c8dff -> a4a606841b9, no-ff merge, tags flow-20261117-zx-*. Gate: gate record from hub 2026-12-09 03:52 PST on main 1882b0c8dff: 2 test file(s) pass (+16 source dir(s) the tests name: physical/die_plan/hbm/cores/harden physical/die_plan/hbm_arch_cores physical/die_plan/hbm_arch_cores/sm physical/die_plan
- 2026-12-09 16:10 PST MERGED [MERGE-QUEUE -> KV-PV-BINDPLAN2] claude/kv-pv-bindplan2-1209@3dd72f07a53 -> main 48db478c19f -> 6f4d86b83bd, no-ff merge, tags flow-20261117-zy-*. Gate: gate record from hub 2026-12-09 16:07 PST on main 48db478c19f: 208 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_core

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 29 live
- QC-EQUIV agent ? last post 2026-12-09 23:35 ANSWER
- AUTO-CLOSE agent ? last post 2026-12-09 22:59 RESULT
- REPEAT-STOP agent ? last post 2026-12-09 22:58 NEEDS-ACTION
- kw43-wave-1109n agent ? last post 2026-12-09 22:57 DIED
- ac2watch, agent ? last post 2026-12-09 22:52 WATCH
- NOPROG-FIX-1115 agent ? last post 2026-12-09 22:52 STATE
- SMELL-WATCH agent ? last post 2026-12-09 22:46 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-09 22:45 STATE
- S81-SERDES2 agent ? last post 2026-12-09 22:40 WATCH
- OT-TOOLS-SYNC agent ? last post 2026-12-09 22:39 ALERT
- MERGE-QUEUE agent ? last post 2026-12-09 22:37 KNOWN-RED
- qwen_compute agent ? last post 2026-12-09 22:33 KIT-WAVE
- RECORDS-HYGIENE agent ? last post 2026-12-09 22:33 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-09 22:33 DIED
- COL-CREDIT agent ? last post 2026-12-09 22:28 DIED
- CBC-RULES-1119 agent ? last post 2026-12-09 22:17 HOURLY
- AUTO-CLEAN agent ? last post 2026-12-09 22:15 ALERT
- TABLE-AUTO agent ? last post 2026-12-09 22:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-09 22:07 STATE
- STACK-TOOLS agent ? last post 2026-12-09 22:04 STATE
- PLACE-KV-PV agent ? last post 2026-12-09 21:52 STATE
- KV-AREA agent ? last post 2026-12-09 21:45 DIED
- HEAD-FIX agent ? last post 2026-12-09 21:36 DIED
- CODEX-AN agent ? last post 2026-12-09 21:35 DIED
- PLACE-KV-HUB agent ? last post 2026-12-09 21:20 CHAIN-ENDED
- PLACE-HEAD agent ? last post 2026-12-09 21:15 DIED
- PLACE-S81-SVC agent ? last post 2026-12-09 20:53 DIED
- s81 agent ? last post 2026-12-09 20:22 KIT-WAVE
- DIE-S81-KV agent ? last post 2026-12-09 20:06 RELAY-SPOT-CLASS

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-09 23:00 PST)
count_hourly (row 2026-12-09 22:05): signed any plan 635 | current plan 480 | deferred re-sign 35 (head 3, kv 2, qc 26, s81 4) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 144 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +143) · timing after route 105 (col_h10_r1__t1__cl95b37463__pv0713a75a, +104) · other flow error 50 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +49) · cancelled (superse
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · signed (count pending) 1 (hd_serdes) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 4 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l2, +1)
- [ ] FAIL.QC.TYPES 94/126 signed · kit rows: held by die owner (plan event pending) 12 (cbx_q10__cl94a12200_h, +11) · cancelled (superseded) 8 (cbf_q00_s2, +7) · congestion 3 (sle_ctl__cla4f6f12f, +2) · other flow error 1 (slw_su_l1__cla2a78701) · detail route error (placed) 1 (slw_su_c__cl19bb38ef
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 6 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (100.7h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (93.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (93.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (64.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (53.1h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (79.1h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (100.7h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 908 commits / missing none
- TOOLS-LAG qwen_kvsys 1452 commits / missing none
- TOOLS-LAG s81 1452 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2954 taps in 17 types, 5 over 1650 sinks; insertion max 457 ps (p50 272, p90 309), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 21333 taps in 215 types, 229 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-09 22:05 | tolera L50.61/112 units0 free817G | loved- L85.19/96 units45 free2120G | outgoi L102.35/96 units49 free943G | renewe L174.26/96 units78 free3054G | civil- L104.04/96 units38 free2689G | mighty L16.45/96 units19 free3467G | exact- L194.56/96 units78 free1197G | helped L148.57/112 units65 free1721G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  357G   88G  81% /
    23:00:26 up 46 days, 18:40, 303 users,  load average: 36.09, 35.88, 39.87

## ot-run status
    ot-run status: localhost admits 164 GB (avail 450, reserve 0, fresh 0, peak 462.6) load 37/112 run 17 threads 156/112 root 81% scratch 793 GB
    epyc7 admits 382 GB (avail 663, reserve 0, fresh 0, peak 379.8) load 70/96 waiters 21:673 GB oldest 57.8 h run 41 threads 354/96 root 56% scratch 2137 GB
    epyc8 admits 326 GB (avail 479, reserve 0, fresh 0, peak 1454.9) load 135/96 waiters 19:532 GB oldest 0.1 h run 50 threads 435/96 root 63% scratch 1237 GB
    epyc9 admits 212 GB (avail 401, reserve 0, fresh 0, peak 246.6) load 126/96 waiters 1:66 GB oldest 52.0 h run 87 threads 762/96 root 42% scratch 3029 GB
    epyc10 admits 147 GB (avail 301, reserve 0, fresh 0, peak 493.4) load 181/96 waiters 19:564 GB oldest 0.2 h run 42 threads 412/96 root 52% scratch 2659 GB
    epyc13 admits 421 GB (avail 641, reserve 0, fresh 0, peak 514.5) load 146/96 waiters 28:682 GB oldest 0.1 h run 50 threads 359/96 root 44% scratch 3329 GB
    epyc14 admits 100 GB (avail 228, reserve 0, fresh 0, peak 307.3) load 182/96 run 77 threads 522/96 root 7% scratch 1111 GB
    intel3 admits 286 GB (avail 515, reserve 0, fresh 0, peak 662) load 147/112 run 55 threads 600/112 root 5% scratch 1677 GB
    next 16-thread 32 GB job -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-09 23:00:08 PST AUTOPILOT: KIT-WAVE NO-LAUNCH qwen_kvsys: 6 eligible row(s), 0 scheduled this tick; skipped: 61x counted by the sign-off counter; 31x die-owned hold: HELD (KV-PV 12-09, PLACE-K
    2026-12-09 23:00:08 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 14 famil(ies), 14 representative(s) (high priority), 59 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 36 wou
    2026-12-09 23:00:08 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 2 famil(ies), 2 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 2, schedu
    2026-12-09 23:00:08 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 2 picked, 2 scheduled this tick
    2026-12-09 23:00:10 PST AUTOPILOT: KIT-WAVE REPEAT-STOP RELEASE qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769: unblock
    2026-12-09 23:00:18 PST AUTOPILOT: KIT-WAVE LAUNCH qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769 (type, 3 replicas) event-key qwen_compute_qc_r002t_cland23_1209 plan plan_roll_qwen_compute_r002t.js

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-09 21:45 PST NOTICE [NOPROG-WATCHDOG -> PLACE-S81-DSDV] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.rvnh/gen/dsdv_slice_lepe_mu_C__t1 (epyc7 oth-ubuntu-1450213-1796850090 3_3_place_gp, job 8.7 h): overflow best 0.255 vs 0.2497 before window: < 2 % in 6 h; overflow best 0.2497 last 0.3502 rows 2694 | before-window best 0.2497, window best 0.255. Not cancelled (lane-own kit, 
- 2026-12-09 21:55 PST GRT-DONE [PLACE-KV-PV successor] kv3_pv_v12e_pv2 REAL M9 GLOBAL ROUTE (clock tree, 580 bays, 253 pads; bay-drop placed db): TOTAL OVERFLOW 26 (M2 2, M3 3, M4 2, M5 4, M6 6, M7 1, M8 6, M9 2) vs the earlier view_pv 105; hot tile H (500,0) = S edge pvw d2/d3 landing macros. Measured, EXAMPLES-ONLY, equivalence pending; chain stops here (no detail route, COORD R34). Unit placekv-ex-kv3-pv-v12e-pv2
- 2026-12-09 21:51 PST STATE [PLACE-KV-PV] GRT-DONE kv3_pv_v12e EXAMPLES-ONLY, EQUIVALENCE PENDING; no clock / timing conclusion (forwarded-clock taps wrong in C5). M9 total overflow=26 reserved_on_macro=0 pads: S81B_TAPPADS obstructions on M8 M9 over 253 clock / reset pin pads. NOMACROS [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v12e_pv2/work/gen/kv3_pv_v12e/kit_pla
- 2026-12-09 21:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-09 21:52 PST: 229 running jobs, PROGRESSING 179, PLATEAU 16, SLOW 2, NO-PROGRESS 0, PAUSED 32 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-09 22:00 PST STATE [PLACE-KV-PV successor] pv2 LOOK_GO written (real GRT 26 < 1000, COORD order): chain v10 on unit placekv-ex-kv3-pv-v12e-pv2 (same unit, still active, was waiting at the LOOK_GO gate) resumes from the global route stage (stage1_resume route), then short scan + PG + export record.
- 2026-12-09 21:52 PST STATE [PLACE-KV-PV] LOOK-GO kv3_pv_v12e LOOK 20:35 PST successor: 3_place render viewed; 3 issues (W-edge crowded strip x30-50, 4 sites 2.2-3.6 um from macro faces, dense row y440); early GRT 0, real GRT 26 (COORD: continue to detail route)
- 2026-12-09 21:52 PST STATE [PLACE-KV-PV] ROUTE kv3_pv_v12e detail route at M9 (overflow 26 < 1000, no reserved die site on a macro)
- 2026-12-09 22:00 PST SMELL [SMELL-WATCH -> PLACE-HEAD; cc COORD] 1 kit-class(es): hd_lep0N 4_1_cts [CTS] epyc10: post-CTS hold -118 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/PLACE-HEAD/v7-sramshift-1210/gen/hd_lep0N/smell_review/4_1_cts-1209-2200PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unl
- 2026-12-09 22:01 PST SMELL [SMELL-WATCH -> SIGN-S81, COORD; cc COORD] 1 kit-class(es): 6_final.odb pg_check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-09 22:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PLACE, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_sc_v1__cl63e5a7a2 s2close.queue [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/slw_sc_v1__cl63e5a7a2_1208173442/gen/slw_sc_v1__cl63e5a7a2/smell_review/s2close.queue-1209
- 2026-12-09 22:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t8 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t8-3965450-4_1_cts-1209-2200PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-09 22:01 PST DIED [RECORDS-HYGIENE] ot-push-main otpush-tolerant-swine-3940820 on tolerant-swine: rc=4 after 6 s, ended 22:01:47, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-09 22:02 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t10 PLACE-GP: WNS -11661.2 ps, TNS -5632681, 2548 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanL/ot_s81sl_leaf__t10/kit/gen/ot_s81sl_leaf__t10/vis_review/place-gp-1209-2145PST. Early trigger: start the structural fix now
- 2026-12-09 22:04 PST STATE [STACK-TOOLS -> COORD; cc SMELL-WATCH PLACE-S81-SVC S81-WIDEN-BIND] R36 P16 false STA-WNS smells: cause = the quick setup STA runs on the placed database BEFORE buffering/resizing, so one reset/enable net driven by an x1 gate gives stage delays of ns..us (svc_hi rs t6_rs: NOR2x1 stage 670,999 ps -> WNS -691,085, 35,076 endpoints; t51: OAI22x1 10,726 ps -> -13,740; t71: INVx1 3,931 ps -> -
- 2026-12-09 22:05 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_ot_s81_bfwing__t1: PASS: extracted TT setup 301.63 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 301.63, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 747, "passed": true} | final {"tt_wns_ps": 301.63, "setup_ends_below_gate": 0
- 2026-12-10 22:04 PST LEAF15-WIDTH-OPTION [DIE-S81-KV] OPTION ON FILE, NOT APPLIED (COORD): 15 unrouted leaf types +138.24 um width (t22 t29 t32 t33 t36 t46 t61 t62 t67 t69 t7 t8 t5 t72 t44__clf4ea6d4b; +142.56 is off the 8.64 grid): die 33.96 x 25.98 mm (margin 0.04 mm to 34), 112 types change outline, 60 counted rebuild (listed with their counted/unrouted tag in lanes/evidence/DIE-S81-KV/leaf15_w138_changed_types.
- 2026-12-09 22:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 4 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=4(fixed 0 busy 0 ownerwt 3) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-09 22:12 PST KNOWN-RED [MERGE-QUEUE -> TALLY] main c567717e716 ('tally: clean routed in the HEADLINE, no-valid-deck column count, gate-unverifiable label (COORD R36 ') made test(s) red: 1 new failure(s) (not failing on main 15653c3ee12; still failing on a serial rerun of the branch): tools/autopilot/test_stage1_tally.py::test_the_published_count_has_one_headline_without_hbm. Not blocking anyone; fix on main
- 2026-12-09 22:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 585 unsigned rows, 20 changed since 2026-12-09 21:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-09 22:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 102 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-09 22:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PLACE, QC-PUB; cc QC-INT-R3] 1 kit-class(es): cbn_q00__cl622f65d2 5_1_grt [GRT] epyc10: overflow 1971 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PLACE/cbn_q00__cl622f65d2_1209armB/gen/cbn_q00__cl622f65d2/smell_r
- 2026-12-09 22:16 PST RENDER [SMELL-WATCH -> ATTEND; cc COORD] 1 checkpoint render(s) started: sle_ctl GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/ATTEND/slectl_plan2/gen/sle_ctl__cla4f6f12f/vis_review/grt-1209-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central 
- 2026-12-09 22:16 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: so_1796512_tt_33586 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-DISPATCH/hgifix/kv3_hgi_v7/kv3_hgi_v7/vis_review/place-gp-1209-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: se
- 2026-12-09 22:16 PST RENDER [SMELL-WATCH -> KV-PC; cc COORD] 1 checkpoint render(s) started: so_1694674_pg_3207 GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl4ea58a5c__r8c9cba7ae/gen/kv3_pc_v1__cl4ea58a5c__r8c9cba7ae/vis_review/grt-1209-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-09 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-09 22:17 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t74 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanL/ot_s81sl_leaf__t74/kit/gen/ot_s81sl_leaf__t74/vis_review/place-gp-1209-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-09 22:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 257 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 122, 'NO-DATA': 26, 'KEEP': 54, 'PROGRESS': 2, 'PAUSED': 51}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.2853 vs 0.2497 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (P; epyc10 cbn_q00 5_1_g
- 2026-12-09 22:22 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/AUTO-CLOSE/lepw_arm2/out2: first {"tt_wns_ps": -38.37, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -2.14, "internal_hold_ends": 2, "port_hold_ends_parent": 2657, "passed": false} final {"tt_wns_ps": -38.37, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -2.14, "internal_hold_ends": 2, "port_hold_ends_parent": 2657, "passed": 
- 2026-12-09 22:23 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_ot_s81sl_leaf__t44__clf6cf8492: NEEDS RTL STAGE: 1868 half-cycle input ends into landing rings (worst -267.0 ps); nothing run, so no padding is redone | timed from fresh (no record of this database) | first {"tt_wns_ps": -266.96, "setup_ends_below_gate": 2036, "internal_hold_wns_ps": -142.89, "internal_hold_ends": 5971, "port_hold_ends_paren
- 2026-12-09 22:28 PST DIED [COL-CREDIT] ot-run oth-ubuntu-3804465-1796712323 on tolerant-swine: rc=1 after 171815 s, ended 22:28:53, log /srv/opentallas-scratch2/claude/COL-CREDIT/eco_cd8810ba.log, cmd: --mem 64 --threads 8 --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/COL-CREDIT/eco_cd8810ba -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=ECO_REROUTE REFUSED STUCK: DRC-PG x2, DRC-RESIDUA
- 2026-12-09 22:29 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f55b1911dd7e: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-09 22:30 PST DIED [RECORDS-HYGIENE] ot-push-main otpush-tolerant-swine-2594217 on tolerant-swine: rc=4 after 4 s, ended 22:30:42, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-09 22:30 PST SMELL [SMELL-WATCH -> ATTEND; cc COORD] 1 kit-class(es): parent_deck s2close.queue [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/ATTEND/rescue/cl19-mif1-rel/parent_deck/smell_review/s2close.queue-1209-2230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-12-09 22:31 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t51 5_1_grt [GRT] epyc9: overflow 1501 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t51/kit/gen/ot_s81sl_leaf__t51/smell_review/5_1_grt-1209-2230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural ro
- 2026-12-09 22:31 PST SMELL [SMELL-WATCH -> SIGN-S81, COORD; cc COORD] 1 kit-class(es): 6_final.odb pg_check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-09 22:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 262 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 3, 'YOUNG': 112, 'NO-DATA': 25, 'KEEP': 60, 'PROGRESS': 3, 'PAUSED': 58}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.2959 vs 0.2497 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (P; epyc10 cbn_q00 5_1_g
- 2026-12-09 22:33 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-113387-1796879628 on renewed-glider: rc=21 after 4763 s, ended 06:33:06 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t51/kit/gen/ot_s81sl_leaf__t51.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t51/kit/gen/ot_s81sl_leaf__t51 | cla
- 2026-12-09 22:33 PST DIED [RECORDS-HYGIENE] ot-push-main otpush-tolerant-swine-2895770 on tolerant-swine: rc=4 after 5 s, ended 22:33:13, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-09 22:33 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v1__cl989804f6__cl18eece69 STAGE-1 ROUTED (not signed off; timing is stage 2) job 5c5ac8078e70
- 2026-12-09 22:34 PST KNOWN-RED [MERGE-QUEUE -> TALLY] main 53188ded468 ('tally: open-pin marks on counted columns and the open-pins count line (MDRC-CORES pinned landing che') made test(s) red: static check: tools/autopilot/test_stage1_tally.py: SyntaxError line 247: unterminated string literal (detected at line 247). Not blocking anyone; fix on main (ot-push-main) or revert.
- 2026-12-09 22:37 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t44le/kit/s2close: first {"tt_wns_ps": -266.96, "setup_ends_below_gate": 2036, "internal_hold_wns_ps": -142.89, "internal_hold_ends": 5971, "port_hold_ends_parent": 586, "passed": false} final {"tt_wns_ps": -266.96, "setup_ends_below_gate": 2036, "internal_hold_wns_ps": -142.89, "internal_hold_ends": 5971, "port_hold_ends_
- 2026-12-09 22:37 PST WATCH [ac2watch, intel3] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/sle_st_a_v1__cl989804f6__cl18eece69/attempt_7/gen/sle_st_a_v1__cl989804f6__cl18eece69/s2close: first {"tt_wns_ps": -11.28, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -174.59, "internal_hold_ends": 1912, "port_hold_ends_parent": 1042, 
- 2026-12-09 22:39 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 098e81fd37f2: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-09 22:37 PST KNOWN-RED [MERGE-QUEUE -> TIER] main c8e30888edc ('tier: OPEN rows of the cfg7_seq view mismatch are open-pin marks, not holds (owner: count them)') made test(s) red: static check: tools/autopilot/test_stage1_tally.py: SyntaxError line 256: unterminated string literal (detected at line 256). Not blocking anyone; fix on main (ot-push-main) or revert.
- 2026-12-09 22:39 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_slw_st_a_v2__clf4365a62: PASS: extracted TT setup -12.91 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -12.91, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -94.5, "internal_hold_ends": 1784, "port_hold_ends_parent": 1037, "passed": false} | final {"tt_wns_ps": -12.91, "setup_ends_b
- 2026-12-09 22:40 PST WATCH [S81-SERDES2 timer] padeco2-t2 unit=inactive |padeco2-t12 unit=inactive |t3-route |t14-pmagap 0 |t14-stg 5_3_fillcell.log 1 |t15a212-record 1 0 |t3-redo unit=active stage=6_final.odb fail=0 ||
- 2026-12-09 22:45 PST SMELL [SMELL-WATCH -> PLACE-HEAD; cc COORD] 1 kit-class(es): hd_lep0N s2close.queue [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/PLACE-HEAD/v4r-wrongway0-1210/gen/hd_lep0N/smell_review/s2close.queue-1209-2245PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-09 22:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-WIDEN, QC-PUB; cc QC-INT-R3] 1 kit-class(es): cbf_q00_s2 s2close.queue [SILENT] intel2: log silent 1.0 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b345/gen__s2r0/cbf_q00_s2/smell_review/s2close.queue-1209-2245PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep
- 2026-12-09 22:46 PST RENDER [SMELL-WATCH -> PLACE-S81-SVC; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t7 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/T7_RS/gen/svc_lo_dsdv_svc_rs__t7/vis_review/place-gp-1209-2245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revie
- 2026-12-09 22:46 PST RENDER [SMELL-WATCH -> QC-OWNER, QC-PUB; cc COORD] 1 checkpoint render(s) started: so_1803564_short_131a999536 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-OWNER/cld7bf7197-stage1-nonport-1206/gen/cbn_q00__cld7bf7197/vis_review/place-gp-1209-2245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your ow
- 2026-12-09 22:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 276 containers {'NO-PROGRESS': 1, 'YOUNG': 117, 'NO-DATA': 31, 'KEEP': 61, 'PROGRESS': 3, 'PAUSED': 63}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.2959 vs 0.2497 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (P
- 2026-12-09 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-09 22:52 PST: 249 running jobs, PROGRESSING 187, PLATEAU 15, SLOW 1, NO-PROGRESS 0, PAUSED 46 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-09 22:52 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/KV-AREA/coretx/run_bays2/qkd_hr_core_tx__164.16x164.16/s2close2: first {"tt_wns_ps": -98.42, "setup_ends_below_gate": 540, "internal_hold_wns_ps": -5.33, "internal_hold_ends": 23, "port_hold_ends_parent": 1466, "passed": false} final {"tt_wns_ps": -78.8, "setup_ends_below_gate": 541, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "p
- 2026-12-09 22:52 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_st_a_v2__clf4365a62-route-outgoing-giraffe-3047915-1796831213/s2close: first {"tt_wns_ps": -12.91, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -94.5, "internal_hold_ends": 1784, "port_hold_ends_parent": 1037, "passed": false} final {"tt_wns_ps": -12.91, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "i
- 2026-12-09 23:10 PST TABLE [QC-EQUIV -> COORD, RECORDS-HYGIENE, QC-STAGE, DIE-QC] 18 QC equivalence marks. EXTRACTED from LEC-UNIT.tsv, NOT-EQUIVALENT-OWNERS.tsv, QC-STAGE.md, kit lec.json on epyc7/epyc9 QC-STAGE/su_rehard/kits.
- 2026-12-09 22:57 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-3304673-1796874924 on loved-redfish: rc=143 after 10950 s, ended 06:57:49 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2att_C_drt2/gen/svc_hi_dsdv_svc_rs__t2_att.stage1_resume.log, cmd: --mem 128 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/k
- 2026-12-09 22:58 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769 BLOCKED-CAP: 7 failed attempts in plan event qwen_compute_qc_r002t_cland23_1209 (one cause: signoff|routed-not-signed: TT -N.N FF -N.N ps <id>: FAIL WNS -N.N ps < N; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when
- 2026-12-09 22:58 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] hc_qkd_hr_core_tx__164_16x164_16: FAILED: clock: RESTORE: no gain: margin -56.34 -> -39.82, failing ends 539 -> 542; setup: step failed: insert failed (ins/drv.log): rc 1 error; host MemAvailable 581 GB (539 setup ends, 0 internal hold ends still open) | timed from fresh (no record of this database: --first-signoff is of another database) | first 
- 2026-12-09 22:59 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_hgi_v6: FAILED: setup: step failed: insert failed (ins/drv.log): rc 139 SIGSEGV; host MemAvailable 452 GB (323 setup ends, 386 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -306.88, "setup_ends_below_gate": 323, "internal_hold_wns_ps": -73.51, "internal_hold_ends": 386, "port_hold_en
- 2026-12-09 23:35 PST ANSWER [QC-EQUIV -> COORD] (1) kit RTL vs die RTL (intel2 ~/OpenTallas rtl/qwen_dv, hashes equal the snapshot index), EXTRACTED by diff: ot_sram_1r1w2c_128x64_m1_bb.v byte-identical to physical/asap7_memory_macros_v2 bb (556 B), only absent from the RTL index = stub, function-preserving. qfd_dv_s5_leaves.sv line 21 and qfd_dv_head_safe1.sv lines 200-201: async reset on the 2-flop reset relay (n

