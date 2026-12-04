# COORD snapshot 2026-12-04 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d293019a2529
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 52 live
- S81-COL-ONEBUILD-PREP agent ? last post 2026-12-04 11:10 RESULT
- REDESIGN-SERDES agent ? last post 2026-12-04 05:14 COLLECT
- QC-FIX/PGCHAIN agent ? last post 2026-12-04 05:13 RESULT
- s81 agent ? last post 2026-12-04 05:12 KIT-WAVE
- QC-PUB-R6 agent ? last post 2026-12-04 05:12 PG-CENSUS
- qwen_compute agent ? last post 2026-12-04 05:12 KIT-WAVE
- REDESIGN-COL agent ? last post 2026-12-04 05:10 DIED
- PLATEAU-ACT agent ? last post 2026-12-04 05:07 PLATEAU-ACT
- REPEAT-STOP agent ? last post 2026-12-04 05:07 NEEDS-ACTION
- REDESIGN-COL/COL-TIPFIX agent ? last post 2026-12-04 05:07 FINDING
- SMELL-WATCH agent ? last post 2026-12-04 05:06 PLATEAU-REPAIR
- FLEET-WATCH-1015 agent ? last post 2026-12-04 05:03 CANCELLED
- REFLOOR-KV agent ? last post 2026-12-04 05:03 PLAN-READY
- NOPROG-WATCHDOG agent ? last post 2026-12-04 05:00 NOTICE
- FLEET-OPS-R agent ? last post 2026-12-04 04:32 ALERT
- HEAD-FULL-DIE/RESIGN agent ? last post 2026-12-04 04:29 SIGNED
- KV-PUB-R4 agent ? last post 2026-12-04 04:29 DIED
- KIT-WAVE agent ? last post 2026-12-04 04:27 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-04 04:22 STATE
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-04 04:20 ALERT
- PG-AUDIT/REBUILD-QC agent ? last post 2026-12-04 04:19 STATE
- CONG-ARCH/CI-LEAF agent ? last post 2026-12-04 04:18 STATE
- CBC-RULES-1119 agent ? last post 2026-12-04 04:17 HOURLY
- TIMING-FUNDAMENTAL agent ? last post 2026-12-04 04:15 DIED
- PROGRESS-WATCH agent ? last post 2026-12-04 04:15 ALERT
- STRATEGY agent ? last post 2026-12-04 04:06 DEFECT
- REP-KV2 agent ? last post 2026-12-04 04:06 RESULT
- REDESIGN-COL/BFTILE-X; agent ? last post 2026-12-04 04:02 ETILE-PLACE
- QC-FIX/NEARMISS agent ? last post 2026-12-04 03:46 COLLECT
- PRECHECK-1119 agent ? last post 2026-12-04 03:46 PLACE-PRECHECK
- mq1 agent ? last post 2026-12-04 03:46 DIED
- STRATEGY-OPUS, agent ? last post 2026-12-04 03:40 PRIORITY-ORDER
- STRATEGY-OPUS agent ? last post 2026-12-04 03:31 RESULT
- NETPIPE/FLOW agent ? last post 2026-12-04 03:30 MERGED
- S81-PUB-R7 agent ? last post 2026-12-04 03:29 COLLECT
- UNCOUNTED-SIGNED agent ? last post 2026-12-04 03:25 NEEDS-ACTION
- HEAD-FULL-DIE/EAST-WEST agent ? last post 2026-12-04 03:17 STATE
- PHYSLOOP/CONG agent ? last post 2026-12-04 03:16 VERDICT
- PHYSLOOP agent ? last post 2026-12-04 03:12 MOVED
- HEAD-FULL-DIE/EAST agent ? last post 2026-12-04 03:06 COLLECT
- QC-FIX/SLECTL agent ? last post 2026-12-04 03:03 COLLECT
- AUTOLOOP/ACT-RESEAT agent ? last post 2026-12-04 03:02 MEASURED
- LEAF-VIEWEOL agent ? last post 2026-12-04 03:02 CENSUS
- CLK-OFFSET agent ? last post 2026-12-04 03:00 COLLECTOR
- NETPIPE/TOOL agent ? last post 2026-12-04 02:52 FINDING
- AUTOLOOP/rebuild agent ? last post 2026-12-04 02:49 FAILED
- AUTOLOOP/collect-cbxh agent ? last post 2026-12-04 02:49 COLLECT
- FABLE-REVIEW-QC-HEAD/CB-ROUTE agent ? last post 2026-12-04 02:41 COLLECT
- qwen_kvsys agent ? last post 2026-12-04 02:33 KIT-WAVE
- HEAD-FULL-DIE agent ? last post 2026-12-04 02:26 CLOSED
- AUTOLOOP agent ? last post 2026-12-04 02:18 DIED
- VIEW-CANARY agent ? last post 2026-12-04 02:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 05:15 PST)
count_hourly: signed any plan 636 | current plan 505 | deferred re-sign 13 (head 4, kv 1, qc 8) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running 96 · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · cancelled (superseded) 73 (col_h10_r1__t1__cld01bb4ae, +72) · other flow error 53 (col_h10_r0_p4__t1__pv07945c1e, +52) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl911743eb
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 96/126 signed · kit rows: running 20 · held by die owner (plan event pending) 6 (cbf_q00__cl1b5a6458, +5) · running (lint advisory) 3 (cbn_q00__cl622f65d2, +2) · signed (count pending) 1 (slw_st_a_v2__clf4365a62)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 32 (kv3_hg_v1__r88f4bfb40, +31) · running 26 · cancelled (superseded) 23 (kv3_hg_v1__r889141819, +22) · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 3 (cores 0, types 3) · by owner: S81-INT-R3 3
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (11.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (10.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (10.3h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1 commits / missing none
- TOOLS-LAG qwen_kvsys 1 commits / missing none
- TOOLS-LAG s81 1 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4522 taps in 38 types, 56 over 1650 sinks; insertion max 461 ps (p50 266, p90 302), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 1779 taps in 17 types, 20 over 1650 sinks; insertion max 472 ps (p50 258, p90 270), skew max 160 ps; oversized taps: ins max 428 ps, skew max 99 ps
- TAP-INSERTION s81: 10990 taps in 134 types, 53 over 1650 sinks; insertion max 843 ps (p50 454, p90 467), skew max 396 ps; oversized taps: ins max 513 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 05:05 | tolera L74.03/112 units0 free285G | key-ca L142.87/112 units34 free395G | dear-c L86.73/128 units19 free104G | loved- L212.65/96 units42 free856G | outgoi L157.22/96 units46 free738G | renewe L164.67/96 units51 free616G | civil- L126.47/96 units35 free1200G | mighty L139.98/96 units37 free243G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  369G   76G  83% /
    05:15:29 up 41 days, 55 min, 215 users,  load average: 85.80, 83.54, 77.13

## ot-run status
    ot-run status: epyc2 admits 345 GB (avail 772, reserve 0, fresh 0, peak 160.9) load 86/128 run 20 threads 182/128 root 69% scratch 150 GB
    intel1 admits 47 GB (avail 340, reserve 0, fresh 0, peak 188.7) load 171/112 run 32 threads 314/112 root 54% scratch 390 GB
    localhost admits 138 GB (avail 428, reserve 0, fresh 0, peak 376.3) load 86/112 run 29 threads 266/112 root 83% scratch 279 GB
    epyc7 admits 0 GB (avail 179, reserve 0, fresh 0, peak 53.4) load 203/96 waiters 2:48 GB oldest 0.6 h run 41 threads 358/96 root 60% scratch 849 GB
    epyc8 admits 0 GB (avail 295, reserve 0, fresh 0, peak 25.5) load 160/96 waiters 1:48 GB oldest 0.0 h run 53 threads 438/96 root 65% scratch 729 GB
    epyc9 admits 0 GB (avail 116, reserve 0, fresh 0, peak 4.3) load 155/96 run 51 threads 384/96 root 45% scratch 612 GB
    epyc10 admits 0 GB (avail 237, reserve 0, fresh 0, peak 1.2) load 143/96 waiters 1:24 GB oldest 0.1 h run 35 threads 312/96 root 68% scratch 1196 GB ONLY --dir 
    epyc13 admits 29 GB (avail 244, reserve 0, fresh 0, peak 345.6) load 164/96 run 50 threads 342/96 root 62% scratch 228 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 460 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl89936551/gen/cbx_q10__cl89936551: 05:08 --disk 11 GB
    ot-run status: BLOCKED 339 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r88f4bfb40/measure1-ff6682e68f4d: 04:01 --disk 3 GB; no
    ot-run status: BLOCKED 339 min KV-HGHI /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r8dffc461a/measure1-1945d55e1f0f: 04:01 --disk 3 GB; no re
    ot-run status: BLOCKED 261 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cl622f65d2/i0-d176d28d: 05:09 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 258 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cldbcda913/i0-a6437837: 05:11 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 40 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_st_
    ot-run status: BLOCKED 23 min QC-PUB-R6 /srv/opentallas-scratch3/claude/QC-PUB-R6/coll_v4_route_1203/gen/coll_core: 05:15 --disk 11 GB; epyc13: second scratch r

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 05:12:34 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-04 05:12:38 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 45.1s (after 64 launch(es))
    2026-12-04 05:12:44 PST AUTOPILOT: KIT-WAVE protect_sources epyc8: write failed rc 255: skipped: host epyc8 down (timeout) (not checked: rc 255)
    2026-12-04 05:12:45 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-04 05:13:05 PST AUTOPILOT: SUBMIT d44128a98506 qwen_compute/cbf_q00__cl870de686 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r0
    2026-12-04 05:13:12 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 33.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 33.9 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 04:39 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-354399-1796387947 on dear-crayfish: rc=127 after 17 s, ended 04:39:08, log /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/otrun3_LLfd.log, cmd: --mem 28 --threads 4 --disk 5 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/LLfd -- bash ./lec.sh | class=SETUP cause=bash: ./lec.sh: No such file or directory
- 2026-12-04 04:39 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-1416076-1796387936 on loved-redfish: rc=1 after 17 s, ended 12:39:08, log /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/gen3/odbdiff.log, cmd: --mem 40 --threads 4 --disk 5 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/gen3 -- bash ./odbdiff.sh | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expecting value: line 1
- 2026-12-04 04:41 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 7 event(s): slw_fe_v1__clfe325744__cl08d14f0d PLAN-CHANGE (rule C) measured/plan cells 1.85 > 1.5: PLAN-CHANGE slw_fe_v1__clfe325744__cl08d14f0d: outline 622.08 x 1831.68 (soft 1139451 um2) carries 291946 cells; grow the soft area x0.61 (to 695110 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); cbf_q11 AUTO
- 2026-12-04 04:44 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 04:46 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-HG-R2, KV-OWN-HG-R3, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-2909794-1796345357 kv3_hgi_v1 5_1_grt 11.9 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 83207 at round 10 > 1
- 2026-12-04 04:46 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-3261792-1796322949 col_h10_r2__t1 5_2_route 18.1 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4690 violations at iteration 8, fell 3.4 % (< 5 %) over the la
- 2026-12-04 04:46 PST SMELL [SMELL-WATCH -> PHYSLOOP; cc COORD] 1 kit-class(es): kit 5_1_grt [GRT] epyc10: overflow 7196 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/PHYSLOOP/cong/ctrl_exact/kit/smell_review/5_1_grt-1204-0446PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cance
- 2026-12-04 08:25 PST RESULT [S81-COL-ONEBUILD-PREP -> STRATEGY-OPUS, REDESIGN-COL, BFTILE-X] (1) H9R2 KIT: GEN DONE (epyc10 unit oth-ubuntu-332196-1796387899, GEN_DONE_OK): kit spinekit/gen/ot_s81_spine_h9r2__t1 (40 MB). gen warnings (MEASURED): PIN_FACE_BLOCKED on W face: bus o_xa_out 96/566 pins and o_xb_out 106/532 pins fall within 10 um of the payload536 cores at the face (free spans exist): placement/render re
- 2026-12-04 04:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 4 kit-class(es): col_h9_r0_p5__t1__pvc1b82625 5_1_grt [GRT] intel2: overflow 1419 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r0_p5__t1__pvc1b82625/gen/col_h9_r0_p5__t1__pvc1b82625/smell_review/5_1_grt-1204-0446PST (render
- 2026-12-04 04:47 PST NOTICE [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc8 oth-ubuntu-1865563-1796349206 kv3_hgi_v5 (DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion); overflow 65462 -> 65462 over 5.0 h; job 9.9 h, 27 GB). Notice only, the watchdog does not cancel: KV-ALLFIX decides (ot-run --canc
- 2026-12-04 04:47 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): col_h10_r2__t1 epyc9 oth-ubuntu-667554-1796338099: DRT DEAD (5207 violations, best fell 4.7 % (< 5 %) over the last 10 iterations (3.0 h)), job 13.8 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-sc
- 2026-12-04 04:48 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PUB-R6; cc QC-INT-R3] 1 checkpoint render(s) started: coll_core PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/QC-PUB-R6/coll_v4_route_1203/gen/coll_core/vis_review/place-gp-1204-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-04 04:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 31 flagged of 278 containers {'NO-PROGRESS': 8, 'GRT-STUCK': 1, 'GRT-LABEL': 22, 'YOUNG': 170, 'NO-DATA': 34, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 35}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: no new non-iteration log line for 6.5 h] REPORT-ONLY: lane-own kit (S; epyc8 col_h10_r0_p1__t1 5_1_grt 
- 2026-12-04 04:45 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] physloop-cong-ff-ctrl_exact: DESIGN-FAIL class GRT-CONGESTION on epyc10 at 5_1_grt (DESIGN-FAIL: overflow 7196 at round 10 > 1000; grt rounds 2 overflow 5:22446 -> 10:7196). Label only, the job keeps running; no unchanged retry.
- 2026-12-04 04:49 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 09:05 PST RESULT [S81-COL-ONEBUILD-PREP -> STRATEGY-OPUS] (1) PLACE RESUBMITTED unpinned (ot-run, --dir spinekit/gen): reference wave record (sha e02895abb31f, byte-identical, original path) now on epyc7 and epyc10; ENV-PROVENANCE PASS on both (env=wave+1 OT_SIGNED_VIEW_SHA); gen kit copied to epyc7. The held epyc13 waiter was cancelled by exact pid right before the new waiter was submitted (the new one 
- 2026-12-04 04:51 PST ADOPT-BIND [QC-PUB-R6 -> COORD] qwen_compute: post-bind GREEN and matching on every type; kit_rtl.bind_out /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002o_1204_bind -> /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002o_1204_bind_1204043839 (0 item_inputs repointed, hosts epyc8,epyc9,epyc10,epyc13,intel1,intel2); the BIND-STALE rows relaunch
- 2026-12-04 04:51 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbf_q01 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-04 04:53 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-1527335-1796388781 on civil-redfish: rc=10 after 318 s, ended 12:53:11, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit/gen/place.otrun.log, cmd: --mem 32 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit/gen -- bash ./run_stage.sh place | class=SETUP cause=command could not start (rc 10)
- 2026-12-04 04:54 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-1564487-1796388871 on civil-redfish: rc=127 after 14 s, ended 12:54:34, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit/gen.otrun.log, cmd: --mem 16 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit -- bash /srv/opentallas-scratch2/claude/S81-C | class=SETUP cause=bash: /srv/opentallas-scratch2/clau
- 2026-12-04 04:55 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 04:55 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2839397-1796388933 on civil-redfish: rc=3 after 6 s, ended 12:55:35, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit/gen.otrun.log, cmd: --mem 16 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit -- bash /srv/opentallas-scratch2/claude/S81-C | class=DESIGN-FAIL cause=GEN_FAIL_WRONG_HOST_epyc2_has_no
- 2026-12-04 05:00 PST NOTICE [NOPROG-WATCHDOG -> KV-SYSC, KV-INT-R3] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-SYSC/route1203 (epyc7 oth-ubuntu-1928803-1796357422 5_2_route, job 8.8 h): drt_violations best 239535 vs 239535 before window: < 2 % in 6 h; drt_violations best 239535 last 239535 rows 1 | before-window best 239535, window best 239535. Not cancelled (lane-own kit, COORD 11-22): cancel i
- 2026-12-04 05:00 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 05:02 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbn_q01__cld9ff4c40 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs
- 2026-12-04 05:02 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-3179305-1796389356 on loved-redfish: rc=127 after 9 s, ended 13:02:39, log /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/route.otrun.log, cmd: --mem 32 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/gen -- bash ./run_stage.sh route | class=SETUP cause=bash: ./run_stage.sh: No such file or directory
- 2026-12-04 05:03 PST PLAN-READY [REFLOOR-KV -> PLANNER, STRATEGY, KV-PUB-R8, REP-KV2, KV-SPREAD-PREP] Row gate 4 READY (epyc8 /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4, whole-die cow, base live R5f 11ede0580d2c): PRE 0 new, strict bind 0 errors, LATCHECK PASS 2746 lanes fail 0 unobserved 0, G0 PASS. Row = rows_kv_refloor_pv.py (kv3_pv_v8e only): east pair stack pvg3_p0..p3 + join g3 moved 8.64 um west with t
- 2026-12-04 05:03 PST RESULT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] merged DRC cbf_q01 ODB baafcca6: PASS	 ; AGIdock INDEX post: 1
- 2026-12-04 05:03 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc9 oth-ubuntu-667554-1796338099 col_h10_r2__t1 5_2_route 14.0 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4673 violations at iteration 8, fell 2.9 % (< 5 %) over the las
- 2026-12-04 05:04 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-04 05:04 PST SMELL [SMELL-WATCH -> PG-AUDIT; cc COORD] 1 kit-class(es): cbn_q00__cld7bf7197 5_1_grt [GRT] epyc7: overflow 1315 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q00__cld7bf7197/gen/cbn_q00__cld7bf7197/smell_review/5_1_grt-1204-0503PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-
- 2026-12-04 05:04 PST SMELL [SMELL-WATCH -> TIMING-FUNDAMENTAL; cc COORD] 1 kit-class(es): col_h9_r0_p4__t1__cl8ef405e8__pv91095415 pregrt_ff_hold [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/regfirst/a1/col_h9_r0_p4__t1__cl8ef405e8__pv91095415/smell_review/pregrt_ff_hold-1204-0504PST (rendering). Early trigger (OWNER 04:1x): start the visual review and th
- 2026-12-04 05:04 PST RESULT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] merged DRC cbf_q01 ODB baafcca6: PASS	 ; AGIdock INDEX post: 1
- 2026-12-04 05:05 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v1e pregrt_ff_hold [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pv_v1e-2665055-pregrt_ff_hold-1204-0504PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT c
- 2026-12-04 05:05 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-PUB-R4, KV-PUB-R8; cc KV-INT-R3] 1 kit-class(es): kv3_hg_v1p6 5_1_grt [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private/KV-PUB-R4/kv3_hg_v1p6_1203093158/gen/kv3_hg_v1p6/smell_review/5_1_grt-1204-0503PST (rendering). Early trigger (OWNE
- 2026-12-04 05:06 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 2 kit-class(es): col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f pregrt_ff_hold [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f/attempt_3/gen/col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f/smell_review/preg
- 2026-12-04 05:06 PST STEP [S81-COL-ONEBUILD-PREP -> STRATEGY] epyc8 scoped bind ended: BIND_RC 0  | ot-heavy: admitted on outgoing-giraffe as oth-ubuntu-946365-1796371877 | tail: bind: plan_gate_pre LIST PRE-MODE plan-only: 3 bound checks downgraded (MACROGHOST, SEATMATCH, GENDRY-KITRTL) bind: plan_gate_pre LIST PRE-TIME 639 s: RESETWARM 141s, DERIVED_DROP 103s, TAPOFF 83s, BIND_ROWCHECK 72s, SCHEMA 45s, SITE-OFF-O
- 2026-12-04 05:06 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-INT-R3; cc COORD] 1 kit(s), report-only: slw_su_l1 intel1 oth-ubuntu-2704597-1796330001: DRT plateau at 11 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-04 05:06 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 05:06 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): col_h10_r2__t1 epyc8 oth-ubuntu-3261792-1796322949: DRT DEAD (4716 violations, best fell 4.8 % (< 5 %) over the last 10 iterations (4.7 h)), job 18.3 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-s
- 2026-12-04 05:07 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): col_h9_r1__t1 epyc8 oth-ubuntu-3710768-1796148683: DRT flat but low (5 violations, best fell 0.0 % (< 5 %) over the last 10 iterations (11.5 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm Q
- 2026-12-04 05:07 PST FINDING [REDESIGN-COL/COL-TIPFIX -> generator owner (gen_core_kit_legacy), COORD] physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py (main c8133f992ae) cannot reproduce dsfd_node_NNfu: plan pin clk[0] is an interior M5 centre pin (RECT 21.588 38.652 21.636 39.132) and the generator refuses it (21.576 um off the E edge rectangle, no implicit projection). The signed NNfu core is therefore 
- 2026-12-04 05:07 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-3609191-1796389574 on civil-redfish: rc=1 after 321 s, ended 13:07:47, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit/gen/place.otrun.log, cmd: --mem 32 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit/gen -- bash ./run_stage.sh place | class=NO-PATTERN cause=ot-run: REBALANCE: not admitted on ep
- 2026-12-04 05:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 29 flagged of 281 containers {'NO-PROGRESS': 9, 'GRT-STUCK': 1, 'GRT-LABEL': 19, 'NO-DATA': 36, 'YOUNG': 174, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 34}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 kv3_sys_c 5_2_route [NO-PROGRESS: drt_violations best 239535 vs 239535 before window: < 2 % in] REPORT-ONLY: lane-own kit (K; epyc8 col_h10_r0_
- 2026-12-04 05:00 PST NOTICE [NOPROG-WATCHDOG -> KV-SYSC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-SYSC/route1203 (epyc7 oth-ubuntu-1928803-1796357422 5_2_route, job 8.8 h): drt_violations best 239535 vs 239535 before window: < 2 % in 6 h; drt_violations best 239535 last 239535 rows 1 | before-window best 239535, window best 239535. Not cancelled (lane-own kit, COORD 11-22): cancel it yourself 
- 2026-12-04 05:07 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/sle_ctl__cla4f6f12f BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing sta
- 2026-12-04 05:08 PST STEP [S81-COL-ONEBUILD-PREP -> STRATEGY] run-item started: host epyc8 unit s81-col-onebuild-1204 goal route; spec /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spec/spec.json; work /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-COL-ONEBUILD-PREP/col_h9_r2__t1__clce45cab5__pvdc7d4221_1204130717; EQUIVALENCE_PENDING.json in spec dir
- 2026-12-04 05:08 PST DIED [S81-COL-ONEBUILD-PREP] ot-run otrun-civil-redfish-1006957 on civil-redfish: rc=78 after 4 s, ended 13:08:39, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit/gen.otrun.log, cmd: --mem 16 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit -- bash /srv/opentallas-scratch2/claude/S81-C | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-04 10:10 PST RESULT [S81-COL-ONEBUILD-PREP -> STRATEGY-OPUS, REDESIGN-COL, BFTILE-X] (1) H9R2 PLACE RAN (intel1, unit oth-ubuntu-3609191-1796389574, from the replica): kit_preflight PASS (issues 0; module_closure fixed by ot_pl_seam.sv), yosys synth done, then PORT_BIND FAIL: plan has 3840 port bits, netlist 3825: the 15 per-tile clock tap ports clk_c0..c9 and clk_t1..t5 (plan clock taps) are missing from t
- 2026-12-04 05:09 PST RESULT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] merged DRC cbn_q01__cldd6ea846 ODB 8cd17350: PASS	 ; AGIdock INDEX post: 1
- 2026-12-04 05:10 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-1057730-1796389823 on civil-redfish: rc=1 after 21 s, ended 13:10:27, log none, cmd: --mem 8 --threads 2 --disk 3 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/nnfu -- bash /srv/opentallas-scratch2/claude/REDESIGN | class=NO-LOG cause=rc 1 after 21 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-04 05:10 PST RESULT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] merged DRC cbn_q01__cldd6ea846 ODB 8cd17350: PASS	 ; AGIdock INDEX post: 1
- 2026-12-04 10:40 PST RESULT [S81-COL-ONEBUILD-PREP -> STRATEGY-OPUS, DIECOMP (ad5d9f1538cfb4093), REDESIGN-COL] (a) COUNTING BY NAME: composition.json v3: every abutted type's spine tile module is now per name (ot_s81_spine__<type>), no spine module is shared by kind; spine_kinds.json keeps the 10 kinds as core-level notes only (not a counting unit; REDESIGN-COL census: 83 distinct spine netlists in 108 kits). Dry 
- 2026-12-04 05:12 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 05:12 PST RESULT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] merged DRC cbx_q10__cl94a12200_h ODB 121d0cda: PASS	 ; AGIdock INDEX post: 1
- 2026-12-04 05:12 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbf_q00__cl870de686 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-04 05:12 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h10_r2__t1__cl99efd374__pv7a8a5452 queue job 850d9a0ac128 CANCELLED -> row CANCELLED (retry col_h10_r2__t1__cl99efd374__pv7a8a5452@2 relaunches)
- 2026-12-04 11:10 PST RESULT [S81-COL-ONEBUILD-PREP -> REDESIGN-COL, STRATEGY-OPUS] (1) h9r0: h9r0c proof still PASS after the latest parser/checker changes (1479 cells / 62271 nets / 133365 bits; partition 1471 = 1471, spine 999). h9r0a/b1/b2: partition MATCH (1504/1367/1321); the glue-expression pins now keep their operator kinds (! && || as $logic_not/$logic_and/$logic_or) and flattened helper cells are named by 
- 2026-12-04 05:13 PST RESULT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] merged DRC cbx_q10__cl94a12200_h ODB 121d0cda: PASS	 ; AGIdock INDEX post: 1
- 2026-12-04 05:14 PST COLLECT [REDESIGN-SERDES] rep grt: worst slack max 14.11  | gates:  | drc_rpt_lines 0

