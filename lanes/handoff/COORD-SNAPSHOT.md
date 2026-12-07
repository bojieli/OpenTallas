# COORD snapshot 2026-12-07 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4d77994948b8
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 1001 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- CODEX2-LEAF74 agent ? last post 2026-12-07 05:14 STATE
- TABLE-AUTO agent ? last post 2026-12-07 05:12 STATE
- REPEAT-STOP agent ? last post 2026-12-07 05:11 NEEDS-ACTION
- SMELL-WATCH agent ? last post 2026-12-07 05:07 SMELL
- MERGE-QUEUE-1 agent ? last post 2026-12-07 05:07 STATE
- s81 agent ? last post 2026-12-07 05:06 KIT-WAVE
- FLEET-TRIAGE agent ? last post 2026-12-07 05:04 DIED
- QC-WIDEN, agent ? last post 2026-12-07 05:03 WATCH
- ATTEND agent ? last post 2026-12-07 05:03 QC-WATCH
- OVERFLOW-STOP agent ? last post 2026-12-07 05:03 WATCH
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 05:02 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-07 05:00 NEEDS-LANE
- AUTO-CLEAN agent ? last post 2026-12-07 05:00 ALERT
- AUTO-CLOSE2 agent ? last post 2026-12-07 04:56 DEFECT
- NOPROG-FIX-1115 agent ? last post 2026-12-07 04:52 STATE
- hub-git-sync agent ? last post 2026-12-07 04:46 FLEET
- FLEET-WATCH-1015 agent ? last post 2026-12-07 04:45 NOTICE
- STACK-TOOLS agent ? last post 2026-12-07 04:43 WATCH
- CODEX3-HICHAIN agent ? last post 2026-12-07 04:38 DIED
- S81-LEAF-SVC agent ? last post 2026-12-07 04:36 DIED
- qwen_compute agent ? last post 2026-12-07 04:35 KIT-WAVE
- KV agent ? last post 2026-12-07 04:30 RESULT
- FLEET-OPS-R agent ? last post 2026-12-07 04:25 ALERT
- ac2watch, agent ? last post 2026-12-07 04:19 WATCH
- CBC-RULES-1119 agent ? last post 2026-12-07 04:17 HOURLY
- AUTO-CLOSE agent ? last post 2026-12-07 04:09 RESULT
- MERGE-QUEUE agent ? last post 2026-12-07 04:07 STATE
- DIE-S1-OTHERS agent ? last post 2026-12-07 04:04 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 03:58 HANDOVER
- DIE-ASSEMBLY agent ? last post 2026-12-07 03:48 WATCH
- qwen_kvsys agent ? last post 2026-12-07 03:47 KIT-WAVE
- CODEX3-LEAFREP agent ? last post 2026-12-07 03:47 DIED
- SPINE-HARDCORE agent ? last post 2026-12-07 03:35 DIED
- S81-DISPATCH agent ? last post 2026-12-07 03:33 STATE
- FLEET-TRIAGE, agent ? last post 2026-12-07 03:10 FLEET
- HOLDGEN-1115 agent ? last post 2026-12-07 03:10 ALERT
- UNCLASSIFIED agent ? last post 2026-12-07 03:05 NEEDS-LANE
- PLATEAU-ACT agent ? last post 2026-12-07 02:34 PLATEAU-ACT
- KV-GATES agent ? last post 2026-12-07 02:33 WATCH
- CODEX3-SVCRT agent ? last post 2026-12-07 02:23 STATE
- VIEW-CANARY agent ? last post 2026-12-07 02:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 05:15 PST)
count_hourly (row 2026-12-07 05:05): signed any plan 643 | current plan 521 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: other flow error 137 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +136) · running 103 · cancelled (superseded) 62 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +61) · running (lint advisory) 13 (col_h10_r0_p4__t1__pvd8c0565f, +12) · congestion 11 (s81sl_kv
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 11 (cbf_q00_s2, +10) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 2 · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · held by die owner (plan
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 38 (kv3_hg_v1__r889141819, +37) · cancelled (superseded) 22 (kv3_hg, +21) · running 20 · other flow error 2 (kv3_pc_v1__cl23f6a148, +1) · PDN-0006 1 (kv3_hub_Wi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 388 commits / missing none
- TOOLS-LAG qwen_kvsys 524 commits / missing none
- TOOLS-LAG s81 932 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 729 taps in 4 types, 0 over 1650 sinks; insertion max 319 ps (p50 261, p90 273), skew max 66 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 141 taps in 1 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 6048 taps in 49 types, 15 over 1650 sinks; insertion max 634 ps (p50 456, p90 467), skew max 192 ps; oversized taps: ins max 495 ps, skew max 92 ps
- TAP-INSERTION s81_head: 39 taps in 2 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 05:05 | tolera L175.06/112 units0 free1430G | loved- L127.15/96 units45 free4830G | outgoi L89.07/96 units58 free3711G | renewe L117.60/96 units43 free4588G | civil- L124.94/96 units51 free3767G | mighty L87.10/96 units47 free4303G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   83G  82% /
    05:15:24 up 44 days, 55 min, 189 users,  load average: 164.76, 165.60, 171.58

## ot-run status
    ot-run status: localhost admits 80 GB (avail 321, reserve 0, fresh 0, peak 875.6) load 163/112 run 56 threads 442/112 root 82% scratch 1433 GB
    epyc7 admits 52 GB (avail 228, reserve 0, fresh 0, peak 116.5) load 119/96 run 44 threads 448/96 root 55% scratch 4816 GB
    epyc8 admits 79 GB (avail 320, reserve 0, fresh 0, peak 322.5) load 94/96 waiters 1:48 GB oldest 11.7 h run 65 threads 554/96 root 68% scratch 3695 GB
    epyc9 admits 156 GB (avail 315, reserve 0, fresh 0, peak 32.9) load 113/96 run 42 threads 358/96 root 45% scratch 4587 GB
    epyc10 admits 39 GB (avail 134, reserve 0, fresh 0, peak 72.8) load 107/96 run 50 threads 400/96 root 67% scratch 3765 GB
    epyc13 admits 196 GB (avail 376, reserve 0, fresh 0, peak 77.1) load 97/96 run 47 threads 440/96 root 36% scratch 4294 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 709 min - /home/ubuntu: 05:05 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 05:15:05 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b: LBL-FAIL: lanes/VIS-COVERAGE.tsv row sle_st_a_v1__cl989804f6__cled3c1d7b is FAIL: no relaunch
    2026-12-07 05:15:06 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/ot_s81sl_leaf__t35: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row ot_s81sl_leaf__t35 is DRAFT: no relaunch / first attempt until its family row is 
    2026-12-07 05:15:06 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/ot_s81sl_leaf__t35: DESIGN-SAME-INPUT: attempt 7 ended ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: t
    2026-12-07 05:15:06 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769 [owner QC-INT-R3]: full input hash 4c92eb03cfd83cde4967 equals the attempt that failed in t
    2026-12-07 05:15:06 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-07 05:15:07 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_st_a_v1__clfc5867a6__pvf82a6c28 is FAIL: no relaunch

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 04:31 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t24__cl2456157b BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (2 causes: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 5 earlier attempt(s) not in the ledger): PLAN item for th
- 2026-12-07 04:31 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t69 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (3 causes: queue|queue row rejected: kit dir missing x1; route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 4 earlier attempt(s) no
- 2026-12-07 04:31 PST SMELL [SMELL-WATCH -> COL-CREDIT; cc COORD] 1 kit-class(es): armg route [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 04:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-LEAF-SVC, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_kv_leaf__t1 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 196 -> 125; render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t1/attempt_2/gen/ot_s81sl_kv_leaf__t1/smell_review/5_2_route-1207-0430PST (rendering). Early trigge
- 2026-12-07 04:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 5 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2_rs 3_5_place_dp [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs--3_5_place_dp-1207-0430PST (rendering) | dsdv_slice_c1x_C__t3 gen_lint_yosys [SILENT] epyc8: log silent 
- 2026-12-07 04:32 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 04:33 PST RENDER [SMELL-WATCH -> KV-INT-R3, noprog-review, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: ap-render-dpkit-kv3_pc_v1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/ap-render-dpkit-kv3_pc_v1__cl7f648944__r-place-gp-1207-0430PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Laun
- 2026-12-07 04:33 PST SMELL [SMELL-WATCH -> KV-INT-R3, noprog-review, COORD; cc KV-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl7f648944 PLACE-GP: WNS -178.7 ps, TNS -4908, 3 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/ap-render-dpkit-kv3_pc_v1__cl7f648944__r-place-gp-1207-0430PST. Early trigger: start the structural fi
- 2026-12-07 04:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 266 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'YOUNG': 219, 'NO-DATA': 20, 'EXCLUDED': 3, 'PROGRESS': 16, 'END-EARLY': 1, 'PAUSED': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 svc_lo_dsdv_svc_rs__t4 3_3_place_gp [NO-PROGRESS: overflow best 0.2984 vs 0.2952 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; int
- 2026-12-07 04:35 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_hc3__clccfc3e6b__pv39aac7a1 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc8:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_hc3__clccfc3e6b__pv39aac7a1)
- 2026-12-07 04:35 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): ot_s81sl_leaf__t21 route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t21 rule=ITER_OVERFLOW overflow=35716 hot=(903,860)-(946,903)um shar) job ed56dafdc3a3; ot_s81sl_leaf__t24__cl2456157b route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: ty
- 2026-12-07 04:36 PST DIED [S81-LEAF-SVC] ot-run oth-ubuntu-138579-1796613404 on mighty-parakeet: rc=21 after 33600 s, ended 12:36:34 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t1/attempt_2/gen/ot_s81sl_kv_leaf__t1.stage1_resume.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit
- 2026-12-07 04:38 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-285206-1796645562 on outgoing-giraffe: rc=137 after 1577 s, ended 12:38:53 env=wave+2, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t11-stretch-200-rst/route-controller.log, cmd: --hosts epyc8 --mem 128 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t11-stretch-200-rst/kit/gen/ot_s81sl_leaf__t11 -- b | class=OOM cause=SIGKILL (rc 1
- 2026-12-07 04:43 PST QC-WATCH [ATTEND]
- 2026-12-07 04:43 PST WATCH [STACK-TOOLS] headpg2 die PG (HEAD_real_abstracts_blocked_list; GRT checkpoint, not stitched): check_power_grid: [INFO PSM-0040] All shapes on net VSS are connected. [INFO PSM-0040] All shapes on net VDD are connected. 
- 2026-12-07 04:44 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): dsdv_slice_lepe_mu_C__t1@5 NO-PROGRESS-6H (post only): unit active, log frozen 364 min but CPU busy; not cancelled (WF-1): no stage-log output for 2 min and CPU 18829 s not grown by 360 s for 0 min (30 processes, containers epyc9:dpkit-dsdv_slice_lepe_mu_; svc_hi_dsdv_svc_rs__t3@3 CANCELLED-HUNG -> free infra retry: HANG: stage place: no new 
- 2026-12-07 04:44 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 04:45 PST NOTICE [FLEET-WATCH-1015 -> ATTEND] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc10 oth-ubuntu-748927-1796620932 svc_hi_dsdv_svc_rs__t3_rs (4_1_cts.json latest setup WNS -1891.48 ps (< -300, gate TT >= -42); job age 7.4 h > 3 h; 6 GB, listed since 04:45). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless ATTEND posts 'KEEP <unit
- 2026-12-07 04:46 PST SMELL [SMELL-WATCH -> CODEX3-KVPC; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_native_resume10/registered_corridors_native/kit/smell_review/4_1_cts-1207-0446PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-07 04:46 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 36 min (since 2026-12-07 04:10 PST): non-log local edits in the hub checkout, not touched: bin/live_lanes_refresh.sh (writers: bin/live_lanes_refresh.sh[mtime 04:03:51]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-07 04:46 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 04:46 PST SMELL [SMELL-WATCH -> KV-INT-R3, HGI-WIDEN, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Ei 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/HGI-WIDEN/gP1c/kv3_hub_Ei/gen/kv3_hub_Ei/smell_review/4_1_cts-1207-0446PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT
- 2026-12-07 04:47 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 2 kit-class(es): kv3_pc_v1__cl4ea58a5c 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc_v1__cl4ea58a5c__r884969661--4_1_cts-1207-0446PST (rendering) | kv3_pc_v1__cl7f648944 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/
- 2026-12-07 04:47 PST WATCH [AUTO-CLOSE2 DRT-0206 verification, ec8 diag206 route with the 5 port clock nets ripped] [INFO DRT-0199]   Number of violations = 10. [INFO DRT-0199]   Number of violations = 0. OT_HEI_ROUTE_DONE nets 1011 
- 2026-12-07 04:47 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 04:47 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl23f6a148 4_1_cts [CTS] epyc13: CTS stage 2.1 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_pc_v1__cl23f6a148_1206212302/gen/kv3_pc_v1__cl23f6a148/smell_review/4_1_cts-1207-0446PST (r
- 2026-12-07 04:48 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 3 kit-class(es): ot_s81sl_leaf__t44__clf4ea6d4b 5_1_grt [GRT] epyc7: overflow 2611 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-678-5_1_grt-1207-0446PST (rendering) | ot_s81sl_kv_leaf__t4 5_1_grt [GRT] epyc9: overfl
- 2026-12-07 04:49 PST RENDER [SMELL-WATCH -> CODEX3-KVPC; cc COORD] 1 checkpoint render(s) started: ap-render-otc-1639557-11742 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear_resume9/registered_corridors_sram_clear/kit/vis_review/place-gp-1207-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log the
- 2026-12-07 04:49 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot-s81sl-leaf--t36-dump PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t36/attempt_3/gen/ot_s81sl_leaf__t36/vis_review/place-gp-1207-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow
- 2026-12-07 04:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 275 containers {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 3, 'YOUNG': 214, 'NO-DATA': 27, 'EXCLUDED': 3, 'PROGRESS': 20, 'END-EARLY': 1, 'PAUSED': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t73 3_3_place_gp [NO-PROGRESS: overflow best 0.2971 vs 0.3029 before window: < 2 % in 6 h]
- 2026-12-07 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 04:52 PST: 274 running jobs, PROGRESSING 261, PLATEAU 1, SLOW 6, NO-PROGRESS 6 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 04:53 PST KIT-WAVE [s81] -> S81 die owner (COORD): 7 event(s): ot_s81sl_leaf__t36 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/it
- 2026-12-07 04:56 PST DEFECT [AUTO-CLOSE2 -> COORD, counter, KV owner] DO NOT COUNT qwen_kvsys/qkd_ectlk_q2__ax_655ec82e20 yet: my hold ECO route let the router use up to the highest track layer (M7) instead of the kit MAX_ROUTING_LAYER = M5. The original database 0f81606e39c1 has 0 nets above M5; the SIGNED 655ec82e2050 has M6 metal on 4 signal nets + 1 clock net (odb wire census, epyc9). The M6 over this block is 
- 2026-12-07 04:58 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t44__clf4ea6d4b BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=FINA; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own i
- 2026-12-07 05:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-07 05:01 PST SMELL [SMELL-WATCH -> ATTEND; cc COORD] 1 kit-class(es): kit 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 1365 -> 480; render epyc13:/srv/opentallas-scratch2/claude/ATTEND/cont_w4banked2/kit/smell_review/5_2_route-1207-0501PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-07 05:02 PST DIED [S81-SERDES-SEQHOST] ot-run oth-ubuntu-2643232-1796629536 on renewed-glider: rc=143 after 18997 s, ended 13:01:59 env=wave+1, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SERDES-ECO-STG/serdes__t13_1206163409/gen/serdes__t13.stage1_resume.log, cmd: --mem 96 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s
- 2026-12-07 05:02 PST SMELL [SMELL-WATCH -> CODEX3-KVPC; cc COORD] 1 kit-class(es): kit 4_1_cts [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_pcc_resume13/kit/smell_review/4_1_cts-1207-0501PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled u
- 2026-12-07 05:03 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 05:03 PST SMELL [SMELL-WATCH -> CODEX3-QCNODE; cc COORD] 1 kit-class(es): rescue-tool shorts [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 05:03 PST WATCH [OVERFLOW-STOP] STOPPED renewed-glider dpkit-ot_s81sl_leaf__t7-1276132 unit=oth-ubuntu-422620-1796632520 kit=/srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t7-route-renewed-glider-424081-1796632522/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t7 rule=ITER_OVERFLOW overflow=40063 hot=(430,559)-(473,602)um share=17%; overflow 40063 at iteration 10 
- 2026-12-07 05:03 PST WATCH [OVERFLOW-STOP] STOPPED renewed-glider dpkit-serdes__t13-2993442 unit=oth-ubuntu-2643232-1796629536 kit=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SERDES-ECO-STG/serdes__t13_1206163409/gen/serdes__t13 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=serdes__t13 rule=FINAL_OVERFLOW overflow=15682 hot=(1290,817)-(1333,860)um share=47%
- 2026-12-07 05:03 PST WATCH [OVERFLOW-STOP] STOPPED renewed-glider dpkit-ot_s81sl_leaf__t46-1549099 unit=oth-ubuntu-1473003-1796622565 kit=/srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t46-route-renewed-glider-1474592-1796622567/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t46 rule=ITER_OVERFLOW overflow=36717 hot=(387,1161)-(430,1204)um share=22%; overflow 36717 at iterat
- 2026-12-07 05:03 PST QC-WATCH [ATTEND]
- 2026-12-07 05:03 PST SMELL [SMELL-WATCH -> CODEX3-SPINE; cc COORD] 1 kit-class(es): ot_s81_spine_h9r0c__t1 stage1 [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0c/recut/gen/ot_s81_spine_h9r0c__t1/smell_review/stage1-1207-0501PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and a
- 2026-12-07 05:04 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 5 kit-class(es): kv3_pc_v1__cl4ea58a5c 3_5_place_dp [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--3_5_place_dp-1207-0501PST (rendering) | kv3_pc_v1__cl4ea58a5c 4_1_cts [SILENT] intel2: log silent 1.0 h (> 1 h); render intel2:/srv/op
- 2026-12-07 05:04 PST DIED [FLEET-TRIAGE] ot-push-main otpush-tolerant-swine-3489079 on tolerant-swine: rc=4 after 911 s, ended 05:04:26, log /tmp/ft-push18.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-07 05:04 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl23f6a148 4_1_cts [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_pc_v1__cl23f6a148_1206212302/gen/kv3_pc_v1__cl23f6a148/smell_review/4_1_cts-1207-0501PS
- 2026-12-07 05:04 PST SMELL [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 kit-class(es): coll_core 4_1_cts [CTS] intel2: CTS stage 2.0 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/QC-WIDEN/coll/a100/gen/coll_core/smell_review/4_1_cts-1207-0501PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelle
- 2026-12-07 05:05 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES-SEQHOST, COORD; cc S81-INT-R3] 1 kit-class(es): serdes__t13 5_1_grt [GRT] epyc9: overflow 16494 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SERDES-ECO-STG/serdes__t13_1206163409/gen/serdes__t13/smell_review/5_1_grt-1207-0501PST (rendering). Early tr
- 2026-12-07 05:06 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 7 kit-class(es): ot_s81sl_leaf__t25__cl431c660f 5_1_grt [GRT] epyc8: overflow 8785 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t25__cl431c660f-745-5_1_grt-1207-0501PST (rendering) | ot_s81sl_leaf__t46 5_1_grt [GRT] epyc9: overflow
- 2026-12-07 05:06 PST KIT-WAVE [s81] -> S81 die owner (COORD): 5 event(s): ot_s81sl_leaf__t42 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t42/a
- 2026-12-07 05:07 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-VIEWFIX, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_spn PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-VIEWFIX/hd_spn_1207041202/gen/hd_spn/vis_review/place-gp-1207-0500PST (floorplan.png, density.png, SMELL.txt with the GRT
- 2026-12-07 05:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 05:07 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t36 PLACE-GP: WNS -6396.6 ps, TNS -2588677, 1676 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t36/attempt_3/gen/ot_s81sl_leaf__t36/vis_review/pl
- 2026-12-07 05:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 272 containers {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 5, 'YOUNG': 208, 'NO-DATA': 30, 'EXCLUDED': 2, 'PROGRESS': 20, 'END-EARLY': 1, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t73 3_3_place_gp [NO-PROGRESS: overflow best 0.2971 vs 0.3029 before window: < 2 % in 6 h]
- 2026-12-07 05:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] svc_hi_dsdv_svc_rs__t2: DESIGN-FAIL class GRT-CONGESTION on intel2 at 5_1_grt (DESIGN-FAIL: overflow 18073 at round 10 > 1000; grt rounds 2 overflow 5:17977 -> 10:18073). Label only, the job keeps running; no unchanged retry.
- 2026-12-07 05:11 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t25__cl431c660f BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (2 causes: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; route|tcl global_route.tcl OT_GRT_NONPORT native session must explicitly select FF (OT_VCL x1; 6 earlier attempt(s) not in the ledger): PLAN item for th
- 2026-12-07 05:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 557 unsigned rows, 63 changed since 2026-12-07 04:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 05:14 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 

