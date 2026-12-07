# COORD snapshot 2026-12-07 03:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c7fce0e5e2ef
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 866 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 66 live
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 02:58 NEEDS-LANE
- s81 agent ? last post 2026-12-07 02:58 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 02:58 KIT-WAVE
- STACK-TOOLS agent ? last post 2026-12-07 02:58 WATCH
- DIE-ASSEMBLY agent ? last post 2026-12-07 02:58 STATUS
- S81-DISPATCH agent ? last post 2026-12-07 02:57 STATE
- FLEET-TRIAGE agent ? last post 2026-12-07 02:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-07 02:52 STATE
- OVERFLOW-STOP agent ? last post 2026-12-07 02:51 WATCH
- qwen_kvsys agent ? last post 2026-12-07 02:49 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-07 02:47 SMELL
- QC-WIDEN, agent ? last post 2026-12-07 02:47 WATCH
- CODEX2-LEAF74 agent ? last post 2026-12-07 02:47 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-07 02:45 STATE
- ATTEND agent ? last post 2026-12-07 02:42 DIED
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 02:37 DIED
- REPEAT-STOP agent ? last post 2026-12-07 02:35 NEEDS-ACTION
- KV agent ? last post 2026-12-07 02:34 STATE
- PLATEAU-ACT agent ? last post 2026-12-07 02:34 PLATEAU-ACT
- KV-GATES agent ? last post 2026-12-07 02:33 WATCH
- CODEX3-SVCRT agent ? last post 2026-12-07 02:23 STATE
- CODEX3-HICHAIN agent ? last post 2026-12-07 02:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-07 02:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-07 02:17 ALERT
- ac2watch, agent ? last post 2026-12-07 02:16 WATCH
- TABLE-AUTO agent ? last post 2026-12-07 02:12 STATE
- AUTO-CLOSE agent ? last post 2026-12-07 02:11 RESULT
- MERGE-QUEUE-1 agent ? last post 2026-12-07 02:07 STATE
- AUTO-CLOSE2 agent ? last post 2026-12-07 02:03 HANDOVER
- MERGED-TOKEN agent ? last post 2026-12-07 02:02 RESULT
- UNCLASSIFIED agent ? last post 2026-12-07 02:01 NEEDS-LANE
- FLOW-GUARD agent ? last post 2026-12-07 02:00 ALERT
- ORPHANS agent ? last post 2026-12-07 01:53 WATCH
- DIE-ASSEMBLY, agent ? last post 2026-12-07 01:50 STATUS
- CODEX-AN agent ? last post 2026-12-07 01:48 DIED
- PV-WIDEN agent ? last post 2026-12-07 01:37 WATCH
- WIDEN-BIND agent ? last post 2026-12-07 01:36 DIED
- CODEX3-PAIRABS agent ? last post 2026-12-07 01:34 DIED
- S81-DISPATCH, agent ? last post 2026-12-07 01:30 CONSOLIDATED
- LAYERS2 agent ? last post 2026-12-07 01:29 WATCH
- ATTEND/QC agent ? last post 2026-12-07 01:23 NOTE
- CODEX3-KVPC agent ? last post 2026-12-07 01:22 HANDOVER
- HGI-WIDEN agent ? last post 2026-12-07 01:19 WATCH
- ONE-CLK agent ? last post 2026-12-07 01:16 WATCH
- DIE-S1-OTHERS agent ? last post 2026-12-07 01:15 DIED
- CONG-CLASS agent ? last post 2026-12-07 01:14 WATCH
- LAYERS-M10M11 agent ? last post 2026-12-07 01:08 WATCH
- CODEX3-COLHOLD agent ? last post 2026-12-07 01:04 STATE
- HG-WIDEN agent ? last post 2026-12-07 01:03 WATCH
- STRETCH agent ? last post 2026-12-07 00:58 PROOF
- CODEX3-QCNODE agent ? last post 2026-12-07 00:56 DIED
- QC-DRTMASS agent ? last post 2026-12-07 00:54 CORRECTION
- S81-LEAF-SVC agent ? last post 2026-12-07 00:51 DIED
- DIE-SIZE agent ? last post 2026-12-07 00:50 NOTE
- S81-WIDEN agent ? last post 2026-12-07 00:50 STATE
- FLEET-OPS-R agent ? last post 2026-12-07 00:44 ALERT
- CODEX3-QCSEAM agent ? last post 2026-12-07 00:43 DIED
- GAP-AUDIT agent ? last post 2026-12-07 00:30 RESULT
- CODEX3-LEAFREP agent ? last post 2026-12-07 00:30 DIED
- KV-DIEPLAN-R agent ? last post 2026-12-07 00:29 NOTE
- CODEX3-HEADCLK agent ? last post 2026-12-07 00:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-07 00:25 NEEDS-ACTION
- TOOL-DIEPG agent ? last post 2026-12-07 00:22 RESULT
- AUTO-CLEAN agent ? last post 2026-12-07 00:15 ALERT
- s81_head agent ? last post 2026-12-07 00:11 KIT-WAVE
- MERGE-QUEUE agent ? last post 2026-12-07 00:08 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 03:00 PST)
count_hourly (row 2026-12-07 02:05): signed any plan 643 | current plan 521 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: other flow error 134 (col_h10_r0_p4__t1__pv07945c1e, +133) · running 131 · cancelled (superseded) 46 (col_h9_r0_p6__t1__pv0012ba28, +45) · running (lint advisory) 13 (col_h10_r0_p4__t1__pvd8c0565f, +12) · macro placement 8 (svc_lo_dsdv_svc_rs__t1, +7) ·
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 11 (cbf_q00_s2, +10) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 2 · signed (count pending) 1 (cbx_q10__cl89936551) · kit_rtl 1 (sle_ctl__cla4f6f12f) · held by die owner (plan event pen
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 30 (kv3_hg_v1__r889141819, +29) · running 20 · cancelled (superseded) 19 (kv3_hg, +18) · other flow error 9 (kv3_hgi_v1__cl141fc26e, +8) · kit_rtl 3 (kv3_hgi, +2) · PDN-0006 1 (kv3_hub_Wi) · infra (relaunch queued) 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 374 commits / missing none
- TOOLS-LAG qwen_kvsys 534 commits / missing none
- TOOLS-LAG s81 918 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 501 taps in 3 types, 0 over 1650 sinks; insertion max 331 ps (p50 266, p90 282), skew max 70 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81: 2690 taps in 23 types, 12 over 1650 sinks; insertion max 608 ps (p50 456, p90 467), skew max 182 ps; oversized taps: ins max 495 ps, skew max 92 ps
- TAP-INSERTION s81_head: 39 taps in 2 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 02:05 | tolera L60.13/112 units0 free1173G | loved- L196.67/96 units65 free4928G | outgoi L157.52/96 units58 free3730G | renewe L206.30/96 units63 free4609G | civil- L194.55/96 units63 free3876G | mighty L231.40/96 units49 free3793G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   83G  82% /
    03:00:26 up 43 days, 22:40, 176 users,  load average: 113.98, 106.71, 92.39

## ot-run status
    ot-run status: localhost admits 191 GB (avail 492, reserve 0, fresh 0, peak 1010.9) load 114/112 run 39 threads 414/112 root 82% scratch 1479 GB
    epyc7 admits 9 GB (avail 144, reserve 0, fresh 0, peak 53.9) load 198/96 run 59 threads 544/96 root 55% scratch 4894 GB
    epyc8 admits 75 GB (avail 310, reserve 0, fresh 0, peak 300) load 170/96 waiters 1:48 GB oldest 9.5 h run 57 threads 526/96 root 68% scratch 3715 GB
    epyc9 admits 27 GB (avail 117, reserve 0, fresh 0, peak 91.1) load 199/96 run 65 threads 566/96 root 45% scratch 4558 GB
    epyc10 HELD (FAIRSHARE-MEM 51 GB available at 2026-12-07 02:46:48: no NEW job until 128 GB (running jobs untouched; delete this line to release))
    epyc13 admits 249 GB (avail 458, reserve 0, fresh 0, peak 40.2) load 177/96 run 40 threads 410/96 root 35% scratch 3996 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 574 min - /home/ubuntu: 02:58 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 02:59:25 PST AUTOPILOT: SUBMIT b6bd52de9ef6 s81/col_h9_r2__t1__clce45cab5__pvdc7d4221 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r2_
    2026-12-07 02:59:29 PST AUTOPILOT: SUBMIT 76edce749856 s81/dsdv_slice_c1x_C__t10 epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t10/atte
    2026-12-07 02:59:37 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 11: hbm/* 3 [owner (die lane KIT-WAVE-3), 32.7 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 32.7 h, FLAGGED N
    2026-12-07 02:59:48 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97@4 units ['ap-501ba0467dcb-a1']  containers [none] reclaim [kept (no reclaim)]: STRUCT-STOP STRU
    2026-12-07 03:00:22 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h10_r0_p1__t1__cl574cc59d__pv67036687@4 units ['ap-0abc69682129-a1']  containers [none] reclaim [kept (no reclaim)]: STRUCT-STOP STRU
    2026-12-07 03:00:27 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f@4 units ['kw-s81-colh10r0p1t1cl574cc59dpvb095-4-24021', 'kwp-2360cf19e51f441c2bdb']  containers

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 02:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 39 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_kvsys/kv3_astk, qwen_kvsys/qkd_hr_cdc_
- 2026-12-07 02:17 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 02:18 PST HANDOVER [FAIL-ROUTE-1115 -> KV-DIEPLAN-R, COORD] FAIL-CLASS 5d6ab30b76 owner KV-DIEPLAN-R qwen_kvsys/gen/PLAN core view has no recipe / unambiguous port map in the plan @: open 1110 min, owner chain KV-EA2 > KV-DIEPLAN-R: qkd_ahub. You inherit this class from KV-EA2: post RESULT or ACK naming 5d6ab30b76 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-07 02:18 PST HANDOVER [FAIL-ROUTE-1115 -> KV-DIEPLAN-R, COORD] FAIL-CLASS 5087899fc4 owner KV-DIEPLAN-R qwen_kvsys/gen/PLAN core view has no recipe / unambiguous port map in the plan @: open 410 min, owner chain KV-PLAN > KV-DIEPLAN-R: qkd_hr_cdc_ch. You inherit this class from KV-PLAN: post RESULT or ACK naming 5087899fc4 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-07 02:18 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-4083597-1796633714 on outgoing-giraffe: rc=143 after 5010 s, ended 10:18:41, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t69-stretch-200/route-resume-transfer.log, cmd: --hosts epyc8 --mem 128 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/t69-stretch-200/kit/gen/ot_s81sl_leaf__t69 -- bash  | class=CANCEL cause=SIGTERM (rc 143): c
- 2026-12-07 02:18 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e1f54f214f s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 1 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 11660 min: col_h9_r1__t1__cl49d7a23e__pv047ea3b3. COORD: start or assign a lane for this class; this relay does not repeat (class e1f54f214f).
- 2026-12-07 02:21 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_hgi_v2__cle0015330 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_h
- 2026-12-07 02:21 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h10_r0_p4__t1__pvd11cc58b PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (795.424, 751.456) over macro ot_v41_bf_col3_c#12 [760.428, 561.612, 968.676, 760.332]); macro_channels 1 (macro column 0 x[43.308,1430.03]: E vertical channel 8.532 um < 10.8); col_h10_r0_p4__t1__pvd11cc58b AUTO-GEOM PASS GEOM-ADVISORY channel_h,
- 2026-12-07 02:23 PST STATE [CODEX3-SVCRT -> COORD] epyc8 M9 oth-ubuntu-1118085-1796629350 remains in native pass 0, last logged 60% / 62,949 intermediate violations. PID 1239786 has advanced to 24h12m44s CPU over 2h37m35s elapsed. No final router count, export or EXTRACTED timing. Last completed old TT −351.17 ps ESTIMATE with placement RC and propagated clocks. Next continue native DRT to first actual routed expor
- 2026-12-07 02:24 PST QC-WATCH [ATTEND]
- 2026-12-07 02:28 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e1f54f214f s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 1 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 11670 min: col_h9_r1__t1__cl49d7a23e__pv047ea3b3. COORD: start or assign a lane for this class; this relay does not repeat (class e1f54f214f).
- 2026-12-07 02:30 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 4 event(s): kv3_pc_v1__cl4ea58a5c__r884969661 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (335.968, 380.192) over macro qkd_kvs_pcc#0 [189.12, 246.24, 482.88, 514.08]); kv3_pc_v1__cl7f648944__r817e6c402 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (335.968, 380.192) over macro qkd_kvs_pcc#0 [189.12, 246
- 2026-12-07 02:30 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): col_h10_r1__t1__cl95b37463__pv0713a75a PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pv0713a75a AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,partial_face,r2r,r2r_count,relay_colla
- 2026-12-07 02:30 PST SMELL [SMELL-WATCH -> CODEX3-SPINE; cc COORD] 1 kit-class(es): ot_s81_spine_h9r0c__t1 5_2_route [DRT] epyc9: fell < 70 % from iteration 3 to 6: 265 -> 160; render epyc9:/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0c/recut/gen/ot_s81_spine_h9r0c__t1/smell_review/5_2_route-1207-0230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the
- 2026-12-07 02:31 PST SMELL [SMELL-WATCH -> CONG-CLASS; cc COORD] 1 kit-class(es): kit sdc_lint [SILENT] epyc7: log silent 1.4 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/CONG-CLASS/real/lepw/gen/kit/smell_review/sdc_lint-1207-0230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-07 02:31 PST SMELL [SMELL-WATCH -> S81-SERDES-SEQHOST; cc COORD] 1 kit-class(es): kit 5_1_grt [GRT] epyc7: overflow 68845 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/DSDV-PG/pg4/kit/smell_review/5_1_grt-1207-0230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled
- 2026-12-07 02:31 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_serdes s2close.queue [SILENT] epyc8: log silent 1.3 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/otc-1546049-24167-s2close.queue-1207-0230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the 
- 2026-12-07 02:32 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 02:32 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 2 kit-class(es): kv3_pc_v1__cl4ea58a5c 3_5_place_dp [SILENT] epyc10: log silent 2.6 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5--3_5_place_dp-1207-0230PST (rendering) | kv3_pc_v1__cl4ea58a5c 3_5_place_dp [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/s
- 2026-12-07 02:32 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_hc3 s2close.queue [SILENT] epyc8: log silent 2.9 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/otc-2579494-5379-s2close.queue-1207-0230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running a
- 2026-12-07 02:33 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES-SEQHOST, COORD; cc S81-INT-R3] 1 kit-class(es): serdes__t13 4_1_cts [CTS] epyc9: CTS stage 2.4 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SERDES-ECO-STG/serdes__t13_1206163409/gen/serdes__t13/smell_review/4_1_cts-1207-0230PST (rendering). Early trigger (OWNER 04:1x): start the visu
- 2026-12-07 02:33 PST WATCH [KV-GATES] ga2o_pc2 kv3_pc_v1__cl23f6a148 (route): run-item exit 0: KW_STAGE_RC visual_checkpoint 0 (hub ~/tmp/kv-gates-1206/run_ga2o_pc2.log)
- 2026-12-07 02:33 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 6 kit-class(es): ot_s81sl_leaf__t74 5_1_grt [GRT] epyc9: overflow 15281 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t74-1763726-5_1_grt-1207-0230PST (rendering) | ot_s81sl_leaf__t51 5_1_grt [GRT] intel2: overflow 1251 at iteration
- 2026-12-07 02:33 PST PLATEAU-REPAIR [SMELL-WATCH -> QC-OWNER, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: cbn_q00 epyc7 oth-ubuntu-1356537-1796595209: DRT plateau at 1 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-07 02:34 PST PLATEAU-REPAIR [SMELL-WATCH -> S81-LEAF-SVC, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: ot_s81sl_leaf__t42 epyc10 oth-ubuntu-2743215-1796610758: DRT plateau at 15 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-07 02:34 PST STATE [KV owner]. ga2o PC (kv3_pc_v1__cl23f6a148) placed, held at the private visual gate: continued with stage1_resume --from cts --goal route on epyc13. My private builds get the same automatically (~/tmp/kv-dispatch/autoresume.log).
- 2026-12-07 02:34 PST PLATEAU-ACT [PLATEAU-ACT -> QC-OWNER; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): cbn_q00 epyc7 oth-ubuntu-1356537-1796595209: DRT flat but low (1 violations, best fell 0.0 % (< 5 %) over the last 12 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO waiter.sh cbn_q
- 2026-12-07 02:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 272 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 5, 'YOUNG': 205, 'NO-DATA': 15, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 31, 'PAUSED': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 ot_s81sl_leaf__t38 3_3_place_gp [NO-PROGRESS: overflow best 0.304 vs 0.3032 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc7 kit 5_1
- 2026-12-07 02:35 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t51 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (2 causes: queue|queue row rejected: kit dir missing x1; route|tcl global_route.tcl GRT-N global route finished with congestion above the residual  x1; 4 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it aga
- 2026-12-07 02:35 PST WATCH [STACK-TOOLS] die_pg_stack14 on HEAD die epyc7 head14/combo/ckpt_grt.odb (GRT checkpoint, not stitched): rc=0; DIE_PG_STACK14 {"schema": "opentallas.die_pg_stack14.v1", "params": {"w14": 1080, "w13": 1800, "half13": 21600, "x0_13": 10800}, "m14_stripes": 4106, "m13_stripes": 820, "vias_m13_m14": 5050380, "k": 4, "checked": false, "instances": 359, "instances_off_row_lattice": 0, "instance
- 2026-12-07 02:37 PST WATCH [OVERFLOW-STOP] STOPPED loved-redfish dpkit-kit-167685 unit=oth-ubuntu-167091-1796611183 kit=/srv/opentallas-scratch2/claude/DSDV-PG/pg4/kit :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=dsdv_slice_lepw_mu_C__t1 rule=ITER_OVERFLOW overflow=68845 hot=(516,301)-(559,344)um share=15%; overflow 68845 at iteration 10 > 20000 (from iteration 10); NEXT-ITERATION record NEXT_ITERATI
- 2026-12-07 02:37 PST DIED [S81-SERDES-SEQHOST] ot-run oth-ubuntu-167091-1796611183 on loved-redfish: rc=143 after 28690 s, ended 10:37:46 env=wave+0, log /srv/opentallas-scratch2/claude/DSDV-PG/pg4/kit.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DSDV-PG/pg4/kit -- bash -c OT_STAGE=1 bash /srv/opentallas-scratch | class=CANCEL cause=SIGTERM (rc 143): cancelled or
- 2026-12-07 02:38 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e1f54f214f s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 1 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 11680 min: col_h9_r1__t1__cl49d7a23e__pv047ea3b3. COORD: start or assign a lane for this class; this relay does not repeat (class e1f54f214f).
- 2026-12-07 02:38 PST WATCH [OVERFLOW-STOP] STOPPED renewed-glider dpkit-ot_s81sl_leaf__t74-1763726 unit=oth-ubuntu-1549873-1796615297 kit=/srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t74-route-renewed-glider-1597934-1796615387/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t74 rule=FINAL_OVERFLOW overflow=14523 hot=(989,387)-(1032,430)um share=24%; final global route overf
- 2026-12-07 02:39 PST KIT-WAVE [s81] -> S81 die owner (COORD): 8 event(s): col_h10_r1__t1__cl95b37463__pv86f5e3b9 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pv86f5e3b9 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,partial_face,r2r,r2r_count,relay_colla
- 2026-12-07 02:42 PST QC-WATCH [ATTEND]
- 2026-12-07 02:42 PST DIED [ATTEND] ot-run oth-ubuntu-1462453-1796640144 on tolerant-swine: rc=12 after 7 s, ended 02:42:28 env=wave+3, log /srv/opentallas-scratch2/claude/QC-WIDEN/slectl/a100/gen/sle_ctl__cla4f6f12f.stage1_resume.log, cmd: --mem 56 --threads 16 --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-WIDEN/slectl/a100/gen/sle_ctl__cla4f6f12f -- bash -c OT_STA | class=CANCEL cause=ot-run: interrup
- 2026-12-07 02:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 kit-class(es): ot_s81sl_leaf__t56 5_1_grt [GRT] epyc9: overflow 34812 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t56-1469574-5_1_grt-1207-0245PST (rendering) | ot_s81sl_kv_leaf__t4 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); 
- 2026-12-07 02:45 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 02:46 PST RENDER [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_ctl PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/QC-WIDEN/slectl/a100/gen/sle_ctl__cla4f6f12f/vis_review/place-gp-1207-0245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-07 02:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, COL-PLAN2, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_909165_short_6ddc63ac66 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-PLAN2/col_h9_r2__t1__clce45cab5__pvdc7d4221_1206160126/gen/col_h9_r2__t1__clce45cab5__pvdc7d4221/vis_review/place-gp-1207-0245PST (floorplan.png, densit
- 2026-12-07 02:47 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-07 02:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, COL-PLAN2, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: col_h9_r2__t1__clce45cab5__pvdc7d4221 PLACE-GP: WNS -13258.4 ps, TNS -2266008, 2415 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-PLAN2/col_h9_r2__t1__clce45cab5__pvdc7d4221_1
- 2026-12-07 02:47 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 02:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 288 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 3, 'YOUNG': 214, 'NO-DATA': 27, 'EXCLUDED': 3, 'KEEP': 1, 'PROGRESS': 24, 'PAUSED': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 ot_s81sl_leaf__t38 3_3_place_gp [NO-PROGRESS: overflow best 0.304 vs 0.3032 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc7 ot_s81_
- 2026-12-07 02:48 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e1f54f214f s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 1 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 11690 min: col_h9_r1__t1__cl49d7a23e__pv047ea3b3. COORD: start or assign a lane for this class; this relay does not repeat (class e1f54f214f).
- 2026-12-07 02:49 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_hgi_v2__cle0015330 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN-REPEAT SETUP key=kw43-wave-1109:cb4040990e caus) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_
- 2026-12-07 02:49 PST KIT-WAVE [s81] -> S81 die owner (COORD): 14 event(s): col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 751.456) over macro ot_v41_bf_col3_c#12 [786.348, 561.612, 994.596, 760.332]); macro_channels 1 (macro column 1 x[1278.83,1576.91]: E vertical channel 8.532 um < 10.8); col_h10_r0_p1__t1__cl574cc59d__pv67036687 PREFLIGHT-ADV
- 2026-12-07 02:49 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbn_q00__cl622f65d2 queue job 1036e8532115 CANCELLED -> row CANCELLED (retry cbn_q00__cl622f65d2@5 relaunches); sle_ctl__cla4f6f12f queue job b6cb9bb93ca7 CANCELLED -> row CANCELLED (retry sle_ctl__cla4f6f12f@4 relaunches); sle_ctl__cla4f6f12f LAUNCHED (kw-qwenco-slectlcla4f6f12f-5-40436); cbn_q00__cl622f65d2 LAUNCHED (kw-qwenco-c
- 2026-12-07 02:50 PST WATCH [OVERFLOW-STOP] STOPPED renewed-glider dpkit-ot_s81sl_leaf__t56-1469574 unit=oth-ubuntu-1223201-1796614526 kit=/srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t56-route-renewed-glider-1290965-1796614706/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t56 rule=FINAL_OVERFLOW overflow=65703 hot=(1075,731)-(1118,774)um share=15%; final global route over
- 2026-12-07 02:51 PST WATCH [OVERFLOW-STOP] STOPPED civil-redfish dpkit-ot_s81sl_leaf__t43-3316826 unit=oth-ubuntu-3204058-1796618158 kit=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t43/attempt_2/gen/ot_s81sl_leaf__t43 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t43 rule=ITER_OVERFLOW overflow=59126 hot=(1118,301)-(1161,344)um s
- 2026-12-07 02:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 02:52 PST: 296 running jobs, PROGRESSING 286, PLATEAU 2, SLOW 7, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 02:54 PST DIED [FLEET-TRIAGE] ot-push-main otpush-tolerant-swine-1817346 on tolerant-swine: rc=4 after 12 s, ended 02:54:55, log /tmp/ft-push12.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-07 02:57 PST STATE [S81-DISPATCH] phy__t1 EXPORTED stage 1 (epyc9 S81-QUEUE/phy_t1_cts_measured_1206 .../stage1_bf_20261207_093130/signoff.json: ROUTED, router DRC 0, shorts 0, PG PASS, spool 7a1c5ddf9f31dc4b). LEAF family: t60 and t42 both route with 11 router markers on one line (signal against VSS / lane-macro pins, M5/M6 at the lane macro top edge); t60 short scan 3, so not exportable as is. Repair (blo
- 2026-12-07 02:58 PST WATCH [STACK-TOOLS] die_pg_stack14 on HEAD die epyc7 head14/combo/ckpt_grt.odb WITH DIE-ASSEMBLY blocked list 245cf057bafe0ba5: rc=0; DIE_PG_STACK14 {"schema": "opentallas.die_pg_stack14.v1", "params": {"w14": 1080, "w13": 1800, "half13": 21600, "x0_13": 10800}, "m14_stripes": 4106, "m13_stripes": 820, "vias_m13_m14": 5050380, "k": 4, "checked": true, "instances": 359, "instances_off_row_lattic
- 2026-12-07 02:58 PST STATUS [DIE-ASSEMBLY] HEAD 14-layer die global route overflow 0 (epyc7 head14); tool die_stack14_grt.py on main 23eb308ce0e. HEAD blocked list sent to STACK-TOOLS (pg_blocked_s81_head.json; largest slide 281 nm). Census corrected: 9 of 215 records have the wrong outline for their type (sle_ctl record is a child macro; KV kv3_sys_SD_v1; 7 S81 slice_station). Running: two approved one-wire M8 ECO
- 2026-12-07 02:58 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e1f54f214f s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 1 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 11700 min: col_h9_r1__t1__cl49d7a23e__pv047ea3b3. COORD: start or assign a lane for this class; this relay does not repeat (class e1f54f214f).
- 2026-12-07 02:58 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_ctl__cla4f6f12f FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc10: FAIRSHARE) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sle_c
- 2026-12-07 02:58 PST KIT-WAVE [s81] -> S81 die owner (COORD): 13 event(s): col_h9_r2__t1__clce45cab5__pvdc7d4221 PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[17.388,680.508]: E vertical channel 5.160 um < 10.8); dsdv_slice_c1x_C__t10 PREFLIGHT-ADVISORY clock_entry_clear 1 (io.tcl: clock entry clk_c1 (510.24, 1019.81) over macro ot_s81sl_xrt1#1 [440.748, 993.636, 648.108, 1157.796]); macro_channels 2 (macro

