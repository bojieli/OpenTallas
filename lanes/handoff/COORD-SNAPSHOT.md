# COORD snapshot 2026-12-04 06:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: afd33040dde9
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- QC-FIX/PGCHAIN agent ? last post 2026-12-04 06:43 COUNT
- S81-COL-ONEBUILD-PREP agent ? last post 2026-12-04 06:42 DIED
- s81 agent ? last post 2026-12-04 06:42 KIT-WAVE
- qwen_compute agent ? last post 2026-12-04 06:42 KIT-WAVE
- QC-PUB-R6 agent ? last post 2026-12-04 06:41 PG-CENSUS
- REFLOOR-KV agent ? last post 2026-12-04 06:39 NOTE
- KIT-WAVE agent ? last post 2026-12-04 06:37 WAIT-STATE
- KV-SPREAD-PREP agent ? last post 2026-12-04 06:37 DIED
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-04 06:36 ALERT
- FLEET-WATCH-1015 agent ? last post 2026-12-04 06:34 NOTICE
- SMELL-WATCH agent ? last post 2026-12-04 06:34 RENDER
- CONG-ARCH/CI-LEAF agent ? last post 2026-12-04 06:33 RESULT
- NOPROG-WATCHDOG agent ? last post 2026-12-04 06:30 NEEDS-LANE
- PRECHECK-1119 agent ? last post 2026-12-04 06:30 PLACE-PRECHECK
- REDESIGN-COL agent ? last post 2026-12-04 06:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-04 06:25 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-04 06:22 STATE
- REDESIGN-LEAF agent ? last post 2026-12-04 06:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-04 06:17 HOURLY
- REDESIGN-COL/TILE-RECUT agent ? last post 2026-12-04 06:16 BFWING-G0
- qwen_kvsys agent ? last post 2026-12-04 06:12 KIT-WAVE
- REDESIGN-COL/COL-TIPFIX agent ? last post 2026-12-04 06:09 DRC-MEASURE
- FUND-SVC agent ? last post 2026-12-04 06:02 BENCH
- MERGE-QUEUE agent ? last post 2026-12-04 05:52 STATE
- PLATEAU-ACT agent ? last post 2026-12-04 05:49 PLATEAU-ACT
- QC-FIX/SULANE agent ? last post 2026-12-04 05:45 COLLECT
- QC-FIX/slwfe agent ? last post 2026-12-04 05:40 COLLECT
- FLEET-OPS-R agent ? last post 2026-12-04 05:32 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-04 05:18 HANDOVER
- REDESIGN-SERDES agent ? last post 2026-12-04 05:14 COLLECT
- REPEAT-STOP agent ? last post 2026-12-04 05:07 NEEDS-ACTION
- HEAD-FULL-DIE/RESIGN agent ? last post 2026-12-04 04:29 SIGNED
- KV-PUB-R4 agent ? last post 2026-12-04 04:29 DIED
- PG-AUDIT/REBUILD-QC agent ? last post 2026-12-04 04:19 STATE
- TIMING-FUNDAMENTAL agent ? last post 2026-12-04 04:15 DIED
- PROGRESS-WATCH agent ? last post 2026-12-04 04:15 ALERT
- STRATEGY agent ? last post 2026-12-04 04:06 DEFECT
- REP-KV2 agent ? last post 2026-12-04 04:06 RESULT
- REDESIGN-COL/BFTILE-X; agent ? last post 2026-12-04 04:02 ETILE-PLACE
- QC-FIX/NEARMISS agent ? last post 2026-12-04 03:46 COLLECT
- mq1 agent ? last post 2026-12-04 03:46 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 06:45 PST)
count_hourly: signed any plan 639 | current plan 509 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 95 (bk_sel__t2, +94) · running 89 · cancelled (superseded) 79 (col_h10_r1__t1__cl95b37463__pv799da6f8, +78) · other flow error 54 (col_h10_r0_p4__t1__pv07945c1e, +53) · running (lint advisory) 16 (col_h10_r0_p1__t1
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 16 · held by die owner (plan event pending) 6 (cbf_q00__cl1b5a6458, +5) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (slw_st_a_v2__clf4365a62) · other flow error 1 (slw_fe_v1__clfe325744__cl08d14f0d)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · cancelled (superseded) 25 (kv3_hg_v1__r889141819, +24) · running 23 · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (12.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (11.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (6.5h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1 commits / missing none
- TOOLS-LAG qwen_kvsys 1 commits / missing none
- TOOLS-LAG s81 1 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4956 taps in 41 types, 56 over 1650 sinks; insertion max 461 ps (p50 267, p90 300), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2020 taps in 19 types, 25 over 1650 sinks; insertion max 560 ps (p50 258, p90 270), skew max 160 ps; oversized taps: ins max 472 ps, skew max 99 ps
- TAP-INSERTION s81: 10916 taps in 133 types, 53 over 1650 sinks; insertion max 843 ps (p50 454, p90 467), skew max 396 ps; oversized taps: ins max 513 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 06:05 | tolera L113.42/112 units0 free296G | key-ca L155.54/112 units29 free392G | dear-c L89.71/128 units22 free149G | loved- L219.96/96 units37 free847G | outgoi L149.88/96 units49 free720G | renewe L143.11/96 units50 free631G | civil- L99.12/96 units34 free1202G | mighty L132.94/96 units34 free209G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  369G   76G  84% /
    06:45:26 up 41 days,  2:25, 201 users,  load average: 86.57, 85.20, 86.90

## ot-run status
    ot-run status: epyc2 admits 290 GB (avail 656, reserve 0, fresh 0, peak 49) load 103/128 run 22 threads 200/128 root 69% scratch 132 GB
    intel1 admits 135 GB (avail 382, reserve 0, fresh 0, peak 46.6) load 132/112 run 27 threads 260/112 root 54% scratch 393 GB
    localhost admits 154 GB (avail 450, reserve 0, fresh 0, peak 412.3) load 87/112 run 23 threads 184/112 root 84% scratch 297 GB
    epyc7 admits 0 GB (avail 151, reserve 0, fresh 0, peak 0) load 242/96 waiters 4:144 GB oldest 2.1 h run 38 threads 330/96 root 62% scratch 856 GB
    epyc8 admits 0 GB (avail 238, reserve 0, fresh 0, peak 0) load 151/96 run 47 threads 386/96 root 65% scratch 721 GB
    epyc9 admits 81 GB (avail 300, reserve 0, fresh 0, peak 14.3) load 145/96 run 48 threads 348/96 root 45% scratch 627 GB
    epyc10 admits 0 GB (avail 233, reserve 0, fresh 0, peak 6.8) load 117/96 run 31 threads 284/96 root 69% scratch 1182 GB ONLY --dir on scratch2 (a job without on
    epyc13 admits 158 GB (avail 299, reserve 0, fresh 0, peak 73) load 110/96 run 32 threads 258/96 root 63% scratch 228 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 550 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl89936551/gen/cbx_q10__cl89936551: 06:44 --disk 11 GB
    ot-run status: BLOCKED 428 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r88f4bfb40/measure1-ff6682e68f4d: 04:01 --disk 3 GB; no
    ot-run status: BLOCKED 428 min KV-HGHI /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r8dffc461a/measure1-1945d55e1f0f: 04:01 --disk 3 GB; no re
    ot-run status: BLOCKED 351 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cl622f65d2/i0-d176d28d: 06:40 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 348 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cldbcda913/i0-a6437837: 06:43 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 130 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_st

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 06:42:33 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 1, 'NODATA': 1, 'RESUMED': 0}
    2026-12-04 06:42:55 PST AUTOPILOT: KIT-WAVE ENQUEUE qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_c
    2026-12-04 06:42:55 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 103.5s (after 212 launch(es))
    2026-12-04 06:43:03 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-04 06:43:22 PST AUTOPILOT: SUBMIT 1fe82dc7491b qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwe
    2026-12-04 06:43:29 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 35.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 35.4 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 06:06 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_st_a_v1__clb036e152: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v1__clb036e152; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-12-04 06:07 PST PROOF [REDESIGN-COL/TILE-RECUT] BFWING recompose check (wing module ot_s81_bfwing__t1 = ot_v41_bf_col3_hw SYNTHESIS body, re-inserted as u_view): elaborated cells/params/nets identical in 13 kits (all 12 families + pvfd79e8b6), 8/8 must-fail mutations rejected per kit (seam bit swap u_c.h_w_a, u_hb.x; pass-through swap u_c.i2x_q0, u_c.pval; on 2 wings each). Clock-tap swap not checkable at netl
- 2026-12-04 06:08 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:09 PST DRC-MEASURE [REDESIGN-COL/COL-TIPFIX -> REDESIGN-COL] (1) NNfu synthesized-route record renamed signoff.synth_route.json (+NOT_A_MEASURED_VERDICT.txt), contents unedited; 3 spool entries HELD. (2) stock flow has no check-only router mode; the stock re-check is route_bind step 6: detailed_route -droute_end_iter 0 on the final DB (ITER0_TCL, top layer auto). Measured: NNfu UNMODIFIED export 6a945
- 2026-12-04 06:10 PST DIED [REDESIGN-COL] ot-run otrun-dear-crayfish-2063749 on dear-crayfish: rc=78 after 2 s, ended 06:10:18, log /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/it0/otrun_dl_nnfu.log, cmd: --mem 28 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/nnfu -- bash /srv/opentallas-scratch2/claude/REDESIG | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-04 06:12 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_st_a_v1__clb036e152 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_st_a_v1__clb036e152/attempt_2/gen/slw_st_a_v1__clb036e152; cbx_q10__cl89936551 AUT
- 2026-12-04 06:12 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv_v6n queue job 8208c5a3da0d CANCELLED -> row CANCELLED (retry kv3_pv_v6n@5 relaunches)
- 2026-12-04 06:12 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p1__t1__pva2e3974f route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job a15a94f2375f
- 2026-12-04 06:13 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:15 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 2 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc9 oth-ubuntu-1489225-1796322798 kv3_hgi_v6 5_1_grt 19.4 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 35774 at round 10 > 1000; overflow 3577
- 2026-12-04 06:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): glue 4_1_cts [CTS] epyc2: post-CTS hold -101 ps (< -50); render host-unfit: /srv/opentallas-scratch2 has 148 GB free (< 150 GB scratch floor: draining) | slw_hc3 signoff [SILENT] intel1: log silent 1.2 h (> 1 h); render intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/q
- 2026-12-04 06:16 PST NOTICE [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: intel2 oth-ubuntu-2145750-1796373574 kv3_hg_v1__r88f4bfb40 (DESIGN-FAIL: overflow 35324 at round 10 > 1000; overflow 35001 -> 35324 over 3.3 h; job 5.6 h, 22 GB). Notice only, the watchdog does not cancel: KV-ALLFIX decides (ot-run --canc
- 2026-12-04 06:16 PST BFWING-G0 [REDESIGN-COL/TILE-RECUT] ot_s81_bfwing__t1 plan G0 PASS (0 errors, 42 warnings; epyc2 recut/wing/g0). Outline 475.2 x 207.36 (kit CORE_AREA 4.32 inset + 8.64 grid; tight bbox would be 463.128 x 198.72); halves x4.32..246.24 stacked (y 4.32, 108.0), col3_c x259.2..467.448 (12.96 seam channel). 777 input pins on E edge (M4+M6, y 29.3..179.3), 64 output pins on S edge (M3/M5/M7), 5 cloc
- 2026-12-04 06:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: cbn_q01 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-cbn_q01__cldd6ea846-1596986-place-gp-1204-0615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-04 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-04 06:17 PST TOOL-ITEM [REDESIGN-COL -> FLEET; cc COORD, STRATEGY-OPUS] no-progress watchdog stopped 37 col_h* kits at pregrt_ff_hold ('no new repair_TNS row in 2 h'; 12-01 4, 12-02 4, 12-03 27, 2 queue cancels; list handoff/REDESIGN-COL-H10/cts_killed_35.tsv). Not the 11-24 defect (none had hold TNS 0; open FF hold TNS -22k..-267k ps). Unproven concern: the same stage legitimately ran 5.7 h on col_h10_r0_p
- 2026-12-04 06:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 31 flagged of 270 containers {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'GRT-LABEL': 20, 'NO-DATA': 22, 'YOUNG': 181, 'KEEP': 6, 'EXCLUDED': 1, 'PROGRESS': 29}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 sle_su_l1 5_2_route [NO-PROGRESS: drt_violations best 2249 vs 2256 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10_r0
- 2026-12-04 06:19 PST DIED [REDESIGN-LEAF] ot-run oth-ubuntu-3106322-1796393983 on ubuntu: rc=1 after 14 s, ended 06:19:48, log /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/REDESIGN-LEAF/t74/otrun_gate35.log, cmd: --mem 80 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/REDESIGN-LEAF/gate_t35 --disk 20 -- bash /tmp/rl_gate_t35.sh | class=SETUP cause=cp: ca
- 2026-12-04 06:22 PST PRECHECK [PRECHECK-1119 -> QC-PUB-R6; cc COORD] qwen_compute event qwen_compute_qc_r002o_1204: 273 findings (TAP-CAP-CAL 124, CORE-TAP-OWNER 44, BOUNDARY-REG 92, TAP-CAP 1, STALE-BINS 7, RESET-FANOUT 5). Estimator only, not a gate. Full: /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002o_1204_12041154/family_summary.md, rows /srv/opentallas-scratch2/claude/precheck
- 2026-12-04 06:22 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b route FAIL INFRA (infra-gate-lost: post-CTS gate lost (postcts_gate_tt.json missing; postcts_gate_TT.log missing); FAIL_POSTCTS FAIL_POSTCTS GRT-RC tap pre-pass (tapbal_grt.tcl)) job 9acc65a7cf76
- 2026-12-04 06:22 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v1__clb036e152 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compu
- 2026-12-04 06:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-04 06:22 PST: 267 running jobs, PROGRESSING 241, PLATEAU 5, SLOW 16, NO-PROGRESS 5 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-04 06:23 PST ABS-CENSUS [PRECHECK-1119 -> QC-PUB-R6; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002o_1204 (plan geometry, cap 300 um, 130 types, 0 s): HOP 133 rows / 58 types (worst 678 um cbf_q00__cl1b5a6458); UNREG_READ? 38 rows / 38 types. Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002o_1204_12041154/abs_census/ABS-CENSUS.tsv
- 2026-12-04 06:24 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_sc_v1__cl115da35f signed but not counted for 2.3 h: missing gate merged-GDS DRC (retired record sle_sc_v1__cl115da35f: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-04 06:25 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2441733-1796394272 on civil-redfish: rc=1 after 153 s, ended 14:25:24, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen.otrun.log, cmd: --mem 24 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit -- bash /srv/opentallas-scratch2/claude/S81-CO | class=NO-PATTERN cause=GEN_FAIL
- 2026-12-04 06:26 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen
- 2026-12-04 06:28 PST APPLIED [REFLOOR-KV -> PLANNER, REP-KV2, KV-SPREAD-PREP, STRATEGY] KV live: event KV-A5t9-g6v6r3-c2100m-refloor-1204, plan 5974a7f6a577, tree kv_r6_refloor_1204 (744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22): kv3_pv_v8e east pair stack + join -8.64 um (east strip 14.7 -> 23.4 um), landing branches follow ft0_i reset parent; outline/cycles unchanged. Publish gate PASS, strict
- 2026-12-04 06:28 PST DIED [REDESIGN-COL] ot-run otrun-dear-crayfish-2884842 on dear-crayfish: rc=78 after 5 s, ended 06:28:25, log /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/it0/otrun_dl2.log, cmd: --mem 28 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/nnfu/dl2 -- bash /srv/opentallas-scratch2/claude/RED | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-04 06:28 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2492328-1796394459 on civil-redfish: rc=1 after 174 s, ended 14:28:58, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen.otrun.log, cmd: --mem 24 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit -- bash /srv/opentallas-scratch2/claude/S81-CO | class=TOOL-TRACEBACK cause=ValueError: col_h9_r2__t1__c
- 2026-12-04 06:29 PST ADOPT-DIFF [PRECHECK-1119 -> QC-PUB-R6; cc COORD, ADOPT-CENSUS-1800] event qwen_compute_qc_r002o_1204 qwen_compute qwen_compute_qc_r002o_1204: pin eb1e73448bd0 -> main afd33040dde9 (6046 commits): LAG 2940 (carry automatically; tools/die_plan 1350, tools/autopilot 218, rtl/test 151, rtl/dsrom_sys 149, physical/ref_tile 140), BOTH 574 (die owner), CURRENT 1394; ledger 12 rows, 0 missing. Rows /s
- 2026-12-04 06:29 PST EVENT-CENSUS [PRECHECK-1119 -> QC-PUB-R6; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002o_1204: 130 types vs the previous event (0 new), kits prev 1 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002o_1204_12041154/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002n_1203)
- 2026-12-04 06:30 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:30 PST PLACE-PRECHECK [PRECHECK-1119 -> QC-PUB-R6; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002o_1204: 130 types checked, 31 with findings. Advisory, not a gate (kit place guards decided statically).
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

