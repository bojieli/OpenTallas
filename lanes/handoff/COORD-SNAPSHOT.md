# COORD snapshot 2026-12-07 05:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4d77994948b8
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 1016 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- s81 agent ? last post 2026-12-07 05:26 KIT-WAVE
- CODEX3-LEAFREP agent ? last post 2026-12-07 05:25 DIED
- OVERFLOW-STOP agent ? last post 2026-12-07 05:24 WATCH
- ATTEND agent ? last post 2026-12-07 05:23 QC-WATCH
- REPEAT-STOP agent ? last post 2026-12-07 05:22 NEEDS-ACTION
- KIT-WAVE agent ? last post 2026-12-07 05:22 WAIT-STATE
- SMELL-WATCH agent ? last post 2026-12-07 05:21 RENDER
- QC-WIDEN, agent ? last post 2026-12-07 05:18 WATCH
- qwen_compute agent ? last post 2026-12-07 05:17 KIT-WAVE
- CODEX2-LEAF74 agent ? last post 2026-12-07 05:17 STATE
- CBC-RULES-1119 agent ? last post 2026-12-07 05:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-07 05:15 STATE
- AUTO-CLEAN agent ? last post 2026-12-07 05:15 ALERT
- TABLE-AUTO agent ? last post 2026-12-07 05:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-07 05:07 STATE
- FLEET-TRIAGE agent ? last post 2026-12-07 05:04 DIED
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 05:02 DIED
- AUTO-CLOSE2 agent ? last post 2026-12-07 04:56 DEFECT
- NOPROG-FIX-1115 agent ? last post 2026-12-07 04:52 STATE
- hub-git-sync agent ? last post 2026-12-07 04:46 FLEET
- FLEET-WATCH-1015 agent ? last post 2026-12-07 04:45 NOTICE
- STACK-TOOLS agent ? last post 2026-12-07 04:43 WATCH
- CODEX3-HICHAIN agent ? last post 2026-12-07 04:38 DIED
- S81-LEAF-SVC agent ? last post 2026-12-07 04:36 DIED
- KV agent ? last post 2026-12-07 04:30 RESULT
- FLEET-OPS-R agent ? last post 2026-12-07 04:25 ALERT
- ac2watch, agent ? last post 2026-12-07 04:19 WATCH
- AUTO-CLOSE agent ? last post 2026-12-07 04:09 RESULT
- MERGE-QUEUE agent ? last post 2026-12-07 04:07 STATE
- DIE-S1-OTHERS agent ? last post 2026-12-07 04:04 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 03:58 HANDOVER
- DIE-ASSEMBLY agent ? last post 2026-12-07 03:48 WATCH
- qwen_kvsys agent ? last post 2026-12-07 03:47 KIT-WAVE
- SPINE-HARDCORE agent ? last post 2026-12-07 03:35 DIED
- S81-DISPATCH agent ? last post 2026-12-07 03:33 STATE
- FLEET-TRIAGE, agent ? last post 2026-12-07 03:10 FLEET
- HOLDGEN-1115 agent ? last post 2026-12-07 03:10 ALERT
- UNCLASSIFIED agent ? last post 2026-12-07 03:05 NEEDS-LANE
- PLATEAU-ACT agent ? last post 2026-12-07 02:34 PLATEAU-ACT
- KV-GATES agent ? last post 2026-12-07 02:33 WATCH

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 05:30 PST)
count_hourly (row 2026-12-07 05:05): signed any plan 643 | current plan 521 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: other flow error 138 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +137) · running 98 · cancelled (superseded) 62 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +61) · congestion 14 (s81sl_kv_leaf__t4, +13) · running (lint advisory) 13 (col_h10_r0_p4__t1__pv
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
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 558 taps in 3 types, 0 over 1650 sinks; insertion max 271 ps (p50 258, p90 267), skew max 52 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 141 taps in 1 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 6210 taps in 50 types, 15 over 1650 sinks; insertion max 634 ps (p50 456, p90 467), skew max 192 ps; oversized taps: ins max 495 ps, skew max 92 ps
- TAP-INSERTION s81_head: 39 taps in 2 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 05:05 | tolera L175.06/112 units0 free1430G | loved- L127.15/96 units45 free4830G | outgoi L89.07/96 units58 free3711G | renewe L117.60/96 units43 free4588G | civil- L124.94/96 units51 free3767G | mighty L87.10/96 units47 free4303G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   83G  82% /
    05:30:25 up 44 days,  1:10, 189 users,  load average: 148.77, 156.94, 163.83

## ot-run status
    ot-run status: localhost admits 101 GB (avail 352, reserve 0, fresh 0, peak 782.3) load 149/112 run 56 threads 436/112 root 82% scratch 1405 GB
    epyc7 admits 44 GB (avail 216, reserve 0, fresh 0, peak 135.1) load 135/96 run 45 threads 444/96 root 55% scratch 4797 GB
    epyc8 admits 36 GB (avail 212, reserve 0, fresh 0, peak 239.4) load 118/96 waiters 1:48 GB oldest 12.0 h run 76 threads 574/96 root 68% scratch 3690 GB
    epyc9 admits 185 GB (avail 359, reserve 0, fresh 0, peak 27.1) load 129/96 run 42 threads 346/96 root 45% scratch 4584 GB
    epyc10 admits 49 GB (avail 150, reserve 0, fresh 0, peak 73) load 111/96 run 48 threads 360/96 root 67% scratch 3766 GB
    epyc13 admits 211 GB (avail 400, reserve 0, fresh 0, peak 75.8) load 109/96 run 44 threads 386/96 root 36% scratch 4280 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 724 min - /home/ubuntu: 05:27 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 05:25:20 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/ot_s81sl_leaf__t54__cl501e5681: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row ot_s81sl_leaf__t54__cl501e5681 is DRAFT: no relaunch / first attempt 
    2026-12-07 05:25:20 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/ot_s81sl_leaf__t54__cl501e5681: DESIGN-SAME-INPUT: attempt 6 ended ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT
    2026-12-07 05:25:36 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 1063 (every 3, rt tools:7e9dfe): last measurement reused
    2026-12-07 05:26:33 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 56.7s (after 74 launch(es))
    2026-12-07 05:26:40 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-07 05:26:50 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 13: hbm/* 3 [owner (die lane KIT-WAVE-3), 35.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 35.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-07 05:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-07 05:15 PST SMELL [SMELL-WATCH -> CODEX3-HICHAIN; cc COORD] 2 kit-class(es): ot_s81sl_leaf__t11 3_5_place_dp [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t11-stretch-200-place-direct/kit/gen/ot_s81sl_leaf__t11/smell_review/3_5_place_dp-1207-0515PST (rendering) | ot_s81sl_leaf__t69 4_1_cts [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/op
- 2026-12-07 05:16 PST SMELL [SMELL-WATCH -> CODEX3-KVPC; cc COORD] 3 kit-class(es): kit 4_1_cts [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc_resume8/registered_corridors_exact_pcc/kit/smell_review/4_1_cts-1207-0515PST (rendering) | kit 4_1_cts [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/COD
- 2026-12-07 05:16 PST SMELL [SMELL-WATCH -> CODEX3-SPINE; cc COORD] 1 kit-class(es): ot_s81_spine_h9r0a__t1 5_1_grt [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0a/recut/gen/ot_s81_spine_h9r0a__t1/smell_review/5_1_grt-1207-0515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-07 05:17 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 05:17 PST KIT-WAVE [s81] -> S81 die owner (COORD): 11 event(s): gunit__t1 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c7 (207.84, 216.032) over macro dsdv_gunit_l1f_bf#10 [207.468, 190.092, 639.468, 406.092]); ot_s81sl_leaf__t32 PREFLIGHT-ADVISORY macro_channels 1 (macro column 3 x[1322.03,1436.51]: E vertical channel 2.052 um < 10.8); ot_s81sl_leaf__t32 FAIL INFRA (infra @place: KW_P
- 2026-12-07 05:17 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q00__cl622f65d2 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_comput
- 2026-12-07 05:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 05:17 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 tcl [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 05:17 PST SMELL [SMELL-WATCH -> DIE-S1-OTHERS; cc COORD] 1 kit-class(es): tiles plan [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 05:18 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 05:18 PST SMELL [SMELL-WATCH -> SPINE-HARDCORE; cc COORD] 1 kit-class(es): kit 5_2_route [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0a/kit/gen/ot_s81_spine_h9r0a__t1/smell_review/5_2_route-1207-0515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT canc
- 2026-12-07 05:18 PST SMELL [SMELL-WATCH -> KV-INT-R3, BLK-KV-SOFTRST, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v3 2_1_floorplan [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc_v3-2596951-2_1_floorplan-1207-0515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep 
- 2026-12-07 05:18 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 7 kit-class(es): kv3_pc__cl254f2e73 4_1_cts [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc__cl254f2e73__r8b421e514-825-4_1_cts-1207-0515PST (rendering) | kv3_pc_v1__cl7f648944 3_3_place_gp [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scr
- 2026-12-07 05:19 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 4 kit-class(es): kv3_pc__cl5a95b461 3_5_place_dp [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_pc__cl5a95b461__r85c02c25c_1207004958/gen/kv3_pc__cl5a95b461__r85c02c25c/smell_revie
- 2026-12-07 05:19 PST SMELL [SMELL-WATCH -> KV-INT-R3, noprog-review, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl7f648944 4_1_cts [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/ap-render-dpkit-kv3_pc_v1__cl7f648944__r-4_1_cts-1207-0515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now
- 2026-12-07 05:20 PST SMELL [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 kit-class(es): cbf_q00_s2 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b345/gen/cbf_q00_s2/smell_review/4_1_cts-1207-0515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT can
- 2026-12-07 05:20 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 kit-class(es): dsdv_slice_kv512_C__t1 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-dsdv_slice_kv512_C__t1-57995-3_5_place_dp-1207-0515PST (rendering) | svc_hi_dsdv_svc_rs__t3_rs 3_5_place_dp [SILENT] epyc8: log silent 1.1 h (> 1 h); r
- 2026-12-07 05:21 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-VIEWFIX, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_spn PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-VIEWFIX/hd_spn_1207041202/gen/hd_spn/vis_review/place-gp-1207-0500PST (floorplan.png, density.png, SMELL.txt with the GRT
- 2026-12-07 05:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 278 containers {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 209, 'NO-DATA': 41, 'EXCLUDED': 3, 'PROGRESS': 18, 'END-EARLY': 1, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t73 3_3_place_gp [NO-PROGRESS: overflow best 0.2971 vs 0.3029 before window: < 2 % in 6 h]
- 2026-12-07 05:22 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t54__cl501e5681 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (2 causes: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 4 earlier attempt(s) not in the ledger): PLAN item for th
- 2026-12-07 05:22 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold col3-pg-omission-33aebeb712-1201: S81-BIND/S81-PUB-R5: carried measured adopted COL3 omissions onto FormG2g. Release each exact parent after native 46/46 floorplan connectivity and route 
- 2026-12-07 05:23 PST QC-WATCH [ATTEND]
- 2026-12-07 05:24 PST WATCH [OVERFLOW-STOP] STOPPED mighty-parakeet dpkit-ot_s81sl_leaf__t1-2644962 unit=oth-ubuntu-1203129-1796631615 kit=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t1/attempt_4/gen/ot_s81sl_leaf__t1 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t1 rule=FINAL_OVERFLOW overflow=7513 hot=(817,860)-(860,903)um share
- 2026-12-07 05:25 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-2356411-1796649018 on outgoing-giraffe: rc=1 after 895 s, ended 13:25:09 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-fixed-native-rcx/timing.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-fixed-native-rcx -- env KIT=/srv/opentall | class=DESIGN-FAIL cause=OT-
- 2026-12-07 05:26 PST KIT-WAVE [s81] -> S81 die owner (COORD): 5 event(s): col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1148.9) over macro ot_v41_bf_col3_c#18 [786.348, 993.612, 994.596, 1192.332]); col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 AUTO-GEOM PASS, ROUTE held: WAIT-STRUCTURE: route hold col3-pg-omission-33aebeb712-1201: S81-BIND/S81-PUB-

