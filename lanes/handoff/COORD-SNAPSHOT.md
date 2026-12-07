# COORD snapshot 2026-12-07 09:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4069824f8c8d
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 1241 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- KV agent ? last post 2026-12-07 09:13 STATE
- TABLE-AUTO agent ? last post 2026-12-07 09:12 STATE
- CODEX3-KVPC agent ? last post 2026-12-07 09:12 DIED
- AUTOPILOT agent ? last post 2026-12-07 09:12 NEEDS-ACTION
- s81 agent ? last post 2026-12-07 09:11 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 09:11 KIT-WAVE
- CODEX2-LEAF74 agent ? last post 2026-12-07 09:11 STATE
- HOLD-OVERDUE agent ? last post 2026-12-07 09:11 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-07 09:07 STATE
- ATTEND agent ? last post 2026-12-07 09:06 DIED
- REPEAT-STOP agent ? last post 2026-12-07 09:05 NEEDS-ACTION
- ac2watch, agent ? last post 2026-12-07 09:05 WATCH
- SMELL-WATCH agent ? last post 2026-12-07 09:02 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-07 09:00 STATE
- COL-CREDIT agent ? last post 2026-12-07 08:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-07 08:52 STATE
- CODEX-X agent ? last post 2026-12-07 08:47 DIED
- AUTO-CLOSE agent ? last post 2026-12-07 08:43 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-07 08:25 NEEDS-ACTION
- OVERFLOW-STOP agent ? last post 2026-12-07 08:23 WATCH
- PLATEAU-ACT agent ? last post 2026-12-07 08:18 PLATEAU-ACT
- CBC-RULES-1119 agent ? last post 2026-12-07 08:17 HOURLY
- qwen_kvsys agent ? last post 2026-12-07 08:12 KIT-WAVE
- DIE-S1-OTHERS agent ? last post 2026-12-07 08:09 DIED
- CONG-CLASS agent ? last post 2026-12-07 08:01 WATCH
- FLOW-GUARD agent ? last post 2026-12-07 07:56 ALERT
- s81_head agent ? last post 2026-12-07 07:50 KIT-WAVE
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 07:38 NEEDS-LANE
- FLEET-OPS-R agent ? last post 2026-12-07 07:37 ALERT
- HOLDGEN-1115 agent ? last post 2026-12-07 07:29 ALERT
- S81-DISPATCH agent ? last post 2026-12-07 07:22 RESULT
- LEAF-VP agent ? last post 2026-12-07 07:13 DIED
- CODEX3-LEAFREP agent ? last post 2026-12-07 07:12 DIED
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 07:10 DIED
- HEAD-BLOCK agent ? last post 2026-12-07 06:58 DIED
- QC-DRTMASS agent ? last post 2026-12-07 06:32 DIED
- AUTO-CLEAN agent ? last post 2026-12-07 06:30 ALERT
- STACK-TOOLS agent ? last post 2026-12-07 06:27 RESULT
- QC-WIDEN, agent ? last post 2026-12-07 06:18 WATCH
- FLEET-WATCH-1015 agent ? last post 2026-12-07 06:18 NOTICE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 09:15 PST)
count_hourly (row 2026-12-07 09:05): signed any plan 631 | current plan 509 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: running 186 · held by die owner (plan event pending) 73 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +72) · congestion 24 (bk_sel__t2, +23) · other flow error 18 (col_h9_r2__t1__cl774acf45__pv11b6518d, +17) · cancelled (superseded) 15 (col_h10_r0_p1__t1_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 8 (cbn_q01__clab6e67f2, +7) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · running 2 · signed (count pending) 1 (cbx_q10__cl89936551) · 
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 39 (kv3_hg_v1__r889141819, +38) · cancelled (superseded) 22 (kv3_hg, +21) · infra (relaunch queued) 10 (kv3_pc_v1__cl4ea58a5c__r828e1c2a5, +9) · running 6 · stopped (ruling/infra) 4 (kv3_pc__cl5a95b461__r882954158, +
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.KV 2 (cores 2, types 0) · by owner: KIT-WAVE-1 2
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-07 02:09 (7.1h) · owner KIT-WAVE-1
  - core qkd_hr_cdc_ch · SIGNED gen COUNTED @ 2026-12-07 02:09 (7.1h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 405 commits / missing none
- TOOLS-LAG qwen_kvsys 523 commits / missing none
- TOOLS-LAG s81 949 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 804 taps in 5 types, 0 over 1650 sinks; insertion max 405 ps (p50 272, p90 320), skew max 217 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 141 taps in 1 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 6639 taps in 55 types, 43 over 1650 sinks; insertion max 634 ps (p50 454, p90 466), skew max 228 ps; oversized taps: ins max 495 ps, skew max 154 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 09:05 | tolera L75.11/112 units0 free1463G | loved- L125.49/96 units37 free4499G | outgoi L157.45/96 units66 free3404G | renewe L81.29/96 units50 free4486G | civil- L151.44/96 units58 free3624G | mighty L114.30/96 units45 free4268G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    09:15:39 up 44 days,  4:55, 141 users,  load average: 73.39, 77.23, 79.23

## ot-run status
    ot-run status: localhost admits 319 GB (avail 501, reserve 0, fresh 0, peak 276.2) load 73/112 run 20 threads 194/112 root 82% scratch 1453 GB
    epyc7 admits 226 GB (avail 496, reserve 0, fresh 0, peak 255.9) load 154/96 waiters 1:48 GB oldest 0.5 h run 41 threads 382/96 root 55% scratch 4518 GB
    epyc8 admits 158 GB (avail 318, reserve 0, fresh 0, peak 495.7) load 179/96 run 68 threads 562/96 root 68% scratch 3368 GB
    epyc9 admits 139 GB (avail 288, reserve 0, fresh 0, peak 330.9) load 101/96 run 52 threads 396/96 root 45% scratch 4473 GB
    epyc10 admits 190 GB (avail 367, reserve 0, fresh 0, peak 364.1) load 140/96 run 60 threads 460/96 root 67% scratch 3589 GB
    epyc13 admits 484 GB (avail 603, reserve 0, fresh 0, peak 136.3) load 141/96 run 45 threads 280/96 root 37% scratch 4264 GB
    epyc14 admits 622 GB (avail 780, reserve 0, fresh 0, peak 5.1) load 65/96 run 17 threads 170/96 root 6% scratch 6667 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 950 min - /home/ubuntu: 09:13 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 09:12:29 PST AUTOPILOT: SUBMIT d760f22edd8a s81/col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_
    2026-12-07 09:12:32 PST AUTOPILOT: SUBMIT c209caa4626e s81/col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_
    2026-12-07 09:12:36 PST AUTOPILOT: SUBMIT a6863166dc00 s81/col_h9_r0_p5__t1__pv5c8f2166 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p5__t1__p
    2026-12-07 09:12:39 PST AUTOPILOT: SUBMIT ce9399e44d1c s81/col_h9_r0_p5__t1__pvee6f8140 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p5__t1__p
    2026-12-07 09:12:42 PST AUTOPILOT: SUBMIT 6cf538bad889 s81/ot_s81sl_leaf__t67 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t67/attempt_4/
    2026-12-07 09:12:49 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 24: hbm/* 3 [owner (die lane KIT-WAVE-3), 38.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 38.9 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 08:18 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, COORD; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): col_h10_r1__t1 epyc8 oth-ubuntu-2918702-1796632072: DRT flat but low (1 violations, best fell 0.0 % (< 5 %) over the last 28 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT
- 2026-12-07 08:20 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/AUTO-CLOSE/ectlk_slew/s2f: first {"tt_wns_ps": 197.19, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -0.44, "internal_hold_ends": 1, "port_hold_ends_parent": 1050, "passed": false} final {"tt_wns_ps": 197.19, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 1050, "passed": tru
- 2026-12-07 08:21 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_cbn_q00__cl622f65d2: PASS: extracted TT setup -6.70 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -6.7, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 2, "passed": true} | final {"tt_wns_ps": -6.7, "setup_ends_below_gate": 0, "inter
- 2026-12-07 08:22 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): slw_su_l1__clcc9d0155 PREFLIGHT-ADVISORY macro_channels 3 (macro column 0 x[4.332,432.012]: W vertical channel 0.012 um < 10.8); slw_su_l1__clcc9d0155 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,col_v,partial_face,pin_reg_max: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (
- 2026-12-07 08:22 PST KIT-WAVE [s81] -> S81 die owner (COORD): 35 event(s): col_h9_r2__t1__cl774acf45__pvea45273b PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[17.388,680.508]: E vertical channel 5.160 um < 10.8); col_h9_r2__t1__clb8d86cd5__pv8d57997d PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[17.388,680.508]: E vertical channel 5.160 um < 10.8); col_h9_r2__t1__clb8d86cd5__pvf1445dce PREFLIGHT-ADV
- 2026-12-07 08:23 PST WATCH [OVERFLOW-STOP] STOPPED outgoing-giraffe dpkit-ot_s81sl_leaf__t75-1314016 unit=oth-ubuntu-2943954-1796632101 kit=/srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t75-route-outgoing-giraffe-2944506-1796632102/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t75 rule=ITER_OVERFLOW overflow=24045 hot=(43,516)-(86,559)um share=13%; overflow 24045 at iterat
- 2026-12-07 08:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/ot_s81sl_leaf__t74 signed but not counted for 3.4 h: missing gate merged-GDS DRC FAILED (not pending: needs a new build) (FAIL 2026-12-06 record bce44d7419dd: 31 new markers at hard cores {'M4.S.2': 4, 'M5.AUX.3': 2, 'V4.M5.AUX.2': 2, 'SHORT.M4': 4, 'SHORT.M5': 19}); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-07 08:25 PST QC-WATCH [ATTEND]
- 2026-12-07 08:28 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t15 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs c
- 2026-12-07 08:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 kit-class(es): ot_s81sl_leaf__t74 5_1_grt [GRT] epyc10: overflow 22828 at iteration 10 (> 1000 at iteration >= 10); render no-odb-yet | ot_s81sl_leaf__t30 5_2_route [DRT] epyc14: fell < 70 % from iteration 3 to 6: 278 -> 163; render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/i
- 2026-12-07 08:31 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: so_3496449_short_7f5c9e6ec7 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/so_3496449_short_7f5c9e6ec7-place-gp-1207-0830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x:
- 2026-12-07 08:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 checkpoint render(s) started: col-h9-r0-p5--t1--pveda1ecc9-dump PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p5__t1__pveda1ecc9/attempt_3/gen/col_h9_r0_p5__t1__pveda1ecc9/vis_review/place-gp-1207-0830PST | svc_hi_dsdv_svc_rs__t2_att PLACE-GP on
- 2026-12-07 08:31 PST SMELL [SMELL-WATCH -> COORD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: work PLACE-GP: WNS -7129.3 ps, TNS -8705257, 5741 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/so_3496449_short_7f5c9e6ec7-place-gp-1207-0830PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-07 08:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: svc_hi_dsdv_svc_rs__t2_att PLACE-GP: WNS -636952.1 ps, TNS -6182861824, 78054 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-svc_hi_dsdv_svc_rs__t2_att-4065670-place-gp-1207-0830PST. Early trigger: st
- 2026-12-07 08:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 225 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 2, 'NO-DATA': 15, 'YOUNG': 191, 'KEEP': 2, 'EXCLUDED': 1, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGRESS: no new non-iteration log line for 6.5 h] REPORT-ONLY: lane-own kit (C; epyc8 1983679 5_1_grt [NO-PROGRESS: no new non-ite
- 2026-12-07 08:33 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_fw_v3 FAIL INFRA (infra (python exception / plan-schema refusal in the kit tool: tool or source skew) @gen: ModuleNotFoundError: No module named 'numpy') evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_fw_v3/attempt_2
- 2026-12-07 08:33 PST KIT-WAVE [s81] -> S81 die owner (COORD): 46 event(s): col_h9_r0_p4__t1__cl8ef405e8__pv70731479 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_bf_col3_c#18 [786.348, 967.692, 994.596, 1166.412]); col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_
- 2026-12-07 08:35 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/QC-OWNER/cbn_q00__cl622f65d2-stage1-nonport-1206/gen/cbn_q00__cl622f65d2/s2close: first {"tt_wns_ps": -6.7, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 2, "passed": true} final {"tt_wns_ps": -6.7, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0,
- 2026-12-07 08:39 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t26 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (2 causes: place|tcl resize.tcl PLACE-HPWL: global placement left at HPWL N.Ne+N um = N.N x its conve x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fin
- 2026-12-07 08:41 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 08:43 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_slw_st_a_v1__clb036e152: PASS: extracted TT setup -7.31 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -7.31, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 0, "passed": true} | final {"tt_wns_ps": -7.31, "setup_ends_below_gate": 0, 
- 2026-12-07 08:44 PST KIT-WAVE [s81] -> S81 die owner (COORD): 39 event(s): col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_bf_col3_c#18 [786.348, 933.132, 994.596, 1131.852]); col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_
- 2026-12-07 08:44 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v2__clf4365a62 LAUNCHED (kw-qwenco-slwstav2clf4365a62-6-61739)
- 2026-12-07 08:45 PST QC-WATCH [ATTEND]
- 2026-12-07 08:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_c1x_C__t10 4_1_cts [CTS] intel2: CTS stage 2.1 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-dsdv_slice_c1x_C__t10-2127524-4_1_cts-1207-0845PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the
- 2026-12-07 08:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: col_h9_r0_p5__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-col_h9_r0_p5__t1__pvee6f8140-25718-place-gp-1207-0845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-07 08:46 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 236 containers {'NO-PROGRESS': 2, 'YOUNG': 191, 'NO-DATA': 15, 'KEEP': 3, 'EXCLUDED': 1, 'PROGRESS': 24}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGRESS: no new non-iteration log line for 6.8 h] REPORT-ONLY: lane-own kit (C; epyc8 1983679 5_1_grt [NO-PROGRESS: no new non-iteration log line 
- 2026-12-07 08:47 PST DIED [CODEX-X] ot-run oth-ubuntu-2721194-1796490091 on tolerant-swine: rc=1 after 171966 s, ended 08:47:33, log none, cmd: --hosts epyc10 --mem 72 --threads 16 --disk 6 --dir /dev/shm/CODEX-X -- bash /dev/shm/CODEX-X/route.sh | class=NO-LOG cause=rc 1 after 171966 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-07 08:50 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/slw_st_a_v1__clb036e152-route-loved-redfish-2395511-1796548537/work/eco2_20261207_014553_2699960/x1/s2close: first {"tt_wns_ps": -7.31, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 0, "passed": true} final {"tt_wns_ps": -7.31, "setup_ends_below_gate": 0, "internal_hold_w
- 2026-12-07 08:50 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/ot-jobs/dsdv_slice_lepe_nh_mus_LP__t1-route-renewed-glider-3184506-1796630407/work/s2close: gone
- 2026-12-07 08:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 08:52 PST: 246 running jobs, PROGRESSING 225, PLATEAU 0, SLOW 4, NO-PROGRESS 17 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 08:52 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t34 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=FINA; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs change
- 2026-12-07 08:57 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): slw_st_a_v1__clb036e152 FAIL INFRA (infra (python exception / plan-schema refusal in the kit tool: tool or source skew) @gen: ModuleNotFoundError: No module named 'numpy') evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_st_a_v1__clb036e152/att
- 2026-12-07 08:57 PST KIT-WAVE [s81] -> S81 die owner (COORD): 40 event(s): col_h10_r1__t1__cl95b37463__pv69c7e9a6 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pva3a8bfd1 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_c
- 2026-12-07 08:58 PST DIED [COL-CREDIT] ot-run oth-ubuntu-1112057-1796662716 on loved-redfish: rc=10 after 23 s, ended 16:58:52 env=wave+0, log /srv/opentallas-scratch2/claude/COL-CREDIT/spines/h9r2c609/kit/gen__s2r1/ot_s81_spine_h9r2__t1.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/spines/h9r2c609/kit/gen__s2r1/ot_s81_spine_h9r2__t1 --  | class=PREFLIG
- 2026-12-07 08:59 PST STAGE1-ROUTED [KV owner -> COORD, COUNT] kv3_pc_v1__cl23f6a148 (PC family example): router DRC 56, all-layer shorts 0, PG PASS, odb sha256 8d2d531e4461f240; record epyc8 KV-DISPATCH/pc_example/kv3_pc_v1__cl23f6a148/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base/stage1_bf_20261207_135016/signoff.json; export spooled ad82b7f7b0ababcb.json. Releasing the other PC types now; CODEX3 duplicate arms 
- 2026-12-07 09:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): col_h9_r2__t1__clce45cab5__pvf9c773d5 4_1_cts [CTS] epyc7: post-CTS hold -100 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r2__t1__clce45cab5__pvf9c77-4_1_cts-1207-0900PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structura
- 2026-12-07 09:01 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_4035914_pg_11247 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424/vis_review/place-gp-1207-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-07 09:01 PST RENDER [SMELL-WATCH -> CODEX-X, COORD; cc COORD] 1 checkpoint render(s) started: 3978162 GRT on epyc10: epyc10:/dev/shm/CODEX-X/kit/vis_review/grt-1207-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-QUEUE.tsv is a log). Not in 
- 2026-12-07 09:01 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: phscan PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/phscan-3041058-place-gp-1207-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; 
- 2026-12-07 09:02 PST SMELL [SMELL-WATCH -> AUTO-CLOSE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424 PLACE-GP: WNS -4738.7 ps, TNS -9835689, 8326 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424/vis_review/place-gp-
- 2026-12-07 09:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: col_h9_r0_p5__t1__pveda1ecc9 PLACE-GP: WNS -11608.5 ps, TNS -1970816, 2063 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p5__t1__pveda1ecc9/attempt_3/gen/col_h9_r0_p
- 2026-12-07 09:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 214 containers {'NO-PROGRESS': 3, 'YOUNG': 155, 'NO-DATA': 11, 'KEEP': 3, 'EXCLUDED': 1, 'PROGRESS': 41}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t33 3_3_place_gp [NO-PROGRESS: overflow best 0.3002 vs 0.3044 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGR
- 2026-12-07 09:05 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/serdes__t2 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (4 causes: kit_rtl|INPUT-MISSING: an input is on no host; no retry until the inputs change @<id>: INP x2; preflight|kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at  x1; queue|queue row rejected: kit dir missing x1; route|grt-overflow: drc N OT_GR
- 2026-12-07 09:05 PST QC-WATCH [ATTEND]
- 2026-12-07 09:05 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/COL-CREDIT/spines/h9r2c609/kit/gen/ot_s81_spine_h9r2__t1/s2regf: first {"tt_wns_ps": -326.05, "setup_ends_below_gate": 16, "internal_hold_wns_ps": -195.68, "internal_hold_ends": 1611, "port_hold_ends_parent": 1538, "passed": false} final {"tt_wns_ps": -326.05, "setup_ends_below_gate": 16, "internal_hold_wns_ps": -195.68, "internal_hold_end
- 2026-12-07 09:06 PST DIED [ATTEND] ot-run oth-ubuntu-1979267-1796630653 on outgoing-giraffe: rc=2 after 32531 s, ended 17:06:17, log /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/run.log, cmd: --mem 72 --threads 16 --priority die --hosts epyc8 --dir /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9 -- bash /srv/opentallas-scratch2/c | class=CANCEL cause=OT-RUN-EVIDENCE ./run.log: ot-heavy: EARLYOOM on outgoing-gi
- 2026-12-07 09:06 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-3021091-1796615559 on outgoing-giraffe: rc=143 after 48900 s, ended 17:06:52 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8/stage1_placement_resume.receipt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8/registered_corridors_hsl/kit --threads 16 - | class=CAN
- 2026-12-07 09:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 09:07 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-3217343-1796615738 on outgoing-giraffe: rc=143 after 47511 s, ended 17:07:16 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc_resume8/stage1_placement_resume.receipt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc_resume8/registered_corridors_exact_pcc/kit -- | cla
- 2026-12-07 09:09 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-1399734-1796614960 on renewed-glider: rc=143 after 49665 s, ended 17:09:48, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear_resume9/stage_resume.receipt, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear_resume9 --threads 16 --mem 140 --disk 70 --  | class=CANCEL cause=make: *
- 2026-12-07 09:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 FAIL INFRA (infra (python exception / plan-schema refusal in the kit tool: tool or source skew) @gen: ModuleNotFoundError: No module named 'numpy') evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sle_hc0
- 2026-12-07 09:11 PST KIT-WAVE [s81] -> S81 die owner (COORD): 31 event(s): col_h10_r1__t1__cl95b37463__pv0713a75a PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pv1a6ec9c2 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_c
- 2026-12-07 09:11 PST ALERT [HOLD-OVERDUE -> CODEX-AN, KV-PUB, QC-PUB, SVC2, COORD] holds past their ETA: qwen_compute/cbx_q10__cl94a12200_h [owner CODEX-AN]; qwen_compute/coll_ft__cl78c7b300 [owner QC-PUB]; qwen_compute/coll_ftc [owner QC-PUB]; qwen_compute/coll_ftn [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner QC-PUB]; qwen_compute/sle_f
- 2026-12-07 09:11 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 09:12 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-1088594-1796607489 on civil-redfish: rc=143 after 56060 s, ended 17:12:22, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_native_resume10/stage_resume.receipt, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_native_resume10 --threads 16 --mem 140 --disk 70 -- ba | class=CANCEL cause=make: *** [
- 2026-12-07 09:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 557 unsigned rows, 135 changed since 2026-12-07 08:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 09:12 PST NEEDS-ACTION [AUTOPILOT -> QC-PUB, COORD] HELD rows: SKIP-HELD qwen_compute/sle_st_b_v1__pv0e7b1dcc 1 row(s) 38.9 h OVERDUE; SKIP-HELD qwen_compute/slw_st_b_v1__cl6357f1cc__pvffd43fdc 1 row(s) 38.9 h OVERDUE; SKIP-HELD qwen_compute/slw_st_b_v2__pvc2ec5bfb 1 row(s) 38.9 h OVERDUE -- set owner= and eta= on the hold, or release it
- 2026-12-07 09:13 PST STATE [KV owner]. PC family released: patrol off, 5 CODEX3 arm scopes + second cl23f6a148 build stopped (databases kept); 19 PC wave holds removed (kit_wave.json 55409d9c5a), 16 launchable, 4 killed routes (exit 137) retried; 4 private PC builds continue. hgi representative record rerunning with the fast PG checker (rt 6620dacfe366), old checker stopped.

