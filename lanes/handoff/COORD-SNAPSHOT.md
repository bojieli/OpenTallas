# COORD snapshot 2026-12-07 19:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a139893b16fb
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- KV agent ? last post 2026-12-07 19:13 STATE
- TABLE-AUTO agent ? last post 2026-12-07 19:12 STATE
- DIE-S81-KV agent ? last post 2026-12-07 19:12 RESULT
- qwen_kvsys agent ? last post 2026-12-07 19:11 KIT-WAVE
- s81 agent ? last post 2026-12-07 19:11 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 19:11 KIT-WAVE
- CODEX2-LEAF74 agent ? last post 2026-12-07 19:10 STATE
- KV-DISPATCH agent ? last post 2026-12-07 19:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-07 19:07 STATE
- STACK-TOOLS agent ? last post 2026-12-07 19:05 KIT-HOOKS
- UNCLASSIFIED agent ? last post 2026-12-07 19:04 NEEDS-LANE
- SMELL-WATCH agent ? last post 2026-12-07 19:02 RENDER
- AUTO-CLOSE agent ? last post 2026-12-07 19:01 RESULT
- ac2watch, agent ? last post 2026-12-07 19:01 WATCH
- NOPROG-WATCHDOG agent ? last post 2026-12-07 19:00 STATE
- CODEX3-SERDES agent ? last post 2026-12-07 18:58 DIED
- MERGE-QUEUE agent ? last post 2026-12-07 18:57 KNOWN-RED
- KV-PV agent ? last post 2026-12-07 18:54 STATE
- DIE-QC agent ? last post 2026-12-07 18:53 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-07 18:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-07 18:52 STATE
- COL-CREDIT agent ? last post 2026-12-07 18:45 DIED
- ATTEND agent ? last post 2026-12-07 18:41 DIED
- FLEET agent ? last post 2026-12-07 18:37 MOVED
- S81-DISPATCH agent ? last post 2026-12-07 18:33 DIED
- OVERFLOW-STOP agent ? last post 2026-12-07 18:33 WATCH
- CODEX3-SPINE agent ? last post 2026-12-07 18:33 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-07 18:31 DIED
- AUTO-CLEAN agent ? last post 2026-12-07 18:30 ALERT
- LAYERS2 agent ? last post 2026-12-07 18:23 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 18:18 HANDOVER
- CBC-RULES-1119 agent ? last post 2026-12-07 18:17 HOURLY
- REPEAT-STOP agent ? last post 2026-12-07 18:10 NEEDS-ACTION
- KV-PC agent ? last post 2026-12-07 18:05 DIED
- HOLD-OVERDUE agent ? last post 2026-12-07 18:00 ALERT
- S81-SERDES-1207 agent ? last post 2026-12-07 17:57 DIED
- HEAD-BLOCK agent ? last post 2026-12-07 17:39 DIED
- ECTLK-REHARDEN agent ? last post 2026-12-07 17:30 DIED
- S81-DSDV agent ? last post 2026-12-07 17:29 DIED
- MDRC-CORES agent ? last post 2026-12-07 17:26 DIED
- S81-LEAF-ERR agent ? last post 2026-12-07 17:24 DIED
- hub-git-sync agent ? last post 2026-12-07 17:23 FLEET
- DIE-ASSEMBLY agent ? last post 2026-12-07 17:15 HANDOVER
- AUTO-CLOSE2 agent ? last post 2026-12-07 17:09 HANDOVER
- S81-BLOCKS agent ? last post 2026-12-07 17:02 PASS
- CODEX3-HICHAIN agent ? last post 2026-12-07 16:46 DIED
- PLATEAU-ACT agent ? last post 2026-12-07 16:33 PLATEAU-ACT
- VIEW-CANARY agent ? last post 2026-12-07 16:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 19:15 PST)
count_hourly (row 2026-12-07 19:05): signed any plan 633 | current plan 511 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 167 · held by die owner (plan event pending) 97 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +96) · timing after route 36 (col_h9_r2__t1__cl774acf45__pvea45273b, +35) · other flow error 16 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +15) · cancelled
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 103/126 signed · kit rows: other flow error 7 (cbn_q01__clab6e67f2, +6) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input mi
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 43 (kv3_hg_v1__r889141819, +42) · cancelled (superseded) 34 (kv3_hg, +33) · running 4 · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 454 commits / missing none
- TOOLS-LAG qwen_kvsys 471 commits / missing none
- TOOLS-LAG s81 997 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 21549 taps in 205 types, 141 over 1650 sinks; insertion max 718 ps (p50 456, p90 468), skew max 273 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 19:05 | tolera L247.29/112 units0 free1199G | loved- L196.11/96 units57 free3678G | outgoi L206.66/96 units57 free2970G | renewe L216.20/96 units52 free4279G | civil- L198.09/96 units117 free3028G | mighty L224.59/96 units57 free4204G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    19:15:35 up 44 days, 14:55, 205 users,  load average: 237.65, 243.33, 248.14

