# COORD snapshot 2026-12-09 02:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5adc790751cb
- 2026-12-08 17:29 PST MERGED [MERGE-QUEUE -> QC-STAGE-FT-ARC] claude/qc-stage-ft-arc-1208@e25ee547499 -> main acdde83a528 -> fdb9ff2dc42, no-ff merge, tags flow-20261117-zs-*. Gate: remote gate record from renewed-glider 2026-12-09 01:18 UTC on main 96471060021: 64 test file(s) pass (+13 source dir(s) the tests name: physical/die_plan/hbm_arch/B2l physical/die_plan/hbm_arch/B2r2 physical/die_plan/hbm_arch_cores phys
- 2026-12-08 17:48 PST MERGED [MERGE-QUEUE -> QC-SIGNFIX] claude/qc-signfix-grow-n-1208@3fe75a31c24 -> main 09c92a41d6b -> aea89a4adff, no-ff merge, tags flow-20261117-zt-*. Gate: 1 test file(s) pass; tests: test_grow_n.py. Lane QC-SIGNFIX.
- 2026-12-08 18:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-otrun-probe-stdin-1208@80f3985178a -> main e640504b4c4 -> 653e936b9b7, no-ff merge, tags flow-20261117-zu-*. Gate: gate record from civil-redfish 2026-12-09 02:26 UTC on main 69bf65ad3d4 (main since: no overlap): 111 test file(s) pass (+2 source dir(s) the tests name: physical/ref_tile results/rtl/dsrom_recovery_20261004/levers) (9 failure(s) al

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 25 live
- s81 agent ? last post 2026-12-09 02:24 KIT-WAVE
- qwen_compute agent ? last post 2026-12-09 02:24 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-09 02:19 SMELL
- CBC-RULES-1119 agent ? last post 2026-12-09 02:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-09 02:17 ALERT
- AUTO-CLEAN agent ? last post 2026-12-09 02:15 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-09 02:15 NOTICE
- TABLE-AUTO agent ? last post 2026-12-09 02:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-09 02:07 STATE
- ac2watch, agent ? last post 2026-12-09 01:56 WATCH
- NOPROG-FIX-1115 agent ? last post 2026-12-09 01:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-09 01:52 DRIFT
- OT-TOOLS-SYNC agent ? last post 2026-12-09 01:48 ALERT
- AUTO-CLOSE agent ? last post 2026-12-09 01:42 RESULT
- FLEET-OPS-R agent ? last post 2026-12-09 01:39 ALERT
- HOLD-OVERDUE agent ? last post 2026-12-09 01:36 ALERT
- S81-STAGES agent ? last post 2026-12-09 01:22 DIED
- REPEAT-STOP agent ? last post 2026-12-09 01:21 NEEDS-ACTION
- DRC-TRUTH agent ? last post 2026-12-09 01:16 STATUS
- KV-AREA agent ? last post 2026-12-09 01:07 CORE-TX-DIR-CHECK
- FLOW-HEALTH-1 agent ? last post 2026-12-09 01:03 RESOLVED
- DIE-S81-KV agent ? last post 2026-12-09 01:00 R30
- QC-STAGE agent ? last post 2026-12-09 00:57 STATUS
- QC-SIGNFIX agent ? last post 2026-12-09 00:38 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-09 00:25 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-09 02:30 PST)
count_hourly (row 2026-12-09 02:05): signed any plan 635 | current plan 478 | deferred re-sign 37 (head 3, kv 2, qc 27, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 132 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +131) · timing after route 108 (col_h10_r1__t1__cl95b37463__pv0713a75a, +107) · other flow error 41 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +40) · cancelled (superse
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · signed (count pending) 1 (hd_serdes) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 4 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l2, +1)
- [ ] FAIL.QC.TYPES 93/126 signed · kit rows: held by die owner (plan event pending) 16 (cbf_q00_s2, +15) · other flow error 6 (phy_serdes, +5) · cancelled (superseded) 1 (sle_su_l1__cl5ea486db) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2) · runni
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 6 (cores 1, types 5) · by owner: S81-INT-R3 5, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (73.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (73.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (48.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (43.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (32.6h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (58.6h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (80.2h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 817 commits / missing none
- TOOLS-LAG qwen_kvsys 1361 commits / missing none
- TOOLS-LAG s81 1361 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1094 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 269, p90 319), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 370 taps in 2 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 21011 taps in 209 types, 212 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-09 02:05 | tolera L200.80/112 units0 free635G | loved- L147.64/96 units49 free1440G | outgoi L140.62/96 units44 free1440G | renewe L171.52/96 units63 free3642G | civil- L166.30/96 units34 free3275G | mighty L2.55/96 units15 free3590G | exact- L176.86/96 units44 free2830G | helped L205.52/112 units47 free2250G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  365G   80G  83% /
    02:30:35 up 45 days, 22:10, 235 users,  load average: 214.40, 214.55, 212.61

## ot-run status
    ot-run status: localhost admits 57 GB (avail 286, reserve 0, fresh 0, peak 185.7) load 211/112 run 34 threads 304/112 root 83% scratch 596 GB
    epyc7 admits 225 GB (avail 421, reserve 0, fresh 0, peak 420.1) load 181/96 waiters 2:140 GB oldest 37.3 h run 59 threads 514/96 root 55% scratch 1425 GB
    epyc8 admits 182 GB (avail 355, reserve 0, fresh 0, peak 468.2) load 202/96 waiters 1:49 GB oldest 37.2 h run 50 threads 418/96 root 69% scratch 1436 GB
    epyc9 admits 221 GB (avail 415, reserve 0, fresh 0, peak 226.2) load 180/96 waiters 1:66 GB oldest 31.5 h run 69 threads 702/96 root 45% scratch 3627 GB
    epyc10 admits 124 GB (avail 265, reserve 0, fresh 0, peak 163.8) load 166/96 run 43 threads 422/96 root 81% scratch 3275 GB
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 158 GB (avail 317, reserve 0, fresh 0, peak 232.6) load 172/96 run 52 threads 390/96 root 6% scratch 2893 GB
    intel3 admits 42 GB (avail 139, reserve 0, fresh 0, peak 499.6) load 192/112 run 46 threads 468/112 root 4% scratch 2249 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 3425 min - /home/ubuntu: 23:53 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-09 02:30:35 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-09 02:30:35 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_kvsys: 3 famil(ies), 3 representative(s) (high priority), 2 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 2 
    2026-12-09 02:30:35 PST AUTOPILOT: KIT-WAVE NO-LAUNCH qwen_kvsys: 5 eligible row(s), 0 scheduled this tick; skipped: 61x counted by the sign-off counter; 32x die-owned hold: KV-DISPATCH 12-07: hg/PV a
    2026-12-09 02:30:35 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 15 famil(ies), 15 representative(s) (high priority), 138 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 51 wo
    2026-12-09 02:30:35 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-09 02:30:35 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 1 picked, 1 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-09 01:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 258 containers {'DRT-BOX-STALL': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 1, 'YOUNG': 90, 'NO-DATA': 21, 'KEEP': 41, 'PROGRESS': 9, 'PAUSED': 94}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 3_3_place_gp [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; epyc9 dsdv_slice_
- 2026-12-09 01:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-09 01:07 PST CORE-TX-DIR-CHECK [KV-AREA] FLEET flagged "retry.sh kv_coretx.log ... --dir KV-AREA/coretx/run/qkd_hr_core_tx__164.16x164.16" as a waiting second KV-AREA retry. Checked 01:06 PST: it is SIGN-KV stage-2 closure on the new record (hub PID 1024266, cwd /home/ubuntu/tmp/sign-kv, stage2_close.py run --kit ...), admitted and running on epyc10 as oth-ubuntu-340679-1796802767 (hold ECO step), writing u
- 2026-12-09 01:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 590 unsigned rows, 17 changed since 2026-12-09 00:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-09 01:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-09 01:15 PST SMELL [SMELL-WATCH -> EQUIV-HEADQC; cc COORD] 1 kit-class(es): kit gold_b.ys [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-09 01:16 PST SMELL [SMELL-WATCH -> QC-PUB; cc COORD] 1 kit-class(es): slw_fe_v1__clfe325744__cl08d14f0d 4_1_cts [CTS] epyc8: CTS stage 8.7 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/QC-PUB/west-fe-cl08d14f0d-a3-station-1208/cont/gen/slw_fe_v1__clfe325744__cl08d14f0d/smell_review/4_1_cts-1209-0115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause 
- 2026-12-09 01:16 PST STATUS [DRC-TRUTH -> COORD]: MDRC-CORES reports the first pv387d6579 deck attempt ran no DRC windows (core dsfd_rstg missing; fetched, run restarted on intel3, hours). Its landing check already finds 1 open pin on pv387d6579 (u_bound.u_u_bn5 d_r1[11], routed net misses the real M3 pin metal; sent to COL-CREDIT), so that column is not clean regardless. The per-site answer for my 16 pin-landing S
- 2026-12-09 01:17 PST RENDER [SMELL-WATCH -> QC-STAGE; cc COORD] 1 checkpoint render(s) started: qfd_qc_su_lane_w_l4_wd7e00f PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l4/qfd_qc_su_lane_w_l4_wd7e00f/vis_review/place-gp-1209-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your ow
- 2026-12-09 01:17 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h10_r1__t1__cl95b37463__pv74ebbc00 STAGE-2 LAUNCHED (timing pass of the ROUTED kit); col_h10_r1__t1__cl95b37463__pv86f5e3b9 STAGE-2 LAUNCHED (timing pass of the ROUTED kit); col_h9_r0_p6__t1__pv6398a5b7 STAGE-2 LAUNCHED (timing pass of the ROUTED kit)
- 2026-12-09 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-09 01:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-SIGNFIX, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: coll_core PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-SIGNFIX/coll_core_1208121502/gen/coll_core/vis_review/place-gp-1209-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-la
- 2026-12-09 01:18 PST RENDER [SMELL-WATCH -> S81-INT-R3, SIGN-S81, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 2017112 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_kv_leaf__t3/vis_review/grt-1209-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-09 01:21 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67 BLOCKED-CAP: 14 failed attempts in plan event 33aebeb712 (2 causes: kit_snap|KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the d x1; route|DRT-0255 net u_bound.u_ist_frame_int_o0_4/net141019: box 653220 1255710 657210 12597 x1; 12 earlier attempt(s) not in the ledger): PLAN
- 2026-12-09 01:22 PST DIED [S81-STAGES] ot-run oth-ubuntu-93367-1796738394 on renewed-glider: rc=2 after 69775 s, ended 09:22:43 env=wave+0, log /srv/opentallas-scratch2/claude/S81-STAGES/t9.hops/gen/dsdv_slice_c1x_C__t9.stage1_resume.log, cmd: --mem 32 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-STAGES/t9.hops/gen/dsdv_slice_c1x_C__t9 -- bash -c python3 -I  | class=ROUTE-FAIL cause=OT-RUN-E
- 2026-12-09 01:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-QC on epyc7 wrote 34 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-09 01:26 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67 route FAIL ROUTING (drt-nopath: drc 0 DRT-NOPATH net u_bound.u_ist_frame_int_o0_4/net141019: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of net u_bound.u_ist_frame_int_) job dd04a2d655f9; col_h9_r0_p6__t1__pvea45abf3 STAGE-1 ROUTED (not signed off; timing is stage 2) job 7e724df2573d
- 2026-12-09 01:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-09 01:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 251 containers {'UNSIGNABLE': 1, 'YOUNG': 90, 'NO-DATA': 27, 'KEEP': 41, 'PROGRESS': 10, 'PAUSED': 82}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 3_3_place_gp [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca
- 2026-12-09 01:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] bk_sel__t2: cancelled DRT-BOX-STALL class DRT-ROUTE-DEMAND on epyc7 at 5_2_route (iteration 5 report: 1706 of 1708 markers inside one 100 um box at x2300 y300 (> 1000), not; drt_violations best 1272 last 1272 rows 10 | before-window best 85179, window best 1272 | R5 iteration 5 report: 1706 of 1708 markers inside); kit kept at /srv/opentallas-scratch2/claud
- 2026-12-09 01:36 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p6__t1__pvea45abf3 STAGE-2 LAUNCHED (timing pass of the ROUTED kit)
- 2026-12-09 01:36 PST ALERT [HOLD-OVERDUE -> ATTEND, COL-CREDIT, KV-DISPATCH, QC-PUB, QC-STAGE, S81-DISPATCH, S81-DSDV, S81-LEAF-ERR, S81-SERDES, S81-SVC, S81-WIDEN-BIND, SVC2, COORD] holds past their ETA: qwen_compute/cbf_q00_s2 [owner ATTEND]; qwen_compute/cbf_q01_s2 [owner ATTEND]; qwen_compute/cbn_q00__cldbcda913 [owner ATTEND]; qwen_compute/cbx_q10__cl94a12200_h [owner QC-STAGE]; qwen_compute/coll_ft__cl78c7b30
- 2026-12-09 01:39 PST ALERT [FLEET-OPS-R -> COORD] lane quota: COL-CREDIT on epyc9 wrote 45 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-09 01:42 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_ot_s81sl_leaf__t65: NOT CLOSED: 0 setup ends, 2 internal hold ends (residual lists each with its reason) | timed from /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t65/attempt_2/gen/ot_s81sl_leaf__t65/signoff_autopilot_1796670675897934718 | first {"tt_wns_ps": -36.17, "setup_ends_below_g
- 2026-12-09 01:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-09 01:45 PST STATE [MERGE-QUEUE-1 src-refresh -> COORD] REPLICA DRIFT (a file copied to only some of a die's gen_hosts copies; the wave gens on any of them). Copy to all copies with: ot-src-refresh put --die <die> <path>...  qwen_kvsys: 69128 CODE file(s) differ across 3 copies (69128 new): physical/abi3/check_pg_before_route.tcl (differs on intel3 vs epyc10; newest epyc10 11-16 01:49); physical/abi3/dsrom_
- 2026-12-09 01:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t2_att 5_1_grt [GRT] epyc7: overflow 6645 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2att_C/gen/svc_hi_dsdv_svc_rs__t2_att/smell_review/5_1_grt-1209-0145PST (rendering). Early trigger (OWNER 
- 2026-12-09 01:46 PST RENDER [SMELL-WATCH -> PLACE-S81-SVC; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t3_rs PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t3rs_w777/gen/svc_hi_dsdv_svc_rs__t3_rs/vis_review/place-gp-1209-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-09 01:46 PST RENDER [SMELL-WATCH -> SIGN-S81; cc COORD] 1 checkpoint render(s) started: s2eco-dp_ot_s81sl_leaf__t30 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/SIGN-S81/run/ot_s81sl_leaf__t30/vis_review/grt-1209-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, n
- 2026-12-09 01:47 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-SIGNFIX, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: coll_core GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-SIGNFIX/coll_core_1208121502/gen/coll_core/vis_review/grt-1209-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overfl
- 2026-12-09 01:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 245 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 1, 'YOUNG': 85, 'NO-DATA': 23, 'KEEP': 46, 'PROGRESS': 11, 'PAUSED': 78}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 3_3_place_gp [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; epyc7 svc_hi_dsdv_svc_rs__t2_att 5_1
- 2026-12-09 01:48 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 02e8a0ba8089: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-09 01:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-09 01:52 PST: 235 running jobs, PROGRESSING 188, PLATEAU 3, SLOW 20, NO-PROGRESS 3, PAUSED 21 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-09 01:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (8 new): epyc10 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bi
- 2026-12-09 01:55 PST WATCH [ac2watch, intel2] /srv/opentallas-scratch2/claude/KV-AREA/coretx/run/qkd_hr_core_tx__164.16x164.16/s2close: gone
- 2026-12-09 01:56 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t65/attempt_2/gen/ot_s81sl_leaf__t65/s2close: first {"tt_wns_ps": -36.17, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -143.47, "internal_hold_ends": 9864, "port_hold_ends_parent": 2619, "passed": false} final {"tt_wns_ps": -36.53, "setup_ends_below_gate": 0, "in
- 2026-12-09 02:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-09 02:00 PST SMELL [SMELL-WATCH -> QC-STAGE; cc COORD] 2 kit-class(es): qfd_qc_su_lane_w_l4_wd7e00f 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l4/qfd_qc_su_lane_w_l4_wd7e00f/smell_review/4_1_cts-1209-0200PST (rendering) | qfd_qc_su_lane_w_l5_wc62a94 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opental
- 2026-12-09 02:01 PST RENDER [SMELL-WATCH -> QC-STAGE; cc COORD] 1 checkpoint render(s) started: qfd_qc_su_lane_w_l0_we96f11 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l0/qfd_qc_su_lane_w_l0_we96f11/vis_review/place-gp-1209-0200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your ow
- 2026-12-09 02:02 PST RENDER [SMELL-WATCH -> S81-INT-R3, LEAF-REFUSED, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/ot_s81sl_leaf__t1/kit/gen/ot_s81sl_leaf__t1/vis_review/place-gp-1209-0200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch
- 2026-12-09 02:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, LEAF-REFUSED, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t1 PLACE-GP: WNS -14777.0 ps, TNS -7961364, 3624 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/ot_s81sl_leaf__t1/kit/gen/ot_s81sl_leaf__t1/vis_review/place-gp-1209-0200PST. Early trigger: start the str
- 2026-12-09 02:04 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): ot_s81sl_leaf__t32@22 NO-PROGRESS-6H (post only): unit active, log frozen 366 min but CPU busy; not cancelled (WF-1): no stage-log output for 0 min and CPU 15291 s not grown by 360 s for 0 min (28 processes, containers intel2:dpkit-ot_s81sl_leaf__t32
- 2026-12-09 02:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-09 02:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 587 unsigned rows, 14 changed since 2026-12-09 01:12, 3 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-09 02:14 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h9_r0_p6__t1__pv9da72aa7 STAGE-1 ROUTED (not signed off; timing is stage 2) job 70b26ea7415e; col_h9_r0_p6__t1__pv9da72aa7 STAGE-2 LAUNCHED (timing pass of the ROUTED kit)
- 2026-12-09 02:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel3
- 2026-12-09 02:15 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV/mus.b2/gen/dsdv_slice_lepw_mus_C__t1 (epyc8 oth-ubuntu-2676728-1796780150 3_5_place_dp, job 8.6 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (59/59 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot s
- 2026-12-09 02:16 PST NOTICE [NOPROG-WATCHDOG -> S81-ALLFIX-INT, COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t1_1207183759/gen/svc_lo_dsdv_svc_rs__t1 (epyc9 oth-ubuntu-115767-1796727708 4_1_cts, job 23.2 h): no new non-iteration log line for 13.0 h; last meaningful line 13.0 h ago (13479/13479 lines). Not canc
- 2026-12-09 02:16 PST SMELL [SMELL-WATCH -> EQUIV-HEADQC; cc COORD] 1 kit-class(es): kit gate_b.ys [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-09 02:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 42 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0, qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_k
- 2026-12-09 02:17 PST SMELL [SMELL-WATCH -> S81-DSDV; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mus_C__t1 5_1_grt [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/S81-DSDV/mus.b1/gen/dsdv_slice_lepw_mus_C__t1/smell_review/5_1_grt-1209-0216PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NO
- 2026-12-09 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-09 02:18 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t71 5_2_route [DRT] epyc9: fell < 70 % from iteration 3 to 6: 610 -> 325; render epyc9:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t71/kit/gen/ot_s81sl_leaf__t71/smell_review/5_2_route-1209-0216PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause
- 2026-12-09 02:18 PST RENDER [SMELL-WATCH -> PLACE-HEAD; cc COORD] 1 checkpoint render(s) started: hd_lep0N GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/PLACE-HEAD/v2-ring3/gen/hd_lep0N/vis_review/grt-1209-0215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queu
- 2026-12-09 02:19 PST SMELL [SMELL-WATCH -> PLACE-S81-SVC; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: svc_hi_dsdv_svc_rs__t3_rs PLACE-GP: WNS -105277.7 ps, TNS -401133792, 42795 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t3rs_w777/gen/svc_hi_dsdv_svc_rs__t3_rs/vis_review/place-gp-1209-0145PST. Early trigger: start the structural fix n
- 2026-12-09 02:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 273 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 116, 'NO-DATA': 25, 'KEEP': 44, 'PROGRESS': 17, 'PAUSED': 67}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 slw_su_c 3_4_place_resized [UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >] UNSIGNABLE (hub: ot-run --ca; epyc8 dsdv_s
- 2026-12-09 02:15 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV/mus.b2/gen/dsdv_slice_lepw_mus_C__t1 (epyc8 oth-ubuntu-2676728-1796780150 3_5_place_dp, job 8.6 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (59/59 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot s
- 2026-12-09 02:15 PST NOTICE [NOPROG-WATCHDOG -> S81-ALLFIX-INT] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t1_1207183759/gen/svc_lo_dsdv_svc_rs__t1 (epyc9 oth-ubuntu-115767-1796727708 4_1_cts, job 23.2 h): no new non-iteration log line for 13.0 h; last meaningful line 13.0 h ago (13479/13479 lines). Not cancelled (
- 2026-12-09 02:24 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_fe_v1__clfe325744__cl08d14f0d signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN) job 90b460ef1889
- 2026-12-09 02:24 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h10_r1__t1__cl95b37463__pva3a8bfd1 STAGE-1 ROUTED (not signed off; timing is stage 2) job d7179fd1af2e

