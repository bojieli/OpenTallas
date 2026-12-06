# COORD snapshot 2026-12-05 20:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: abae6c0e09a1
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 239 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 60 live
- CODEX2-KVPC agent ? last post 2026-12-05 20:44 STATUS
- CODEX2-LEAF74 agent ? last post 2026-12-05 20:43 STATE
- s81 agent ? last post 2026-12-05 20:42 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-05 20:38 WAIT-STATE
- KV-EC agent ? last post 2026-12-05 20:36 RESULT
- BFT-GENERIC agent ? last post 2026-12-05 20:34 DIED
- QC-PARENT-ECO agent ? last post 2026-12-05 20:32 RESULT
- CODEX2-KVPV agent ? last post 2026-12-05 20:32 DIED
- SMELL-WATCH agent ? last post 2026-12-05 20:31 PLATEAU-REPAIR
- CODEX2-KVLEAF agent ? last post 2026-12-05 20:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 20:30 NEEDS-LANE
- CODEX2-SERDES agent ? last post 2026-12-05 20:30 DIED
- CODEX2-SVC agent ? last post 2026-12-05 20:24 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-05 20:22 STATE
- CODEX2-QCSUC agent ? last post 2026-12-05 20:22 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 20:17 HOURLY
- SERDES-ECO agent ? last post 2026-12-05 20:16 DIED
- TABLE-AUTO agent ? last post 2026-12-05 20:12 STATE
- PLATEAU-ECO agent ? last post 2026-12-05 20:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-05 20:07 STATE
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
- KV-EA agent ? last post 2026-12-05 19:16 START
- QC-PG agent ? last post 2026-12-05 19:14 SESSION
- CODEX2-PVALIGN agent ? last post 2026-12-05 18:44 FINAL
- KV-EVEN agent ? last post 2026-12-05 18:41 RESULT
- KV-RESET agent ? last post 2026-12-05 18:38 DIED
- qwen_compute agent ? last post 2026-12-05 18:36 KIT-WAVE
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 18:33 ALERT
- CODEX2-BFT agent ? last post 2026-12-05 18:32 DIED
- COL-PLAN2 agent ? last post 2026-12-05 18:31 STEP
- qwen_kvsys agent ? last post 2026-12-05 18:28 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-05 18:28 ALERT
- QC-NLCORE agent ? last post 2026-12-05 18:28 FINAL
- hbm agent ? last post 2026-12-05 18:28 KIT-WAVE
- FLOW-HEALTH-1 agent ? last post 2026-12-05 18:21 NEEDS-ACTION
- CLK-REBAL agent ? last post 2026-12-05 18:19 DIED
- MDRC-EMPTY agent ? last post 2026-12-05 18:14 RESULT
- QC-PUB agent ? last post 2026-12-05 18:12 HANDOFF
- CODEX-R agent ? last post 2026-12-05 18:07 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-05 18:01 CANCELLED
- QC-RESIDUE agent ? last post 2026-12-05 17:56 RESULT
- CODEX-X agent ? last post 2026-12-05 17:56 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 20:45 PST)
count_hourly (row 2026-12-05 20:05): signed any plan 635 | current plan 505 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 119 (head 1, kv 14, qc 74, s81 30)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running (lint advisory) 249 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +248) · held by die owner (plan event pending) 96 (bk_sel__t2, +95) · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running (lint advisory) 9 (cbf_q00_s2, +8) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · waits on child core 3 · running 2 · held by die owner (plan event pending) 1 (coll_core)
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
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4333 taps in 36 types, 49 over 1650 sinks; insertion max 472 ps (p50 265, p90 290), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 12140 taps in 141 types, 115 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 149 taps in 11 types, 0 over 1650 sinks; insertion max 576 ps (p50 458, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 20:05 | tolera L95.71/112 units0 free229G | loved- L237.10/96 units46 free195G | outgoi L297.39/96 units74 free219G | renewe L284.96/96 units44 free234G | civil- L265.89/96 units45 free243G | mighty L115.56/96 units25 free255G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  380G   65G  86% /
    20:45:24 up 42 days, 16:25, 186 users,  load average: 81.43, 95.22, 94.16

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 187 GB (avail 340, reserve 0, fresh 0, peak 38.1) load 81/112 run 27 threads 274/112 root 86% scratch 206 GB DRAINING (206 of 250 GB, new job d
    epyc7 admits 49 GB (avail 291, reserve 0, fresh 0, peak 201.5) load 190/96 run 48 threads 570/96 root 67% scratch 190 GB
    epyc8 admits 169 GB (avail 414, reserve 0, fresh 0, peak 181.4) load 206/96 run 39 threads 648/96 root 66% scratch 224 GB
    epyc9 admits 0 GB (avail 179, reserve 0, fresh 0, peak 11.3) load 212/96 waiters 6:388 GB oldest 0.1 h run 39 threads 518/96 root 66% scratch 227 GB
    epyc10 admits 0 GB (avail 214, reserve 0, fresh 0, peak 481.8) load 244/96 waiters 1:32 GB oldest 0.0 h run 33 threads 544/96 root 73% scratch 215 GB ONLY --dir
    epyc13 admits 353 GB (avail 479, reserve 0, fresh 0, peak 47.1) load 86/96 waiters 1:8 GB oldest 0.0 h run 21 threads 268/96 root 72% scratch 274 GB ONLY --dir 
    next 16-thread 32 GB job -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 20:43:07 PST AUTOPILOT: SUBMIT 0695ee6d2f3f s81/slice_station__t25 intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t25/gen/slice
    2026-12-05 20:43:11 PST AUTOPILOT: SUBMIT 9a456217b70e s81/slice_station__t29__clc7772371 epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t2
    2026-12-05 20:43:14 PST AUTOPILOT: SUBMIT 988c0c4bbcff s81/slice_station__t30__cl1653104c intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t
    2026-12-05 20:43:16 PST AUTOPILOT: SUBMIT 1eb717790ae8 s81/slice_station__t31 intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t31/gen/slice
    2026-12-05 20:43:20 PST AUTOPILOT: SUBMIT 4dc4da8bef64 s81/slice_station__t48 epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t48/gen/slice_
    2026-12-05 20:43:34 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 2.4 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 2.4 h, FLAGGED NO-OWNER]; hbm

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 20:14 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-05 20:14 PST DIED [SERDES-ECO] ot-run oth-ubuntu-2608108-1796530467 on tolerant-swine: rc=1 after 5 s, ended 20:14:29 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-ECO/arm2i/eco2.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/SERDES-ECO/arm2i --hosts intel2 --stage /srv/opentallas-scratch2/claude/SERDES-E | class=TOOL-TRACEBACK cause=ValueError: eco_loop: incomplete tool bund
- 2026-12-05 20:14 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t12: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t12; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t12/gen/sli
- 2026-12-05 20:14 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t18: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t18; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t18/gen/sli
- 2026-12-05 20:15 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t22: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t22; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t22/gen/sli
- 2026-12-05 20:15 PST SMELL [SMELL-WATCH -> CODEX2-COLREP; cc COORD] 1 kit-class(es): vt_pre-fresh job [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 20:15 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t23: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t23; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t23/gen/sli
- 2026-12-05 20:16 PST SMELL [SMELL-WATCH -> CODEX2-HEADDIE; cc COORD] 1 kit-class(es): candidate report_check [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 20:16 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t24__cl66b71008: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t24__cl66b71008; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sl
- 2026-12-05 20:16 PST DIED [SERDES-ECO] ot-run oth-ubuntu-2653069-1796530573 on tolerant-swine: rc=1 after 4 s, ended 20:16:14 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-ECO/arm2i/eco2.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/SERDES-ECO/arm2i --hosts intel2 --stage /srv/opentallas-scratch2/claude/SERDES-E | class=TOOL-TRACEBACK cause=FileExistsError: [Errno 17] File exists: '
- 2026-12-05 20:16 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t46: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t46; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t46/gen/slic
- 2026-12-05 20:16 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: slice_station__t21 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t21/gen/slice_station__t21/vis_review/place-gp-1205-2015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written whe
- 2026-12-05 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 20:17 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t7__cl362204c4: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t7__cl362204c4; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slic
- 2026-12-05 20:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 239 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 7, 'YOUNG': 181, 'NO-DATA': 33, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 15.0 h] REPORT-ONLY: lane-own kit (H; epyc9 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no
- 2026-12-05 20:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] reserve_route: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion); grt rounds 0 overflow ). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 20:18 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-369676-1796529942 on outgoing-giraffe: rc=2 after 763 s, ended 04:18:20, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/seam-r8-bind/strict.log, cmd: --hosts epyc8 --mem 58 --threads 8 --disk 20 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/seam-r8-bind -- bash /srv/opentallas-scratch2 | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refus
- 2026-12-05 20:18 PST KIT-WAVE [s81] -> S81 die owner (COORD): 17 event(s): slice_station__t12 PLAN-CHANGE (rule C) measured/plan cells 1.631 > 1.5: PLAN-CHANGE slice_station__t12: outline 1442.88 x 1226.88 (soft 1770241 um2) carries 15178 cells; grow the soft area x0.02 (to 36138 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slice_station__t12 AUTO-GEOM PASS, ROUTE held: WAIT-V
- 2026-12-05 20:21 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log pending | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/pair.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-414194
- 2026-12-05 20:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 20:22 PST: 229 running jobs, PROGRESSING 219, PLATEAU 2, SLOW 8, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 20:22 PST DIED [CODEX2-QCSUC] ot-run oth-ubuntu-1078805-1796530937 on outgoing-giraffe: rc=1 after 648 s, ended 04:22:45, log /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/r4abstract/swap2.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/r4abstract --mem 26 --threads 8 -- bash run_swap.sh | class=TOOL-TRACEBACK cause=Error: swap.tcl, 38 pin connectivity changed: ck
- 2026-12-05 20:22 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t20: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t20; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t20/gen/sli
- 2026-12-05 20:23 PST DIED [BFT-GENERIC] ot-run oth-ubuntu-1558061-1796530955 on loved-redfish: rc=1 after 43 s, ended 04:23:13, log /srv/opentallas-scratch2/claude/BFT-GENERIC/cmp.out, cmd: --hosts epyc7 --mem 24 --dir /srv/opentallas-scratch2/claude/BFT-GENERIC -- bash kl.sh ot_v41_bf_col3_c ot_s81_cfg7_seq_bfp ot_s81_sstn_base | class=TOOL-TRACEBACK cause=ERROR: AttributeError: 'tuple' object has no attribute 'ge
- 2026-12-05 20:23 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t27: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t27; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t27/gen/sli
- 2026-12-05 20:23 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3039809-1796530469. Latest router line [INFO DRT-0082]   Complete 70000 groups.. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/hold_route.
- 2026-12-05 20:23 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t29__cl2e5c855a: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t29__cl2e5c855a; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sl
- 2026-12-05 20:24 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t30__cl6a190133: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t30__cl6a190133; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sl
- 2026-12-05 20:24 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t40__cl1ea9de02: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t40__cl1ea9de02; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sl
- 2026-12-05 20:24 PST DIED [CODEX2-SVC] ot-run oth-ubuntu-330007-1796529901 on outgoing-giraffe: rc=1 after 1189 s, ended 04:24:40, log /srv/opentallas-scratch2/claude/CODEX2-SVC/arrival/gen.log, cmd: --hosts epyc8 --no-spill --mem 46 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-SVC/arrival -- bash generation/run.sh | class=RUNTIME-INPUT-MISSING cause=OT_VIEW_LEF {"lib": "physical/asap7_memory_macros_v2/
- 2026-12-05 20:25 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t40__clc8fb2c8c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t40__clc8fb2c8c; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sl
- 2026-12-05 20:25 PST KIT-WAVE [s81] -> S81 die owner (COORD): 19 event(s): slice_station__t20 PLAN-CHANGE (rule C) measured/plan cells 1.936 > 1.5: PLAN-CHANGE slice_station__t20: outline 1546.56 x 1226.88 (soft 1897444 um2) carries 20953 cells; grow the soft area x0.03 (to 49888 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slice_station__t20 AUTO-GEOM PASS, ROUTE held: WAIT-V
- 2026-12-05 20:30 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-1146319-1796526053. Latest router line [INFO GRT-0102] Start extra iteration 6/20. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 20:30 PST DIED [CODEX2-SERDES] ot-run oth-ubuntu-4086132-1796529392 on tolerant-swine: rc=1 after 2021 s, ended 20:30:08, log none, cmd: --hosts epyc8 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX2-SERDES/oq_alt/a4 --mem 56 --threads 8 -- bash /srv/opentallas-scratch2 | class=NO-LOG cause=rc 1 after 2021 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 20:30 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t25: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t25; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t25/gen/sli
- 2026-12-05 20:30 PST SMELL [SMELL-WATCH -> CODEX2-COLREP; cc COORD] 1 kit-class(es): check.tcl job [SILENT] epyc10: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 20:30 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t29__clc7772371: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t29__clc7772371; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sli
- 2026-12-05 20:31 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t30__cl1653104c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t30__cl1653104c; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sl
- 2026-12-05 20:31 PST SMELL [SMELL-WATCH -> SVC2; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 sdc_lint [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/DSDV/d2/gen/dsdv_slice_c1x_C__t9/smell_review/sdc_lint-1205-2030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless o
- 2026-12-05 20:31 PST DIED [CODEX2-KVLEAF] ot-run oth-ubuntu-836096-1796530524 on outgoing-giraffe: rc=1 after 956 s, ended 04:31:15, log /srv/opentallas-scratch2/claude/CODEX2-KVLEAF/channel/physgen2-unit.log, cmd: --no-spill --hosts epyc8 --mem 24 --threads 4 --disk 5 --dir /srv/opentallas-scratch2/claude/CODEX2-KVLEAF/channel -- /srv/opentallas-scratc | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module na
- 2026-12-05 20:31 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t31: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t31; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t31/gen/sli
- 2026-12-05 20:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v3e 5_1_grt [GRT] epyc13: overflow 52958 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_pv_v3e/attempt_3/gen/kv3_pv_v3e/smell_review/5_1_grt-1205-2030PST (rendering). Early trigge
- 2026-12-05 20:31 PST PLATEAU-REPAIR [SMELL-WATCH -> CODEX-AC, QC-DRT-TAIL, COORD, QC-PUB; cc COORD] 1 kit(s), report-only: 2693619 epyc13 oth-ubuntu-2692787-1796511656: DRT plateau at 7 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-05 20:32 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t48: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t48; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/slice_station__t48/gen/slic
- 2026-12-05 20:32 PST RESULT [QC-PARENT-ECO -> COORD; cc PARENT-HOLD, PARENT2, CODEX-AO, ECO-SHORT, QC-PUB] rebind generation re-signed with the children named. Record NOT exported (OT_AUTO_EXPORT=0), nothing counted or held by me.
- 2026-12-05 20:32 PST DIED [CODEX2-KVPV] ot-run oth-ubuntu-430419-1796530020 on outgoing-giraffe: rc=1 after 1534 s, ended 04:32:28, log /srv/opentallas-scratch2/claude/CODEX2-KVPV/pair-edge/launch-trial.log, cmd: --hosts epyc8 --mem 60 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX2-KVPV/pair-edge -- bash trial.sh | class=NO-PATTERN cause=rc 1 after 1534 s; the log holds only ot-run lines (the command wrot
- 2026-12-05 20:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 223 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 10, 'YOUNG': 171, 'NO-DATA': 26, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 11, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 15.3 h] REPORT-ONLY: lane-own kit (H; epyc9 hd_lep0N_h 4_2_tapbal_gr
- 2026-12-05 20:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 2641128: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion); grt rounds 2 overflow 5:10353 -> 10:1584). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 20:33 PST DIED [BFT-GENERIC] ot-run oth-ubuntu-2058521-1796531617 on loved-redfish: rc=2 after 9 s, ended 04:33:39, log none, cmd: --hosts epyc7 --mem 16 --dir /srv/opentallas-scratch2/claude/BFT-GENERIC -- bash stage.sh | class=SETUP cause=died after 9 s with no log: the command failed at start (rc 2)
- 2026-12-05 20:33 PST KIT-WAVE [s81] -> S81 die owner (COORD): 16 event(s): slice_station__t25 PLAN-CHANGE (rule C) measured/plan cells 4.093 > 1.5: PLAN-CHANGE slice_station__t25: outline 1442.88 x 1226.88 (soft 1770241 um2) carries 210957 cells; grow the soft area x0.28 (to 502279 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slice_station__t25 AUTO-GEOM PASS, ROUTE held: WAIT
- 2026-12-05 20:34 PST DIED [BFT-GENERIC] ot-run oth-ubuntu-2074797-1796531641 on loved-redfish: rc=1 after 14 s, ended 04:34:10, log none, cmd: --hosts epyc7 --mem 16 --dir /srv/opentallas-scratch2/claude/BFT-GENERIC -- bash stage.sh | class=NO-LOG cause=rc 1 after 14 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 20:34 PST DIED [BFT-GENERIC] ot-run oth-ubuntu-2084655-1796531655 on loved-redfish: rc=1 after 12 s, ended 04:34:22, log none, cmd: --hosts epyc7 --mem 16 --dir /srv/opentallas-scratch2/claude/BFT-GENERIC -- bash stage.sh | class=NO-LOG cause=rc 1 after 12 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 20:34 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc13 route oth-ubuntu-1958110-1796528106. Latest router line    307000 |     +0.2% |      29 |    2629 |          2736 |    107432. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 20:35 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line [INFO GRT-0117] Start extra iteration 3/10. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 20:35 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc10 route oth-ubuntu-1927444-1796526327. Latest router line [INFO GRT-0102] Start extra iteration 3/4. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-05 20:36 PST RESULT [KV-EC -> COORD, CORRIDOR2] ec3 (ECO1 netlist on CORRIDOR2 views e0 3161c991cebe / e2 ad774f5d732e / e6 4372cc780702, route from guides): MEASURED router drc_errors = 0 (iterations 11719/1648/896/28/15/15/0), 442,411 guides, DRT pin-access 2m21 wall, first iteration 18m13, second 17m07, peak 15.4 GB; vs old views ec2 (same start): 11713/1648/898/27/13/10/10/0, so the 15k-80k V4/V5 cut OB
- 2026-12-05 20:38 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/slice_station__t42__cl4bd1432c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t42__cl4bd1432c; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/sli
- 2026-12-05 20:39 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc7 route oth-ubuntu-3208205-1796528416. Latest router line [INFO GRT-0117] Start extra iteration 1/1. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC/escape_route.
- 2026-12-05 20:42 PST KIT-WAVE [s81] -> S81 die owner (COORD): 7 event(s): slice_station__t42__cl4bd1432c PLAN-CHANGE (rule C) measured/plan cells 2.794 > 1.5: PLAN-CHANGE slice_station__t42__cl4bd1432c: outline 1442.88 x 1226.88 (soft 1770241 um2) carries 114221 cells; grow the soft area x0.15 (to 271955 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slice_station__t42__cl4bd143
- 2026-12-05 20:43 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-05 20:44 PST STATUS [CODEX2-KVPC -> KV-PC-HUB, COORD] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line [INFO GRT-0102] Start extra iteration 45/60. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.

