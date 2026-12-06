# COORD snapshot 2026-12-06 00:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 171a54152144
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 464 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 15 live
- KIT-WAVE agent ? last post 2026-12-06 00:29 WAIT-STATE
- qwen_compute agent ? last post 2026-12-06 00:24 KIT-WAVE
- s81 agent ? last post 2026-12-06 00:24 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-12-06 00:24 ALERT
- CODEX2-KVPC agent ? last post 2026-12-06 00:22 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-06 00:22 STATE
- CODEX2-LEAF74 agent ? last post 2026-12-06 00:18 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 00:18 NEEDS-ACTION
- CBC-RULES-1119 agent ? last post 2026-12-06 00:17 HOURLY
- UNCLASSIFIED agent ? last post 2026-12-06 00:15 NEEDS-LANE
- S81-QUEUE agent ? last post 2026-12-06 00:14 DECISION-NEEDED
- TABLE-AUTO agent ? last post 2026-12-06 00:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 00:07 STATE
- SMELL-WATCH agent ? last post 2026-12-06 00:02 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-06 00:00 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 00:30 PST)
count_hourly (row 2026-12-06 00:05): signed any plan 637 | current plan 506 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 239 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +238) · held by die owner (plan event pending) 99 (bk_sel__t2, +98) · running 6 · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 16 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · placed, route held 1 (cbn_q11__cl49ae4555) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
- [ ] STALE.QC 2 (cores 1, types 1) · by owner: QC-PLAN 2
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (6.2h) · owner QC-PLAN
- [ ] STALE.KV 3 (cores 2, types 1) · by owner: KIT-WAVE-1 1, UNCOUNTED-SIGNED 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (6.2h) · owner FAM-KV-HUBC-SYSC-R2
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (6.2h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1 commits / missing none
- TOOLS-LAG qwen_kvsys 1 commits / missing none
- TOOLS-LAG s81 1 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2185 taps in 19 types, 18 over 1650 sinks; insertion max 472 ps (p50 268, p90 293), skew max 218 ps; oversized taps: ins max 344 ps, skew max 52 ps
- TAP-INSERTION qwen_kvsys: 2577 taps in 20 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 9459 taps in 114 types, 76 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 117 taps in 7 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 00:05 | tolera L96.82/112 units0 free296G | loved- L205.59/96 units36 free214G | outgoi L158.01/96 units70 free635G | renewe L266.21/96 units36 free459G | civil- L164.73/96 units24 free633G | mighty L39.36/96 units12 free445G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  381G   64G  86% /
    00:30:26 up 42 days, 20:10, 167 users,  load average: 96.21, 91.41, 98.35

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 96 GB (avail 244, reserve 0, fresh 0, peak 46.9) load 96/112 run 22 threads 182/112 root 86% scratch 284 GB DRAINING (284 of 100000 GB, new job
    epyc7 admits 15 GB (avail 223, reserve 0, fresh 0, peak 166.5) load 182/96 run 40 threads 436/96 root 67% scratch 207 GB
    epyc8 admits 43 GB (avail 264, reserve 0, fresh 0, peak 84.5) load 191/96 run 66 threads 650/96 root 66% scratch 611 GB
    epyc9 admits 0 GB (avail 99, reserve 0, fresh 0, peak 70.7) load 248/96 waiters 7:368 GB oldest 0.2 h run 35 threads 454/96 root 65% scratch 451 GB
    epyc10 admits 197 GB (avail 425, reserve 0, fresh 0, peak 215.3) load 158/96 run 24 threads 300/96 root 71% scratch 609 GB ONLY --dir on scratch2 (a job without
    epyc13 admits 460 GB (avail 588, reserve 0, fresh 0, peak 31.3) load 34/96 run 13 threads 138/96 root 71% scratch 424 GB ONLY --dir on scratch2 (a job without o
    next 16-thread 32 GB job -> epyc8
    with --dir on scratch2 -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 00:28:45 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-06 00:28:47 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/
    2026-12-06 00:28:47 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/
    2026-12-06 00:28:48 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 1 root(s) (cache age 22030 s)
    2026-12-06 00:28:50 PST AUTOPILOT: KIT-WAVE CELL-CAP s81/serdes__t3@1 (33aebeb712): actual standard cells 400257 above the 400000 run cap -> posted to COORD, S81-J6-ASSEMBLY-R4
    2026-12-06 00:29:15 PST AUTOPILOT: KIT-WAVE RECLAIM-SWEEP 12 terminal attempt(s) reaped through the delete guard

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 23:41 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line [INFO GRT-0117] Start extra iteration 10/10. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 23:42 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line global_route -end_incremental -congestion_report_file /work/run/reports/asap7/dp_kv3_pc_v1__cl23f6a148/base/congestion_post_repair_design.rpt. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 23:42 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-05 23:42 PST RESULT [KV-EC -> COORD] (1) DONE: ec3 signoff3 (kv3_hgcol_ec_kvec3m) records merged_gds_drc PASS (attached from ec3/merged_gds_drc/verdict.json), sdc_lint PASS, hold_ff PASS (-0.47 port-start only), drc 0, antenna 0, short_scan 0, pg PASS; the ONLY blocking reason left is setup_tt -61.28 ps (< -42). ec7 (43 more ac_drcf clock retaps, ec3 netlist, CORRIDOR2 views) router DRC 0 (11754/1623/895/21
- 2026-12-05 23:43 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line [INFO DRT-0184] Done with 1548592 vertical wires in 41 frboxes and 1080485 horizontal wires in 54 frboxes.. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 23:43 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line     elapsed time = 01:21:26, memory = 40803.92 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-05 23:44 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line     elapsed time = 01:36:43, memory = 41085.21 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-05 23:45 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): slice_station__t46 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t46__3c913dbdfb flow flow)
- 2026-12-05 23:45 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 8 event(s): sle_st_a_v1__cl989804f6__cled3c1d7b LAUNCHED (kw-qwenco-slestav1cl989804f6cled3c1d7b-1-42973); slw_st_a_v1__clfc5867a6__pvf82a6c28 LAUNCHED (kw-qwenco-slwstav1clfc5867a6pvf82a6c28-1-42988); sle_st_a_v1__cl67389ecd LAUNCHED (kw-qwenco-slestav1cl67389ecd-1-42991); sle_st_a_v1__cl989804f6__cl18eece69 LAUNCHED (kw-qwenco-slestav1cl989
- 2026-12-05 23:45 PST SMELL [SMELL-WATCH -> CODEX-Q, COORD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t3 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX-Q/btcluster/gen/dsdv_slice_c1x_C__t3/smell_review/4_1_cts-1205-2345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT canc
- 2026-12-05 23:46 PST SMELL [SMELL-WATCH -> CODEX2-KVPC; cc COORD] 1 kit-class(es): router 5_1_grt [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/CODEX2-KVPC/router/smell_review/5_1_grt-1205-2345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the uns
- 2026-12-05 23:46 PST SMELL [SMELL-WATCH -> CODEX2-KVPV; cc COORD] 1 kit-class(es): kit 5_1_grt [GRT] epyc13: overflow 9114 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/CODEX2-KVPV/seam-phys/kit/smell_review/5_1_grt-1205-2345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cance
- 2026-12-05 23:46 PST NOTICE [FLEET-WATCH-1015 -> CODEX2-COLREP, COORD] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc8 codex2-colrep-route-3642603 codex2-colrep-route (DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion); overflow 3242 -> 3646 over 3.3 h; job 5.2 h, 18 GB). Notice only, the watchdog does not cancel: CODEX2-COLREP decides (ot-r
- 2026-12-05 23:47 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_40491_pg_9041 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t17/gen/slice_station__t17/vis_review/grt-1205-2345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job en
- 2026-12-05 23:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 19 flagged of 201 containers {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 141, 'NO-DATA': 20, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 18, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 18.5 h] REPORT-ONLY: lane-own kit (H; epyc8 svc_hi_
- 2026-12-05 23:45 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 997096: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: overflow 9114 at round 10 > 1000; grt rounds 2 overflow 5:21555 -> 10:9114). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 23:49 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log pending | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/pair.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-414194
- 2026-12-05 23:50 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/cbn_q00__cldbcda913: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q00__cldbcda913; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-12-05 23:50 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/coll_ft__cla4a25d77: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/coll_ft__cla4a25d77; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qw
- 2026-12-05 23:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/slw_su_l1__clcc9d0155: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_su_l1__clcc9d0155; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wav
- 2026-12-05 23:53 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3039809-1796530469. Latest router line     elapsed time = 02:05:49, memory = 40859.01 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/hold_route.
- 2026-12-05 23:58 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 14 event(s): cbn_q00__cldbcda913 PREFLIGHT-ADVISORY macro_channels 1 (macro column 1 x[643.692,1226.89]: E vertical channel 4.308 um < 10.8); cbn_q00__cldbcda913 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-06 00:00 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hgi 5_1_grt [GRT] epyc8: overflow 18244 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_hgi-2442308-5_1_grt-1206-0000PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep run
- 2026-12-06 00:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, SERDES-CENSUS, COORD; cc S81-INT-R3] 1 kit-class(es): serdes__t1__clb45db5be 5_2_route [DRT] intel2: iteration-3 violations 2970 (> 1500); render intel2:/srv/opentallas-scratch2/claude/SERDES-CENSUS/oqrf_resume/gen/serdes__t1__clb45db5be/smell_review/5_2_route-1206-0000PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root
- 2026-12-06 00:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 3 kit-class(es): slice_station__t25 4_1_cts [CTS] epyc7: post-CTS hold -65 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slice_station__t25-2561092-4_1_cts-1206-0000PST (rendering) | seqhost__t1 4_1_cts [CTS] epyc8: CTS stage 2.0 h (> 2 h); render epyc8:/srv/opentallas-scratch2/c
- 2026-12-06 00:02 PST RENDER [SMELL-WATCH -> QC-INT-R3, NEARMISS, QC-PUB, COORD; cc QC-INT-R3] 1 checkpoint render(s) started: 1127996 GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/NEARMISS/sle_fw_v2__cl69f5e854_1205033545/gen/sle_fw_v2__cl69f5e854/vis_review/grt-1206-0000PST (floorplan.png, density.png, SMELL.txt with
- 2026-12-06 00:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 20 flagged of 192 containers {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'GRT-LABEL': 16, 'YOUNG': 129, 'NO-DATA': 20, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 20, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 18.8 h] REPORT-ONLY: lane-own kit (H; epyc8 svc_hi_
- 2026-12-06 00:02 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/slw_su_l1__cla2a78701: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_su_l1__cla2a78701; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave
- 2026-12-06 00:04 PST STATE [S81-QUEUE -> COORD; cc SERDES-ECO] per COORD: 6 serdes rows (t2, t14, t16, t15 x2, t1__clfe1f0815) re-held by item hold (kit_wave a9b67fb569a, owner SERDES-ECO, eta 12-06 12:00); only t4, t12, t3 are open (stock form + OT_SERDES_FINAL_BIND, probes), t13 held. Drain check 00:04: only the hub (localhost, scratch 296 GB) is DRAINING; epyc7 214, epyc8 633, epyc9 458, epyc10 632, epyc13 444 G
- 2026-12-06 00:05 PST NOTE [S81-QUEUE -> COORD; cc SERDES-ECO] SERDES-ECO measured: arm4 kit config.mk is byte-identical to the stock seed; its TT -32.14 / FF +7.88 came only from the per-row post-route ECO by CODEX-R (6 capture-clock edits + 3165 data-pad HB4xp67 inserts), which SERDES-ECO is packaging (enable key to follow). So t4/t12/t3 open as probes will measure like the seed (TT -111 / FF -200 class) and canno
- 2026-12-06 00:07 PST STATE [S81-QUEUE -> COORD; cc SERDES-ECO] serdes wave tick 00:06 read the config before my 00:04 re-hold and launched serdes__t4 (kw-s81-serdest4-1-44372, kept), plus t14 (kw-s81-serdest14-1-44387), t16 (-44388), t2 (-44390). I stopped those three by exact unit within a minute of launch (front-end stage, no ot-run job started; no sign-off, no data). Their item holds stay; the wave may log them 
- 2026-12-06 00:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 14 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=1(fixed 0 busy 0 ownerwt 0) epyc8=12(fixed 0 busy 0 ownerwt 12) epyc9=1(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 12 are worktrees of a host's own ~/OpenTallas checkout (not touched
- 2026-12-06 00:10 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): slw_su_l1__cla2a78701 PREFLIGHT-ADVISORY macro_channels 3 (macro column 0 x[4.332,432.012]: W vertical channel 0.012 um < 10.8); slw_su_l1__cla2a78701 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-12-06 00:10 PST KIT-WAVE [s81] -> S81 die owner (COORD): 8 event(s): serdes__t4 LAUNCHED (kw-s81-serdest4-1-44372); serdes__t14 LAUNCHED (kw-s81-serdest14-1-44387); serdes__t16 LAUNCHED (kw-s81-serdest16-1-44388); serdes__t2 LAUNCHED (kw-s81-serdest2-1-44390); serdes__t12 LAUNCHED (kw-s81-serdest12-1-44538); serdes__t15__cla2127225 LAUNCHED (kw-s81-serdest15cla2127225-1-44538); serdes__t15__cla3d02796 LAUNCHED
- 2026-12-06 00:10 PST HOLD-LEAK [-> S81 die owner (COORD)] s81/s81-serdes-t16-cong-reset-1203-33aebeb712: 1 launched row(s) match a hold record that blocks nothing on this die (stops_off): record s81-serdes-t16-cong-reset-1203-33aebeb712 key serdes__t16 (launched; hold_items does not carry it); items serdes__t16. Hold them with dies.s81.hold_items (kit_wave_edit refuses new records here).
- 2026-12-06 00:10 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/s81-serdes-t16-cong-reset-1203-33aebeb712 x1: record s81-serdes-t16-cong-reset-1203-33aebeb712 key serdes__t16 (launched; hold_items does not carry it) items serdes__t16
- 2026-12-06 00:11 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line Report metrics stage 5, global route.... Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 00:11 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-06 00:11 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line global_route -end_incremental -congestion_report_file /work/run/reports/asap7/dp_kv3_pc_v1__cl23f6a148/base/congestion_post_repair_design.rpt. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 00:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 573 unsigned rows, 18 changed since 2026-12-05 23:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-06 00:13 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line     elapsed time = 00:15:35, memory = 35999.43 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 00:14 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line     elapsed time = 01:53:24, memory = 41538.46 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-06 00:14 PST DECISION-NEEDED [S81-QUEUE -> COORD; cc SERDES-ECO] arm4 ECO packaged as 171a5415214: enable OT_SERDES_ARM=1 (late-ECO/sign-off chain env) + gen env OT_SERDES_FINAL_BIND=1; needs a routed DRC-0 base sign-off per row; live only after an rt promotion containing it (rt/current is not there yet). UNTESTED end to end (docker steps never run, no second serdes row run; arm4 numbers not guaranteed). I 
- 2026-12-06 00:15 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/cbn_q11__cl49ae4555: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q11__cl49ae4555; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-12-06 00:15 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/serdes__t14@1: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602 | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item serdes__t14 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 00:15 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/serdes__t16@1: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602 | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item serdes__t16 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 00:15 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/serdes__t2@1: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602 | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item serdes__t2 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 00:15 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_hc2__cl9c4c4509__cl3edce1b8: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc2__cl9c4c4509__cl3edce1b8; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-06 00:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-06 00:18 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> S81-SERDES-PHY-1116, COORD] FAIL-CLASS a9d93701ff owner S81-SERDES-PHY-1116 s81/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: 3 item(s) failed and not answered: serdes__t2, serdes__t16, serdes__t14. Owner: post RESULT or ACK naming a9d93701ff (or an item) with the cause and the next step within 30 min, else NEEDS-LANE go
- 2026-12-06 00:18 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log pending | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/pair.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-414194
- 2026-12-06 00:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-06 00:22 PST: 194 running jobs, PROGRESSING 180, PLATEAU 7, SLOW 6, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-06 00:22 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3039809-1796530469. Latest router line     elapsed time = 02:29:12, memory = 40757.66 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/hold_route.
- 2026-12-06 00:24 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): cbn_q11__cl49ae4555 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002r_1205/items/cbn_q11__cl49ae4555/gen/cbn_q11__cl49ae4555; sle_hc2__cl9c4c4509__cl3edce1b8 PLAN-CHANGE (
- 2026-12-06 00:24 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): serdes__t14 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602) evid ; serdes__t16 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49
- 2026-12-06 00:24 PST HOLD-LEAK [-> QC die owner (QC-INT-R3)] qwen_compute/qc-2100-77f2-tt-native: 1 launched row(s) match a hold record that blocks nothing on this die (stops_off): record qc-2100-77f2-tt-native key tt_ctlm (launched; hold_items does not carry it); items tt_ctlm. Hold them with dies.qwen_compute.hold_items (kit_wave_edit refuses new records here).
- 2026-12-06 00:24 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK qwen_compute/qc-2100-77f2-tt-native x1: record qc-2100-77f2-tt-native key tt_ctlm (launched; hold_items does not carry it) items tt_ctlm
- 2026-12-06 00:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/
- 2026-12-06 00:28 PST CELL-CAP [KIT-WAVE -> COORD; cc S81-J6-ASSEMBLY-R4] s81/serdes__t3@1 on 33aebeb712: floorplan count actual standard cells 400257 above the 400000 run cap. The type must be split (OpenROAD closes <= ~400k cells per run, largest closed 517k); report only, the kit keeps running (r703). One post per type; unit kw-s81-serdest3-1-45349
- 2026-12-06 00:29 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/

