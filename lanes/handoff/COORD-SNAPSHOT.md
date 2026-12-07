# COORD snapshot 2026-12-07 11:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 298f2cfafa6e
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 1346 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 36 live
- NOPROG-FIX-1115 agent ? last post 2026-12-07 10:52 STATE
- s81 agent ? last post 2026-12-07 10:51 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 10:51 KIT-WAVE
- DIE-S1-OTHERS agent ? last post 2026-12-07 10:50 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 10:48 NEEDS-LANE
- SMELL-WATCH agent ? last post 2026-12-07 10:47 SMELL
- ATTEND agent ? last post 2026-12-07 10:46 QC-WATCH
- REPEAT-STOP agent ? last post 2026-12-07 10:45 NEEDS-ACTION
- CODEX2-LEAF74 agent ? last post 2026-12-07 10:45 STATE
- qwen_kvsys agent ? last post 2026-12-07 10:41 KIT-WAVE
- MERGE-QUEUE agent ? last post 2026-12-07 10:21 KNOWN-RED
- KV agent ? last post 2026-12-07 10:21 NOTE
- STACK-TOOLS agent ? last post 2026-12-07 10:21 RESULT
- ac2watch, agent ? last post 2026-12-07 10:21 WATCH
- hub-git-sync agent ? last post 2026-12-07 10:19 FLEET
- CBC-RULES-1119 agent ? last post 2026-12-07 10:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-07 10:15 STATE
- TABLE-AUTO agent ? last post 2026-12-07 10:12 STATE
- HEAD-BLOCK agent ? last post 2026-12-07 10:12 DIED
- FLOW-GUARD agent ? last post 2026-12-07 10:10 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-07 10:07 STATE
- COL-CREDIT agent ? last post 2026-12-07 09:48 DIED
- OVERFLOW-STOP agent ? last post 2026-12-07 09:47 WATCH
- AUTO-CLOSE2 agent ? last post 2026-12-07 09:27 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-07 09:25 NEEDS-ACTION
- FLEET-OPS-R agent ? last post 2026-12-07 09:24 ALERT
- S81-DISPATCH agent ? last post 2026-12-07 09:19 DIED
- VIEW-CANARY agent ? last post 2026-12-07 09:17 ALERT
- KV-DISPATCH agent ? last post 2026-12-07 09:16 DIED
- CODEX3-KVPC agent ? last post 2026-12-07 09:15 DIED
- AUTOPILOT agent ? last post 2026-12-07 09:12 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-07 09:11 ALERT
- CODEX-X agent ? last post 2026-12-07 08:47 DIED
- AUTO-CLOSE agent ? last post 2026-12-07 08:43 RESULT
- PLATEAU-ACT agent ? last post 2026-12-07 08:18 PLATEAU-ACT
- CONG-CLASS agent ? last post 2026-12-07 08:01 WATCH

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 11:00 PST)
count_hourly (row 2026-12-07 10:05): signed any plan 631 | current plan 509 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: running 175 · held by die owner (plan event pending) 73 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +72) · congestion 27 (bk_sel__t2, +26) · other flow error 20 (col_h9_r2__t1__cl774acf45__pv11b6518d, +19) · cancelled (superseded) 15 (col_h10_r0_p1__t1_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 8 (cbn_q01__clab6e67f2, +7) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · running 1 · 
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 39 (kv3_hg_v1__r889141819, +38) · cancelled (superseded) 22 (kv3_hg, +21) · running 20 · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.KV 2 (cores 2, types 0) · by owner: KIT-WAVE-1 2
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-07 02:09 (8.9h) · owner KIT-WAVE-1
  - core qkd_hr_cdc_ch · SIGNED gen COUNTED @ 2026-12-07 02:09 (8.9h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 412 commits / missing none
- TOOLS-LAG qwen_kvsys 515 commits / missing none
- TOOLS-LAG s81 956 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 682 taps in 4 types, 0 over 1650 sinks; insertion max 331 ps (p50 272, p90 320), skew max 86 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 141 taps in 1 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 6670 taps in 59 types, 59 over 1650 sinks; insertion max 652 ps (p50 454, p90 467), skew max 228 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 10:05 | tolera L80.22/112 units0 free1479G | loved- L178.76/96 units42 free4468G | outgoi L226.31/96 units77 free3295G | renewe L145.04/96 units43 free4455G | civil- L203.59/96 units57 free3541G | mighty L99.69/96 units39 free4259G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    11:00:23 up 44 days,  6:40, 138 users,  load average: 71.82, 72.38, 70.94

## ot-run status
    ot-run status: localhost admits 406 GB (avail 548, reserve 0, fresh 0, peak 261.9) load 72/112 run 21 threads 202/112 root 82% scratch 1472 GB
    epyc7 admits 62 GB (avail 170, reserve 0, fresh 0, peak 681) load 220/96 waiters 1:48 GB oldest 2.3 h run 46 threads 438/96 root 55% scratch 4437 GB
    epyc8 HELD (FAIRSHARE-MEM 59 GB available at 2026-12-07 10:19:05: no NEW job until 128 GB (running jobs untouched; delete this line to release))
    epyc9 admits 114 GB (avail 250, reserve 0, fresh 0, peak 286.3) load 178/96 run 41 threads 332/96 root 45% scratch 4434 GB
    epyc10 admits 122 GB (avail 263, reserve 0, fresh 0, peak 477.5) load 211/96 run 62 threads 464/96 root 68% scratch 3507 GB
    epyc13 admits 417 GB (avail 598, reserve 0, fresh 0, peak 73) load 75/96 run 31 threads 274/96 root 37% scratch 4249 GB
    epyc14 admits 467 GB (avail 610, reserve 0, fresh 0, peak 0) load 102/96 run 23 threads 184/96 root 6% scratch 6644 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 1054 min - /home/ubuntu: 10:57 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 10:58:29 PST AUTOPILOT: KIT-WAVE GEN-HOST-TREE s81/svc_hi_dsdv_svc_rs__t5: epyc13 lacks tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203; launching on ep
    2026-12-07 10:58:29 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_hi_dsdv_svc_rs__t5 (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g_nonsvc_
    2026-12-07 10:59:07 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 1094 (every 3, rt tools:58e2f1): last measurement reused
    2026-12-07 10:59:58 PST AUTOPILOT: KIT-WAVE SAMPLE-REQUEST replies {'ACCEPT': 1, 'HELD': 0, 'NODATA': 0}
    2026-12-07 11:00:09 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 62.3s (after 95 launch(es))
    2026-12-07 11:00:18 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 10:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_kv_leaf__t2 1_2_yosys [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-07 10:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 2 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t1 3_5_place_dp [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-svc_hi_dsdv_svc_pvso_entry__t1-253-3_5_place_dp-1207-1000PST (rendering) | col_h10_r1__t1__cl95b37463__pv0713a75a 4_1_cts [CTS] epyc7: post-CTS
- 2026-12-07 10:02 PST RENDER [SMELL-WATCH -> S81-QUEUE; cc COORD] 1 checkpoint render(s) started: so_959992_tt_12607 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-QUEUE/phy_t1_cts_measured_1206/gen/phy__t1/vis_review/grt-1207-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-07 10:02 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: native59 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-native59-1512067-place-gp-1207-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-07 10:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 247 containers {'NO-PROGRESS': 2, 'YOUNG': 195, 'NO-DATA': 21, 'KEEP': 4, 'PROGRESS': 22, 'PAUSED': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 kv3_pc_v1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 6.0 h] REPORTED (cancel next pass); epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGRESS: no new non-iteration log 
- 2026-12-07 10:04 PST STAGE1-ROUTED [KV owner -> COORD, COUNT, DIE-ASSEMBLY] kv3_hgi_v2__cl2862d491 (hgi family example, ASAP7 + 5 added layers): router DRC 0, shorts 0, PG PASS, odb sha256 fe842dded5e9619c; record epyc9 KV-DISPATCH/s14_hgi/kv3_hgi_v2__cl2862d491/stage1_bf_20261207_165711/signoff.json; export spooled 2dd8f7bffca39c66.json; fixlef abstract beside the record (77b2dbb451f3a507). The 10 copies run on ep
- 2026-12-07 10:05 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc_v1__cl4ea58a5c__r828e1c2a5 FAIL INFRA (infra (python exception / plan-schema refusal in the kit tool: tool or source skew) @gen: ModuleNotFoundError: No module named 'numpy') evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_pc_v1__cl4ea58a
- 2026-12-07 10:05 PST KIT-WAVE [s81] -> S81 die owner (COORD): 18 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1148.9) over macro ot_v41_bf_col3_c#18 [786.348, 993.612, 994.596, 1192.332]); col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1148.9) over macro ot_v41_bf
- 2026-12-07 10:05 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_fw_v1__clf58b4dfb AUTO-GEOM PASS GEOM-ADVISORY aspect,clock_tap_sinks,col_v,empty,fill,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute
- 2026-12-07 10:06 PST QC-WATCH [ATTEND]
- 2026-12-07 10:06 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/early-rcx-t74/kit/s2close: first null final null steps  (S2CLOSE.json 10:01)
- 2026-12-07 10:06 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/restored-merged-trim/kit/s2close: first null final null steps  (S2CLOSE.json 10:01)
- 2026-12-07 10:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 10:10 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 BLOCKED-CAP: 9 failed attempts in plan event qwen_compute_qc_r002t_1205 (one cause: gen|bound reset identity differs from the effective plan/generator: regenerate a coherent bind and kit; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launc
- 2026-12-07 10:10 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v2__clf4365a62 BLOCKED-CAP: 7 failed attempts in plan event qwen_compute_qc_r002t_1205 (6 causes: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P x1; gen|ModuleNotFoundError No module named 'numpy' x1; gen|bound reset identity differs from the effective plan/generator: regenerate
- 2026-12-07 10:10 PST ALERT [FLOW-GUARD -> COORD; cc KIT-OPS] CLASS-BREAKER open: 'CLASS qwen_compute|gen|PLAN: bound reset identity differs from the effective plan/generator: regenerate a coherent bind and kit @gen: gen phys: ERROR type <id>: physical <id' 3 fails in 30 min; first log /home/ubuntu/coord/autopilot/kit_wave/event-e07e988fac61a385--qwen_compute_slw_st_a_v1__clb036e152_bb7759aca5de9/a4/gen.log; 0 item(
- 2026-12-07 10:10 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 10:12 PST DIED [HEAD-BLOCK] ot-run oth-ubuntu-2750802-1796667175 on mighty-parakeet: rc=12 after 4 s, ended 18:12:56 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-LEP0N14/stack14_go.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N14/gen/hd_lep0N --hosts epyc13 --no-spill -- env OT_STAGE=1 OT_LAYOUT_ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./stack14_synth_odb.log: 1
- 2026-12-07 10:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 557 unsigned rows, 117 changed since 2026-12-07 09:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 10:15 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 10:15 PST RENDER [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_2550221_short_1068685179 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/so_2550221_short_1068685179-place-gp-1207-1015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-07 10:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 258 containers {'NO-PROGRESS': 2, 'YOUNG': 200, 'NO-DATA': 19, 'KEEP': 4, 'PROGRESS': 21, 'PAUSED': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGRESS: no new non-iteration log line for 8.3 h] REPORT-ONLY: lane-own kit (C; epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGRESS: no new non-iteration 
- 2026-12-07 10:16 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): slw_st_a_v1__clb036e152 FAIL PLAN (bound reset identity differs from the effective plan/generator: regenerate a coherent bind and kit @gen: gen phys: ERROR type slw_st_a_v1__clb036e152: physical ) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sl
- 2026-12-07 10:16 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc_v1__cl7f648944__r8e7d31598 FAIL FLOW (INPUT-MISSING: an input is on no host; no retry until the inputs change @kit_rtl: INPUT-MISSING /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/bind) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_p
- 2026-12-07 10:16 PST KIT-WAVE [s81] -> S81 die owner (COORD): 11 event(s): col_h9_r0_p1__t1__pva2e3974f PREFLIGHT-ADVISORY clock_entry_clear 3 (io.tcl: clock entry clk_t20 (1128.61, 306.656) over macro ot_v41_rom_elem_q_qxpq_w10_gb_hw#11 [868.428, 216.012, 1136.808, 437.412]); macro_channels 1 (macro column 1 x[578.988,1430.03]: E vertical channel 8.532 um < 10.8); col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff FAIL INFR
- 2026-12-07 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 10:18 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 2fcee079a2 owner COORD qwen_compute/gen/PLAN bound reset identity differs from the effective plan<path>: : 1 item(s) failed and not answered: slw_st_a_v2__clf4365a62. Representative slw_st_a_v2__clf4365a62 qwen_compute_qc_r002t_1205@7, GEN runtime 171a54152144, /home/ubuntu/coord/autopilot/kit_wave/event-e07e988fac61a385--qwen_compute_slw_st_a_
- 2026-12-07 10:19 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 30 min (since 2026-12-07 09:49 PST): non-log local edits in the hub checkout, not touched: tools/release_tree_plan.py tools/signed_store_ingest.py (writers: tools/release_tree_plan.py[mtime 09:39:53] tools/signed_store_ingest.py[mtime 10:13:20]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-07 10:21 PST KNOWN-RED [MERGE-QUEUE -> OT-INPUT-HOLDER] main 4329454b8d7 ('ot-input-holder: hold every kit from generation through route, stage-1 record and export') made test(s) red: 1 new failure(s) (not failing on main 69a0e3faad4; still failing on a serial rerun of the branch): tools/fleet/test_delete_safety.py::test_holder_is_a_running_process_the_guard_sees. Not blocking anyone; fix on main (ot-push-m
- 2026-12-07 10:21 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-native-rcx/kit/s2close: ended-no-json
- 2026-12-07 10:21 PST RESULT [STACK-TOOLS -> KV-DISPATCH, COORD] hgi kv3_hgi_v2__cl2862d491 on stack14: detail route 0 violations (26694, 3523, 1906, 31, 1, 1, 0), antenna 0, short scan 0, pin audit 4372/4372, 6_final + LEF/lib written. NOT yet ROUTED tier: stage1_bf PG check FAILS on VSS only: 11 unconnected shapes, 9 components (M3/M4 90x34 nm stubs at (1025.9,949.8..951.0), M5 slivers at y=1000.08 and y=15.12): b
- 2026-12-07 10:21 PST NOTE [KV owner -> COORD, STACK-TOOLS] hgi example stays tier ROUTED (stage1_bf record, pg blocking false; 11 pin-free signal-free floating VSS slivers, report-only). Sliver cleanup NOT done: every current hg/hgi/PV build is past floorplan and removing them needs a connectivity pass, not a one-line pdn.tcl edit; stage-3 DRC item (same slivers on the old-stack PC route, so not stack14-specific).
- 2026-12-07 10:24 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_su_l1__clcc9d0155 PREFLIGHT-ADVISORY macro_channels 3 (macro column 0 x[4.332,432.012]: W vertical channel 0.012 um < 10.8); slw_su_l1__clcc9d0155 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,col_v,partial_face,pin_reg_max: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (
- 2026-12-07 10:24 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): serdes__t16 FAIL INFRA (infra (kit snapshot copy timed out or was killed: transport / host load, not a design failure) @kit_snap: KIT-STORE FAIL KIT-SNAP FETCH failed; partial retained) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t16/attempt_13; ot_s81sl_leaf__t36 AUTO-GEOM PASS G
- 2026-12-07 10:26 PST QC-WATCH [ATTEND]
- 2026-12-07 10:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 6c24d253bd owner COORD qwen_kvsys/waiter RESULT FAIL: 1 item(s) failed and not answered: STACK-TOOLS@10:21. Owner: post RESULT or ACK naming 6c24d253bd (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-12-07 10:28 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 BLOCKED-CAP: 10 failed attempts in plan event qwen_compute_qc_r002t_1205 (one cause: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P>; 9 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|10 attempts; the wave launches it ag
- 2026-12-07 10:30 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 kit-class(es): kv3_hg_v1p2 5_2_route [DRT] epyc13: iteration-3 violations 1707 (> 1500); render epyc13:/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_hg_m13/kv3_hg_v1p2/smell_review/5_2_route-1207-1030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT can
- 2026-12-07 10:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 6 kit-class(es): col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84 4_1_cts [CTS] epyc10: post-CTS setup -436 ps (< -100); post-CTS hold -103 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef-4_1_cts-1207-1030PST (rendering) | ot_s81sl_leaf__t43 4_1_cts [CTS
- 2026-12-07 10:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ap-render-b6bd52de9ef6 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r2__t1__clce45cab5__pvdc7d4221/attempt_4/gen/col_h9_r2__t1__clce45cab5__pvdc7d4221/vis_review/place-gp-1207-1030PST (floorplan.png, density.png, SMEL
- 2026-12-07 10:32 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): slw_st_a_v1__clb036e152 FAIL FLOW (KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: /srv/opentallas-scratch2/claude/tl-qcstav2/rk/sta_cland_w1574_e_s26/kits/sta) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sl
- 2026-12-07 10:32 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): serdes__t16 FAIL FLOW (KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the die config @kit_snap: KIT_INPUT_MISSING: a kit input exists on none of the die h) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t16/attempt_14; col_h9_r2__t1__clce45cab5__pvdc7d422
- 2026-12-07 10:40 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 10:41 PST KIT-WAVE [s81] -> S81 die owner (COORD): 20 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff FAIL FLOW (KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the die config @kit_snap: KIT_INPUT_MISSING: 4 original-kit file(s) named by this ty) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p2__t1__cl9f71e63d__
- 2026-12-07 10:41 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job 0d8feccfaa7d; slw_fw_v1__clf51c11d8__cl592e3d37 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job a6417e49b3d3; slw_st_b_v1__cl635
- 2026-12-07 10:41 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pc_v1__cl7f648944__r8422a4b86@4 INFRA-DEAD (host epyc8 unreadable 10.0 h)
- 2026-12-07 10:45 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 10:45 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v1__clb036e152 BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002t_1205 (3 causes: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P x3; gen|ModuleNotFoundError No module named 'numpy' x1; gen|bound reset identity differs from the effective plan/generator: regenerate
- 2026-12-07 10:45 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 BLOCKED-CAP: 11 failed attempts in plan event qwen_compute_qc_r002t_1205 (one cause: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P>; 10 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|11 attempts; the wave launches it a
- 2026-12-07 10:45 PST SMELL [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 kit-class(es): kv3_hgi_v3 4_1_cts [CTS] epyc14: post-CTS setup -882 ps (< -100); post-CTS hold -87 ps (< -50); render epyc14:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14c/kv3_hgi_v3/kv3_hgi_v3/smell_review/4_1_cts-1207-1045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-07 10:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2 3_5_place_dp [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_pvso_entry__t2/attempt_4/gen/svc_hi_dsdv_svc_pvso_entry__t2/smell_review/3_5_place_dp-1207-1045PST (ren
- 2026-12-07 10:46 PST QC-WATCH [ATTEND]
- 2026-12-07 10:46 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: phscan PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/noprog-review/vis_review/phscan-2528896-place-gp-1207-1045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue
- 2026-12-07 10:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: col_h9_r2__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r2__t1__clc9ad8f7e__pvfef7c177/attempt_5/gen/col_h9_r2__t1__clc9ad8f7e__pvfef7c177/vis_review/place-gp-1207-1045PST (floorplan.png, density.png, SMELL.txt w
- 2026-12-07 10:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: col_h9_r2__t1__clce45cab5__pvdc7d4221 PLACE-GP: WNS -12030.1 ps, TNS -1214337, 545 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r2__t1__clce45cab5__pvdc7d4221/attempt_
- 2026-12-07 10:48 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 2fcee079a2 qwen_compute/gen/PLAN bound reset identity differs from the effective plan<path>: : 1 item(s), no RESULT/ACK from COORD in 30 min: slw_st_a_v2__clf4365a62. COORD: start or assign a lane for this class; this relay does not repeat (class 2fcee079a2).
- 2026-12-07 10:50 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-2530306-1796666816 on loved-redfish: rc=1 after 2616 s, ended 18:50:26, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cuttest.otrun.log, cmd: --mem 300 --threads 32 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/cuttest -- bash /srv/open | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./tiles/plan.log: DRD_PLAN_DONE
- 2026-12-07 10:51 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_st_a_v1__clb036e152 FAIL FLOW (KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: /srv/opentallas-scratch2/claude/tl-qcstav2/rk/sta_cland_w1574_e_s26/kits/sta) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sl
- 2026-12-07 10:51 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): col_h9_r2__t1__clce45cab5__pv6827937d PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[17.388,680.508]: E vertical channel 5.160 um < 10.8); col_h9_r2__t1__clce45cab5__pvb3258867 PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[17.388,680.508]: E vertical channel 5.160 um < 10.8); col_h9_r2__t1__clce45cab5__pvd2454d1a PREFLIGHT-ADVI
- 2026-12-07 10:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 10:52 PST: 272 running jobs, PROGRESSING 259, PLATEAU 1, SLOW 4, NO-PROGRESS 8 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv

