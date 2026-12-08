# COORD snapshot 2026-12-08 13:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bd39f6f2fcab
- 2026-12-08 11:25 PST MERGED [TOKEN -> COORD, REVIEW, S81] main c8f592f9e5ac: frame_schedule_asb relay-delay fixes + emitted_depth.py independent oracle + 15 new tests (R25-B20 / item 44 TOKEN checker). Final 72-frame run on the merged extractor 63b1c080c020: 72/72 PASS; same run: xo-stage mutant FAIL 2 rows, seam offset CONTROL_FAIL 11 rows, base u_f_0R01 misaligned. emitted-pipe oracle 72/72, 1,933,994 bits, 3 mut

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- TABLE-AUTO agent ? last post 2026-12-08 13:12 STATE
- s81 agent ? last post 2026-12-08 13:12 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-08 13:12 KIT-WAVE
- HEAD-FIX agent ? last post 2026-12-08 13:11 DIED
- S81-DSDV agent ? last post 2026-12-08 13:09 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 13:09 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-08 13:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 13:07 STATE
- QC-PLACE agent ? last post 2026-12-08 13:07 DIED
- REPEAT-STOP agent ? last post 2026-12-08 13:07 NEEDS-ACTION
- HEAD-BLOCK agent ? last post 2026-12-08 13:06 DIED
- kw43-wave-1109n agent ? last post 2026-12-08 13:05 DIED
- SMELL-WATCH agent ? last post 2026-12-08 13:03 SMELL
- S81-LEAF-ERR agent ? last post 2026-12-08 13:03 DIED
- FLEET-OPS-R agent ? last post 2026-12-08 13:02 ALERT
- KV-AREA agent ? last post 2026-12-08 13:02 ECTLK-FINAL-WIDTHS
- COL-FP agent ? last post 2026-12-08 13:01 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-08 13:00 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-08 12:52 STATE
- ac2watch, agent ? last post 2026-12-08 12:48 WATCH
- KV-AREA-HUB agent ? last post 2026-12-08 12:48 HUB-ROWS-PLANDIR
- qwen_compute agent ? last post 2026-12-08 12:40 KIT-WAVE
- COL-CREDIT agent ? last post 2026-12-08 12:38 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 12:36 RESULT
- TOKEN agent ? last post 2026-12-08 12:34 RESULT
- KV-AREA-C1 agent ? last post 2026-12-08 12:29 WATCH
- CBC-RULES-1119 agent ? last post 2026-12-08 12:18 HOURLY
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 12:18 HANDOVER
- VIEW-CANARY agent ? last post 2026-12-08 12:17 ALERT
- KV-AREA-HGTILE agent ? last post 2026-12-08 12:13 HGTILE-DIEBAYS4
- QC-SIGNFIX agent ? last post 2026-12-08 12:10 DIED
- AUTOPILOT agent ? last post 2026-12-08 12:04 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-08 12:03 ALERT
- KV-PV, agent ? last post 2026-12-08 11:56 MOVE
- KV-PV agent ? last post 2026-12-08 11:51 REDO
- CORE-DEFINES agent ? last post 2026-12-08 11:50 DIED
- KV-AREA-SYSIO agent ? last post 2026-12-08 11:48 LINKCHECK
- MERGE-QUEUE agent ? last post 2026-12-08 11:47 KNOWN-RED
- QC-STAGE agent ? last post 2026-12-08 11:42 NOTICE
- UNCLASSIFIED agent ? last post 2026-12-08 11:26 NEEDS-LANE
- S81-DISPATCH agent ? last post 2026-12-08 11:09 DIED
- DIE-S81-KV agent ? last post 2026-12-08 10:51 S81-OPEN-FWD-CLOCK-TAPS
- PLATEAU-ACT agent ? last post 2026-12-08 10:50 PLATEAU-ACT
- GATE-RESUME agent ? last post 2026-12-08 10:35 START
- DIE-QC agent ? last post 2026-12-08 10:28 DIED
- KV-DISPATCH, agent ? last post 2026-12-08 10:18 R25

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 13:15 PST)
count_hourly (row 2026-12-08 13:05): signed any plan 630 | current plan 496 | deferred re-sign 14 (head 3, kv 3, qc 7, s81 1) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_eng_rr_h0)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 117 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +116) · running 89 · timing after route 86 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +85) · cancelled (superseded) 25 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +24) 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 68/69 signed · open: no kit-wave row 1 (qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 98/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 6 (cbx_q10__cl89936551_h, +5) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2) 
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_ectlk_q0)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 46 (kv3_hg_v1__r889141819, +45) · cancelled (superseded) 34 (kv3_hg, +33) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (35.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (19.4h) · owner S81-INT-R3
- [ ] STALE.HEAD 2 (cores 0, types 2) · by owner: S81-HEAD 1, unowned 1
  - type hd_spn · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (66.9h) · owner S81-HEAD
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (45.3h) · owner unowned
- [ ] STALE.QC 5 (cores 0, types 5) · by owner: QC-PLAN 2, QC-R3-SCCLK 2, KIT-WAVE-12 1
  - type sle_sc_v1__cl7479a5ec · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (66.9h) · owner KIT-WAVE-12
  - type slw_sc_v1__cl63e5a7a2 · CANCELLED place SUPERSEDED @ 2026-12-05 18:21 (66.9h) · owner QC-PLAN
  - type slw_sc_v1__cl64543eaf__cl4590432d · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (66.9h) · owner QC-R3-SCCLK
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · CANCELLED prov_views SUPERSEDED @ 2026-12-05 18:21 (66.9h) · owner QC-R3-SCCLK
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-05 18:21 (66.9h) · owner QC-PLAN
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 667 commits / missing none
- TOOLS-LAG qwen_kvsys 602 commits / missing none
- TOOLS-LAG s81 1211 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20008 taps in 193 types, 115 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 13:05 | tolera L168.68/112 units0 free696G | loved- L173.15/96 units42 free1898G | outgoi L187.80/96 units54 free1775G | renewe L239.97/96 units73 free2764G | civil- L174.13/96 units70 free2832G | mighty L124.10/96 units38 free3644G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   82G  82% /
    13:15:26 up 45 days,  8:55, 273 users,  load average: 112.34, 120.42, 131.20

## ot-run status
    ot-run status: localhost admits 0 GB (avail 188, reserve 0, fresh 0, peak 82.7) load 112/112 waiters 1:32 GB oldest 0.6 h run 48 threads 442/112 root 82% scratc
    epyc7 admits 182 GB (avail 354, reserve 0, fresh 0, peak 174.5) load 169/96 waiters 2:140 GB oldest 24.1 h run 40 threads 446/96 root 55% scratch 1888 GB
    epyc8 admits 71 GB (avail 183, reserve 0, fresh 0, peak 456.2) load 183/96 waiters 2:199 GB oldest 23.9 h run 55 threads 504/96 root 69% scratch 1771 GB
    epyc9 admits 146 GB (avail 299, reserve 0, fresh 0, peak 237.4) load 174/96 waiters 2:132 GB oldest 18.3 h run 77 threads 752/96 root 45% scratch 2742 GB
    epyc10 admits 91 GB (avail 214, reserve 0, fresh 0, peak 166.1) load 151/96 waiters 5:449 GB oldest 1.4 h run 75 threads 618/96 root 78% scratch 2823 GB
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 115 GB (avail 252, reserve 0, fresh 0, peak 67.5) load 180/96 run 30 threads 320/96 root 6% scratch 5425 GB
    intel3 admits 96 GB (avail 222, reserve 0, fresh 0, peak 30.5) load 197/112 run 44 threads 378/112 root 4% scratch 2293 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 2629 min - /home/ubuntu: 13:11 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 13:12:47 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 101.2s (after 110 launch(es))
    2026-12-08 13:12:59 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 81 hold(s), 0 without owner/eta (HOLD-NO-TERM), 68 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-08 13:12:59 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 80 hold(s), 0 without owner/eta (HOLD-NO-TERM), 61 overdue: kv3_hub_C [owner KV-PUB] eta 12-01 23:00; kv3_hub_Eo [owner KV-DISPATCH] e
    2026-12-08 13:12:59 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 186 hold(s), 0 without owner/eta (HOLD-NO-TERM), 57 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; serdes__t1__clfe1f0815 [own
    2026-12-08 13:12:59 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 13:13:10 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 99: hbm/* 3 [owner (die lane KIT-WAVE-3), 66.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 66.9 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 12:36 PST DIED [COL-FP] ot-run otrun-tolerant-swine-3632192 on tolerant-swine: rc=78 after 6 s, ended 12:35:31, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h10_r2__t1__clac068e56_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r2__t1__c | class=NOT
- 2026-12-08 12:36 PST DIED [COL-FP] ot-run otrun-tolerant-swine-3656158 on tolerant-swine: rc=78 after 6 s, ended 12:36:11, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p5__t1__pvc1b82625_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p5__t1_ | class=N
- 2026-12-08 12:37 PST C5-REHEARSAL-HG [KV-AREA] rehearsal under gate conditions: hg 8 x 2 row and hg stages row outputs match the offline arm (KV-AREA-HGTILE field comparison: 12 hg type sections 0 value differences, 37 tap re-seats both). One difference among the other 81 types: kv3_hub_C.clock.sink_bins_file path string (from the hub step, rows 1-7, not rehearsed): to be resolved by KV-AREA-C1 before relaunch. PV 
- 2026-12-08 12:38 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2217727-1796721734 on tolerant-swine: rc=21 after 40559 s, ended 12:38:07, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl31d0dc4b.log, cmd: --mem 48 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl31d0dc4b/gen/col_h9_r0_p | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: ma
- 2026-12-08 12:39 PST DIED [COL-FP] ot-run otrun-tolerant-swine-3745520 on tolerant-swine: rc=78 after 3 s, ended 12:38:30, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r2__t1__clc9ad8f7e__pvfef7c177_1208120827/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r2__t1__cl 
- 2026-12-08 12:40 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 unstarted waiter RESTAGED (epyc10 -> intel2); col_h9_r0_p5__t1__pvb22875c0 unstarted waiter RESTAGED (epyc13 -> intel2); col_h9_r0_p6__t1__pv8d617470@3 INFRA-DEAD (host epyc13 unreadable 2.1 h)
- 2026-12-08 12:40 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555@11 INFRA-DEAD (host epyc13 unreadable 2.1 h)
- 2026-12-08 12:40 PST ALERT [FLEET-OPS-R -> COORD] lane quota: COL-CREDIT on epyc9 wrote 35 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 12:41 PST DIED [KV-AREA] ot-push-main otpush-civil-redfish-532559 on civil-redfish: rc=2 after 1 s, ended 20:41:30, log /srv/opentallas-scratch2/claude/KV-AREA/pvtile/push7.out, cmd: ot-push-main  | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796762489.log
- 2026-12-08 12:43 PST PV-C6-ROWS [KV-AREA] (from KV-AREA-PVTILE, static, nothing built) on main aa37e21ff33c: tap rule (forwarded-clock output takes the tap nearest its own pin; other tap references need a shared sink; nearest-old-site refused): 31 pv types checked, 0 failed; normalize rc 0 and G0 with band base 0 errors on its offline arm; 24 outputs still have no tap within 300 um (max 449); table evidence/KV-AREA
- 2026-12-08 12:43 PST FOREIGN-EDIT [KV-AREA] tools/die_plan/die_bays.tcl in KV-AREA-PVTILE private clone epyc10:/srv/opentallas-scratch2/claude/KV-AREA/pvtile/kvarea_pvtile_wt_1796760105 was edited at 12:01:49 PST by another lane (BAYS-M9 / FT-SEAT lines, .preseat backup beside it). Not ours; left untouched; PVTILE pushed from a fresh clone. Author: your edit is not on main from that copy.
- 2026-12-08 12:45 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2259396-1796761866 on loved-redfish: rc=1 after 857 s, ended 20:45:11, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/grt4.otrun.log, cmd: --mem 100 --threads 12 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/head13s -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./grtpg4/grt.log: [ERROR GRT-0
- 2026-12-08 12:46 PST SMELL [SMELL-WATCH -> NOPROG-FLOW-RESUME; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 431 -> 248; render epyc13:/srv/opentallas-scratch2/claude/KV-PC/mv/kv3_pc_v1__cl7f648944__r8c6505067/gen/kv3_pc_v1__cl7f648944__r8c6505067/smell_review/5_2_route-1208-1246PST (rendering). Early trigger (OWNER 04:1x): start the visual review and th
- 2026-12-08 12:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t1 4_1_cts [CTS] epyc10: CTS stage 5.3 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/pvso1_pack/gen/svc_hi_dsdv_svc_pvso_entry__t1/smell_review/4_1_cts-1208-1246PST (rendering). Early trigger (OWNER 04:1x): start the vis
- 2026-12-08 12:47 PST DIED [COL-FP] ot-run otrun-tolerant-swine-3995641 on tolerant-swine: rc=78 after 6 s, ended 12:46:36, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h10_r2__t1__clac068e56_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r2__t1__c | class=NOT
- 2026-12-08 12:47 PST RENDER [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 checkpoint render(s) started: so_3829610_pg_64837 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/HEAD-FIX/hd_host_e_a/hd_host_e/vis_review/place-gp-1208-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched
- 2026-12-08 12:47 PST DIED [COL-FP] ot-run otrun-tolerant-swine-4013131 on tolerant-swine: rc=78 after 5 s, ended 12:47:11, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p5__t1__pvc1b82625_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p5__t1_ | class=N
- 2026-12-08 12:48 PST RENDER [SMELL-WATCH -> KV-ECTLK-EX; cc COORD] 1 checkpoint render(s) started: kvcore-qkd_ectlk_q0__216x172.8_ PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-ECTLK-EX/q0h15/qkd_ectlk_q0__216x172.8/vis_review/place-gp-1208-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-08 12:48 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/SIGN-S81/eng_mcp/kit/s2close: first {"tt_wns_ps": -40.97, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -3.77, "internal_hold_ends": 1, "port_hold_ends_parent": 1625, "passed": false} final {"tt_wns_ps": -40.97, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -3.77, "internal_hold_ends": 1, "port_hold_ends_parent": 1625, "passed"
- 2026-12-08 12:48 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PLACE, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: so_337787_short_21c66bd587 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/QC-PLACE/coll_ftm_1208062643/gen/coll_ftm/vis_review/place-gp-1208-1245PST (floorplan.png, density.png, SMELL.txt with the G
- 2026-12-08 12:48 PST HUB-ROWS-PLANDIR [KV-AREA-HUB] main 539efb19479e: rows_kv_hubrepack.py 508d0186f3fc and rows_kv_hgiland.py d1b4f4a7f5a9 (for C6; placement unchanged). New: PLAN_IN PLAN_OUT REPORT --plan-dir DIR (pin tables / core_conns / bins; searched first, working copy written there); the row STOPS naming the file when a pins_file / lef / lib / sink_bins_file of a processed type does not resolve (before: si
- 2026-12-08 12:49 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-SERDES-1207, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: serdes__t3 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen/serdes__t3/vis_review/place-gp-1208-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-08 12:50 PST DIED [COL-FP] ot-run otrun-tolerant-swine-4115886 on tolerant-swine: rc=78 after 2 s, ended 12:49:25, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r2__t1__clc9ad8f7e__pvfef7c177_1208120827/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r2__t1__cl 
- 2026-12-08 12:50 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES-1207, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: serdes__t3 PLACE-GP: WNS -25539.4 ps, TNS -49789896, 19296 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen/serdes__t3/vis_review/place-gp-1208-1245PST. Early trigger: start the structural fix n
- 2026-12-08 12:51 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hub_Wo signoff FAIL ROUTING (routed-not-signed: drc 7 drc: FAIL 7; setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: FAIL (3 different-net metal overlaps in the routed database)) job ba1a48096d3f
- 2026-12-08 12:51 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): col_h9_r1__t1__cl49d7a23e__pv49636389 unstarted waiter RESTAGED (epyc13 -> intel2); col_h9_r1__t1__cl49d7a23e__pv58f6356d unstarted waiter RESTAGED (epyc13 -> intel2); col_h9_r1__t1__cl49d7a23e__pvcb813ee7@12 INFRA-DEAD (host epyc13 unreadable 2.1 h); ot_s81sl_leaf__t62@11 INFRA-DEAD (host epyc13 unreadable 2.1 h); ot_s81sl_leaf__t75@16 INFRA
- 2026-12-08 12:51 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-36318-1796748000 on loved-redfish: rc=2 after 15108 s, ended 20:51:44 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t4att_grow2/gen/svc_hi_dsdv_svc_rs__t4_att.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wav
- 2026-12-08 12:52 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-37896-1796748002 on loved-redfish: rc=2 after 15141 s, ended 20:52:18 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t6_grow2/gen/svc_hi_dsdv_svc_rs__t6.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/3
- 2026-12-08 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-08 12:52 PST: 357 running jobs, PROGRESSING 312, PLATEAU 2, SLOW 9, NO-PROGRESS 34 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-08 12:55 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b BLOCKED-CAP: 9 failed attempts in plan event 33aebeb712 (2 causes: kit_snap|KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the d x1; route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; 7 earlier attempt(s) not in the ledger): PLAN i
- 2026-12-08 12:58 PST DIED [COL-FP] ot-run otrun-tolerant-swine-220820 on tolerant-swine: rc=78 after 6 s, ended 12:57:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h10_r2__t1__clac068e56_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h10_r2__t1__c | class=NOT-
- 2026-12-08 12:59 PST DIED [COL-FP] ot-run otrun-tolerant-swine-237265 on tolerant-swine: rc=78 after 7 s, ended 12:58:19, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r0_p5__t1__pvc1b82625_1208120826/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p5__t1_ | class=NO
- 2026-12-08 12:59 PST PV-STAGE-CLASSES [KV-AREA] (from KV-AREA-PVTILE; evidence/KV-AREA/pvtile_join/) join-link row now covers 30 side-by-side pv types at depth 3: max rank hop 286 um, 0 seats in a keepout, G0 with band base 0 errors; net +566,488 flops per die; affected 50 um bins on v12e 3.9% -> 6.9% mean utilisation, worst 38% (cell area only). 24 far forwarded-clock outputs -> 0 with 7 appended taps in 7 types. 
- 2026-12-08 13:00 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b rule=NOT_FALLING overflow=1239 hot=(645,12) job fa5f4283d79b
- 2026-12-08 13:00 PST SMELL [SMELL-WATCH -> HEAD-FIX; cc COORD] 1 kit-class(es): hd_ctl 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 353 -> 143; render epyc13:/srv/opentallas-scratch2/claude/HEAD-FIX/hd_ctl_a/hd_ctl/smell_review/5_2_route-1208-1300PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unle
- 2026-12-08 13:01 PST DIED [COL-FP] ot-run otrun-tolerant-swine-311111 on tolerant-swine: rc=78 after 3 s, ended 13:00:35, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/COL-FP/s81_col_h9_r2__t1__clc9ad8f7e__pvfef7c177_1208120827/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r2__t1__cl |
- 2026-12-08 13:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t2_att PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2att_slot_m9/gen/svc_hi_dsdv_svc_rs__t2_att/vis_review/place-gp-1208-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written w
- 2026-12-08 13:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_983408_short_7f5c9e6ec7 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepe_mu_LP__t2/attempt_5/gen/dsdv_slice_lepe_mu_LP__t2/vis_review/place-gp-1208-1300PST (floorplan.png, density.png, SMELL.txt with the GRT p
- 2026-12-08 13:02 PST R26 [KV-AREA] COORD order: freeze the C5 row set after this rehearsal, get one bound plan out, launch examples from it; C6 in a separate arm that never delays it; KV-PC examples that do not depend on the bind must not wait. Taken: C5 row set frozen as rehearsed (no new row / option / runtime file); commitment to COORD: C5 strict bind outputs by 18:00 PST (relaunch about 13:45 PST + about 3 h 45
- 2026-12-08 13:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: svc_hi_dsdv_svc_rs__t2_att PLACE-GP: WNS -429170.5 ps, TNS -4394343424, 79066 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2att_slot_m9/gen/svc_hi_dsdv_svc_rs__t2_att/vis_review/pl
- 2026-12-08 13:02 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-S1-OTHERS on epyc14 wrote 30 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 13:02 PST ECTLK-FINAL-WIDTHS [KV-AREA] (from KV-ECTLK-EX) files for q0 / q2 / q3 on main 4340975b3df8 (cores/ectlk_285/): q1 and q2 at 285.12 um (east pins +41.472); q0 and q3 stay 216 um with unchanged pins (SRAM sites move only). All four cores now have files, so the width change enters C6 (C5 frozen at 243.648 for q1 / q2). Ordered from KV-AREA-HGTILE: static fit + tap solve for exactly this case on t
- 2026-12-08 13:03 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-2944589-1796763643 on loved-redfish: rc=12 after 148 s, ended 21:03:07 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t6comb/gen/ot_s81sl_leaf__t6.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t6comb/gen/ot_s81sl_leaf__t6 -- bash -c python3 -I /s | class=NO-PATTERN cause=RESYNTH-
- 2026-12-08 13:03 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepe_mu_LP__t2 PLACE-GP: WNS -7129.3 ps, TNS -8705257, 5741 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_lepe_mu_LP__t2/attempt_5/gen/dsdv_slice_lepe_mu
- 2026-12-08 13:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 358 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 3, 'YOUNG': 103, 'NO-DATA': 39, 'KEEP': 131, 'PROGRESS': 20, 'PAUSED': 59}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 ot_s81sl_kv_leaf__t5 3_3_place_gp [NO-PROGRESS: no new overflow row in 6 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (S; epyc7 ot_s81sl_leaf__t54 2_4_floorpla
- 2026-12-08 13:05 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-4121344-1796732929 on loved-redfish: rc=2 after 31012 s, ended 21:05:34 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2_grow/gen/svc_hi_dsdv_svc_rs__t2.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/
- 2026-12-08 13:06 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-474587 on tolerant-swine: rc=78 after 0 s, ended 13:05:15, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_su_c__cl92142dac/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT
- 2026-12-08 13:06 PST DIED [HEAD-BLOCK] ot-run oth-ubuntu-1889771-1796756765 on tolerant-swine: rc=21 after 7234 s, ended 13:06:29, log /srv/opentallas-scratch2/claude/HEAD-LEP0N13/route13.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N13/build2/gen/hd_lep0N --hosts epyc13 --no-spill -- env OT_STAGE=1 OT_ | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Makefile:603: 
- 2026-12-08 13:06 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-490699 on tolerant-swine: rc=78 after 0 s, ended 13:05:40, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_su_c__cl92142dac/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT
- 2026-12-08 13:06 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-3496638-1796757655 on renewed-glider: rc=143 after 6336 s, ended 21:06:24 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanF/ot_s81sl_leaf__t39/kit/gen/ot_s81sl_leaf__t39.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanF/ot_s81sl_leaf__t39/kit/gen/ot_s81sl_leaf__t39 | c
- 2026-12-08 13:07 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-526954 on tolerant-swine: rc=78 after 0 s, ended 13:06:23, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_su_c__cl92142dac/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT
- 2026-12-08 13:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-08 13:07 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 BLOCKED-CAP: 12 failed attempts in plan event 33aebeb712 (one cause: gen_lint|unclassified failure @<id> (see log): ot-run: rt pinned for this unit: OT_TOOLSTALE_RT; 11 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|12 attempts; the wave launches it again only when one o
- 2026-12-08 13:08 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-1317264-1796764077 on loved-redfish: rc=1 after 5 s, ended 21:07:58, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/strapplan.otrun.log, cmd: --mem 60 --threads 12 --priority die --no-spill --hosts epyc14 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/straps -- bash -c rt=$(re | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directo
- 2026-12-08 13:09 PST DIED [S81-DSDV] ot-run oth-ubuntu-3330469-1796747903 on outgoing-giraffe: rc=21 after 16272 s, ended 21:09:29 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/nh.fp/gen/dsdv_slice_lepe_nh_mus_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DSDV/nh.fp/gen/dsdv_slice_lepe_nh_mus_C__t1 -- bash -c python3 | class=NOT-RUN cause=ot-r
- 2026-12-08 13:09 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-3186821-1796753278 on outgoing-giraffe: rc=143 after 10900 s, ended 21:09:32 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t25__cl431c660f/attempt_8/gen/ot_s81sl_leaf__t25__cl431c660f.stage1_resume.log, cmd: --mem 48 --threads 12 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/kw4
- 2026-12-08 13:11 PST DIED [HEAD-FIX] ot-run oth-ubuntu-1436322-1796762978 on renewed-glider: rc=2 after 1319 s, ended 21:11:31 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-FIX/tile_c/go.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/tile_c/hd_tile --hosts epyc9 --no-spill -- env OT_STAGE=1 OT_LAYOUT_REND | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Make
- 2026-12-08 13:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 565 unsigned rows, 94 changed since 2026-12-08 12:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 13:12 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 FAIL UNCLASSIFIED (unclassified failure @gen_lint (see log): ot-run: rt pinned for this unit: OT_TOOLSTALE_RT=/srv/opentallas-scratch3/claude/rt-data/539efb19479e (current; TOOLST) evid intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p2__t1__cl9f7
- 2026-12-08 13:12 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hub_Wo LAUNCHED (kw-qwenkv-kv3hubWo-5-64220)

