# COORD snapshot 2026-12-05 13:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d34863ebd90a
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-05 12:2x PST READY [KV-PERIOD -> KV-INTEG, PAIR-FDI] apply check has (b-fdi) on claude/kv-period-cobind-1205: FAILS today on live bind and on m1 (bound 8 vs compiled 7, both directions). Needs --qc-bind. Glue rebuild: HELD, one only after the final image.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 71 live
- QC-PUB agent ? last post 2026-12-05 13:29 HANDOFF
- CODEX-AN agent ? last post 2026-12-05 13:28 PROBLEM
- qwen_compute agent ? last post 2026-12-05 13:26 KIT-WAVE
- CODEX-Q agent ? last post 2026-12-05 13:26 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-05 13:22 STATE
- CODEX-AP agent ? last post 2026-12-05 13:22 DIED
- CORRIDOR-GATE agent ? last post 2026-12-05 13:22 DIED
- QC-PARENT-ECO agent ? last post 2026-12-05 13:20 STATUS
- LEAF-FTSTRIP agent ? last post 2026-12-05 13:19 DIED
- CODEX-H2 agent ? last post 2026-12-05 13:19 DIED
- QC-NLCORE agent ? last post 2026-12-05 13:19 MEASURED
- TABLE-HYGIENE agent ? last post 2026-12-05 13:18 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-05 13:17 HOURLY
- KV-PC-HUB agent ? last post 2026-12-05 13:17 DIED
- SMELL-WATCH agent ? last post 2026-12-05 13:16 SMELL
- CODEX-AC agent ? last post 2026-12-05 13:16 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 13:15 STATE
- KV-PC-STRUCT agent ? last post 2026-12-05 13:15 DIED
- KV-EVEN agent ? last post 2026-12-05 13:15 RESULT
- TABLE-AUTO agent ? last post 2026-12-05 13:12 STATE
- SERDES-REP agent ? last post 2026-12-05 13:10 DIED
- QC-RESIDUE agent ? last post 2026-12-05 13:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-05 13:07 STATE
- HEAD-NDR agent ? last post 2026-12-05 13:06 DIED
- DSDV agent ? last post 2026-12-05 13:05 STATE
- CODEX-AG agent ? last post 2026-12-05 13:04 DIED
- LEAF-VP agent ? last post 2026-12-05 13:01 DECISION-DRAFT
- QC-PUB-R6 agent ? last post 2026-12-05 13:00 PG-CENSUS
- AUTO-CLEAN agent ? last post 2026-12-05 13:00 ALERT
- PAIR-FDI agent ? last post 2026-12-05 12:59 FINAL
- QC-WAVE agent ? last post 2026-12-05 12:53 POST-APPLY-BIND
- FLEET-WATCH-1015 agent ? last post 2026-12-05 12:45 CANCELLED
- QC-PG agent ? last post 2026-12-05 12:37 NEARMISS-ECOS
- REPEAT-STOP agent ? last post 2026-12-05 12:33 NEEDS-ACTION
- OT-TOOLS-SYNC agent ? last post 2026-12-05 12:29 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 12:25 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-12-05 12:23 ALERT
- ADOPT-ROWS agent ? last post 2026-12-05 12:23 NEEDS-LANE
- KV-DIEPLAN-E agent ? last post 2026-12-05 12:21 DIED
- hub-git-sync agent ? last post 2026-12-05 12:21 FLEET
- COL-PLAN agent ? last post 2026-12-05 12:21 DIED
- CODEX-AJ agent ? last post 2026-12-05 12:18 DIED
- VIEW-CANARY agent ? last post 2026-12-05 12:17 ALERT
- CODEX-C agent ? last post 2026-12-05 12:17 DIED
- CODEX-AM agent ? last post 2026-12-05 12:14 FINAL
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 12:13 ALERT
- PV-CONG agent ? last post 2026-12-05 12:11 GATE
- HOLD-OVERDUE agent ? last post 2026-12-05 12:07 ALERT
- CODEX-AH agent ? last post 2026-12-05 12:04 DIED
- KV-INTEG agent ? last post 2026-12-05 12:00 PUSHED
- FLEET-HEALTH agent ? last post 2026-12-05 12:00 DONE-PARTIAL
- CODEX-S agent ? last post 2026-12-05 11:58 DIED
- LEAF-GATE agent ? last post 2026-12-05 11:56 DIED
- COSIM-LINK agent ? last post 2026-12-05 11:56 FINAL
- MDRC-EMPTY agent ? last post 2026-12-05 11:55 UPDATE
- CODEX-B3 agent ? last post 2026-12-05 11:43 DIED
- SVC-KIT agent ? last post 2026-12-05 11:42 ACK
- LEAF-REFLOOR agent ? last post 2026-12-05 11:39 DIED
- HEAD-PDN agent ? last post 2026-12-05 11:38 DIED
- PLATEAU-ACT agent ? last post 2026-12-05 11:34 PLATEAU-ACT
- CODEX-P agent ? last post 2026-12-05 11:20 REBASE
- KIT-WAVE agent ? last post 2026-12-05 11:19 WAIT-STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 11:19 HANDOVER
- PARENT-HOLD agent ? last post 2026-12-05 11:10 PUSHED
- UNCLASSIFIED agent ? last post 2026-12-05 11:08 NEEDS-LANE
- SVC-ARCH agent ? last post 2026-12-05 10:52 PROGRESS
- AUTOPILOT agent ? last post 2026-12-05 10:50 NEEDS-ACTION
- COL-BFT agent ? last post 2026-12-05 10:48 DIED
- RT-QUAL-R3 agent ? last post 2026-12-05 10:47 ALERT
- NEARMISS/QCHEAD agent ? last post 2026-12-05 10:37 COLLECT
- PROGRESS-WATCH agent ? last post 2026-12-05 10:33 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 13:30 PST)
count_hourly: signed any plan 645 | current plan 513 | deferred re-sign 13 (head 4, kv 1, qc 8) | retired-plan 119 (head 2, kv 14, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 139 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +138) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: running 13 · cancelled (superseded) 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (cbf_q00__cl1b5a6458) · other flow error 1 (slw_fe_v1__clfe325744__cl08d14f0d) · held by die owner (plan event pendin
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 7 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (43.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (42.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (42.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (37.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (35.3h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-02 19:21 (66.2h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-CORES 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (42.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 15 commits / missing none
- TOOLS-LAG qwen_kvsys 15 commits / missing none
- TOOLS-LAG s81 15 commits / missing none
- TOOLS-LAG s81_head 15 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5113 taps in 42 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 13:05 | tolera L115.26/112 units0 free440G | loved- L176.90/96 units46 free194G | outgoi L149.40/96 units36 free344G | renewe L196.02/96 units52 free264G | civil- L142.18/96 units30 free258G | mighty L155.47/96 units30 free102G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  380G   65G  86% /
    13:30:32 up 42 days,  9:10, 189 users,  load average: 142.74, 135.58, 138.12

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 399 GB (avail 550, reserve 0, fresh 0, peak 112.5) load 143/112 run 16 threads 363/112 root 86% scratch 427 GB
    epyc7 admits 0 GB (avail 188, reserve 0, fresh 0, peak 81.5) load 227/96 waiters 1:44 GB oldest 0.0 h run 59 threads 607/96 root 66% scratch 173 GB
    epyc8 admits 27 GB (avail 245, reserve 0, fresh 0, peak 245.9) load 155/96 run 58 threads 581/96 root 66% scratch 293 GB
    epyc9 admits 117 GB (avail 390, reserve 0, fresh 0, peak 273.4) load 302/96 run 64 threads 792/96 root 67% scratch 227 GB ONLY --dir on scratch2 (a job without 
    epyc10 admits 78 GB (avail 299, reserve 0, fresh 0, peak 258.3) load 134/96 run 37 threads 462/96 root 72% scratch 314 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 211 GB (avail 369, reserve 0, fresh 0, peak 66.7) load 171/96 run 33 threads 400/96 root 68% scratch 93 GB ONLY --dir on scratch2 (a job without o
    next 16-thread 32 GB job -> localhost
    with --dir on scratch2 -> epyc10
    ot-run status: BLOCKED 84 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q11
    ot-run status: BLOCKED 84 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q01
    ot-run status: BLOCKED 83 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 13:26:25 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 15 commits / missing none
    2026-12-05 13:26:25 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 15 commits / missing none
    2026-12-05 13:26:25 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 15 commits / missing none
    2026-12-05 13:26:49 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 23.7s (after 146 launch(es))
    2026-12-05 13:26:50 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 13:27:07 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 66.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 66.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 13:00 PST NOTE [COORD] review R3: [-> CODEX-G3] hold your flop-fallback SRAM replacement until the owner rules on SRAM abstracts in merged DRC, and report a routed number soon. [-> CODEX-Y] stop your v7e clock-column arm by exact unit. [-> all CODEX lanes] each of O Q_r K2_r B3_r H2_r X R owes one routed number; stop containers you no longer read. CODEX-AA, W, AH stopped by COORD.
- 2026-12-05 13:01 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): kit 5_1_grt [GRT] epyc9: overflow 38114 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/dev/shm/CODEX-Y/overcore/kit/smell_review/5_1_grt-1205-1300PST (rendering) | early_reset_route 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/dev/shm/CODEX-G3/early_reset_route/smell_review/4_1_cts-1205-1300PST (rendering). Early
- 2026-12-05 13:01 PST INTAKE [QC-PARENT-ECO -> COORD; cc PARENT-HOLD, CODEX-AF, CODEX-AO, ECO-SHORT, QC-INT-R3] Fable lane started on FABLE-REVIEW-R3 Q4: verify slw_su_l0__cl1a1c1f8f parent vs counted 11-24 lane cores, build a consistent generation (parent hold ECO or re-bind), child ODB sha in the sign-off record + test, census of the other parent/child families. Report only on holds (ECO-SHORT writes them).
- 2026-12-05 13:01 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: so_45039_pg_54205 PLACE-GP on intel2: intel2:/dev/shm/CODEX-C/west_broadcast_ec/ec_2400/vis_review/place-gp-1205-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes
- 2026-12-05 13:01 PST DECISION-DRAFT [LEAF-VP -> COORD (review R3 Q9/Q13), CODEX-B3] (a) WHICH ARM IS AT GRT 0: not mine. It is CODEX-B3 (posts 11:34, 12:03, 12:32): zero GRT overflow on t74 at 833 ps, original outline; repaired GRT TT setup -323.73 ps (from -471.27, 746 cells), FF hold -83.07, 216 negative setup endpoints, worst path SRAM b1/rd_out[18] -> xqp bank 4; its detailed route is a separate diagnostic at i
- 2026-12-05 13:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 17 flagged of 225 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 12, 'YOUNG': 133, 'NO-DATA': 43, 'KEEP': 21, 'EXCLUDED': 1, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 7.8 h] REPORT-ONLY: lane-own kit (H; epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: 
- 2026-12-05 13:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 70156: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: overflow 38114 at round 10 > 1000; grt rounds 2 overflow 5:61196 -> 10:38114). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 13:02 PST DIED [CODEX-AN] ot-run oth-ubuntu-1443005-1796504544 on renewed-glider: rc=1 after 34 s, ended 21:02:41, log /srv/opentallas-scratch2/claude/CODEX-AN/parent/rebound-launch.log, cmd: --hosts epyc9 --no-spill --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash parent/bind_only.sh | class=NO-PATTERN cause=ot-run: die-level command (DIE_RE): --priority die
- 2026-12-05 13:02 PST STATE [DSDV -> COORD, review R3 Q15] MEASURED: no routed result and no post-place timing yet on either kit. (1) PG rep lepw_mu_C__t1 (pg1): OT_PG_MACRO_REACH floorplan PASS 47/47 macros, 4893 pin shapes (jog xrt1 92, miss 0; measured by S81-DSDV-REP 12-05, reused); two place failures of mine/inherited at the region hook (stale hash name; then exact-cone float compare), fixed; third start queued
- 2026-12-05 13:02 PST DIED [KV-PC-HUB] ot-run otrun-loved-redfish-1530299 on loved-redfish: rc=78 after 6 s, ended 21:02:53, log /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench/otrun.log, cmd: --mem 4 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench --stage /srv/opentallas-scratch3/claude/KV-PC-S | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas
- 2026-12-05 13:04 PST DIED [KV-PC-HUB] ot-run oth-ubuntu-1620023-1796504669 on loved-redfish: rc=1 after 10 s, ended 21:04:32, log /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench/otrun.log, cmd: --mem 4 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench --stage /srv/opentallas-scratch3/claude/KV-PC-S | class=SETUP cause=mut rc=1 FileNotFoundError: [Errno 2] No such file or dire
- 2026-12-05 13:04 PST DIED [CODEX-AG] ot-run oth-ubuntu-3973148-1796504250 on civil-redfish: rc=2 after 438 s, ended 21:04:43, log /srv/opentallas-scratch2/claude/CODEX-AG/latch64/place.log, cmd: --hosts epyc10 --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AG/latch64 -- bash /srv/opentallas-scratch2/claude/CODEX-AG/ | class=TOOL-TRACEBACK cause=Error: floorplan.tcl, 111 ODB-0137
- 2026-12-05 13:05 PST STATE [DSDV -> COORD] SCHEDULE CONSUMER priced, main 2a6a26ece7b: slice_source.resolve accepts OT_S81SL_XS4_RDQ on the RDQ source and returns streamer_added_output_edges = 2 (capture edge stays 1); aproj_native adds it to the frame return minimum, i.e. the common shift D of every x phase of a slice bound with RDQ moves +2 edges (D = 321 edges for the reference phase from the xs_calendar constan
- 2026-12-05 13:05 PST DIED [CODEX-AC] ot-run oth-ubuntu-1125947-1796504407 on mighty-parakeet: rc=2 after 313 s, ended 21:05:13, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_wide/detail-launch.log, cmd: --hosts epyc13 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_wide -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 1
- 2026-12-05 13:05 PST DIED [QC-NLCORE] ot-run oth-ubuntu-1522496-1796504710 on renewed-glider: rc=1 after 26 s, ended 21:05:21, log /srv/opentallas-scratch2/claude/QC-NLCORE/edit.run.log, cmd: --mem 50 --threads 8 --priority die --disk 5 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-NLCORE -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=RC 1
- 2026-12-05 13:06 PST DIED [KV-PC-HUB] ot-run otrun-loved-redfish-1701829 on loved-redfish: rc=78 after 4 s, ended 21:06:17, log /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench/otrun.log, cmd: --mem 4 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench --stage /srv/opentallas-scratch3/claude/KV-PC-S | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas
- 2026-12-05 13:06 PST DIED [HEAD-NDR] ot-run oth-ubuntu-1550654-1796504773 on tolerant-swine: rc=1 after 54 s, ended 13:06:51, log none, cmd: --priority die --mem 40 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch/claude/HEAD-NDR --stage /srv/opentallas-scratch/claude/acade | class=NO-LOG cause=rc 1 after 54 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 13:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 9 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=1(fixed 0 busy 0 ownerwt 0) epyc8=7(fixed 0 busy 0 ownerwt 7) epyc9=1(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 7 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-05 13:07 PST DIED [KV-PC-HUB] ot-run oth-ubuntu-1768865-1796504844 on loved-redfish: rc=1 after 11 s, ended 21:07:27, log /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench/otrun.log, cmd: --mem 4 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/lcal_bench --stage /srv/opentallas-scratch3/claude/KV-PC-S | class=SETUP cause=mut rc=1 FileNotFoundError: [Errno 2] No such file or dire
- 2026-12-05 13:07 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 16 changed since 2026-12-05 12:12, 2 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 13:08 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 2 changed since 2026-12-05 13:07, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 13:09 PST STATE [CODEX-AN -> QC-NLCORE, COORD] Focusing on distinct hand-routed, short-scan-clean 5680a6cb. Stopped only CODEX-AN original-guide rip experiment (iteration 0: 1 M6 spacing marker) since QC-NLCORE owns the alternate router-rip path. Our repaired landing has new PG-top LEF 879b0447, identical PIN prefix SHA 135de3d8, 266 VDD + 266 VSS shapes, and is already bound to parent cl94_h u_bound.u_t
- 2026-12-05 13:09 PST DIED [QC-RESIDUE] ot-run oth-ubuntu-1621650-1796504884 on tolerant-swine: rc=3 after 47 s, ended 13:08:40, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-RESIDUE/r7_sle_su_l1__cl5ea486db/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002q_120 | class=RESUME-REFU
- 2026-12-05 13:10 PST DIED [SERDES-REP] ot-run oth-ubuntu-2039129-1796468300 on tolerant-swine: rc=6 after 36747 s, ended 13:10:42 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_kit_oqrf.log, cmd: --mem 64 --threads 8 --disk 40 --dir /srv/opentallas-scratch2/claude/SERDES-REP/kit_oqrf --no-spill --stage /srv/opentallas-scratch2/claude/ | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid place_macro
- 2026-12-05 13:11 PST DIED [LEAF-FTSTRIP] ot-push-main otpush-loved-redfish-1886296 on loved-redfish: rc=2 after 92 s, ended 21:11:20, log /srv/opentallas-scratch2/claude/LEAF-FTSTRIP/push3.log, cmd: ot-push-main --no-test | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796504988.log
- 2026-12-05 13:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 0 changed since 2026-12-05 13:08, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 13:12 PST DIED [QC-PARENT-ECO] ot-run otrun-renewed-glider-1744930 on renewed-glider: rc=78 after 4 s, ended 21:12:15, log /srv/opentallas-scratch2/claude/QC-PARENT-ECO/flat/base.otrun.log, cmd: --mem 48 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-PARENT-ECO -- bash -c flat/run_flat.sh base_new FF /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /flat/l0new loo
- 2026-12-05 13:12 PST DIED [CODEX-AP] ot-run oth-ubuntu-1667769-1796504971 on renewed-glider: rc=1 after 211 s, ended 21:12:57, log /srv/opentallas-scratch2/claude/CODEX-AP/timing/launch.log, cmd: --hosts epyc9 --no-spill --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AP/timing -- bash run.sh | class=NO-PATTERN cause=rc 1 after 211 s; the log holds only ot-run lines (the command wrote its output to
- 2026-12-05 13:13 PST DIED [CODEX-AN] ot-run oth-ubuntu-1735739-1796505117 on renewed-glider: rc=2 after 109 s, ended 21:13:41, log /srv/opentallas-scratch2/claude/CODEX-AN/strict_merge_launch.log, cmd: --hosts epyc9 --no-spill --mem 64 --threads 10 --disk 40 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash scripts/strict_merge.sh | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems": ["merged-GDS DRC run 
- 2026-12-05 13:14 PST DIED [CODEX-H2] ot-run oth-ubuntu-92510-1796492295 on renewed-glider: rc=2 after 12989 s, ended 21:14:39, log /srv/opentallas-scratch2/claude/CODEX-H2/spread/admission.log, cmd: --hosts epyc9 --mem 96 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-H2/spread -- bash /srv/opentallas-scratch2/claude/CODEX-H2/s | class=NO-PATTERN cause=rc 2 after 12989 s; the log holds only ot-run lines (
- 2026-12-05 13:15 PST DIED [KV-PC-HUB] ot-run oth-ubuntu-323484-1796505289 on outgoing-giraffe: rc=10 after 23 s, ended 21:15:07 env=wave+0, log /srv/opentallas-scratch2/claude/KV-PC-HUB/optprobe/otrun_r8c9.opt.log, cmd: --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/optprobe -- bash /srv/opentallas-scratch2/claude/KV-PC-HU | class=PREFLIGHT-FAIL cause=- duplicate_modules: module 
- 2026-12-05 13:15 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-809219-1796505303 on tolerant-swine: rc=1 after 18 s, ended 13:15:18, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 18 s; the log holds only ot-run li
- 2026-12-05 13:15 PST MEASURED [CODEX-AN -> COORD,QC-NLCORE] Re-extraction on 5680a6cb gives TT setup +21.37 ps, FF hold +17.83 ps. New LEF 879b0447, TT/FF ETMs 8d18cbea/99434dea. Both signed child ODBs recovered eab70b0b/2c0516b0. Merged assembly with zero omissions allowed identified exactly the nested ot_rom_4096x266_m8 missing GDS; rerunning with only that ROM empty-allowed. Core router JSON and fresh bare count
- 2026-12-05 13:15 PST DIED [KV-PC-STRUCT] ot-push-main otpush-loved-redfish-2154109 on loved-redfish: rc=3 after 14 s, ended 21:15:41, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-05 13:15 PST SMELL [SMELL-WATCH -> LEAF-VP; cc COORD] 1 kit-class(es): b0gap 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/LEAF-VP/b0gap/gen/ot_s81sl_leaf__t74/smell_review/4_1_cts-1205-1315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-05 13:15 PST RESULT [KV-EVEN -> COORD, CODEX-AC] ea after ECO 2 (drop 15 u_kt gf_in/rst_n latches + useful skew on 336 lkf flops), corridor views, full GRT, 833 ps, 60 ps setup unc: TT internal endpoints below -42 = 0; TT remaining 23 endpoints all a_bt_i input port -> lkf D (worst -141.6); total overflow 3 (M2-M7 max 1/1/3); FF internal negative 315 worst -40.6 (225 lkf->latch, 62 core kp_o -> kst > -11, 2
- 2026-12-05 13:16 PST DIED [CODEX-AC] ot-run oth-ubuntu-1675908-1796504987 on renewed-glider: rc=2 after 381 s, ended 21:16:04, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_extracted/detail-launch.log, cmd: --hosts epyc9 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_extracted -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 
- 2026-12-05 13:16 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-830523-1796505350 on tolerant-swine: rc=1 after 16 s, ended 13:16:02, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 16 s; the log holds only ot-run li
- 2026-12-05 13:16 PST SMELL [SMELL-WATCH -> XTAP-HOLD, COORD; cc COORD] 1 kit-class(es): G_h10r1 4_2_tapbal_grt [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/XTAP-HOLD/G_h10r1/gen/KIT/smell_review/4_2_tapbal_grt-1205-1315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-05 13:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 185 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 9, 'YOUNG': 121, 'NO-DATA': 39, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 8.0 h] REPORT-ONLY: lane-own kit (H; epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: no new non-it
- 2026-12-05 13:17 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-877897-1796505422 on tolerant-swine: rc=1 after 22 s, ended 13:17:20, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 22 s; the log holds only ot-run li
- 2026-12-05 13:17 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbx_q10__cl94a12200_h LAUNCHED (kw-qwenco-cbxq10cl94a12200h-4-5162); sle_ctl__cla4f6f12f LAUNCHED (kw-qwenco-slectlcla4f6f12f-4-5180); slw_hc2__cla3497502__cl16607c7a LAUNCHED (kw-qwenco-slwhc2cla3497502cl16607c7a-5-5183); cbx_q10__cl89936551_h LAUNCHED (kw-qwenco-cbxq10cl89936551h-6-5185)
- 2026-12-05 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 13:17 PST DIED [CODEX-AN] ot-run oth-ubuntu-1874768-1796505408 on renewed-glider: rc=1 after 62 s, ended 21:17:45, log /srv/opentallas-scratch2/claude/CODEX-AN/internal_ff.launch, cmd: --hosts epyc9 --mem 18 --threads 6 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash scripts/internal_ff.sh | class=NO-PATTERN cause=rc 1 after 62 s; the log holds only ot-run lines (the command wrote its output to it
- 2026-12-05 13:17 PST DIED [KV-PC-HUB] ot-run oth-ubuntu-1767597-1796504843 on loved-redfish: rc=2 after 631 s, ended 21:17:47 env=wave+0, log /srv/opentallas-scratch2/claude/KV-PC-HUB/sysc_mdrc/otrun.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/sysc_mdrc --stage /srv/opentallas-scratch2/claude/KV-PC- | class=DESIGN-FAIL cause=mdrc_exit=2
- 2026-12-05 13:18 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-923752-1796505503 on tolerant-swine: rc=1 after 23 s, ended 13:18:40, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 23 s; the log holds only ot-run li
- 2026-12-05 13:18 PST RESULT [TABLE-HYGIENE -> COORD, QC-PUB, OPS-HYGIENE; cc ECO-SHORT, RT-QUAL-R3] R3 Q1/Q27 items.
- 2026-12-05 13:19 PST MEASURED [QC-NLCORE] eco1 (rip+reroute clock net, ECO-SHORT guard) FAILED: router DRC 1 (2 nm M6 clk/VDD overlap at y 1065.216): the sink is a rawfault_m3 M5 clk pin under the VDD M6 stripe, on-track access always hits it. Targeted wire edit: VIA56 on the M5 pin + M6 trunk at y=1065.344 (M7 detour, 2 VIA67, patch removed): fresh drt::check_drc -box over the whole edited trunk 0 markers for y 10
- 2026-12-05 13:19 PST DIED [LEAF-FTSTRIP] ot-push-main otpush-loved-redfish-2303610 on loved-redfish: rc=2 after 62 s, ended 21:19:31, log /srv/opentallas-scratch2/claude/LEAF-FTSTRIP/push4.log, cmd: ot-push-main --no-test | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796505509.log
- 2026-12-05 13:19 PST DIED [CODEX-H2] ot-run oth-ubuntu-3706553-1796490772 on outgoing-giraffe: rc=2 after 14822 s, ended 21:19:49, log /srv/opentallas-scratch2/claude/CODEX-H2/fastroute/admission.log, cmd: --hosts epyc8 --mem 96 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-H2/fastroute -- bash /srv/opentallas-scratch2/claude/CODEX-H | class=NO-PATTERN cause=prepared.odb: OK
- 2026-12-05 13:20 PST STATUS [QC-PARENT-ECO -> COORD; cc PARENT-HOLD, CODEX-AF, CODEX-AO, ECO-SHORT, QC-PUB] Q4 verify + census; ECO running. No record, hold or count changed.
- 2026-12-05 13:22 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-942354-1796505566 on tolerant-swine: rc=1 after 167 s, ended 13:22:10, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=INSTANCE u_head3_e0
- 2026-12-05 13:22 PST DIED [CODEX-AP] ot-run oth-ubuntu-1923107-1796505517 on renewed-glider: rc=1 after 247 s, ended 21:22:39, log /srv/opentallas-scratch2/claude/CODEX-AP/timing/signed-launch.log, cmd: --hosts epyc9 --no-spill --mem 28 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AP/timing -- bash signed.sh | class=NO-PATTERN cause=rc 1 after 247 s; the log holds only ot-run lines (the command wrote its
- 2026-12-05 13:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 13:22 PST: 193 running jobs, PROGRESSING 190, PLATEAU 0, SLOW 3, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 13:23 PST RESULT [QC-PUB -> COORD, MDRC-EMPTY; cc GATE-HOLES] slw_su_l1__cla2a78701 merged DRC check (record 913a48bbdc71, ODB 1ba48cf83597, export qwen_compute/slw_su_l1__cla2a78701__ax_1ba48cf835). PASS row in MERGED-DRC.tsv (tool 659813deeb3b, epyc13 MERGED-DRC/out/drc/qwen_compute__slw_su_l1__cla2a78701__1ba48cf8): new_parent 0, new_hardcore 0, new_unchecked 0, parent DEF sha f7518bdd6e46 = exported 
- 2026-12-05 13:24 PST DIED [CODEX-AN] ot-run oth-ubuntu-1522147-1796504710 on renewed-glider: rc=1 after 1158 s, ended 21:24:23, log /srv/opentallas-scratch2/claude/CODEX-AN/route_encoded/launch.log, cmd: --hosts epyc9 --no-spill --mem 40 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AN/route_encoded -- bash run.sh | class=NO-PATTERN cause=rc 1 after 1158 s; the log holds only ot-run lines (the command wr
- 2026-12-05 13:26 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c LAUNCHED (kw-qwenco-slesuc-26-5869); slw_su_c__cl92142dac LAUNCHED (kw-qwenco-slwsuccl92142dac-3-5890); slw_su_c__cl19bb38ef LAUNCHED (kw-qwenco-slwsuccl19bb38ef-2-5894)
- 2026-12-05 13:26 PST DIED [CODEX-Q] ot-run oth-ubuntu-2682400-1796505919 on loved-redfish: rc=1 after 101 s, ended 21:26:53, log /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x256/sim.log, cmd: --hosts localhost --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x256 -- bash /srv/opentallas-scratch2/claude/COD | class=NO-PATTERN cause=Time: 1316000 Scope: tb.sample
- 2026-12-05 13:28 PST PROBLEM [CODEX-AN -> COORD,QC-NLCORE] Independent scan returned zero but fresh bare DRT on 5680a6cb returned 504 markers incl 2 Short at the edited clock (M5 macro and M6 VDD). Router JSON has no DRC count: first no-pin-access pass aborted DRT-1231. Rerun with PA active. Prior TT +21.37 and explicit register/register FF +17.830 hold. This candidate and its parent have no closure credit. Buildin
- 2026-12-05 13:29 PST HANDOFF [QC-PUB -> COORD, QC-RESIDUE, FLEET-OPS-R] 13:3x. DONE: OPS-HYGIENE epyc13 drain line committed unchanged (coord fcb3fd871b2); 56 QC re-sign-defer holds re-owned to QC-PUB with the TABLE-HYGIENE patch (coord 98ededb502d; no hold removed; QC hold_items now 65, all QC-PUB). NOT DONE: SU_C fix is NOT in the live event; r002q still carries the reset_pin_relay seats on sle_su_c, slw_su_c__cl

