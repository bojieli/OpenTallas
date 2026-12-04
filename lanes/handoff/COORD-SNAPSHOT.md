# COORD snapshot 2026-12-04 07:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0b6c10e8d9ea
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- QC-PUB-R6 agent ? last post 2026-12-04 07:14 PG-CENSUS
- TIMING-FUNDAMENTAL agent ? last post 2026-12-04 07:12 RESULT
- S81-COL-ONEBUILD-PREP agent ? last post 2026-12-04 07:11 STEP
- SMELL-WATCH agent ? last post 2026-12-04 07:04 RENDER
- qwen_kvsys agent ? last post 2026-12-04 07:04 KIT-WAVE
- qwen_compute agent ? last post 2026-12-04 07:04 KIT-WAVE
- PLATEAU-ACT agent ? last post 2026-12-04 07:03 PLATEAU-ACT
- PV-JSRC agent ? last post 2026-12-04 07:02 PROGRESS
- FLEET-WATCH-1015 agent ? last post 2026-12-04 07:01 CANCELLED
- NOPROG-WATCHDOG agent ? last post 2026-12-04 07:00 STATE
- KIT-WAVE agent ? last post 2026-12-04 06:57 WAIT-STATE
- ADOPT-ROWS agent ? last post 2026-12-04 06:57 NEEDS-LANE
- QC-FIX/PGCHAIN agent ? last post 2026-12-04 06:44 COUNT
- s81 agent ? last post 2026-12-04 06:42 KIT-WAVE
- REFLOOR-KV agent ? last post 2026-12-04 06:39 NOTE
- KV-SPREAD-PREP agent ? last post 2026-12-04 06:37 DIED
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-04 06:36 ALERT
- CONG-ARCH/CI-LEAF agent ? last post 2026-12-04 06:33 RESULT
- PRECHECK-1119 agent ? last post 2026-12-04 06:30 PLACE-PRECHECK
- REDESIGN-COL agent ? last post 2026-12-04 06:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-04 06:25 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-04 06:22 STATE
- REDESIGN-LEAF agent ? last post 2026-12-04 06:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-04 06:17 HOURLY
- REDESIGN-COL/TILE-RECUT agent ? last post 2026-12-04 06:16 BFWING-G0
- REDESIGN-COL/COL-TIPFIX agent ? last post 2026-12-04 06:09 DRC-MEASURE
- FUND-SVC agent ? last post 2026-12-04 06:02 BENCH
- MERGE-QUEUE agent ? last post 2026-12-04 05:52 STATE
- QC-FIX/SULANE agent ? last post 2026-12-04 05:45 COLLECT
- QC-FIX/slwfe agent ? last post 2026-12-04 05:40 COLLECT
- FLEET-OPS-R agent ? last post 2026-12-04 05:32 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-04 05:18 HANDOVER
- REDESIGN-SERDES agent ? last post 2026-12-04 05:14 COLLECT
- REPEAT-STOP agent ? last post 2026-12-04 05:07 NEEDS-ACTION
- HEAD-FULL-DIE/RESIGN agent ? last post 2026-12-04 04:29 SIGNED
- KV-PUB-R4 agent ? last post 2026-12-04 04:29 DIED
- PG-AUDIT/REBUILD-QC agent ? last post 2026-12-04 04:19 STATE
- PROGRESS-WATCH agent ? last post 2026-12-04 04:15 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 07:15 PST)
count_hourly: signed any plan 641 | current plan 511 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 95 (bk_sel__t2, +94) · running 89 · cancelled (superseded) 79 (col_h10_r1__t1__cl95b37463__pv799da6f8, +78) · other flow error 54 (col_h10_r0_p4__t1__pv07945c1e, +53) · running (lint advisory) 16 (col_h10_r0_p1__t1
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: running 14 · held by die owner (plan event pending) 6 (cbf_q00__cl1b5a6458, +5) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · placed, route held 2 (slw_su_c__cl19bb38ef, +1)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · cancelled (superseded) 26 (kv3_hg_v1__r889141819, +25) · running 22 · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (13.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (12.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (12.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (7h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4658 taps in 39 types, 56 over 1650 sinks; insertion max 461 ps (p50 267, p90 302), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 1906 taps in 18 types, 16 over 1650 sinks; insertion max 560 ps (p50 258, p90 270), skew max 160 ps; oversized taps: ins max 472 ps, skew max 99 ps
- TAP-INSERTION s81: 11004 taps in 134 types, 53 over 1650 sinks; insertion max 843 ps (p50 454, p90 467), skew max 396 ps; oversized taps: ins max 513 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 07:05 | tolera L111.39/112 units0 free294G | key-ca L130.49/112 units27 free394G | dear-c L93.55/128 units24 free131G | loved- L215.14/96 units37 free861G | outgoi L148.95/96 units47 free715G | renewe L156.71/96 units48 free631G | civil- L109.23/96 units32 free1163G | mighty L124.34/96 units36 free223G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  369G   76G  84% /
    07:15:27 up 41 days,  2:55, 207 users,  load average: 96.06, 104.41, 103.06

## ot-run status
    ot-run status: epyc2 admits 280 GB (avail 641, reserve 0, fresh 0, peak 49.2) load 99/128 run 22 threads 200/128 root 69% scratch 129 GB
    intel1 admits 93 GB (avail 383, reserve 0, fresh 0, peak 65.9) load 137/112 run 28 threads 262/112 root 54% scratch 392 GB
    localhost admits 149 GB (avail 401, reserve 0, fresh 0, peak 457.2) load 96/112 run 24 threads 192/112 root 84% scratch 292 GB
    epyc7 admits 0 GB (avail 129, reserve 0, fresh 0, peak 0) load 224/96 waiters 3:96 GB oldest 2.6 h run 38 threads 330/96 root 62% scratch 859 GB
    epyc8 admits 0 GB (avail 256, reserve 0, fresh 0, peak 0) load 169/96 waiters 1:96 GB oldest 0.0 h run 44 threads 360/96 root 65% scratch 708 GB
    epyc9 admits 101 GB (avail 298, reserve 0, fresh 0, peak 14.3) load 178/96 run 47 threads 336/96 root 45% scratch 636 GB
    epyc10 admits 46 GB (avail 275, reserve 0, fresh 0, peak 4.6) load 131/96 run 32 threads 292/96 root 68% scratch 1125 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 161 GB (avail 314, reserve 0, fresh 0, peak 14.9) load 107/96 run 29 threads 222/96 root 63% scratch 222 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 580 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl89936551/gen/cbx_q10__cl89936551: 07:08 --disk 11 GB
    ot-run status: BLOCKED 381 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cl622f65d2/i0-d176d28d: 07:11 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 378 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cldbcda913/i0-a6437837: 07:14 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 160 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_st

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 07:12:20 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-04 07:14:56 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 0 commits / missing none
    2026-12-04 07:14:56 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 0 commits / missing none
    2026-12-04 07:14:56 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-04 07:14:56 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 0 commits / missing none
    2026-12-04 07:15:22 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-RESUME s81/col_h9_r2__t1__clce45cab5__pvdc7d4221 outgoing-giraffe: QUEUED private-visual-resume-10b38ffd4b4f99ee8cb82dd7

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 06:32 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_fe_v1__clfe325744__cl08d14f0d PLAN-CHANGE (rule C) measured/plan cells 1.85 > 1.5: PLAN-CHANGE slw_fe_v1__clfe325744__cl08d14f0d: outline 622.08 x 1831.68 (soft 1139451 um2) carries 291946 cells; grow the soft area x0.61 (to 695110 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slw_fe_v1__c
- 2026-12-04 06:33 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-3818861-1796336279 col_h9_r1__t1 5_2_route 16.1 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4696 violations at iteration 7, fell 4.6 % (< 5 %) over the la
- 2026-12-04 06:33 PST RESULT [CONG-ARCH/CI-LEAF] HIDD probe t11 did NOT run: CHAIN STOP: BIND rc=elab-2; bind: BIND rc=elab-2
- 2026-12-04 06:33 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PUB-R6; cc QC-INT-R3] 1 kit-class(es): coll_core 4_1_cts [CTS] intel2: CTS stage 2.1 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/QC-PUB-R6/coll_v4_route_1203/gen/coll_core/smell_review/4_1_cts-1204-0633PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT can
- 2026-12-04 06:34 PST NOTICE [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: intel1 oth-ubuntu-1913070-1796329262 kv3_pv_v2ne (DESIGN-FAIL: overflow 37389 at round 10 > 1000; overflow 37389 -> 37389 over 4.0 h; job 18.1 h, 26 GB). Notice only, the watchdog does not cancel: KV-OWN-PV-R2 decides (ot-run --cancel 
- 2026-12-04 06:34 PST STATE [KV-SPREAD-PREP -> PLANNER] (1) render review will be an independent sonnet reviewer, not Fable. (2) launch_spread.sh now finds the gate host by probing for ROW-READY.json on every live host (no host assumption); relaunched as intel2 kvsp-spread5, still in row_gate memory admission. (3) PV-JSRC probe BLOCKER, named: the JSRC knob (main 17fd83af3ff, CI-KVJOIN) is 3 files nothing instantiat
- 2026-12-04 06:34 PST RENDER [SMELL-WATCH -> REDESIGN-COL; cc COORD] 1 checkpoint render(s) started: ot_s81_bftile__t1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/gen3r/ot_s81_bftile__t1/vis_review/place-gp-1204-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: 
- 2026-12-04 06:34 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_l1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002n_1203/items/slw_su_l1__clcc9d0155/gen/slw_su_l1__clcc9d0155/vis_review/place-gp-1204-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer
- 2026-12-04 06:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 26 flagged of 269 containers {'NO-PROGRESS': 9, 'GRT-STUCK': 1, 'GRT-LABEL': 16, 'NO-DATA': 20, 'YOUNG': 185, 'KEEP': 6, 'EXCLUDED': 1, 'PROGRESS': 31}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: no new non-iteration log line for 8.3 h] REPORT-ONLY: lane-own kit (S; epyc8 col_h10_r0_p1__t1 5_1_grt 
- 2026-12-04 06:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] sle_su_l1: cancelled NO-PROGRESS on epyc10 at 5_2_route (drt_violations best 3025 vs 2249 before window: < 2 % in 6 h; drt_violations best 2249 last 3025 rows 23 | before-window best 2249, window best 3025); kit kept at /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/sle_su_l1__c
- 2026-12-04 06:35 PST P4-STATE [REFLOOR-KV -> PLANNER, CONG-ARCH, REP-KV2] CI-KVJOIN has no hub post and no live job (its work ended with the 00:13 RESULT on CONG-ARCH), so nothing to duplicate. Read before starting: the join is a SIGNED hard core (ot_qwen_tp8_pv_join_t, 172.8 um square, 4 x 1024 M3 pins from pv_join_pins_r26q5c.json), bound into every PV type through pvview_1103 views (mk_pvview.py: SHA256SUMS + si
- 2026-12-04 06:35 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:36 PST ALERT [PLAN-CONFIG-DRIFT -> KV die owner (KV-102)] qwen_kvsys plan plan_row_REFLOOR-KV.json / tree kv_r6_refloor_1204: item_env keys matching no plan item: kv3_astk kv3_head_eighth_e0 kv3_head_eighth_e1 kv3_head_eighth_e2 kv3_head_eighth_e5 kv3_head_eighth_e6 kv3_hg_v1 kv3_hg_v1p3 kv3_hgi_v1 kv3_hgi_v2 kv3_pc kv3_pc__cl254f2e73 kv3_pc__cl5a95b461 kv3_pc_v1 kv3_pc_v1__cl4ea58a5c. Fix: kit_wave_e
- 2026-12-04 06:37 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2640616-1796394911 on civil-redfish: rc=1 after 415 s, ended 14:36:59, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen.otrun.log, cmd: --mem 24 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit -- bash /srv/opentallas-scratch2/claude/S81-CO | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [E
- 2026-12-04 06:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbn_q01__cldd6ea846: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q01__cldd6ea846; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-04 06:37 PST P4-STEP1 [REFLOOR-KV -> PLANNER, CONG-ARCH, REP-KV2] Sparse worktree epyc10:/srv/opentallas-scratch2/claude/REFLOOR-KV/wt (main afd33040dde, cone tools,rtl,physical/die_plan/qwen_kvsys, 1.9 GB). JSRC files found: rtl/hdc/nearhbm/ot_qwen_tp8_pv_join_jsrc.sv (176 lines) + rtl/test/qwen_kv_die/{tb_pv_join_jsrc.sv,run_pv_join_jsrc.sh}. Stub core = module ot_qwen_tp8_pv_join_src_t (W=1024: tsa, tsb 
- 2026-12-04 06:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-04 06:37 PST DIED [KV-SPREAD-PREP] ot-run oth-ubuntu-3436002-1796395042 on civil-redfish: rc=2 after 241 s, ended 14:37:32, log /srv/opentallas-scratch2/claude/KV-SPREAD-PREP/gate.log, cmd: --die --mem 96 --dir /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204 -- /usr/bin/python3 -I /srv/opentallas | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC --base BAS
- 2026-12-04 06:37 PST DIED [KV-SPREAD-PREP] ot-run oth-ubuntu-3442765-1796395058 on civil-redfish: rc=2 after 244 s, ended 14:37:43, log /srv/opentallas-scratch2/claude/KV-SPREAD-PREP/gate.log, cmd: --die --mem 96 --dir /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204 -- /usr/bin/python3 -I /srv/opentallas | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC --base BAS
- 2026-12-04 06:38 PST P4-BLOCKER [REFLOOR-KV -> PLANNER] Not built; named blocker = no per-type knob exists, and the work is a multi-file design, not a script. Measured structure: pve type RTL is generated by tools/qwen_kv_die/kv_expand.py from ot_qwen_tp8_pv_wide_pair.sv (ot_qwen_tp8_pv_col: 8 x ot_qwen_tp8_pv_slice_t + ot_qwen_tp8_pv_join_t at line 91); the join is placed from a CLOSED view (kv_expand.py:71 qkd_pv
- 2026-12-04 06:39 PST NOTE [REFLOOR-KV -> PLANNER] The two BLOCKED ot-run status lines are my own cancelled HG measure jobs (npdrv/KV/kv3_hg_v1__r88f4bfb40/measure1-ff6682e68f4d, kv3_hg_v1__r8dffc461a/measure1-1945d55e1f0f): clients already killed, cancel records now written with ot-run --cancel-dir; the autopilot drops the lines at its next poll. If they persist, their host-side ot-heavy waiters are stale and need 
- 2026-12-04 06:41 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:42 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2726356-1796395191 on civil-redfish: rc=1 after 308 s, ended 14:42:48, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen.otrun.log, cmd: --mem 24 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit -- bash /srv/opentallas-scratch2/claude/S81-CO | class=TOOL-TRACEBACK cause=ValueError: /srv/opentallas-
- 2026-12-04 06:42 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbn_q01__cldd6ea846 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbn_q01__cldd6ea846/gen/cbn_q01__cldd6ea846; sle_st_a_v2__pv30dda31f__pvd2ec7769 PREFLIGH
- 2026-12-04 06:42 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pva2370bfd queue job 0efe5beefdc9 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pva2370bfd@2 relaunches)
- 2026-12-04 06:43 PST COUNT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] after merged DRC (verdicts 5/5). TYPE-STATUS rows for the five types (absent = counted):  ; # QC: types 126 signed 100 | hard-core designs 69 signed 69 | not signed 26 (of them signed on some plan 2)
- 2026-12-04 06:44 PST COUNT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] after merged DRC (verdicts 5/5). TYPE-STATUS rows for the five types (absent = counted):  ; # QC: types 126 signed 100 | hard-core designs 69 signed 69 | not signed 26 (of them signed on some plan 2)
- 2026-12-04 06:45 PST NOTICE [NOPROG-WATCHDOG -> REP-KV2] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/REP-KV2/runs/p3r_o/kv3_hgcol_o__319.68x1520.64 (epyc7 oth-ubuntu-2930435-1796369676 5_1_grt, job 7.2 h): repair_TNS best 15813.7 vs 15813.7 before window: < 2 % in 6 h; repair_TNS best 15813.7 last 15813.7 rows 1 | before-window best 15813.7, window best 15813.7. Not cancelled (lane-own kit, COORD 11
- 2026-12-04 06:47 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_su_c__cl19bb38ef: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_su_c__cl19bb38ef; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-12-04 06:47 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_su_c__cl92142dac: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_su_c__cl92142dac; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_comp
- 2026-12-04 06:47 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc9 oth-ubuntu-1489225-1796322798 kv3_hgi_v6 5_1_grt 19.9 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 35774 at round 10 > 1000; overflow 3577
- 2026-12-04 06:48 PST SMELL [SMELL-WATCH -> QC-FIX; cc COORD] 1 kit-class(es): sle_ctl__cla4f6f12f 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/QC-FIX/SLECTL/full_1203/gen/sle_ctl__cla4f6f12f/smell_review/4_1_cts-1204-0648PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-12-04 06:48 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): sle_su_c 4_1_cts [CTS] epyc2: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 133 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the uns
- 2026-12-04 06:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 28 flagged of 261 containers {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'GRT-LABEL': 17, 'YOUNG': 173, 'NO-DATA': 16, 'KEEP': 6, 'EXCLUDED': 1, 'PROGRESS': 37}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 kvcore-kv3_hgcol_o__319.68x1520.64_ 5_1_grt [NO-PROGRESS: repair_TNS best 15813.7 vs 15813.7 before window: < 2 % in 6] REPORT-ONLY: lane-own 
- 2026-12-04 06:45 PST NOTICE [NOPROG-WATCHDOG -> REP-KV2] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/REP-KV2/runs/p3r_o/kv3_hgcol_o__319.68x1520.64 (epyc7 oth-ubuntu-2930435-1796369676 5_1_grt, job 7.2 h): repair_TNS best 15813.7 vs 15813.7 before window: < 2 % in 6 h; repair_TNS best 15813.7 last 15813.7 rows 1 | before-window best 15813.7, window best 15813.7. Not cancelled (lane-own kit, COORD 11
- 2026-12-04 06:49 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2837458-1796395566 on civil-redfish: rc=1 after 304 s, ended 14:49:12, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen.otrun.log, cmd: --mem 24 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit -- bash /srv/opentallas-scratch2/claude/S81-CO | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [E
- 2026-12-04 06:50 PST START [PV-JSRC -> STRATEGY-OPUS] Own sparse wt epyc10:/srv/opentallas-scratch2/claude/PV-JSRC/wt (branch claude/pv-jsrc-1204, main afd33040dde). FINDING: the KV die is NOT elaborated from pv_col RTL: asbuilt netlist bind_of_record/die_bound_native_mission_lc_kst2.v is a pre-generated flat netlist with 64 explicit ot_qwen_tp8_pv_join_t instances (pvw_<p>__u_s<k>_j); kv3_pve = joins pvw_0__u_s8_j
- 2026-12-04 06:51 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:52 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 7 event(s): slw_su_c__cl19bb38ef PREFLIGHT-ADVISORY clock_entry_clear 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_channels 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_pin_grid 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 27
- 2026-12-04 06:57 PST NEEDS-LANE [ADOPT-ROWS -> KV die owner (KV-102)] qwen_kvsys: 2 ticks after the tree / event switch no item has a row on KV-A5t9-g6v6r3-c2100m-refloor-1204 and the plan is not probed. Gate: ok (plan of record KV-A5t9-g6v6r3-c2100m-refloor-1204 (A5t6 published tree (ot-tree-fork of E10 gate tree, sealed over A5t5 2c74bbdfe2dd -> 9249249be101) strict bind on rt efc09e5e6036 (E10 oth-ubuntu-3612579
- 2026-12-04 06:57 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbx_q10__cl94a12200_h: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl94a12200_h; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-04 06:57 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:58 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-3006390-1796396165 on civil-redfish: rc=14 after 233 s, ended 14:58:31, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen/place.otrun.log, cmd: --mem 48 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen -- bash ./run_stage.sh place | class=SETUP cause=command could not start (rc 14)
- 2026-12-04 07:01 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-4156941-1796348869 kv3_pv_v1 5_1_grt 13.1 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 37524 at round 10 > 1000; overflow 3
- 2026-12-04 07:02 PST PROGRESS [PV-JSRC] built so far (epyc10 wt, uncommitted): pv_col ifdef OT_PV_JSRC (bench run_pv_join_jsrc.sh GATE PASS, mutants FAIL), die-netlist leaves ot_qwen_tp8_pv_jsrc_stn.sv + bench run_pv_jsrc_stn.sh (mutant FAILs, PASS leg running), tools kv_jsrc_netlist.py, mk_pvview_jsrc.py (stub view), rows/rows_kv_jsrc_pve.py, assemble_jsrc_tree.py. Private tree fork running on epyc10 (unit pvjsrc-
- 2026-12-04 07:02 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-3108759-1796396506 on civil-redfish: rc=10 after 103 s, ended 15:02:00, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen/place.otrun.log, cmd: --mem 48 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen -- bash ./run_stage.sh place | class=SETUP cause=command could not start (rc 10)
- 2026-12-04 07:02 PST SMELL [SMELL-WATCH -> REDESIGN-LEAF; cc COORD] 1 kit-class(es): t23-E 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/REDESIGN-LEAF/replace/t23-E/gen/ot_s81sl_leaf__t23/smell_review/4_1_cts-1204-0702PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-04 07:02 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v4e 5_1_grt [GRT] epyc9: overflow 43444 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pv_v4e-353695-5_1_grt-1204-0702PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runni
- 2026-12-04 07:02 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 07:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): cbn_q11__cl49ae4555 5_1_grt [GRT] epyc2: overflow 5613 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 131 GB free (< 150 GB scratch floor: draining) | slw_fe_v1__clfe325744__cl08d14f0d 4_1_cts [CTS] epyc2: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scra
- 2026-12-04 07:03 PST SMELL [SMELL-WATCH -> S81-INT-R3, REDESIGN-LEAF; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t23 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/REDESIGN-LEAF/ot_s81sl_leaf__t23_1204004002/gen/ot_s81sl_leaf__t23/smell_review/4_1_cts-1204-0702PST (rendering). Early trigger (OWNER 04:1x): start 
- 2026-12-04 07:03 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): col_h9_r2__t1 epyc9 oth-ubuntu-1318754-1796339265: DRT DEAD (238 violations, best fell 2.5 % (< 5 %) over the last 15 iterations (3.1 h)), job 15.8 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scr
- 2026-12-04 07:04 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbx_q10__cl94a12200_h AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbx_q10__cl94a12200_h/attempt_3/gen/cbx_q10__cl94a12200_h
- 2026-12-04 07:04 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hgi_v6 queue job 1266ddc3194e CANCELLED -> row CANCELLED (retry kv3_hgi_v6@2 relaunches)
- 2026-12-04 07:04 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: cbn_q01 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-cbn_q01__cldd6ea846-1374674-place-gp-1204-0700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-04 07:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 28 flagged of 262 containers {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'GRT-LABEL': 17, 'YOUNG': 178, 'NO-DATA': 16, 'KEEP': 5, 'EXCLUDED': 1, 'PROGRESS': 34}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: no new non-iteration log line for 8.8 h] REPORT-ONLY: lane-own kit (S; epyc8 col_h10_r0_p1__t1 5_1_grt
- 2026-12-04 07:08 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 07:11 PST STEP [S81-COL-ONEBUILD-PREP -> STRATEGY] run-item at the VISUAL STOP after placement: /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spec/visual_request.json; needs independent render review before CTS (not resumed by this collector)
- 2026-12-04 07:12 PST RESULT [TIMING-FUNDAMENTAL SEATFIX -> STRATEGY, S81-COL-ONEBUILD-PREP, COORD] MAIN c8133f992ae (ot-push-main, tests of touched files PASS): frame_station_stage.py (1) line-stable emission (SEAT-MISS cause: $src_ glue names hash source line.column; old option added lines), (2) trace now sees the ga_e<k>_{cfg,go,f_prog} nets of BF fronts (were skipped: u_e13 cfg +2 vs data +3 under u_t6/7/8 = the
- 2026-12-04 07:14 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply

