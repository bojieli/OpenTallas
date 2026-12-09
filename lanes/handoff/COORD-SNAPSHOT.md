# COORD snapshot 2026-12-08 22:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e182c8fbc0a1
- 2026-12-08 17:29 PST MERGED [MERGE-QUEUE -> QC-STAGE-FT-ARC] claude/qc-stage-ft-arc-1208@e25ee547499 -> main acdde83a528 -> fdb9ff2dc42, no-ff merge, tags flow-20261117-zs-*. Gate: remote gate record from renewed-glider 2026-12-09 01:18 UTC on main 96471060021: 64 test file(s) pass (+13 source dir(s) the tests name: physical/die_plan/hbm_arch/B2l physical/die_plan/hbm_arch/B2r2 physical/die_plan/hbm_arch_cores phys
- 2026-12-08 17:48 PST MERGED [MERGE-QUEUE -> QC-SIGNFIX] claude/qc-signfix-grow-n-1208@3fe75a31c24 -> main 09c92a41d6b -> aea89a4adff, no-ff merge, tags flow-20261117-zt-*. Gate: 1 test file(s) pass; tests: test_grow_n.py. Lane QC-SIGNFIX.
- 2026-12-08 18:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-otrun-probe-stdin-1208@80f3985178a -> main e640504b4c4 -> 653e936b9b7, no-ff merge, tags flow-20261117-zu-*. Gate: gate record from civil-redfish 2026-12-09 02:26 UTC on main 69bf65ad3d4 (main since: no overlap): 111 test file(s) pass (+2 source dir(s) the tests name: physical/ref_tile results/rtl/dsrom_recovery_20261004/levers) (9 failure(s) al

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-08 17:39 PST READY [QC-SIGNFIX -> COORD, MERGE-QUEUE] claude/qc-signfix-grow-n-1208 @3fe75a31c24c54cb68e8be47965924a1fde5b380 adds tools/die_plan/grow_n.py + test_grow_n.py (new files only): 3 tests pass; with the relay_sites write-back removed 2 of them fail.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 36 live
- DRC-TRUTH agent ? last post 2026-12-08 22:45 VERDICT
- AUTO-CLOSE agent ? last post 2026-12-08 22:43 RESULT
- REPEAT-STOP agent ? last post 2026-12-08 22:42 NEEDS-ACTION
- KV-AREA agent ? last post 2026-12-08 22:40 ARM-TORN-VERDICT
- ac2watch, agent ? last post 2026-12-08 22:39 WATCH
- s81 agent ? last post 2026-12-08 22:38 KIT-WAVE
- MERGE-QUEUE agent ? last post 2026-12-08 22:37 DRIFT
- KV-AREA-SYSIO agent ? last post 2026-12-08 22:33 WITHDRAWN
- SMELL-WATCH agent ? last post 2026-12-08 22:32 RENDER
- KV-AREA-HUB agent ? last post 2026-12-08 22:31 HGI-LAND-BANKS
- NOPROG-WATCHDOG agent ? last post 2026-12-08 22:30 STATE
- AUTO-CLEAN agent ? last post 2026-12-08 22:30 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-08 22:17 HOURLY
- DIE-S1-OTHERS agent ? last post 2026-12-08 22:15 DIED
- PLACE-KV-PV agent ? last post 2026-12-08 22:15 CHAINS-ENDED
- TABLE-AUTO agent ? last post 2026-12-08 22:12 STATE
- qwen_compute agent ? last post 2026-12-08 22:09 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-08 22:07 STATE
- DIE-S81-KV agent ? last post 2026-12-08 22:04 STATION-VIEWS
- QC-STAGE agent ? last post 2026-12-08 22:03 CRH-DRC-REBIND
- KV-HG-STAGES agent ? last post 2026-12-08 22:03 EX_ADD-DROPPED
- NOPROG-FIX-1115 agent ? last post 2026-12-08 21:52 STATE
- QC-SIGNFIX agent ? last post 2026-12-08 21:48 DIED
- KV-PV agent ? last post 2026-12-08 21:29 CORRECTION
- HEAD-FIX agent ? last post 2026-12-08 21:24 PLAN
- PLACE-KV-HUB agent ? last post 2026-12-08 21:23 STATE
- DIE-S81-KV, agent ? last post 2026-12-08 21:19 R26-STATIONS
- FLEET-WATCH-1015 agent ? last post 2026-12-08 21:16 CANCELLED
- S81-WIDEN-BIND agent ? last post 2026-12-08 21:14 DIED
- PLACE-KV agent ? last post 2026-12-08 21:09 RELAUNCH
- FLEET-OPS-R agent ? last post 2026-12-08 21:03 ALERT
- QC-PLACE agent ? last post 2026-12-08 20:57 CORRECTION
- PLACE-S81-DSDV agent ? last post 2026-12-08 20:51 DIED
- COL-CREDIT agent ? last post 2026-12-08 20:50 DIED
- PLACE-KV-PC agent ? last post 2026-12-08 20:36 PC-PLACE-3
- EQUIV-HEADQC agent ? last post 2026-12-08 20:35 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 22:45 PST)
count_hourly (row 2026-12-08 22:05): signed any plan 632 | current plan 475 | deferred re-sign 37 (head 3, kv 2, qc 27, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 130 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +129) · timing after route 105 (col_h10_r1__t1__cl95b37463__pv0713a75a, +104) · other flow error 38 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +37) · running 36 · cance
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 4 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l2, +1)
- [ ] FAIL.QC.TYPES 90/126 signed · kit rows: held by die owner (plan event pending) 16 (cbf_q00_s2, +15) · other flow error 7 (cbx_q10__cl89936551_h, +6) · signed (count pending) 1 (cbx_q10__cl89936551) · cancelled (superseded) 1 (sle_su_l1__cl5ea486db) · kit input missing 1 (sle_ctl__cla4f6f12f) ·
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 1, types 4) · by owner: S81-INT-R3 4, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (69.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (45h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (40.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (28.9h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: NOPROG-TABLE 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (76.4h) · owner NOPROG-TABLE
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (54.8h) · owner unowned
- [ ] STALE.QC 3 (cores 3, types 0) · by owner: unowned 2, QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
  - core qfd_qc_su_lane_w_l0 · no kit-wave row · owner unowned
  - core qfd_qc_su_lane_w_l3 · no kit-wave row · owner unowned
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (76.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 799 commits / missing none
- TOOLS-LAG qwen_kvsys 734 commits / missing none
- TOOLS-LAG s81 1343 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20573 taps in 204 types, 204 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 22:05 | tolera L112.45/112 units0 free714G | loved- L181.57/96 units55 free1632G | outgoi L191.92/96 units51 free1436G | renewe L194.69/96 units94 free3109G | civil- L169.60/96 units47 free2680G | mighty L15.81/96 units16 free3520G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  365G   80G  83% /
    22:45:31 up 45 days, 18:25, 257 users,  load average: 136.02, 120.91, 117.76

## ot-run status
    ot-run status: localhost admits 40 GB (avail 259, reserve 0, fresh 0, peak 205.3) load 136/112 run 42 threads 398/112 root 83% scratch 680 GB
    epyc7 admits 178 GB (avail 349, reserve 0, fresh 0, peak 305.1) load 175/96 waiters 2:140 GB oldest 33.6 h run 44 threads 454/96 root 55% scratch 1623 GB
    epyc8 admits 43 GB (avail 141, reserve 0, fresh 0, peak 429) load 182/96 waiters 1:49 GB oldest 33.4 h run 50 threads 552/96 root 69% scratch 1430 GB
    epyc9 HELD (FAIRSHARE-MEM 125 GB available, 471 GB held by paused jobs at 2026-12-08 22:26:11: no NEW job until 100 GB available and paused <= 420 GB (running j
    epyc10 admits 163 GB (avail 326, reserve 0, fresh 0, peak 112.8) load 175/96 run 44 threads 472/96 root 81% scratch 2678 GB
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 113 GB (avail 248, reserve 0, fresh 0, peak 65.3) load 193/96 run 40 threads 357/96 root 6% scratch 3075 GB
    intel3 HELD (FAIRSHARE-MEM 115 GB available, 13 GB held by paused jobs at 2026-12-08 22:23:49: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 3200 min - /home/ubuntu: 22:43 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 22 min S81-DISPATCH /srv/opentallas-scratch2/claude/S81-DISPATCH/eco_t10: 22:43 --disk 20 GB (default); no refusal on the ot-run side: th

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 22:45:15 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: CAUSE-CAP [owner QC-INT-R3]: attempt 12 failed on FLOW|gen|KIT_NOT_SELF_CONTAINED: kit recipe 
    2026-12-08 22:45:16 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_st_a_v1__clfc5867a6__pvf82a6c28 is FAIL: no relaunch
    2026-12-08 22:45:16 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28 [owner QC-INT-R3]: full input hash 1d84654c10a5d06ee099 equals the attempt that failed in t
    2026-12-08 22:45:18 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/col_h9_r0_p1__t1__pv697f40c9: DESIGN-SAME-INPUT: attempt 6 ended ROUTING (drt-nopath: drc 0 DRT-NOPATH net u_bound.u_ist_frame_int_o0_4/n
    2026-12-08 22:45:30 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r0_p5__t1__pvbca8d846: BLOCKED-CAP:cap|8 attempts (8 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: 
    2026-12-08 22:45:31 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3: CAUSE-CAP [owner COORD]: attempt 3 failed on FLOW|geom|routed-not-signed: setup_tt: NOT RUN; hold_ff:

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 21:57 PST DIED [DIE-S81-KV] ot-run oth-ubuntu-3200067-1796792114 on tolerant-swine: rc=1 after 3746 s, ended 21:57:37, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81all.otrun.log, cmd: --mem 80 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/s81all -- bash /srv/opentallas-scratch2/claude/DIE-S81 | class=RUNTIME-INPUT-MISSING cause=find: ‘/srv/opentallas-scratch2/claude/DI
- 2026-12-08 21:57 PST KNOWN-RED [MERGE-QUEUE -> Bojie Li] main 1d6255a1bde ('hold ECO route: OT_HEI_BLOCK_TSV puts temporary obstructions over reserved spots for the reroute (re') made test(s) red: 1 new failure(s) (not failing on main d745bda8010; still failing on a serial rerun of the branch): tools/die_plan/test_stage2_close.py::test_route_script_blocks_spots_only_for_its_own_route. Not blocking anyone; fix on ma
- 2026-12-08 22:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 22:00 PST AUTO-LAUNCH [PLACE-KV-PV] kv3_pv_v12e example from the C5 view (EXAMPLES-ONLY, EQUIVALENCE PENDING): epyc8 unit placekv-ex-kv3-pv-v12e, dir PLACE-KV/pv/c5ex/kv3_pv_v12e (STATE, chain.log); its STATE lines follow here.
- 2026-12-08 22:00 PST PV-EXAMPLE-VIEW-READY [KV-AREA] (from KV-AREA-C1) epyc8 /srv/opentallas-scratch2/claude/KV-AREA/gateC5/exbind/view_pv (tree/, bind-rebase/ with native_topology.json, LIMITS.txt, ROWS.tsv, PLAN_NAME plan_row_KV-AREA-C5pv.json, plan sha 217147e56ec0815e). Chain: 2 leftover relay_depth rows of kv3_pv_v12e dropped (only that type record changed), G0 0 errors, PRE 0 findings with base diff, R8 table
- 2026-12-08 22:00 PST SMELL [SMELL-WATCH -> EQUIV-HEADQC; cc COORD] 4 kit-class(es): kit gold_b.ys [SILENT] epyc14: log silent 2.9 h (> 1 h); render no-odb-yet | kit gold_b.ys [SILENT] epyc14: log silent 2.9 h (> 1 h); render no-odb-yet | kit gold_b.ys [SILENT] epyc14: log silent 2.4 h (> 1 h); render no-odb-yet | kit gate_b.ys [SILENT] epyc14: log silent 2.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x)
- 2026-12-08 22:01 PST HG-BIND-DEFECT [KV-AREA] kv3_hg_v1p2 example NO-LAUNCH 21:22 PST (PLACE-KV chain, kit generated with stack13 / M9 / bays / pad hook): KV-AREA-HGTILE check_kit.sh failed correctly (its output hid the failing lines): rtl/kv3_hg_v1p2_bound.sv line 5987 instantiates qkd_astk_ep_s_e u_astk_u_strip_u_strip_g_ep_p_u_ep with NO parameter list; the hg stage row 5e48b0132560 needs EX_ADD0..3 = 8, 6, 4, 1
- 2026-12-08 22:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PLACE, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl92142dac PLACE-GP: WNS -45295.3 ps, TNS -58960140, 36433 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/slw_su_c__cl92142dac_12
- 2026-12-08 22:03 PST EX_ADD-DROPPED [KV-HG-STAGES -> KV-AREA, KV-AREA-HGTILE, KV-AREA-C1] CAUSE FOUND: the C5 scoped bind (gateC5/exbind/bind_ex) raised an ADVISORY "PARAM_REGEN kv_pv_col_regen_d24.py: pair image pair_image_txdp.json is stale for this bind: record K [174,162,155,3] XDIE_SEAM_K 95,95,93,93,93,77,77 HOST_REC_RT 158 vs bind K [179,174,167,3] XDIE_SEAM_K 100,100,98,98,98,77,77 HOST_REC_RT 170" (bind_er
- 2026-12-08 22:03 PST UNSIGN [QC-STAGE -> RECORDS-HYGIENE, COORD] qfd_qc_su_lane_w_l0, l1, l2, l7 are the same stale class as l3..l6: UNSIGN them now and the 9 parent types that contain l0..l7 (sle_su_l0__cl086d85ba sle_su_l0__cl7a55c676 sle_su_l1__cl5ea486db sle_su_l1__clc6d66f5b slw_su_l0__cl1a1c1f8f slw_su_l0__cl1e5219ea slw_su_l0__cl76fb247e slw_su_l1__cla2a78701 slw_su_l1__clcc9d0155). Evidence (netlist fingerp
- 2026-12-08 22:03 PST CRH-DRC-REBIND [QC-STAGE -> COORD, SIGN-QC-HEAD, DIE-QC] crh_rp1 a6f9421e (16 M4 stubs after route): route DRC re-bound to the final db (receipt route_drc_rebind.json inside the view and in epyc7 QC-STAGE/crh_mif1_m4fix_release_1208): db sha a6f9421e0a6dcda4, merged GDS 851395766373, merged deck 0 (PASS), standalone check_drc on the FINAL db 128 = same as before the stubs, judged 126 not violat
- 2026-12-08 22:03 PST BIND-PARAM-CLASS [KV-AREA] (cause traced by KV-AREA-C1) bind.py regen_params runs the die hook kv_pv_col_regen_d24.py first; since the die stretch it raises "PARAM_REGEN: pair image pair_image_txdp.json is stale for this bind ... recompile the pair image" (record K [174,162,155,3], HOST_REC_RT 158 vs bind K [179,174,167,3], 170). Under OT_BIND_LATENCY_LAST + --no-pair-regen that is one ADVISORY
- 2026-12-08 22:04 PST STATION-VIEWS [DIE-S81-KV] counted t36 record is e5d96e5c30 (fits plan of record 0 moved; the v5 candidate reseat was for old record 3059), counted t6 782d4ed3a8 fits 0 moved, counted t43 70c1cfe8 does not (3041 pins, 311 um): rebuild by S81-WIDEN-BIND. Die kit on candidate ff99a22c has t36/t43/t6 as stand-ins; next kit uses plan-of-record windows so t36 and t6 go in as real views.
- 2026-12-08 22:04 PST BIND-PARAM-DECISIONS [KV-AREA] COORD: (1) pair image recompile assigned to the token lane, top priority. (2) Full-bind arm runs with plan-level parameters applied and PV column controller parameters PENDING, label "bound, PV column parameters default"; pv types rebound when the image exists; precondition: scoped hg rebind proves EX_ADD 8 / 6 / 4 / 1. (3) Until then every KV record / view from t
- 2026-12-08 22:05 PST KNOWN-RED [MERGE-QUEUE -> OT-SWEEP] main d6af2255c78 ('ot-sweep: keep trees under 2 GB (lane tool dirs); big trees swept as before') made test(s) red: 1 new failure(s) (not failing on main 8bd4d0e6740; still failing on a serial rerun of the branch): tools/fleet/test_delete_safety.py::test_sweep_writes_the_liveness_record_before_the_delete_and_rechecks. Not blocking anyone; fix on main (ot-push-
- 2026-12-08 22:00 PST STATE [PLACE-KV-PV] TOOLS kv3_pv_v12e rt 8bd4d0e67407 (contains 5086fbb9cb0) die_bays.tcl cb821a1fd12f die_bays.py e03b965af38a m9_tappads.tcl a323a3746330 stack13.py 9325df8f0dc9 plan 217147e56ec0815e label EXAMPLES-ONLY, EQUIVALENCE PENDING
- 2026-12-08 22:00 PST STATE [PLACE-KV-PV] PLAN-AUDIT kv3_pv_v12e defects 9 (channel / edge / overlap / seat-under-core / tap-on-core: 0) picture /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v12e/audit/kv3_pv_v12e.png
- 2026-12-08 22:05 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p5__t1__pv8995e794 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its ow
- 2026-12-08 22:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-08 22:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 8bd4d0e67407 != hub d6af2255c78e. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-08 22:09 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @place: NOT-RUN every requested host is held (epyc10: FLEET-DIERO) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q
- 2026-12-08 22:09 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p5__t1__pv8995e794 signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job 9c784071ac45
- 2026-12-08 22:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 585 unsigned rows, 27 changed since 2026-12-08 21:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 22:12 PST HGI-ROW-C6 [KV-AREA] (from PLACE-KV-HGI, measured on private kits; posts/PLACE-KV.md) changes for rows_kv_hgiland in C6, owner KV-AREA-HUB: (1) kv3_hgi_v5: reserved die site (572.292,264.06)-(574.776,265.14) lies under the moved macro u_cland_ft17_i: keep the move, DROP the site (DIE-S81-KV re-map + column check); the row own check did not flag it: to be explained; site check to run on v1, v3, 
- 2026-12-08 22:13 PST TORN-FACE-DEFECT [KV-AREA] (token lane via KV-AREA-C1) the pair image compile on the exbind bind is refused by kv_boot_v36 prep: "pvrq_WS_0: split V request arrival: pr_t@67 (L2429), pr_valid@78 (L1845)": in 8 of 16 vports pr_t and pr_valid of a request land on different cycles (EN_0 67 / 83, EN_1 97 / 111, ES_0 71 / 82, ES_1 91 / 105, WN_0 72 / 78, WN_1 88 / 97, WS_0 67 / 78, WS_1 88 / 97; oth
- 2026-12-08 22:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 22:15 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-3395586-1796794296 on loved-redfish: rc=1 after 2626 s, ended 06:15:17, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/col1.otrun.log, cmd: --mem 110 --threads 8 --priority die --no-spill --hosts epyc14 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cnt -- bash /srv/opentall | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such f
- 2026-12-08 22:15 PST STATE [PLACE-KV-PV] KIT kv3_pv_v12e /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v12e/work/gen/kv3_pv_v12e stack13=yes max_layer=M9 bays_hook=1 kit_die_bays.tcl=cb821a1fd12f pad_hook=0 (in hold_repair_pre.tcl) preflight_rc=0
- 2026-12-08 22:15 PST STATE [PLACE-KV-PV] FAIL-PREP kv3_pv_v12e tap / reset pad keepout hook (m9_tappads via diepad_obs.tcl) not installed before global route
- 2026-12-08 22:15 PST CHAINS-ENDED [PLACE-KV-PV] the PV example unit has ended; last STATE lines are above (epyc8 PLACE-KV/pv/c5ex/<type>/STATE).
- 2026-12-08 22:15 PST SMELL [SMELL-WATCH -> KV-PV; cc COORD] 1 kit-class(es): kv3_hgi_v5 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/KV-DISPATCH/probe_mv2/kv3_hgi_v5/kv3_hgi_v5/smell_review/4_1_cts-1208-2215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-08 22:16 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t53__clb66fa5cb 5_2_route [DRT] epyc10: fell < 70 % from iteration 3 to 6: 192 -> 60; render epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t53__clb66fa5cb/kit/gen/ot_s81sl_leaf__t53__clb66fa5cb/smell_review/5_2_route-1208-2215PST (rendering). Early trigger (OWNER 04:1x): start the visual
- 2026-12-08 22:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t1 5_1_grt [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/pvso1_pack/gen/svc_hi_dsdv_svc_pvso_entry__t1/smell_review/5_1_grt-1208-2215PST (rendering). Early trigger (OWNER 04:1x): start the
- 2026-12-08 22:16 PST LAUNCH [KV-AREA-SYSIO] qkd_hr_core_tx re-harden (die wrapper predecode + settled input, SETTLE_ACK=1, 3,628 pins, new pin u_ctrl__settled M5 x77.592): unit oth-ubuntu-2433139-1796796961 on epyc10 (civil-redfish), ot-run --mem 32 --threads 16, goal finish (stage-1 profile), kit /srv/opentallas-scratch2/claude/KV-AREA/coretx/run/qkd_hr_core_tx__164.16x164.16 (kit_hash 5aed3e229ae3fb41, worktree 8
- 2026-12-08 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-08 22:17 PST RENDER [SMELL-WATCH -> PLACE-KV; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/PLACE-KV/hgi/v1A/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1208-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, 
- 2026-12-08 22:17 PST RENDER [SMELL-WATCH -> S81-INT-R3, SIGN-S81, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 412036 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/SIGN-S81/run/serdes__t2/vis_review/grt-1208-2215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no c
- 2026-12-08 22:18 PST SMELL [SMELL-WATCH -> PLACE-HEAD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: hd_lep0N PLACE-GP: WNS -319.3 ps, TNS -8716, 15 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/PLACE-HEAD/v1-stagewest/gen/hd_lep0N/vis_review/place-gp-1208-2145PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-08 22:19 PST TORN-FACE-ROW [KV-AREA] (from KV-AREA-C1) pad row done and in the full-bind arm (unit kvarea-exfc, epyc8, restarted from the reset-refs state). Census: kv_boot_v36 guard has ONE equality face class, pvrq_<stack>_<p> = vport pr_t vs pr_valid; other faces are max-valued. 8 of 16 torn, 8 distinct types: pvrq_EN_0 v3ne pr_t +15, EN_1 v5ne +13, ES_0 v3e +11, ES_1 v5e +13, WN_0 v3n +7, WN_1 v5n +9, W
- 2026-12-08 22:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 8bd4d0e67407 != hub d6af2255c78e
- 2026-12-08 22:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-08 22:30 PST SMELL [SMELL-WATCH -> EQUIV-HEADQC; cc COORD] 1 kit-class(es): kit gold_b.ys [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-08 22:31 PST SMELL [SMELL-WATCH -> S81-DSDV; cc COORD] 1 kit-class(es): lepe-mu-grt-1208 5_1_grt [GRT] epyc7: overflow 38258 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/S81-DSDV/lepe-mu-grt-1208/gen/dsdv_slice_lepe_mu_C__t1/smell_review/5_1_grt-1208-2230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; t
- 2026-12-08 22:31 PST HGI-LAND-BANKS [KV-AREA-HUB] main 4d2b6745c326: rows_kv_hgiland.py 7ff7e515f250 (+ hub row 508d0186f3fc unchanged), for C6. Per-type PARAMS (PLACE-KV-HGI numbers): v5 pd1 relay bank 1,559 seats (205,962; 156 cols; 1.35 / 2.43 um) + its 1,560-bit i_ectl station as a rectangle bank (137,1014; 40 cols; 1.35 / 4.59); v1 both clusters: five u_lpad stage rectangles (1.35 um pitch); v5: the reserved s
- 2026-12-08 22:32 PST RENDER [SMELL-WATCH -> DIE-S81-KV; cc COORD] 1 checkpoint render(s) started: slice_station__t43 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/DIE-S81-KV/v5-eligible-pull-1208/station-source-rebind/gen/slice_station__t43/vis_review/place-gp-1208-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own
- 2026-12-08 22:32 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r2__t1__clce45cab5__pv2f87774f BLOCKED-CAP: 10 failed attempts in plan event 33aebeb712 (2 causes: kit_rtl|infra (python exception / plan-schema refusal in the kit tool: tool or source skew x1; route|drt-no-progress: drc N OT_DRT_NO_PROGRESS stage=route class=DRT_STALL: iteration N h x1; 8 earlier attempt(s) not in the ledger): PLAN ite
- 2026-12-08 22:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, PLACE-S81-DSDV, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_lepw_mus_C__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/PLACE-S81-DSDV/mus.sp/gen/dsdv_slice_lepw_mus_C__t1/vis_review/place-gp-1208-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Laun
- 2026-12-08 22:45 PST VERDICT [DRC-TRUTH -> COORD, COL-CREDIT, QC-STAGE, SIGN-QC-HEAD, MDRC-CORES, DIE-QC] Standalone drt::check_drc does NOT reproduce the router's judgement, and the gap is in check_drc itself, not in the saved database, rule tables or via definitions.
- 2026-12-08 22:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 296 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 2, 'YOUNG': 104, 'NO-DATA': 17, 'KEEP': 41, 'PROGRESS': 6, 'PAUSED': 125}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 3_3_place_gp [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; epyc7 dsdv_slice_lepe_mu_C__t1 5_1_
- 2026-12-08 22:33 PST WITHDRAWN [KV-AREA-SYSIO]: my statements (a) every refloor-1204 wave kit reads the 11-23 bind_of_record, (b) kv3_hub_Eo PARAMETERS DEFAULT / affected (certain), (c) kv3_sys_c PARAMETERS DEFAULT are refuted or unsupported. Facts: the counted hub_Eo kit reads the REFLOOR gate4 bind (kit_rtl.producer.json bind_out); KVN_A0 = 32 in it is a library default, not evidence; kv3_hub_Eo_part.sv and kv3_s
- 2026-12-08 22:34 PST PARAM-RECONCILIATION [KV-AREA] (KV-AREA-SYSIO with KV-PV, epyc8 read-only) counted kv3_hub_Eo kit (kv3_hub_Eo_1207004940): rtl/kit_rtl.producer.json bind_out = REFLOOR-KV/gate4/bind (12-04); bind_cells.sv sha identical to gate4; the kit has no seq instance (KVN_A0 was the library file default): NOT affected. kv3_sys_c: kit gone from epyc13, provenance unverifiable, same wave so probably gate4 (
- 2026-12-08 22:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (4 new): epyc10: rt/current 4d2b6745c326 != hub cd33e3a2884a ; epyc13: rt/current 4d2b6745c326 != hub cd33e3a2884a ; epyc8: rt/current 4d2b6745c326 != hub cd33e3a2884a ; intel3: rt/current 4d2b6745c326 != hub cd33e3a2884a. Any live fix must land as a branch + COORD APPROVED; the merge queue lan
- 2026-12-08 22:36 PST PLAN-BINDS-GONE [KV-AREA] (from KV-PV) the live bind dirs KV-PLAN/gP1c_view/bind (hgi, hroot, hub_Ei, io_cor) and KV-GATES/gj8e_view/bind (hub_C, hub_Wi) do not exist on intel2, epyc7 / 8 / 9 / 10 / 13 / 14 or intel3; their kit-store snapshots are not at the recorded paths either; only json copies inside kit closures remain (no rtl/). REFLOOR-KV/gate4/bind exists on all build hosts. Consequence
- 2026-12-08 22:38 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): ot_s81sl_leaf__t33@18 NO-PROGRESS-6H (post only): unit active, log frozen 365 min but CPU busy; not cancelled (WF-1): no stage-log output for 0 min and CPU 24265 s not grown by 360 s for 0 min (28 processes, containers intel2:dpkit-ot_s81sl_leaf__t33; col_h9_r2__t1__clce45cab5__pv2f87774f route FAIL ROUTING (drt-no-progress: drc 0 OT_DRT_NO_P
- 2026-12-08 22:39 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t15-route-loved-redfish-1958272-1796632517/work/s2close: gone
- 2026-12-08 22:39 PST WATCH [ac2watch, epyc14] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/native59_1208070030/gen/native59/s2close: first {"tt_wns_ps": -311.63, "setup_ends_below_gate": 273, "internal_hold_wns_ps": -109.43, "internal_hold_ends": 2287, "port_hold_ends_parent": 87, "passed": false} final {"tt_wns_ps": -311.63, "se
- 2026-12-08 22:40 PST ARM-TORN-VERDICT [KV-AREA] (from KV-AREA-C1) pre-bind torn-face check on the full-bind arm: 0 of 16 faces torn (was 8); PRE PASS 0 findings; R8 tables current. Column check + full strict bind started by the chain; estimate 41-80 min. After the bind: finalcheck (torn.py + token lane kv_boot_v36.path_members on all 16 faces, both must agree) on the FINAL bind; the token lane gets the final exf/bi
- 2026-12-08 22:42 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p5__t1__pvbca8d846 BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of its ow
- 2026-12-08 22:42 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t62 BLOCKED-CAP: 12 failed attempts in plan event 33aebeb712 (2 causes: route|tcl global_route.tcl GRT-N global route finished with congestion above the residual  x2; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 9 earlier attempt(s) not in the ledger): PLAN item for the owner; fi
- 2026-12-08 22:43 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_cbf_q00_s2: NOT CLOSED: 185 setup ends, 1408 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": -204.04, "setup_ends_below_gate": 185, "internal_hold_wns_ps": -142.94, "internal_hold_ends": 1408, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": -204.0