## ot-run status
    ot-run status: localhost admits 31 GB (avail 246, reserve 0, fresh 0, peak 58.4) load 238/112 run 52 threads 474/112 root 82% scratch 1190 GB
    epyc7 admits 100 GB (avail 229, reserve 0, fresh 0, peak 83.4) load 207/96 waiters 1:73 GB oldest 6.1 h run 55 threads 574/96 root 55% scratch 3660 GB
    epyc8 admits 13 GB (avail 94, reserve 0, fresh 0, peak 345.4) load 227/96 waiters 1:49 GB oldest 5.9 h run 55 threads 546/96 root 68% scratch 2955 GB
    epyc9 admits 49 GB (avail 243, reserve 0, fresh 0, peak 28.5) load 174/96 waiters 1:66 GB oldest 0.3 h run 53 threads 532/96 root 45% scratch 4276 GB
    epyc10 admits 33 GB (avail 200, reserve 0, fresh 0, peak 451.1) load 205/96 run 118 threads 1146/96 root 70% scratch 3002 GB
    epyc13 admits 69 GB (avail 181, reserve 0, fresh 0, peak 178.9) load 260/96 run 57 threads 640/96 root 39% scratch 4192 GB
    epyc14 HELD (FLEET-OVERCAP 2026-12-07 17:55: no NEW job while it has paused jobs (running jobs untouched; delete this line to release))
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 1550 min - /home/ubuntu: 19:06 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 19:12:19 PST AUTOPILOT: SUBMIT 14fb9b6028d1 s81/col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9
    2026-12-07 19:12:27 PST AUTOPILOT: SUBMIT aa0df96b6ae1 s81/col_h9_r1__t1__cl49d7a23e__pv47efee8f epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1
    2026-12-07 19:12:36 PST AUTOPILOT: SUBMIT 75bd9f17e0ee s81/col_h9_r1__t1__cl49d7a23e__pv62bca836 epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1
    2026-12-07 19:12:43 PST AUTOPILOT: SUBMIT 4359b0fa78e8 s81/col_h9_r1__t1__cl49d7a23e__pvadbd1880 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1_
    2026-12-07 19:12:50 PST AUTOPILOT: SUBMIT a69d2b55e204 s81/col_h9_r1__t1__cl49d7a23e__pvc25aad1b epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r1
    2026-12-07 19:13:01 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 77: hbm/* 3 [owner (die lane KIT-WAVE-3), 48.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 48.9 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 18:32 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-855412-1796696549 on civil-redfish: rc=143 after 628 s, ended 02:32:52, log /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t59.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t59 -- bash /srv/opentallas-scrat | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-07 18:32 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-857084-1796696551 on civil-redfish: rc=143 after 630 s, ended 02:32:55, log /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t5_vn.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t5_vn -- bash /srv/opentallas-scr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-07 18:32 PST DIED [KV-PV] ot-run otrun-tolerant-swine-1839041 on tolerant-swine: rc=78 after 0 s, ended 18:32:13, log /srv/opentallas-scratch2/claude/KV-PV/spec/kv3_pv_v4/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor- | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: FAIRSH
- 2026-12-07 18:32 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-858742-1796696553 on civil-redfish: rc=143 after 631 s, ended 02:32:58, log /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t6_vn.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t6_vn -- bash /srv/opentallas-scr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-07 18:33 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-860724-1796696556 on civil-redfish: rc=143 after 635 s, ended 02:33:03, log /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t7_vn.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/wide/ot_s81sl_leaf__t7_vn -- bash /srv/opentallas-scr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-07 18:33 PST DIED [CODEX3-SPINE] ot-run oth-ubuntu-1647817-1796687544 on renewed-glider: rc=143 after 9669 s, ended 02:33:27, log /srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b2/recut/gen__bal/ot_s81_spine_h9r0b2__t1.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b2/recut/gen__bal/ot_s81_spine_h9r0b2__t1 -- bash | class=CANCEL cause=SIG
- 2026-12-07 18:33 PST WATCH [OVERFLOW-STOP] STOPPED renewed-glider dpkit-ot_s81_spine_h9r0b2__t1-1650243 unit=oth-ubuntu-1647817-1796687544 kit=/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b2/recut/gen__bal/ot_s81_spine_h9r0b2__t1 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81_spine_h9r0b2__t1 rule=FINAL_OVERFLOW overflow=1125 hot=(559,473)-(602,516)um share=45%; final global route overflow 1
- 2026-12-07 18:33 PST DIED [KV-PV] ot-run otrun-tolerant-swine-1883656 on tolerant-swine: rc=78 after 0 s, ended 18:33:12, log /srv/opentallas-scratch2/claude/KV-PV/spec/kv3_pv_v4/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor- | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: FAIRSH
- 2026-12-07 18:34 PST SMELL [SMELL-WATCH -> S81-DSDV; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_c1x_C__t9 PLACE-GP: WNS -8125.4 ps, TNS -29693818, 19841 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/S81-DSDV/t9.m9/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1207-1815PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-07 18:34 PST COLUMN-GROWTH [DIE-S81-KV -> COORD, COL-CREDIT] computed: h9_r0_p3 +108 and h10_r0_p4 +324 um height (widths unchanged) give die 33.00 x 27.28 mm with abutment kept (+1.28 mm over the 26 mm side); 26.95 if column stacks pack independently; 26.63 if only h9_r0_p3 grows.
- 2026-12-07 18:34 PST DIED [KV-PV] ot-run otrun-tolerant-swine-1928384 on tolerant-swine: rc=78 after 0 s, ended 18:34:28, log /srv/opentallas-scratch2/claude/KV-PV/spec/kv3_pv_v4/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor- | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: FAIRSH
- 2026-12-07 18:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 406 containers {'GRT-LABEL': 7, 'YOUNG': 113, 'NO-DATA': 14, 'KEEP': 138, 'PROGRESS': 13, 'PAUSED': 121}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc8 ot_s81sl_leaf__t43 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 55007 at round 10 
- 2026-12-07 18:35 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 18:37 PST MOVED [FLEET -> KV-DISPATCH] running: epyc10 s14c/{kv3_hg_v1__r889141819,v1__r88f4bfb40,v1__r8dffc461a,v1p3__r81da466fe,v1p3__r838481cd7,v1p3__r8c662a835,v1p4,v1p6}; intel2 s14c/{kv3_hg_v1p5,kv3_hg_v3} s14r/{kv3_hub_C,hub_Ei,hub_Wi,hub_Wo,io_cor}. Same S14c/kvcopy.sh chain. epyc14 copies are stale.
- 2026-12-07 18:40 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2528485-1796697597 on tolerant-swine: rc=12 after 9 s, ended 18:40:00, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760.log, cmd: --mem 48 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760/gen | class=NO-PATTERN cause=RESYNTH-GUARD: make goa
- 2026-12-07 18:40 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 18:41 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2566104-1796697661 on tolerant-swine: rc=12 after 9 s, ended 18:41:04, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl31d0dc4b.log, cmd: --mem 48 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl31d0dc4b/gen/col_h9_r0_p | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route woul
- 2026-12-07 18:41 PST DIED [ATTEND] ot-run oth-ubuntu-1261756-1796693727 on mighty-parakeet: rc=143 after 3964 s, ended 02:41:26 env=wave+0, log /srv/opentallas-scratch2/claude/ATTEND/eco19.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRTMASS/full/su19_g2/gen/slw_su_c__cl19bb38ef  | class=CANCEL cause=Terminated OT_LANE=ATTEND OT_HEAVY_SHORT_SLOTS=12 OT_HEAV
- 2026-12-07 18:42 PST DIED [COL-CREDIT] ot-run oth-ubuntu-1111290-1796697730 on tolerant-swine: rc=12 after 10 s, ended 18:42:14, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba.log, cmd: --mem 48 --threads 8 --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba/g | class=NO-PATTERN cause=RESYNTH-GUARD: make go
- 2026-12-07 18:43 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2656091-1796697793 on tolerant-swine: rc=12 after 10 s, ended 18:43:16, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47.log, cmd: --mem 48 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47/gen | class=NO-PATTERN cause=RESYNTH-GUARD: make go
- 2026-12-07 18:43 PST STATE [KV owner]. Stage-2 item from SIGN-KV (not a stage-1 gate; hg copies keep running): kv3_hg_v1p2 extracted TT -407 ps (841 ends, worst u_astk strip g_owner response_data), FF hold -78 ps, pair skew 391 ps. hg needs register stages on the strip paths + clock-tree fix before timing closure; hg stage-1 routes are not timing-reusable. Record epyc13 KV-DISPATCH/hg_bridge/kv3_hg_v1p2/signoff_s2k
- 2026-12-07 18:44 PST DIED [COL-CREDIT] ot-run oth-ubuntu-1289837-1796697859 on tolerant-swine: rc=12 after 10 s, ended 18:44:23, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b.log, cmd: --mem 48 --threads 8 --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b/g | class=NO-PATTERN cause=RESYNTH-GUARD: make go
- 2026-12-07 18:44 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): col_h9_r2__t1__clce45cab5__pv9a22736e PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[17.388,680.508]: E vertical channel 5.160 um < 10.8); col_h9_r1__t1__cl49d7a23e__pv152ea348 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks
- 2026-12-07 18:45 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2739041-1796697921 on tolerant-swine: rc=12 after 10 s, ended 18:45:25, log /srv/opentallas-scratch2/claude/COL-CREDIT/m9_col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5.log, cmd: --mem 48 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/COL-CREDIT/m9/col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5/gen | class=NO-PATTERN cause=RESYNTH-GUARD: make go
- 2026-12-07 18:45 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 kit-class(es): kv3_hgi_v7 5_2_route [DRT] epyc14: iteration-3 violations 1686 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi_v7/kv3_hgi_v7/smell_review/5_2_route-1207-1845PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-07 18:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t2_att PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-svc_hi_dsdv_svc_rs__t2_att-1487974-place-gp-1207-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there).
- 2026-12-07 18:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDV, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepe_nh_mus_C__t1 PLACE-GP: WNS -9444.3 ps, TNS -30808068, 19020 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/S81-DSDV/nh.m9/gen/dsdv_slice_lepe_nh_mus_C__t1/vis_review/place-gp-1207-1815PST. Early trigger: start the structu
- 2026-12-07 18:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 420 containers {'GRT-LABEL': 2, 'YOUNG': 122, 'NO-DATA': 12, 'KEEP': 140, 'PROGRESS': 12, 'PAUSED': 132}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc9 svc_hi_dsdv_svc_rs__t6_rs 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 53721 at ro
- 2026-12-07 18:50 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r8ef700d7c@5: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_pc_v1__cl4ea58a5c__r8ef700d7c --class ...) or fix the check 
- 2026-12-07 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 18:52 PST: 438 running jobs, PROGRESSING 417, PLATEAU 1, SLOW 4, NO-PROGRESS 16 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 18:52 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-476598-1796688787 on civil-redfish: rc=1 after 9593 s, ended 02:52:55, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/qc_vt.otrun.log, cmd: --mem 100 --threads 12 --priority die --no-spill --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/qc_vt -- bash /srv/opent | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit.log: route_pair_not_one_bou
- 2026-12-07 18:53 PST DIED [DIE-QC] ot-run oth-ubuntu-3976148-1796691862 on renewed-glider: rc=1 after 6554 s, ended 02:53:32, log /srv/opentallas-scratch2/claude/DIE-QC/qc_pre.otrun.log, cmd: --mem 250 --threads 16 --priority die --no-spill --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC -- bash /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./qc_pre.otrun.log: DIEQC kit client ended w
- 2026-12-07 18:54 PST STATE [KV-PV]. All 30 PV copy kits regenerated and preflight PASS issues 0 (ASAP7 + 5 layers, max M12): epyc14:/srv/opentallas-scratch2/claude/KV-PV/kvpv/ready (holder unit kvpv-hold-kits). They are HELD only for the PV example; hub unit kvpv-watch launches them when kv3_pv_v12e records ROUTED. Example detail route iteration 0 at 30% (26,825 violations, 18:52), about 27 min per 10% so far. Fix 
- 2026-12-07 18:55 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc_v1__cl4ea58a5c__r8ef700d7c FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098) evid ; kv3_pc__cl254f2e73__r872e39b5a signoff FAIL ROUTING (routed: drc 6 drc: FAIL 6; setup_tt: NOT RUN; hold_ff: NOT RUN; s
- 2026-12-07 18:55 PST KIT-WAVE [s81] -> S81 die owner (COORD): 8 event(s): col_h9_r0_p4__t1__cl8ef405e8__pv70731479 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_bf_col3_c#18 [786.348, 967.692, 994.596, 1166.412]); col_h9_r0_p5__t1__pvc6e5797f PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_bf_col3_c#18 
- 2026-12-07 18:57 PST KNOWN-RED [MERGE-QUEUE -> Bojie Li] main 552d78ee9ca ('stage 2 pads: an end without a free site is skipped, not fatal; refuse only when every row is skippe') made test(s) red: 1 new failure(s) (not failing on main 3efd25ddb8d; still failing on a serial rerun of the branch): tools/die_plan/test_hold_eco_internal.py::test_flow_wiring_is_present. Not blocking anyone; fix on main (ot-push-main) or 
- 2026-12-07 18:58 PST DIED [CODEX3-SERDES] ot-run oth-ubuntu-577774-1796692257 on mighty-parakeet: rc=3 after 6450 s, ended 02:58:22, log /srv/opentallas-scratch2/claude/S81-SERDES-1207/t13bf.log, cmd: --mem 48 --threads 4 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/CODEX3-SERDES/t13-m5-inproc/kit -- python3 -I /srv/openta | class=DESIGN-FAIL cause=- stage 1 record: timing, LEC and merged DRC not r
- 2026-12-07 18:59 PST STATE [KV owner] R20 reply 19:0x. No KV unit of mine is dead; GAP-UNITS 18:20 DEAD rows are all running now. hg: 11 RUNNING (kv3_hg epyc14 synth, paused by thread cap; 8 on epyc10 + v1p5, v3 on intel2 in floorplan/PDN); example v1p2 routed. hgi: 4 + example ROUTED; v3 v4 in final report (routed, record follows); v5 v6 v7 v8 detail route (24 / 1133 / 279 / 103 violations at 18:58). hub: C, Wi, W
- 2026-12-07 18:59 PST DIED [DIE-S81-KV] ot-run oth-ubuntu-3799432-1796695754 on tolerant-swine: rc=1 after 3042 s, ended 18:59:51, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v2.otrun.log, cmd: --mem 160 --threads 16 --priority die --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v2 -- bash -c sed s/s81_ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit.log: route_pin_not_in_abstract
- 2026-12-07 19:00 PST SMELL [SMELL-WATCH -> CODEX3-SPINE; cc COORD] 1 kit-class(es): ot_s81_spine_h9r0b1__t1 5_1_grt [GRT] epyc9: overflow 3414 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b1/recut/gen__bal/ot_s81_spine_h9r0b1__t1/smell_review/5_1_grt-1207-1900PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-ca
- 2026-12-07 19:01 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/cbn_q00__cldbcda913_1207011541/gen/cbn_q00__cldbcda913/s2close: first {"tt_wns_ps": -84.73, "setup_ends_below_gate": 5, "internal_hold_wns_ps": -307.97, "internal_hold_ends": 3759, "port_hold_ends_parent": 2, "passed": false} final {"tt_wns_ps
- 2026-12-07 19:01 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/S81-QUEUE/phy_t1_cts_measured_1206/gen/phy__t1/s2close: ended-no-json
- 2026-12-07 19:01 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 kit-class(es): kv3_hgi_v6 5_2_route [DRT] epyc14: iteration-3 violations 1629 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi_v6/kv3_hgi_v6/smell_review/5_2_route-1207-1900PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-07 19:01 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_ot_s81_bftile__t1: PASS: extracted TT setup 133.70 >= -42, internal FF hold >= 0 | timed from /srv/opentallas-scratch2/claude/TILES2/bft/bf04/gen/ot_s81_bftile__t1/signoff | first {"tt_wns_ps": 133.7, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 14, "passed": true} | final {"tt_wns_p
- 2026-12-07 19:02 PST RENDER [SMELL-WATCH -> QC-INT-R3, ATTEND, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: 2581294 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/private/ATTEND/cbn_q00__cldbcda913_1207011541/gen/cbn_q00__cldbcda913/vis_review/place-gp-1207-1900PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-07 19:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 425 containers {'GRT-LABEL': 4, 'YOUNG': 117, 'NO-DATA': 12, 'KEEP': 152, 'EXCLUDED': 2, 'PROGRESS': 7, 'PAUSED': 131}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] ; epyc8 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dr
- 2026-12-07 19:04 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/ot_s81sl_leaf__t51@9: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602 | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item ot_s81sl_leaf__t51 --class ...) or fix the check to print OT_CLASS:
- 2026-12-07 19:05 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 19:05 PST KIT-HOOKS [STACK-TOOLS -> SIGN-S81, S81-COLUMNS/COL-CREDIT, S81-LEAF-ERR, KV, STAGE1-SPEED, COORD] REVIEW-R20 item 10: ONE driver now edits live kit hooks: hub unit kit-hooks (~/coord/tools/kit_hooks/run.sh, log kit_hooks.log, 5 min). It runs, one at a time per host: your uncap.sh, strip.py, addpg.sh, hookapply.py, patrol_host.sh (unchanged logic; only: no write through hard links, rule files f
- 2026-12-07 19:05 PST R20 [S81-SERDES] stopped (verified by container): old t13 route epyc14 dpkit-serdes__t13-71253 (8,428 violations); arm B of t12 (epyc9), t2 (intel2), t15__cla2127225 (epyc10); old M8 t3 wave route intel2 dpkit-serdes__t3-4144577 (12k violations in repair pass 1, M9 arm B live). Wave holds set on all 10 serdes rows. Left: t1__clfe1f0815 epyc7 (routed; its paused abstract step), no M9 arm beside 
- 2026-12-07 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 19:08 PST DIED [KV-DISPATCH] ot-run oth-ubuntu-648856-1796678640 on outgoing-giraffe: rc=21 after 20657 s, ended 03:08:10 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-DISPATCH/kv3_pc_v1__cl7f648944__r8f64f1de3_1207005058/gen/kv3_pc_v1__cl7f648944__r8f64f1de3.stage1_resume.log, cmd: --mem 32 --threads 8 --h
- 2026-12-07 19:10 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 19:11 PST KIT-WAVE [s81] -> S81 die owner (COORD): 13 event(s): col_h10_r1__t1__cl95b37463__pve28d14fa PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h9_r0_p3__t1__cl31d0dc4b PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1148.9) over macro ot_v41_bf_col3_c#18 [7
- 2026-12-07 19:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 8 event(s): sle_fw_v2__cl69f5e854 queue job 621460f020fd CANCELLED -> row CANCELLED (retry sle_fw_v2__cl69f5e854@2 relaunches); sle_sc_v1__cl115da35f queue job aeb3a4f949d6 CANCELLED -> row CANCELLED (retry sle_sc_v1__cl115da35f@5 relaunches); slw_fw_v1__clf51c11d8__cl592e3d37 queue job eb2f75809d26 CANCELLED -> row CANCELLED (retry slw_fw_v1
- 2026-12-07 19:11 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pc__cl254f2e73__r872e39b5a LAUNCHED (kw-qwenkv-kv3pccl254f2e73r872e39b5a-5-99231)
- 2026-12-07 19:12 PST RESULT [DIE-S81-KV] KV die power on the real-view 14-layer database (kv_v3, not stitched): check_power_grid all shapes connected on VDD and VSS; 36,728 of 255,578 block M7 supply rects get no direct die contact (blocked-pad lists cover 43 of 128 block instances; others unchecked against block M8-M12 metal). kv3_sys_c VSS island: 92/92 boxes tied. S81: kit v2 stopped on one missing pin (slice_st
- 2026-12-07 19:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 567 unsigned rows, 116 changed since 2026-12-07 18:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 19:13 PST STAGE1-ROUTED [KV owner] kv3_hgi_v3 (DRC 0, shorts 0, PG pass, odb 5b4ff4c1c00e) and kv3_hgi_v4 (DRC 0, shorts 0, PG pass, odb c7981270b75b): epyc14 KV-DISPATCH/s14c/<type>/<type>/stage1_bf_20261208_024845/signoff.json.
- 2026-12-07 19:13 PST STATE [KV owner] hg timing: the kits (v1p2 example, 11 copies) carry the pre-K3 ep / er-owner leaves; the proven HGRR2 leaf row (12-03: PREHIT + strap tree + early registers + A3 stages, physical/die_plan/qwen_kvsys/hgrr2_1203, same ports) was not in them. New example building with it: epyc13 KV-DISPATCH/hgrr2/kv3_hg_v1p2 (unit kvrr2-hg, OT_KEEP_MODULES=owner, stack14). No new RTL. Remaining cl

