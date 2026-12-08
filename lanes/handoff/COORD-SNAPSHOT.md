# COORD snapshot 2026-12-07 23:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3e516a1d92e4
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- FLEET-OPS-R agent ? last post 2026-12-07 23:42 ALERT
- s81 agent ? last post 2026-12-07 23:40 KIT-WAVE
- CODEX2-LEAF74 agent ? last post 2026-12-07 23:37 STATE
- ac2watch, agent ? last post 2026-12-07 23:33 WATCH
- SMELL-WATCH agent ? last post 2026-12-07 23:32 RENDER
- PLATEAU-ACT agent ? last post 2026-12-07 23:31 PLATEAU-ACT
- NOPROG-WATCHDOG agent ? last post 2026-12-07 23:30 STATE
- AUTO-CLEAN agent ? last post 2026-12-07 23:30 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-07 23:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-07 23:17 ALERT
- KV agent ? last post 2026-12-07 23:16 STATE
- TABLE-AUTO agent ? last post 2026-12-07 23:12 STATE
- DIE-S81-KV agent ? last post 2026-12-07 23:11 WATCH
- S81-LEAF-ERR agent ? last post 2026-12-07 23:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-07 23:07 STATE
- HOLD-OVERDUE agent ? last post 2026-12-07 23:06 ALERT
- qwen_kvsys agent ? last post 2026-12-07 22:55 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-07 22:52 STATE
- UNCLASSIFIED agent ? last post 2026-12-07 22:50 NEEDS-LANE
- AUTO-CLOSE agent ? last post 2026-12-07 22:48 RESULT
- COL-CREDIT agent ? last post 2026-12-07 22:20 DIED
- qwen_compute agent ? last post 2026-12-07 22:18 KIT-WAVE
- OVERFLOW-STOP agent ? last post 2026-12-07 22:03 WATCH
- S81-DSDV agent ? last post 2026-12-07 22:03 DIED
- KV-PC agent ? last post 2026-12-07 22:02 DIED
- DIE-QC agent ? last post 2026-12-07 21:49 DIED
- S81-SERDES-1207 agent ? last post 2026-12-07 21:46 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-07 21:31 DIED
- ATTEND agent ? last post 2026-12-07 21:20 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 21:18 HANDOVER
- CODEX3-SPINE agent ? last post 2026-12-07 21:11 DIED
- S81-DISPATCH agent ? last post 2026-12-07 20:49 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 23:45 PST)
count_hourly (row 2026-12-07 23:05): signed any plan 634 | current plan 512 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 129 · held by die owner (plan event pending) 105 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +104) · timing after route 42 (col_h9_r0_p5__t1__pv35382794, +41) · cancelled (superseded) 28 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +27) · other f
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 103/126 signed · kit rows: other flow error 7 (cbn_q01__clab6e67f2, +6) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input mi
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 35 (kv3_hg, +34) · running 2 · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (17.2h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 474 commits / missing none
- TOOLS-LAG qwen_kvsys 475 commits / missing none
- TOOLS-LAG s81 1018 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 329 taps in 3 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 20636 taps in 195 types, 116 over 1650 sinks; insertion max 718 ps (p50 456, p90 468), skew max 273 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 23:05 | tolera L279.05/112 units0 free991G | loved- L231.62/96 units94 free3234G | outgoi L195.32/96 units52 free2711G | renewe L195.94/96 units59 free4105G | civil- L222.60/96 units87 free2863G | mighty L236.63/96 units55 free4304G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   83G  82% /
    23:45:31 up 44 days, 19:25, 203 users,  load average: 255.54, 261.38, 264.91

## ot-run status
    ot-run status: localhost HELD (FAIRSHARE-MEM 107 GB available at 2026-12-07 23:08:11: no NEW job until 150 GB (running jobs untouched; delete this line to relea
    epyc7 HELD (FAIRSHARE-MEM 77 GB available at 2026-12-07 23:27:22: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc8 admits 38 GB (avail 133, reserve 0, fresh 0, peak 169.3) load 199/96 waiters 1:49 GB oldest 10.4 h run 59 threads 562/96 root 68% scratch 2683 GB
    epyc9 admits 59 GB (avail 165, reserve 0, fresh 0, peak 60.3) load 203/96 waiters 1:66 GB oldest 4.8 h run 66 threads 624/96 root 45% scratch 3818 GB
    epyc10 HELD (FAIRSHARE-MEM 72 GB available at 2026-12-07 23:17:47: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc13 HELD (FAIRSHARE-MEM 75 GB available at 2026-12-07 23:26:49: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc14 admits 42 GB (avail 139, reserve 0, fresh 0, peak 25.7) load 184/96 run 63 threads 530/96 root 6% scratch 5979 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 1820 min - /home/ubuntu: 23:36 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 222 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/t13_pg: 21:46 --disk 20 GB (default); no refusal on the ot-run si
    ot-run status: BLOCKED 44 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_pvso_entry__t1/attempt_7/
    ot-run status: BLOCKED 44 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen/serdes__t3/smell_review/4_1_cts-1207-2301PST
    ot-run status: BLOCKED 30 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hg_v3/kv3_hg_v3/review: 23:45 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 30 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hg_v3/kv3_hg_v3/smell_review/4_1_cts-1207-2315PST: 23:35 --disk 2
    ot-run status: BLOCKED 15 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14r/kv3_hub_Ei/kv3_hub_Ei/review: 23:40 --disk 20 GB (default); no refusa
    ot-run status: BLOCKED 15 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hg_v3/kv3_hg_v3/smell_review/4_1_cts-1207-2330PST: 23:41 --disk 2

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 23:44:36 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-07 23:44:40 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-07 23:44:45 PST AUTOPILOT: KIT-WAVE RETRY-IGNORED s81/col_h9_r0_p1__t1__pvf9acce4c@1: attempt 7 is the latest of col_h9_r0_p1__t1__pvf9acce4c; col_h9_r0_p1__t1__pvf9acce4c@1 was consumed by it
    2026-12-07 23:44:45 PST AUTOPILOT: KIT-WAVE RETRY-IGNORED s81/col_h10_r1__t1__cl95b37463__pv86f5e3b9@1: attempt 9 is the latest of col_h10_r1__t1__cl95b37463__pv86f5e3b9; col_h10_r1__t1__cl95b37463__p
    2026-12-07 23:44:46 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 4 root(s) (cache age 560 s)
    2026-12-07 23:44:46 PST AUTOPILOT: KIT-WAVE REAP-PROBE prog: refresh started in the background for 4 root(s) (cache age 566 s)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 22:21 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-2305226-1796710251 on loved-redfish: rc=2 after 673 s, ended 06:21:58 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m12b/gen/ot_s81sl_leaf__t21.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m12b/gen/ot_s81sl_leaf__t21 -- bash -c python3 -I  | class=ROUTE-FAIL cause=OT-RUN-
- 2026-12-07 22:25 PST STAGE1-ROUTED [KV owner] kv3_hgi_v6 (router DRC 0, shorts 0, PG pass, odb 2d85ec2141bd): epyc14 KV-DISPATCH/s14c/kv3_hgi_v6/kv3_hgi_v6/stage1_bf_20261208_042947/signoff.json. Timing rebuild with the far-reset register stages is queued.
- 2026-12-07 22:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 104 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-07 22:31 PST SMELL [SMELL-WATCH -> SIGN-QC-HEAD; cc COORD] 4 kit-class(es): cbf_q11 static [SILENT] epyc10: log silent 5.2 h (> 1 h); render no-odb-yet | cbf_q01 deck_pin [SILENT] epyc10: log silent 4.5 h (> 1 h); render no-odb-yet | cbf_q00__cl870de686 deck_pin [SILENT] epyc10: log silent 4.5 h (> 1 h); render no-odb-yet | cbn_q00__cld7bf7197 static [SILENT] epyc9: log silent 5.1 h (> 1 h); render no-odb-y
- 2026-12-07 22:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 kit-class(es): svc_hi_dsdv_svc_rs__t3 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t3/attempt_5/gen/svc_hi_dsdv_svc_rs__t3/smell_review/4_1_cts-1207-2230PST (rendering) | svc_hi_dsdv_svc_rs__t6 4_1_c
- 2026-12-07 22:32 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: 2945302 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi/kv3_hgi/vis_review/place-gp-1207-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-07 22:32 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi_v2__cle0015330/kv3_hgi_v2__cle0015330/s2close: ended-no-json
- 2026-12-07 22:33 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 22:34 PST KIT-WAVE [s81] -> S81 die owner (COORD): 9 event(s): col_h10_r2__t1__cl1f5d6c2a__pvf1512c16 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job b0fc57092e5c; col_h9_r2__t1__clce45cab5__pv6827937d signoff FAIL TIMING (routed-not-signed: TT 70.51 FF -101.61 ps hold_ff: FAIL WNS -101.61 ps < 0) job bc73e466cb0b; col_h9_r2__t1__clce45cab5__pvb3258867 si
- 2026-12-07 22:38 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 22:44 PST KIT-WAVE [s81] -> S81 die owner (COORD): 7 event(s): col_h9_r0_p5__t1__pv5c8f2166 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc10: FAIRSHARE) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p5__t1__pv5c8f2166/attempt_8; co
- 2026-12-07 22:44 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pc__cl254f2e73__r8b421e514 signoff FAIL ROUTING (routed: drc 7 drc: FAIL 7; setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job def6324fbbea
- 2026-12-07 22:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 119 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-07 22:45 PST SMELL [SMELL-WATCH -> SIGN-QC-HEAD; cc COORD] 2 kit-class(es): cbf_q11 deck_pin [SILENT] epyc10: log silent 5.3 h (> 1 h); render no-odb-yet | cbf_q00__cl870de686 static [SILENT] epyc10: log silent 4.9 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the uns
- 2026-12-07 22:46 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 3 kit-class(es): kv3_hg_v1p3 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hg_v1p3__r8c662a835/kv3_hg_v1p3__r8c662a835/smell_review/4_1_cts-1207-2245PST (rendering) | kv3_hg_v1p4 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratc
- 2026-12-07 22:46 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: 3763856 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi_v1__cl141fc26e/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1207-2245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-07 22:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 372 containers {'GRT-LABEL': 1, 'YOUNG': 74, 'NO-DATA': 28, 'KEEP': 125, 'PROGRESS': 3, 'PAUSED': 141}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] 
- 2026-12-07 22:48 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_col_h10_r2__t1__cl99efd374__pv9ae398c2: NOT CLOSED: 0 setup ends, 21 internal hold ends (residual lists each with its reason) | timed from /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-CREDIT/col_h10_r2__t1__cl99efd374__pv9ae398c2_1207055005/gen/col_h10_r2__t1__cl99efd374__pv9ae398c2/signoff_autopi
- 2026-12-07 22:50 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r828e1c2a5@15: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_pc_v1__cl4ea58a5c__r828e1c2a5 --class ...) or fix the check
- 2026-12-07 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 22:52 PST: 366 running jobs, PROGRESSING 332, PLATEAU 0, SLOW 14, NO-PROGRESS 20 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 22:55 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc_v1__cl4ea58a5c__r828e1c2a5 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22 main dd297e399df5 files 327098) evid ; kv3_pc__cl254f2e73__r8b421e514 LAUNCHED (kw-qwenkv-kv3pccl254f2e73r8b421e514-6-12814)
- 2026-12-07 22:55 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv291547b4@3 GHOST (queue client gone, nothing running): reset; col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8@4 GHOST (queue client gone, nothing running): reset; col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 LAUNCHED (kw-s81-colh9r0p2t1cl9f71e63dpv29154-4-12826); col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8 LAUNCHED (kw-s81-c
- 2026-12-07 23:01 PST SMELL [SMELL-WATCH -> ATTEND; cc COORD] 2 kit-class(es): slw_su_c__cl92142dac 4_1_cts [CTS] epyc13: CTS stage 2.5 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/QC-DRTMASS/full/su92_g2/gen/slw_su_c__cl92142dac/smell_review/4_1_cts-1207-2300PST (rendering) | slw_su_c__cl92142dac 4_1_cts [SILENT] epyc13: log silent 2.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/QC-DRTMASS/
- 2026-12-07 23:01 PST SMELL [SMELL-WATCH -> SIGN-QC-HEAD; cc COORD] 1 kit-class(es): cbn_q00__cl622f65d2 deck_pin [SILENT] epyc9: log silent 5.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 23:02 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 2 kit-class(es): kv3_hg_v1p3 4_1_cts [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hg_v1p3__r8c662a835/kv3_hg_v1p3__r8c662a835/smell_review/4_1_cts-1207-2300PST (rendering) | kv3_hg_v1p4 4_1_cts [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentalla
- 2026-12-07 23:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DISPATCH, COORD; cc S81-INT-R3] 1 kit-class(es): svc_lo_dsdv_svc_rs__t4 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-DISPATCH/svc_lo_dsdv_svc_rs__t4_1207002852/gen/svc_lo_dsdv_svc_rs__t4/smell_review/4_1_cts-1207-2301PST (rendering). Early trigger (O
- 2026-12-07 23:02 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-CREDIT/col_h10_r2__t1__cl99efd374__pv9ae398c2_1207055005/gen/col_h10_r2__t1__cl99efd374__pv9ae398c2/s2close: first {"tt_wns_ps": 117.53, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -97.21, "internal_hold_ends": 1572, "port_hold_ends_parent": 1233, "passed": false} final 
- 2026-12-07 23:03 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 23:03 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES-1207, COORD; cc S81-INT-R3] 1 kit-class(es): serdes__t3 4_1_cts [CTS] intel2: CTS stage 3.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen/serdes__t3/smell_review/4_1_cts-1207-2301PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-07 23:03 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 3 kit-class(es): svc_hi_dsdv_svc_rs__t1 4_1_cts [CTS] epyc13: CTS stage 2.7 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t1/attempt_3/gen/svc_hi_dsdv_svc_rs__t1/smell_review/4_1_cts-1207-2301PST (rendering) | svc_hi_dsdv_svc_rs__t5 4_1_c
- 2026-12-07 23:04 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_hgi_v1__cl141fc26e PLACE-GP: WNS -272.0 ps, TNS -32283, 134 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi_v1__cl141fc26e/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1207-2245PST. Early trigger: start the structural fix now; the ki
- 2026-12-07 23:06 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv291547b4 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN every requested host is held (epyc9: FAIRSHARE-) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p2__t1__cl9f71e63d__p
- 2026-12-07 23:06 PST ALERT [HOLD-OVERDUE -> CODEX-AN, KV-DISPATCH, KV-PUB, QC-PUB, S81-DISPATCH, SVC2, COORD] holds past their ETA: qwen_compute/cbx_q10__cl94a12200_h [owner CODEX-AN]; qwen_compute/coll_ft__cl78c7b300 [owner QC-PUB]; qwen_compute/coll_ftc [owner QC-PUB]; qwen_compute/coll_ftn [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner 
- 2026-12-07 23:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 23:08 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 23:08 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-3547392-1796713562 on loved-redfish: rc=12 after 1361 s, ended 07:08:03 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m12b/gen/ot_s81sl_leaf__t21.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m12b/gen/ot_s81sl_leaf__t21 -- bash -c python3 -I  | class=DESIGN-FAIL cause=ot-r
- 2026-12-07 23:11 PST WATCH [DIE-S81-KV] s81_v3 die PG (epyc7, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v3_pg.otrun.log): ot-run: WARN P-FALSE-GREEN: script /srv/opentallas-scratch2/claude/DIE-S81-KV/diepg.sh ends with `echo DIEPG_END` and has no set -e / pipefail: its exit status is 0 whatever failed before; a failure inside may be reported as exit 0 (use set -o pipefail / `|| exit $?`; OT_RUN_STRICT_PIPE
- 2026-12-07 23:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 566 unsigned rows, 63 changed since 2026-12-07 22:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 23:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 101 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-07 23:15 PST SMELL [SMELL-WATCH -> ATTEND; cc COORD] 1 kit-class(es): kit 5_1_grt [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/kit/smell_review/5_1_grt-1207-2315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-
- 2026-12-07 23:16 PST STATE [KV owner] kv3_hg_v1p4 ENDED at CTS (do-4_1_cts Error 241 = SIGTERM after the final CTS report; sender not found in the kill ledger). HELD, not relaunched with old leaves: it goes in the HGRR2 relaunch set when the example passes global route (COORD rule). 3_place database kept. hg others: v1p6 has 4_cts.odb (goes on to route as a stage-1 result), the rest and the HGRR2 example are in CTS
- 2026-12-07 23:16 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hg_v3 4_1_cts [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hg_v3/kv3_hg_v3/smell_review/4_1_cts-1207-2315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-07 23:16 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: 419026 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/ot_s81sl_leaf__t42-route-outgoing-giraffe-2221576-1796648808/vis_review/place-gp-1207-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-07 23:17 PST KIT-WAVE [s81] -> S81 die owner (COORD): 10 event(s): col_h10_r1__t1__cl95b37463__pv799da6f8 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_topology: NOT-RUN every requested host is held (epyc7: FAIRS) evid epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_r1__t1__cl95b37463__pv79
- 2026-12-07 23:10 PST EXPORTED [S81-SERDES] serdes__t1__clfe1f0815 and serdes__t13 auto-exported (AUTO-EXPORT.md; t1 in STAGE1-TALLY as EVIDENCE); lane holders on their dirs released. t14 (layout fix) GRT overflow 26 at iteration 17. t2/t12 first DR pass 63,991 / 64,237 violations; other routes still in pass 0.
- 2026-12-07 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 23:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 39 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_kvsys/kv3_astk, qwen_kvsys/qkd_hr_cdc_
- 2026-12-07 23:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 366 containers {'GRT-LABEL': 1, 'YOUNG': 96, 'NO-DATA': 22, 'KEEP': 130, 'PROGRESS': 6, 'PAUSED': 111}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] 
- 2026-12-07 23:18 PST DIED [S81-SVC] ot-run oth-ubuntu-2574378-1796714277 on mighty-parakeet: rc=143 after 66 s, ended 07:18:57, log /srv/opentallas-scratch2/claude/S81-SVC/widen/bind_client.log, cmd: --mem 48 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-SVC/widen/bind -- bash /srv/opentallas-scratch2/claude/S81-SVC | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81
- 2026-12-07 23:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 116 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-07 23:30 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-DISPATCH, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hg_v3 4_1_cts [CTS] intel2: CTS stage 2.1 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hg_v3/kv3_hg_v3/smell_review/4_1_cts-1207-2330PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT 
- 2026-12-07 23:31 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: dsdv_slice_lepw_mus_LP__t2 epyc9 oth-ubuntu-3734156-1796691454: DRT plateau at 8 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-07 23:31 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, COORD; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): dsdv_slice_lepw_mus_LP__t2 epyc9 oth-ubuntu-3734156-1796691454: DRT flat but low (8 violations, best fell 0.0 % (< 5 %) over the last 11 iterations (3.2 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): woul
- 2026-12-07 23:32 PST RENDER [SMELL-WATCH -> SIGN-S81; cc COORD] 1 checkpoint render(s) started: 2707652 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/SIGN-S81/h10r2/kit/vis_review/place-gp-1207-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lane
- 2026-12-07 23:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 379 containers {'GRT-LABEL': 1, 'YOUNG': 109, 'NO-DATA': 23, 'KEEP': 123, 'PROGRESS': 9, 'PAUSED': 114}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 kv3_pc_v1 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion)] 
- 2026-12-07 23:33 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 23:33 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-CREDIT/col_h10_r2__t1__cl99efd374__pv9ae398c2_1207055005/gen/col_h10_r2__t1__cl99efd374__pv9ae398c2/s2close: first null final null steps  (S2CLOSE.json 23:23)
- 2026-12-07 23:37 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 23:40 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): col_h10_r1__t1__cld01bb4ae FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_topology: NOT-RUN every requested host is held (epyc10: FAIR) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_r1__t1__cld01bb4ae/attempt_8; col_h9
- 2026-12-07 23:42 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-QC on epyc9 wrote 341 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm

