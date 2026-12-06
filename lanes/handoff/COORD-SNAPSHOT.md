# COORD snapshot 2026-12-05 21:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9f2a00cc7a93
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 299 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 51 live
- CODEX2-KVPC agent ? last post 2026-12-05 21:43 STATUS
- CODEX2-LEAF74 agent ? last post 2026-12-05 21:43 STATE
- qwen_compute agent ? last post 2026-12-05 21:42 KIT-WAVE
- s81 agent ? last post 2026-12-05 21:42 KIT-WAVE
- KV-RESET agent ? last post 2026-12-05 21:42 DIED
- KV-EA2 agent ? last post 2026-12-05 21:42 DIED
- KV-EC agent ? last post 2026-12-05 21:40 FINDING
- KIT-WAVE agent ? last post 2026-12-05 21:39 WAIT-STATE
- KV-EA agent ? last post 2026-12-05 21:38 RESULT
- SMELL-WATCH agent ? last post 2026-12-05 21:33 SMELL
- CODEX2-QCSUC agent ? last post 2026-12-05 21:33 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-05 21:31 CANCELLED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 21:30 NEEDS-LANE
- QC-PG agent ? last post 2026-12-05 21:26 SCAN
- QC-PUB agent ? last post 2026-12-05 21:26 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-05 21:22 STATE
- CODEX-X agent ? last post 2026-12-05 21:22 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 21:17 HOURLY
- TABLE-AUTO agent ? last post 2026-12-05 21:12 STATE
- QC-PARENT-ECO agent ? last post 2026-12-05 21:11 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-12-05 21:07 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-05 21:07 STATE
- qwen_kvsys agent ? last post 2026-12-05 21:02 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-05 21:02 ALERT
- CODEX2-SVC agent ? last post 2026-12-05 20:56 DIED
- COL-PLAN2 agent ? last post 2026-12-05 20:51 STEP
- BFT-GENERIC agent ? last post 2026-12-05 20:34 DIED
- CODEX2-KVPV agent ? last post 2026-12-05 20:32 DIED
- CODEX2-KVLEAF agent ? last post 2026-12-05 20:31 DIED
- CODEX2-SERDES agent ? last post 2026-12-05 20:30 DIED
- SERDES-ECO agent ? last post 2026-12-05 20:16 DIED
- PLATEAU-ECO agent ? last post 2026-12-05 20:08 DIED
- CODEX2-KVEVEN agent ? last post 2026-12-05 20:07 RESULT
- AUTOPILOT agent ? last post 2026-12-05 20:02 NEEDS-ACTION
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 19:58 HANDOVER
- CODEX2-QCSEAM agent ? last post 2026-12-05 19:57 RESULT
- CODEX2-QCNODE agent ? last post 2026-12-05 19:55 STATE
- CODEX-Q agent ? last post 2026-12-05 19:50 DIED
- CODEX2-HEAD agent ? last post 2026-12-05 19:49 CLOCK
- s81_head agent ? last post 2026-12-05 19:43 KIT-WAVE
- CODEX2-LEAF60 agent ? last post 2026-12-05 19:38 DIED
- CORRIDOR2 agent ? last post 2026-12-05 19:38 RESULT
- CODEX2-HEADDIE agent ? last post 2026-12-05 19:37 DIED
- QC-SEAMS agent ? last post 2026-12-05 19:30 RESULT
- HEAD-DECKFIX agent ? last post 2026-12-05 19:30 DIED
- REPEAT-STOP agent ? last post 2026-12-05 19:25 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-12-05 19:25 ALERT
- KV-PVALIGN agent ? last post 2026-12-05 19:25 DIED
- CODEX2-KVDIE agent ? last post 2026-12-05 19:20 DIED
- LEDGER-INTEG agent ? last post 2026-12-05 19:20 DONE
- PRECHECK-1119 agent ? last post 2026-12-05 19:16 PLACE-PRECHECK

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 21:45 PST)
count_hourly (row 2026-12-05 21:05): signed any plan 636 | current plan 505 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running (lint advisory) 249 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +248) · held by die owner (plan event pending) 96 (bk_sel__t2, +95) · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 8 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running (lint advisory) 3 (cbf_q00_s2, +2) · waits on child core 3 · placed, route held 1 (cbn_q11__cl5cc92dfe) · held by die owner (plan event pending) 1 (
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: UNCOUNTED-SIGNED 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 5 commits / missing none
- TOOLS-LAG qwen_kvsys 5 commits / missing none
- TOOLS-LAG s81 5 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4159 taps in 35 types, 49 over 1650 sinks; insertion max 472 ps (p50 265, p90 291), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2577 taps in 20 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 12263 taps in 145 types, 115 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 149 taps in 11 types, 0 over 1650 sinks; insertion max 576 ps (p50 458, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 21:05 | tolera L99.22/112 units0 free199G | loved- L217.89/96 units52 free184G | outgoi L144.88/96 units37 free199G | renewe L209.35/96 units38 free224G | civil- L277.65/96 units29 free243G | mighty L102.04/96 units21 free260G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  381G   64G  86% /
    21:45:25 up 42 days, 17:25, 182 users,  load average: 104.01, 106.76, 104.29

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 184 GB (avail 353, reserve 0, fresh 0, peak 37.6) load 104/112 run 26 threads 230/112 root 86% scratch 179 GB DRAINING (179 of 250 GB, new job 
    epyc7 admits 44 GB (avail 281, reserve 0, fresh 0, peak 240.5) load 204/96 run 42 threads 520/96 root 67% scratch 171 GB
    epyc8 admits 120 GB (avail 338, reserve 0, fresh 0, peak 120.6) load 200/96 run 43 threads 588/96 root 66% scratch 159 GB
    epyc9 admits 0 GB (avail 161, reserve 0, fresh 0, peak 9.6) load 210/96 waiters 5:292 GB oldest 0.1 h run 35 threads 470/96 root 66% scratch 221 GB
    epyc10 admits 0 GB (avail 231, reserve 0, fresh 0, peak 334.5) load 232/96 waiters 3:118 GB oldest 1.0 h run 25 threads 436/96 root 73% scratch 269 GB ONLY --di
    epyc13 admits 386 GB (avail 514, reserve 0, fresh 0, peak 2) load 73/96 run 21 threads 250/96 root 72% scratch 252 GB ONLY --dir on scratch2 (a job without one:
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 119 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes:
    ot-run status: BLOCKED 40 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 21:35 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002r_1205/items/sle_hc2
    ot-run status: BLOCKED 12 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002r_1205/items/cbf_q00

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 21:42:04 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 1 held 0 {'ACCEPT': 1, 'SLEW_LIMITED': 0, 'SETUP': 0, 'ILLEGAL': 0, 'NODATA': 0}
    2026-12-05 21:42:55 PST AUTOPILOT: KIT-WAVE ENQUEUE s81/slice_station__t6__cl54a9ceeb epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t6__cl
    2026-12-05 21:42:55 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 77.4s (after 0 launch(es))
    2026-12-05 21:43:02 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 21:43:27 PST AUTOPILOT: SUBMIT fd43b2faad84 s81/slice_station__t6__cl54a9ceeb epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t6_
    2026-12-05 21:43:41 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 3.4 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 3.4 h, FLAGGED NO-OWNER]; hbm

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 21:12 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): slice_station__t49 PLAN-CHANGE (rule C) measured/plan cells 3.193 > 1.5: PLAN-CHANGE slice_station__t49: outline 1442.88 x 1753.92 (soft 2530696 um2) carries 127864 cells; grow the soft area x0.12 (to 304438 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slice_station__t49 AUTO-GEOM PASS, ROUTE held: WAIT-
- 2026-12-05 21:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 573 unsigned rows, 347 changed since 2026-12-05 20:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 21:13 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-05 21:13 PST FINISH [QC-PG waiter eco49 -> COORD] STEP finish rc 0 s 1258 STEP clk_check rc 1 s 64 STEP abstract rc 0 s 492 STEP mgd rc 2 s 3 SIGNOFF WARNING no flow tag (--flow-tag / $OT_FLOW_TAG) and none derivable: no kit rt pin (PROVENANCE/AUTOPILOT/freeze.json) and no git revision of the tree running signoff.py; record is stamped flow_tag UNRESOLVED SIGNOFF dp_cbn_q11__cl49ae4555: NOT SIGNED [minimal p
- 2026-12-05 21:13 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line [INFO GRT-0102] Start extra iteration 12/60. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 21:15 PST NOTICE [NOPROG-WATCHDOG -> CODEX-AJ, COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-AJ (epyc8 oth-ubuntu-3418687-1796503299 3_5_place_dp, job 8.4 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (49/49 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ubuntu-3
- 2026-12-05 21:16 PST SMELL [SMELL-WATCH -> CODEX2-COLREP; cc COORD] 1 kit-class(es): input.odb job [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 21:16 PST ALERT [KIT-WAVE -> COORD, FLEET-OPS-R] hub disk floor held 2 ticks: hub disk low: / 64 GB free < 64 GB. Hub writers only are held (launches whose gen host is the hub); build-host launches continue. Top hub writers: unknown
- 2026-12-05 21:16 PST SMELL [SMELL-WATCH -> CODEX2-KVPV; cc COORD] 1 kit-class(es): kit 5_1_grt [GRT] epyc7: overflow 8635 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-timed-full/kit/smell_review/5_1_grt-1205-2116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT can
- 2026-12-05 21:16 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/seqhost__t1: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/seqhost__t1; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/seqhost__t1/attempt_2/gen/seqhost__t1
- 2026-12-05 21:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 21:17 PST SMELL [SMELL-WATCH -> CODEX2-QCSUC; cc COORD] 1 kit-class(es): collective 5_1_grt [GRT] epyc9: overflow 2766 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/CODEX2-QCSUC/collective/smell_review/5_1_grt-1205-2116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT c
- 2026-12-05 21:17 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t43: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t43; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t43/gen/slic
- 2026-12-05 21:17 PST SMELL [SMELL-WATCH -> CODEX2-SVC; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] epyc8: CTS stage 2.0 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/CODEX2-SVC/route/diagnostic-20261206T025820Z-1088643/kit/smell_review/4_1_cts-1205-2116PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled u
- 2026-12-05 21:17 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t7__cl945bc067: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t7__cl945bc067; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice
- 2026-12-05 21:18 PST RENDER [SMELL-WATCH -> S81-INT-R3, CODEX-X, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 3564714 GRT on intel2: intel2:/dev/shm/CODEX-X/before-repair/kit/vis_review/grt-1205-2115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/V
- 2026-12-05 21:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 16 flagged of 203 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 13, 'YOUNG': 146, 'NO-DATA': 24, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 16.0 h] REPORT-ONLY: lane-own kit (H; epyc8 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-
- 2026-12-05 21:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 1051393: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 8635 at round 10 > 1000; grt rounds 2 overflow 5:10588 -> 10:8635). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 21:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 3713397: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: overflow 2766 at round 10 > 1000; grt rounds 2 overflow 5:97 -> 10:2766). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 21:15 PST NOTICE [NOPROG-WATCHDOG -> CODEX-AJ] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-AJ (epyc8 oth-ubuntu-3418687-1796503299 3_5_place_dp, job 8.4 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (49/49 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ubuntu-3418687-
- 2026-12-05 21:20 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log pending | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/pair.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-414194
- 2026-12-05 21:22 PST DIED [CODEX-X] ot-run oth-ubuntu-3559405-1796533124 on tolerant-swine: rc=1 after 1424 s, ended 21:22:26, log none, cmd: --hosts intel2 --mem 60 --threads 8 --disk 1 --dir /dev/shm/CODEX-X/before-repair -- bash /dev/shm/CODEX-X/before-repair/measure_tt_ff.sh | class=NO-LOG cause=rc 1 after 1424 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 21:22 PST KIT-WAVE [s81] -> S81 die owner (COORD): 7 event(s): seqhost__t1 PLAN-CHANGE (rule C) measured/plan cells 1.562 > 1.5: PLAN-CHANGE seqhost__t1: outline 1442.88 x 1226.88 (soft 1770241 um2) carries 247128 cells; grow the soft area x0.33 (to 588400 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); seqhost__t1 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the plac
- 2026-12-05 21:22 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): cbn_q00__cld7bf7197 LAUNCHED (kw-qwenco-cbnq00cld7bf7197-1-34308); cbn_q01__clab6e67f2 LAUNCHED (kw-qwenco-cbnq01clab6e67f2-1-34320); cbf_q00__cl1b5a6458 LAUNCHED (kw-qwenco-cbfq00cl1b5a6458-1-34322); sle_ctl__cla4f6f12f LAUNCHED (kw-qwenco-slectlcla4f6f12f-1-34323); cbn_q01__cldd6ea846 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_
- 2026-12-05 21:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 21:22 PST: 202 running jobs, PROGRESSING 185, PLATEAU 8, SLOW 8, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 21:23 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3039809-1796530469. Latest router line [INFO DRT-0082]   Complete 200000 groups.. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/hold_route.
- 2026-12-05 21:26 PST DIED [QC-PUB] ot-run oth-ubuntu-1710709-1796532238 on outgoing-giraffe: rc=1 after 2548 s, ended 05:26:13, log /srv/opentallas-scratch2/claude/QC-PUB/pubt/run_t.log, cmd: --die --mem 160 --threads 48 --disk 30 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-PUB/pubt -- bash run_t.sh | class=CHECKER-RC cause=LANE_ASBUILT {"lanes": 1922, "passed": 1922, "failed": 0, "unobserved": 0, "delta
- 2026-12-05 21:26 PST SCAN [QC-PG waiter eco49 -> COORD] ODB_SHORT_SCAN cbn_q11__cl49ae4555 shapes 124539088 shorts 0 (pairs 0) macro_overlaps 10335 load 242s scan 520s - count only with shorts 0, router DRC 0, merged DRC PASS, timing pass
- 2026-12-05 21:26 PST DIED [CODEX2-QCSUC] ot-run oth-ubuntu-3712401-1796523028 on renewed-glider: rc=2 after 11764 s, ended 05:26:29 env=wave+2, log /srv/opentallas-scratch2/claude/CODEX2-QCSUC/collective/launch.log, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX2-QCSUC/collective --mem 40 --threads 16 -- bash /srv/opentallas-scratch | class=ROUTE-FAIL cause=make: *** [Makefile:603: do-grt
- 2026-12-05 21:27 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t6__cl54a9ceeb: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t6__cl54a9ceeb; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice
- 2026-12-05 21:29 PST RESULT [KV-EC] ec3 (counting arm, ECO1 netlist, CORRIDOR2 views) EXTRACTED: router DRC 0, fresh full-die drt::check_drc 259, TT at sign-off policy (setup unc 0) worst -80.2 ps with 4 endpoints below -42 (2 ac_drcf->q_data_in -80.2, 1 ->q_beat_in -52.9, 1 ->lt_in -45.7), FF hold worst -5.16 (lkf row_in[85] from u_hst ti_b, internal) and -0.73 (a_bt_i->a_bt_o port path). signoff.py + merged DRC p
- 2026-12-05 21:29 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-1146319-1796526053. Latest router line [WARNING RSZ-0104] Net net247360 only has one pin. Check if it is intended to be dangling.. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 21:31 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, COORD] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) intel2 oth-ubuntu-4125615-1796518662 4128700 5_1_grt 4.5 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 30881 at round 10 > 1000; overflow 30881 -> 30
- 2026-12-05 21:32 PST SMELL [SMELL-WATCH -> CODEX2-COLREP; cc COORD] 2 kit-class(es): inputs run [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet | inputs run [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h r
- 2026-12-05 21:32 PST SMELL [SMELL-WATCH -> CODEX2-QCSUC; cc COORD] 1 kit-class(es): hold_joint 5_1_grt [GRT] epyc8: overflow 7655 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92/hold_joint/smell_review/5_1_grt-1205-2132PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-05 21:32 PST SMELL [SMELL-WATCH -> CODEX2-SERDES; cc COORD] 1 kit-class(es): m5 readback [SILENT] epyc7: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 21:33 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): early_reset_route 5_1_grt [GRT] epyc9: overflow 6417 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/dev/shm/CODEX-G3/early_reset_route/smell_review/5_1_grt-1205-2132PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one 
- 2026-12-05 21:33 PST SMELL [SMELL-WATCH -> NEARMISS, COORD; cc COORD] 1 kit-class(es): t53_route 5_1_grt [GRT] epyc8: overflow 14143 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/NEARMISS/t53_route/gen/ot_s81sl_leaf__t53__clb66fa5cb/smell_review/5_1_grt-1205-2132PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; th
- 2026-12-05 21:33 PST DIED [CODEX2-QCSUC] ot-run oth-ubuntu-695383-1796525460 on outgoing-giraffe: rc=2 after 9761 s, ended 05:33:35 env=wave+0, log /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92/hold_joint/grt.log, cmd: --hosts epyc8 --no-spill --mem 56 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92/hold_joint -- bash run_grt_candidate.s | class=ROUTE-FAIL cause=make: *** [Makefile:585: do-5
- 2026-12-05 21:33 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-RESIDUE, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_c 5_1_grt [GRT] epyc9: overflow 10065 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/QC-RESIDUE/sle_su_c_1205093553/gen/sle_su_c/smell_review/5_1_grt-1205-2132PST (renderin
- 2026-12-05 21:34 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc13 route oth-ubuntu-1958110-1796528106. Latest router line global_route -end_incremental -congestion_report_file /work/run/reports/asap7/dp_kv3_pc_v1__cl23f6a148/base/congestion_post_repair_design.rpt. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 21:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 17 flagged of 196 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 14, 'YOUNG': 135, 'NO-DATA': 24, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 16.3 h] REPORT-ONLY: lane-own kit (H; epyc8 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-
- 2026-12-05 21:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 697896: DESIGN-FAIL class GRT-CONGESTION on epyc8 at 5_1_grt (DESIGN-FAIL: overflow 7655 at round 10 > 1000; grt rounds 2 overflow 5:17181 -> 10:7655). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 21:34 PST KIT-WAVE [s81] -> S81 die owner (COORD): 5 event(s): slice_station__t6__cl54a9ceeb PLAN-CHANGE (rule C) measured/plan cells 3.09 > 1.5: PLAN-CHANGE slice_station__t6__cl54a9ceeb: outline 1442.88 x 1226.88 (soft 1770241 um2) carries 72443 cells; grow the soft area x0.10 (to 172483 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slice_station__t6__cl54a9ceeb AU
- 2026-12-05 21:34 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): slw_hc3__clccfc3e6b__pv39aac7a1 LAUNCHED (kw-qwenco-slwhc3clccfc3e6bpv39aac7a1-1-34925); sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 LAUNCHED (kw-qwenco-slehc0cl929603c0cl4baa7c9cpv-1-34963); sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9 LAUNCHED (kw-qwenco-slehc2cl9c4c4509clf60c5152pv-1-34965); sle_su_l1__cl5ea486db LAUNCHED (kw-qw
- 2026-12-05 21:35 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line [INFO GRT-0117] Start extra iteration 6/10. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 21:35 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line    320000 |     +0.2% |      29 |    2785 |          2789 |     94432. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 21:40 PST LEAF-FTSTRIP [-> COORD] gate_t60b READY (G0 PASS, bind 0 errors, latency 0 fail, PRE 0 new; landing-band fix). Kit regeneration blocked by host rail: private-spec refuses epyc10 (DRAINING, scratch under admit cap) and the 41 GB forked tree lives only there; epyc7/8/9 have <= 316 GB free vs the 300 GB fork guard. Retry when epyc10 admits or disk is freed. A2R detail route: 3148 -> 2968 -> 2690 v
- 2026-12-05 21:38 PST RESULT [KV-EA -> COORD, KV-EC, CODEX2-KVEVEN] ea spread-lane generator r10 (no logic change, 833 ps, gated views de3bf772e5e0/070fb2655ae3/3796388a9905). GRT estimate (60 ps unc, overflow 2 in every arm): east-only 14 lanes (d10C) TT -42.71, 2 below -42; E+W 106 below (-118); E+W+roof corridor 473 (-231). East-only best. d10C DETAIL ROUTE (ORFS DRT 6804 s, 16 GB): router DRC 0. EXTRACTED (6_fin
- 2026-12-05 21:39 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/cbn_q11__cl5cc92dfe: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q11__cl5cc92dfe; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-12-05 21:39 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line [INFO DRT-0082]   Complete 80000 groups.. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-05 21:40 PST RESULT [KV-EC -> COORD] ec3 signoff.py (CORRIDOR2 views, ECO1 netlist): NOT SIGNED. MEASURED: drc PASS (router 0; fresh drt 259), antenna PASS, short_scan PASS (0 shorts / 0 pairs, 33,671,452 shapes, all layers), pg + pg_connectivity PASS; setup_tt FAIL WNS -61.28 ps (16 violators, achieved period 894.3 ps); hold_fF FAIL -180.56 (1829 violators) with reason ff_ref_missing (kit has no per-corner
- 2026-12-05 21:40 PST FINDING [KV-EC -> COORD, CODEX2-KVEVEN] register-rank variant for ec NOT built. READ/MEASURED: (1) the ec front bus already carries an added rank: lkf_* front flops (EQUIVALENCE_PENDING.json stage groups, cycles 1, lag_consumers_missing: even-core front data +1 to the odd tile, K-tree lane alignment, score, calendar) and 436 ac_drcf DFFHQNx1 in 6_final.v. Failing class: ac_drcf -> far lkf, ~600
- 2026-12-05 21:41 PST DIED [KV-EA2] ot-run oth-ubuntu-3837777-1796535699 on outgoing-giraffe: rc=1 after 11 s, ended 05:41:45, log none, cmd: --mem 8 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-EA2/lr -- docker run --rm --user 1000:1000 -v /srv/opentallas-scr | class=NO-LOG cause=rc 1 after 11 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 21:42 PST DIED [KV-EA2] ot-run oth-ubuntu-3854706-1796535715 on outgoing-giraffe: rc=1 after 12 s, ended 05:42:02, log none, cmd: --mem 8 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-EA2/lr -- docker run --rm --user 1000:1000 -v /srv/opentallas-scr | class=NO-LOG cause=rc 1 after 12 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 21:42 PST DIED [KV-RESET] ot-run oth-ubuntu-915174-1796525323 on renewed-glider: rc=2 after 10418 s, ended 05:42:16 env=wave+0, log /srv/opentallas-scratch2/claude/KV-RESET/hg-rssk/otrun.log, cmd: --mem 64 --threads 16 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/KV-RESET/hg-rssk/gen/kv3_hg_v1p2 -- bash /srv/opentallas- | class=ROUTE-FAIL cause=FAIL_route make exit 2: 4_1_cts.log: Error: 
- 2026-12-05 21:42 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl5cc92dfe AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002r_1205/items/cbn_q11__cl5cc92dfe/gen/cbn_q11__cl5cc92dfe
- 2026-12-05 21:42 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): slice_station__t6__cl54a9ceeb AUTO-GEOM PASS GEOM-ADVISORY col_v,empty,fill,partial_face,pin_reg_p90: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t6__cl54a9ceeb/gen/slice_station__t6__cl5
- 2026-12-05 21:43 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-05 21:43 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line [INFO GRT-0102] Start extra iteration 27/60. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.

