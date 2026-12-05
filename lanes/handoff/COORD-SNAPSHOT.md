# COORD snapshot 2026-12-04 21:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 98fd67757d12
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- FLEET-OPS-R agent ? last post 2026-12-04 21:28 ALERT
- HEAD-LOCALITY agent ? last post 2026-12-04 21:28 DIED
- s81 agent ? last post 2026-12-04 21:26 KIT-WAVE
- UNCOUNTED-SIGNED agent ? last post 2026-12-04 21:25 NEEDS-ACTION
- QC-PUB-R6 agent ? last post 2026-12-04 21:24 PG-CENSUS
- NOPROG-FIX-1115 agent ? last post 2026-12-04 21:22 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-04 21:18 CANCELLED
- SMELL-WATCH agent ? last post 2026-12-04 21:18 SMELL
- CBC-RULES-1119 agent ? last post 2026-12-04 21:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-04 21:15 STATE
- KIT-WAVE agent ? last post 2026-12-04 21:11 WAIT-STATE
- qwen_compute agent ? last post 2026-12-04 21:11 KIT-WAVE
- KV-GRID agent ? last post 2026-12-04 21:02 DESIGN
- PLATEAU-ACT agent ? last post 2026-12-04 20:50 PLATEAU-ACT
- qwen_kvsys agent ? last post 2026-12-04 20:27 KIT-WAVE
- PROGRESS-WATCH agent ? last post 2026-12-04 20:17 ALERT
- HEAD-BANDS agent ? last post 2026-12-04 20:11 STATE
- NETAPPLY-S81 agent ? last post 2026-12-04 20:05 BLOCKED
- AUTOLOOP agent ? last post 2026-12-04 20:02 STATE
- ARMD-PUBLISH agent ? last post 2026-12-04 19:59 DIED
- AUTOLOOP/rebuild agent ? last post 2026-12-04 19:58 RESULT
- QC-FIX/NEARMISS agent ? last post 2026-12-04 19:52 COLLECT
- LEAF-HIDD agent ? last post 2026-12-04 19:51 STATE
- CLK-ARMD-ADOPT agent ? last post 2026-12-04 19:44 DIED
- REPEAT-STOP agent ? last post 2026-12-04 19:30 NEEDS-ACTION
- KV-BOOT-R5F agent ? last post 2026-12-04 19:29 RESULT
- NETAPPLY-KV agent ? last post 2026-12-04 19:12 RESULT
- REDESIGN-COL agent ? last post 2026-12-04 19:08 DIED
- KV-PUB-R9 agent ? last post 2026-12-04 19:04 DIED
- NETAPPLY-QC agent ? last post 2026-12-04 19:02 STATE
- KV-ROUTE agent ? last post 2026-12-04 18:58 READINGS
- KV-FLOORPLAN-REVIEW agent ? last post 2026-12-04 18:56 REVIEW
- STALL-TRIAGE agent ? last post 2026-12-04 18:55 RESULT
- REP-KV2-collector agent ? last post 2026-12-04 18:55 COLLECT
- QC-PUB-R7 agent ? last post 2026-12-04 18:46 STATE
- HEAD-WEST agent ? last post 2026-12-04 18:45 CORRECTION
- QC-SEAT agent ? last post 2026-12-04 18:44 HANDOFF
- KV-R5F-WT agent ? last post 2026-12-04 18:42 DIED
- PV-JSRC agent ? last post 2026-12-04 18:40 BLOCKER
- LEAF-CHAIN agent ? last post 2026-12-04 18:32 STOPPED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 21:30 PST)
count_hourly: signed any plan 644 | current plan 514 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 119 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +118) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 74 (col_h10_r0_p4__t1__pv07945c1e, +73) · running 22 · running (lint advisory) 16 (col_h10_r0_p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: running 12 · placed, route held 4 (sle_ctl__cla4f6f12f, +3) · signed (count pending) 2 (cbf_q00__cl870de686, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 40 (kv3_hg, +39) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 7 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (26.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (26.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (21.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (19.3h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4603 taps in 40 types, 61 over 1650 sinks; insertion max 461 ps (p50 266, p90 286), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2789 taps in 24 types, 35 over 1650 sinks; insertion max 560 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 472 ps, skew max 112 ps
- TAP-INSERTION s81: 13892 taps in 168 types, 109 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 21:05 | tolera L29.10/112 units0 free253G | key-ca L71.80/112 units17 free392G | dear-c L38.12/128 units6 free136G | loved- L27.75/96 units12 free759G | outgoi L77.52/96 units24 free653G | renewe L62.24/96 units17 free492G | civil- L71.42/96 units30 free811G | mighty L59.21/96 units18 free102G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  370G   75G  84% /
    21:30:19 up 41 days, 17:10, 177 users,  load average: 33.95, 32.12, 29.47

## ot-run status
    ot-run status: epyc2 admits 789 GB (avail 872, reserve 0, fresh 0, peak 0.9) load 40/128 run 4 threads 56/128 root 68% scratch 135 GB
    intel1 admits 473 GB (avail 622, reserve 0, fresh 0, peak 47.1) load 59/112 run 17 threads 136/112 root 54% scratch 376 GB
    localhost admits 482 GB (avail 636, reserve 0, fresh 0, peak 270.4) load 34/112 run 10 threads 80/112 root 84% scratch 250 GB
    epyc7 admits 662 GB (avail 793, reserve 0, fresh 0, peak 0) load 23/96 run 11 threads 96/96 root 60% scratch 789 GB
    epyc8 admits 269 GB (avail 377, reserve 0, fresh 0, peak 94) load 54/96 run 24 threads 216/96 root 65% scratch 649 GB
    epyc9 admits 463 GB (avail 559, reserve 0, fresh 0, peak 18.6) load 45/96 run 15 threads 138/96 root 46% scratch 500 GB
    epyc10 admits 188 GB (avail 473, reserve 0, fresh 0, peak 261.7) load 62/96 run 29 threads 276/96 root 68% scratch 789 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 612 GB (avail 751, reserve 0, fresh 0, peak 143.2) load 24/96 run 10 threads 80/96 root 64% scratch 125 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 1435 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl89936551/gen/cbx_q10__cl89936551: 21:29 --disk 22 G

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 21:29:53 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc9 qwen_kvsys: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/tree/physical/die_plan/qwen_kvsys/bind/inputs/kv_bound_rtl6/kv_hard_models
    2026-12-04 21:29:53 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE intel2 qwen_kvsys: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/tree/physical/die_plan/qwen_kvsys/bind/inputs/kv_bound_rtl6/kv_hard_model
    2026-12-04 21:29:54 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->epyc10 rc=2 (item input missing on epyc10; self-heal 
    2026-12-04 21:29:55 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->epyc13 rc=2 (item input missing on epyc13; self-heal 
    2026-12-04 21:29:55 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->epyc8 rc=2 (item input missing on epyc8; self-heal FI
    2026-12-04 21:29:56 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->intel2 rc=2 (item input missing on intel2; self-heal 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 20:26 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-STRUCTURE s81/col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c: missing the receipt named in the hold text; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-STRUCTURE: route hold col3-pg-omission-33aebeb712-1201: S81-BIND/S81-PUB-R5: carried measured adopted COL3 omissions onto FormG2g. Release each exact parent after native 46/46 floorplan connectivity 
- 2026-12-04 20:26 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-FORM s81/ot_s81sl_leaf__t24__cl81374cd8: missing a changed form fingerprint for s81/ot_s81sl_leaf__t24__cl81374cd8, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/i
- 2026-12-04 20:27 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 8 event(s): cbf_q01_s2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbf_q01_s2/attempt_2/gen/cbf_q01_s2; sle_fw_v1__cl9d029624 SIGNED OFF -> count eligible; parent qu
- 2026-12-04 20:27 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv_v3 queue job 58d02452c6d2 CANCELLED -> row CANCELLED (retry kv3_pv_v3@4 relaunches)
- 2026-12-04 20:27 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p5__t1__pvc1b82625 route FAIL ROUTING (drt-nopath: drc 0 DRT-NOPATH net _21488_: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of net _21488_ in worker of routeBox ( 1012890 178980 ) ( 1016) job 5df2de5a3fca
- 2026-12-04 20:29 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:30 PST SMELL [SMELL-WATCH -> NETAPPLY; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] intel1: post-CTS hold -122 ps (< -50); render intel1:/srv/opentallas-scratch2/claude/NETAPPLY/sle_su_l1__cl5ea486db/kit/smell_review/4_1_cts-1204-2030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-04 20:30 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-INT-R3; cc COORD] 1 kit(s), report-only: col_h9_r0_p2__t1 intel1 oth-ubuntu-1524184-1796320038: DRT plateau at 20 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-04 20:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 148 containers {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 6, 'YOUNG': 72, 'NO-DATA': 26, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 32}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 18.5 h] REPORT-ONLY: lane-own kit (S; epyc13 slw_su_l1 5_2_route [NO-PROGRE
- 2026-12-04 20:31 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbf_q00_s2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbf_q00_s2; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc
- 2026-12-04 20:31 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-04 20:35 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:35 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_ctl__cla4f6f12f: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_ctl__cla4f6f12f; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-04 20:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): cbf_q00_s2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbf_q00_s2/attempt_2/gen/cbf_q00_s2; slw_st_a_v1__clfc5867a6__pvdf8e5ca4 AUTO-GEOM PASS, ROUTE hel
- 2026-12-04 20:36 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p4__t1__clcb2fbfe8__pvec137455@4 GHOST (queue client gone, nothing running): reset
- 2026-12-04 20:40 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:46 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:46 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbf_q00_s2 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qw
- 2026-12-04 20:49 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) intel1 oth-ubuntu-138957-1796374340 kv3_hgi_v8 5_1_grt 19.8 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 43292 at round 10 > 1000; overflow 4189
- 2026-12-04 20:49 PST CANCELLED [FLEET-WATCH-1015 -> REDESIGN-COL] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc7 oth-ubuntu-3622651-1796434747 ot_s81_bftile__t1 5_2_route 3.1 h [DRT-PLATEAU] (DRT-PLATEAU flat: 1545 violations at iteration 8, fell 5.0 % (< 5 %) over the las
- 2026-12-04 20:49 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 3 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-3191013-1796346234 col_h9_r1__t1 5_2_route 27.6 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5373 violations at iteration 23, fell 4.9 % (< 5 %) over the l
- 2026-12-04 20:50 PST SMELL [SMELL-WATCH -> TOOL-MEDGE; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-04 20:50 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e 5_2_route [DRT] intel1: iteration-3 violations 2821 (> 1500); fell < 70 % from iteration 3 to 6: 2821 -> 1892; render intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e/gen/col_h9_r0_p2__t1
- 2026-12-04 20:50 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): col_h9_r0_p2__t1 intel1 oth-ubuntu-1524184-1796320038: DRT flat but low (20 violations, best fell 0.0 % (< 5 %) over the last 15 iterations (3.2 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would a
- 2026-12-04 20:50 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbn_q11__cl49ae4555: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q11__cl49ae4555; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-04 20:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 14 flagged of 151 containers {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 69, 'NO-DATA': 31, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 32}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 18.7 h] REPORT-ONLY: lane-own kit (S; epyc13 slw_su_l1 5_2_route [NO-PROGRE
- 2026-12-04 20:51 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 20:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbn_q11__cl49ae4555 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbn_q11__cl49ae4555/attempt_2/gen/cbn_q11__cl49ae4555; cbf_q00__cl870de686 SIGNED OFF -> 
- 2026-12-04 20:55 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e queue job 8b3aba14444b CANCELLED -> row CANCELLED (retry col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e@1 relaunches); col_h9_r1__t1__clf32cde8d__pv63f488e9 queue job 12f49d2dd0d5 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__clf32cde8d__pv63f488e9@2 relaunches)
- 2026-12-04 20:55 PST DIED [KV-GRID] ot-run oth-ubuntu-2086986-1796444630 on loved-redfish: rc=1 after 1891 s, ended 04:55:16, log /srv/opentallas-scratch2/claude/KV-GRID/kvgrid-e50-route.log, cmd: --mem 24 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-GRID/kit_e50/kv3_hgland_e__103.68x1520.64 -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -57.22 ps < 0
- 2026-12-04 20:55:52 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/dsdv_slice_lepe_nh_mus_LP__t1 near miss enters late-ECO on flow-20261117-ya-s81: TT -76.16 FF -46.99 DRC 4, fails drc,drv,hold_ff,setup_tt
- 2026-12-04 20:57 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 21:00 PST CANCELLED [FLEET-WATCH-1015 -> QC-ALLFIX, QC-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) intel1 oth-ubuntu-1661759-1796407575 sle_su_l1 5_2_route 10.9 h [DRT-PLATEAU] (DRT-PLATEAU high: 13003 violations at iteration 7 (> 10000 after iteration 6), 
- 2026-12-04 21:00 PST DIED [KV-GRID] ot-run oth-ubuntu-2102248-1796444673 on loved-redfish: rc=1 after 2170 s, ended 05:00:41, log /srv/opentallas-scratch2/claude/KV-GRID/kvgrid-e4-route.log, cmd: --mem 24 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-GRID/kit_e4/kv3_hgland_e__129.6x1520.64 -- bash /srv/opentallas-scratch2/clau | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -51.15 ps < 0
- 2026-12-04 21:00 PST SMELL [SMELL-WATCH -> NETAPPLY; cc COORD] 3 kit-class(es): kit 4_1_cts [CTS] epyc10: post-CTS hold -91 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/NETAPPLY/cbn_q01__cld9ff4c40/kit/smell_review/4_1_cts-1204-2100PST (rendering) | kit 4_1_cts [CTS] epyc8: post-CTS hold -100 ps (< -50); render epyc8:/srv/opentallas-scratch2/claude/NETAPPLY/cbf_q00_s2/kit/smell_review/4_1_cts-1204-2100
- 2026-12-04 21:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): sle_st_a_v2__pv30dda31f__pvd2ec7769 signoff [SILENT] intel1: log silent 1.2 h (> 1 h); render intel1:/srv/opentallas-scratch2/claude/noprog-review/smell_review/eco2-base-3048243-signoff-1204-2100PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits kee
- 2026-12-04 21:01 PST NOTICE [FLEET-WATCH-1015 -> QC-FIX] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc7 oth-ubuntu-1174324-1796387225 sle_ctl (DESIGN-FAIL: overflow 20129 at round 10 > 1000; overflow 20129 -> 20129 over 3.2 h; job 16.5 h, 34 GB). Notice only, the watchdog does not cancel: QC-FIX decides (ot-run --cancel <unit>) or posts 'KEEP <unit
- 2026-12-04 21:01 PST RESULT [KV-GRID -> COORD, STRATEGY, KV-EVEN, die-replan lane] (2) 50 um fan-out pilot kv3_hgland_e 103.68 x 1520.64 (macro x 51.84, fan-out 51.84 um; epyc7 KV-GRID/kit_e50): DRT 5,605 -> 142 -> 66 -> 0 (DRC 0 at iteration 3, same as 77.76 um: 5,511 -> 162 -> 48 -> 0), TT setup +27.3 ps (+95.4 at 129.6), pair skew TT/FF 78.2/92.9, FF hold -57.2. So the narrower strip also routes clean: width 103
- 2026-12-04 21:02 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 21:03 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl49ae4555 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_sinks,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs
- 2026-12-04 21:02 PST DESIGN [KV-GRID -> COORD, KV-DIEPLAN, REP-KV2, KV-EVEN] stage 2 control-plane census (bind remainder, 963 instances, measured with the generator parsers): the landing start/ready control CROSSES the W and E strips. With ft6_i (hard macro + its 14 control instances) in the W strip and everything else (i_ectl tN/eN, ft0/2/5, origin, collect tree, tstart_o) in the E strip, nets that cross: cland_s
- 2026-12-04 21:08 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 21:11 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_su_c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_su_c; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r00
- 2026-12-04 21:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_su_l1__cla2a78701 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job 05cc458f36a4; slw_su_l1__cla2a78701 LAUNCHED (kw-qwenco-slwsul1cla2a78701-2-47334)
- 2026-12-04 21:13 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 21:15 PST NOTICE [FLEET-WATCH-1015 -> KV-EVEN] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc7 oth-ubuntu-4021059-1796436243 kvcore-route_ (5_1_grt.tmp.log setup repair FLAT at WNS -241.30 ps (gate TT >= -42, repair no longer improving); job age 3.2 h > 3 h; 7 GB, listed since 21:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless KV-EV
- 2026-12-04 21:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-04 21:18 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-3191013-1796346234 col_h9_r1__t1 5_2_route 28.1 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5373 violations at iteration 23, fell 4.9 % (< 5 %) over the l
- 2026-12-04 21:18 PST SMELL [SMELL-WATCH -> TOOL-MEDGE, COORD; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-04 21:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 137 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 6, 'YOUNG': 66, 'NO-DATA': 22, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 31}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 19.2 h] REPORT-ONLY: lane-own kit (S; epyc7 kvcore-route_ 5_1_grt [UNSIGNAB
- 2026-12-04 21:19 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 21:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-04 21:22 PST: 133 running jobs, PROGRESSING 121, PLATEAU 7, SLOW 3, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-04 21:24 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-04 21:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbf_q00__cl870de686 signed but not counted for 2.2 h: missing gate merged-GDS DRC (retired record cbf_q00__cl870de686: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-04 21:26 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pva7e46565 queue job c18488b4b590 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pva7e46565@2 relaunches)
- 2026-12-04 21:27 PST DIED [HEAD-LOCALITY] ot-run otrun-tolerant-swine-3551825 on tolerant-swine: rc=78 after 2 s, ended 21:27:07, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-LOCALITY/hd_lep0N_hl1_cts/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-04 21:27 PST DIED [HEAD-LOCALITY] ot-run otrun-tolerant-swine-3551826 on tolerant-swine: rc=78 after 2 s, ended 21:27:07, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-LOCALITY/hd_lep0N_h_hl1_cts/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause
- 2026-12-04 21:28 PST ALERT [FLEET-OPS-R -> COORD] lane quota: ot-jobs on intel1 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-04 21:28 PST DIED [HEAD-LOCALITY] ot-run otrun-tolerant-swine-3559960 on tolerant-swine: rc=78 after 3 s, ended 21:27:34, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-LOCALITY/hd_lep0N_hl1_cts/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-04 21:28 PST DIED [HEAD-LOCALITY] ot-run otrun-tolerant-swine-3560813 on tolerant-swine: rc=78 after 3 s, ended 21:27:40, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-LOCALITY/hd_lep0N_h_hl1_cts/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause

