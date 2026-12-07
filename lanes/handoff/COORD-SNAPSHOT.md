# COORD snapshot 2026-12-07 13:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e4baf08cd7b3
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 26 live
- AUTO-CLOSE agent ? last post 2026-12-07 12:59 RESULT
- KV agent ? last post 2026-12-07 12:59 STATE
- ac2watch, agent ? last post 2026-12-07 12:58 WATCH
- NOPROG-FIX-1115 agent ? last post 2026-12-07 12:52 STATE
- s81 agent ? last post 2026-12-07 12:51 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-07 12:47 SMELL
- ATTEND agent ? last post 2026-12-07 12:47 QC-WATCH
- CODEX2-LEAF74 agent ? last post 2026-12-07 12:44 STATE
- qwen_compute agent ? last post 2026-12-07 12:42 KIT-WAVE
- STACK-TOOLS agent ? last post 2026-12-07 12:42 RESULT
- NOPROG-WATCHDOG agent ? last post 2026-12-07 12:30 STATE
- CBC-RULES-1119 agent ? last post 2026-12-07 12:17 HOURLY
- TABLE-AUTO agent ? last post 2026-12-07 12:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-07 12:07 STATE
- OVERFLOW-STOP agent ? last post 2026-12-07 12:02 WATCH
- REPEAT-STOP agent ? last post 2026-12-07 11:59 NEEDS-ACTION
- AUTO-CLEAN agent ? last post 2026-12-07 11:30 ALERT
- qwen_kvsys agent ? last post 2026-12-07 11:27 KIT-WAVE
- PLATEAU-ACT agent ? last post 2026-12-07 11:16 PLATEAU-ACT
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 11:08 NEEDS-LANE
- FLEET-OPS-R agent ? last post 2026-12-07 11:01 ALERT
- DIE-S1-OTHERS agent ? last post 2026-12-07 10:50 DIED
- MERGE-QUEUE agent ? last post 2026-12-07 10:21 KNOWN-RED
- hub-git-sync agent ? last post 2026-12-07 10:19 FLEET
- HEAD-BLOCK agent ? last post 2026-12-07 10:12 DIED
- FLOW-GUARD agent ? last post 2026-12-07 10:10 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 13:00 PST)
count_hourly (row 2026-12-07 12:05): signed any plan 631 | current plan 509 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 183 · held by die owner (plan event pending) 74 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +73) · congestion 32 (bk_sel__t2, +31) · other flow error 20 (col_h9_r2__t1__cl774acf45__pv11b6518d, +19) · cancelled (superseded) 17 (col_h10_r0_p1__t1_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 8 (cbn_q01__clab6e67f2, +7) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input mi
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 39 (kv3_hg_v1__r889141819, +38) · cancelled (superseded) 22 (kv3_hg, +21) · running 20 · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (11.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (6.4h) · owner S81-INT-R3
- [ ] STALE.KV 2 (cores 2, types 0) · by owner: KIT-WAVE-1 2
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-07 02:09 (10.9h) · owner KIT-WAVE-1
  - core qkd_hr_cdc_ch · SIGNED gen COUNTED @ 2026-12-07 02:09 (10.9h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 418 commits / missing none
- TOOLS-LAG qwen_kvsys 494 commits / missing none
- TOOLS-LAG s81 962 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 775 taps in 5 types, 0 over 1650 sinks; insertion max 335 ps (p50 272, p90 320), skew max 86 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 141 taps in 1 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 8736 taps in 78 types, 67 over 1650 sinks; insertion max 718 ps (p50 455, p90 467), skew max 273 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 12:05 | tolera L83.28/112 units0 free1457G | loved- L214.01/96 units40 free4471G | outgoi L214.77/96 units82 free3243G | renewe L191.14/96 units39 free4497G | civil- L208.44/96 units62 free3499G | mighty L118.29/96 units31 free4403G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    13:00:27 up 44 days,  8:40, 145 users,  load average: 108.93, 118.05, 115.38

## ot-run status
    ot-run status: localhost admits 208 GB (avail 503, reserve 0, fresh 0, peak 402.6) load 109/112 run 27 threads 242/112 root 82% scratch 1451 GB
    epyc7 admits 117 GB (avail 255, reserve 0, fresh 0, peak 626.4) load 184/96 run 42 threads 426/96 root 55% scratch 4424 GB
    epyc8 HELD (FAIRSHARE-MEM 59 GB available at 2026-12-07 10:19:05: no NEW job until 128 GB (running jobs untouched; delete this line to release))
    epyc9 admits 67 GB (avail 177, reserve 0, fresh 0, peak 245.4) load 212/96 run 39 threads 300/96 root 45% scratch 4448 GB
    epyc10 admits 48 GB (avail 148, reserve 0, fresh 0, peak 96.4) load 201/96 run 67 threads 466/96 root 68% scratch 3475 GB
    epyc13 admits 278 GB (avail 491, reserve 0, fresh 0, peak 67.7) load 112/96 run 33 threads 280/96 root 37% scratch 4393 GB
    epyc14 admits 272 GB (avail 384, reserve 0, fresh 0, peak 83.1) load 164/96 run 63 threads 370/96 root 6% scratch 6566 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 1174 min - /home/ubuntu: 12:53 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 12:59:17 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/ot_s81sl_leaf__t74: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row ot_s81sl_leaf__t74 is DRAFT: no relaunch / first attempt until its family row is 
    2026-12-07 12:59:17 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/ot_s81sl_leaf__t74: DESIGN-SAME-INPUT: attempt 4 ended ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: t
    2026-12-07 12:59:52 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 494 commits / missing none
    2026-12-07 12:59:52 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 962 commits / missing none
    2026-12-07 12:59:52 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-07 12:59:52 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 418 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 11:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_sc_v1__cl115da35f route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job feffdf2d88cd; sle_sc_v1__cl115da35f LAUNCHED (kw-qwenco-slescv1cl115da35f-5-72059)
- 2026-12-07 11:39 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 11:44 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 11:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 3 kit-class(es): ot_s81sl_leaf__t38 5_1_grt [GRT] epyc13: overflow 14064 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t38/attempt_8/gen/ot_s81sl_leaf__t38/smell_review/5_1_grt-1207-1145PST (rendering) | ot_s8
- 2026-12-07 11:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t6 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-dsdv_slice_c1x_C__t6-1115990-place-gp-1207-1145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your
- 2026-12-07 11:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 287 containers {'GRT-LABEL': 1, 'YOUNG': 86, 'NO-DATA': 5, 'KEEP': 113, 'PROGRESS': 5, 'PAUSED': 77}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 ot_s81sl_leaf__t38 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 14064 at round 10 > 1000] 
- 2026-12-07 11:47 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): ot_s81sl_leaf__t40__cl86ea32b3 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s8
- 2026-12-07 11:47 PST QC-WATCH [ATTEND]
- 2026-12-07 11:51 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t13 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (2 causes: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 4 earlier attempt(s) not in the ledger): PLAN item for the owner; fin
- 2026-12-07 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 11:52 PST: 287 running jobs, PROGRESSING 252, PLATEAU 1, SLOW 5, NO-PROGRESS 29 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 11:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): glue SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/glue__eb1e73448b flow flow-2026)
- 2026-12-07 11:55 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): ot_s81sl_leaf__t13 route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t13 rule=FINAL_OVERFLOW overflow=5848 hot=(215,645)-(258,688)um shar) job 6581066b4131; ot_s81sl_leaf__t23 route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_
- 2026-12-07 11:59 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t38 BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (2 causes: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fin
- 2026-12-07 12:00 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: phscan PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/noprog-review/vis_review/phscan-564055-place-gp-1207-1200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; l
- 2026-12-07 12:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 288 containers {'NO-PROGRESS': 1, 'YOUNG': 71, 'NO-DATA': 5, 'KEEP': 111, 'PROGRESS': 5, 'PAUSED': 95}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 2749177 5_2_route [NO-PROGRESS: drt_violations best 484 vs 487 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C
- 2026-12-07 12:02 PST WATCH [OVERFLOW-STOP] STOPPED tolerant-swine dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 unit=oth-ubuntu-2970147-1796643398 kit=/srv/opentallas-scratch2/claude/ot-jobs/svc_hi_dsdv_svc_rs__t1_rs-route-tolerant-swine-2971170-1796643401/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=svc_hi_dsdv_svc_rs__t1_rs rule=ITER_OVERFLOW overflow=30062 hot=(559,1419)-(602,1462)um share=8%; over
- 2026-12-07 12:04 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): ot_s81sl_leaf__t38 route FAIL ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t38 rule=FINAL_OVERFLOW overflow=11144 hot=(1032,731)-(1075,774)um s) job a9084c195cd9; ot_s81sl_leaf__t65 signoff FAIL ROUTING (routed-not-signed: drc 9 drc: FAIL 9; hold_ff: FAIL WNS -143.47 ps < 0) job 2a0f4967
- 2026-12-07 12:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 12:07 PST QC-WATCH [ATTEND]
- 2026-12-07 12:09 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 12:13 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): col_h9_r2__t1__clce45cab5__pv9a22736e PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[17.388,680.508]: E vertical channel 5.160 um < 10.8); col_h9_r2__t1__clce45cab5__pv9a22736e AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks
- 2026-12-07 12:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 557 unsigned rows, 55 changed since 2026-12-07 11:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 12:14 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 12:15 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t14 5_1_grt [GRT] epyc10: overflow 8363 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t14-837923-5_1_grt-1207-1215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structu
- 2026-12-07 12:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: so_1745848_short_09c955743f PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/so_1745848_short_09c955743f-place-gp-1207-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus re
- 2026-12-07 12:16 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t5/attempt_5/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1207-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer
- 2026-12-07 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 12:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 280 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 62, 'NO-DATA': 6, 'KEEP': 109, 'PROGRESS': 6, 'PAUSED': 95}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 2749177 5_2_route [NO-PROGRESS: drt_violations best 484 vs 487 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc10 ot_s81sl_leaf__t14 5_1_grt [GRT-L
- 2026-12-07 12:23 PST KIT-WAVE [s81] -> S81 die owner (COORD): 8 event(s): col_h10_r1__t1__cl95b37463__pvce76611c route FAIL INFRA (infra-gate-lost: post-CTS gate lost (postcts_gate_tt.json missing; postcts_gate_TT.log missing); FAIL_POSTCTS FAIL_POSTCTS GRT-RC tap pre-pass (tapbal_grt.tcl)) job 72fee43078d0; col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef route FAIL INFRA (infra-gate-lost: post-CTS gate lost (postcts_gate
- 2026-12-07 12:27 PST QC-WATCH [ATTEND]
- 2026-12-07 12:30 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wo 4_1_cts [CTS] epyc7: CTS stage 3.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_hub_Wo-1583484-4_1_cts-1207-1230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-07 12:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t40__clf8bbdae1 5_2_route [DRT] epyc7: fell < 70 % from iteration 3 to 6: 1000 -> 711; render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t40__clf8bbdae1-222-5_2_route-1207-1230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and
- 2026-12-07 12:31 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: so_1259036_short_fe842dded5 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-DISPATCH/s14_hgi/kv3_hgi_v2__cl2862d491/vis_review/place-gp-1207-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-07 12:32 PST KIT-WAVE [s81] -> S81 die owner (COORD): 4 event(s): svc_hi_dsdv_svc_pvso_entry__t2@4 HANG (report, cancel follows): HANG: stage place: no new log output for 90 min while the CPU still grows (watchdog stop only past 360 min, not a design verdict); cancelled only if the silence passes that limit; no stage-log output ; col_h10_r2__t1__cl99efd374__pv9ae398c2 LAUNCHED (kw-s81-colh10r2t1cl99efd374pv
- 2026-12-07 12:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t5/attempt_5/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1207-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer
- 2026-12-07 12:32 PST SMELL [SMELL-WATCH -> COORD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: work PLACE-GP: WNS -3073.4 ps, TNS -2312098, 1639 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/noprog-review/vis_review/phscan-564055-place-gp-1207-1200PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-07 12:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 277 containers {'NO-PROGRESS': 1, 'YOUNG': 78, 'NO-DATA': 6, 'KEEP': 110, 'PROGRESS': 6, 'PAUSED': 76}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 2749177 5_2_route [NO-PROGRESS: drt_violations best 484 vs 487 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C
- 2026-12-07 12:37 PST WATCH [ac2watch, intel2] /srv/opentallas-scratch2/claude/AUTO-CLOSE/hd_serdes/drcfix/s2: first {"tt_wns_ps": 38.41, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 5, "passed": true} final {"tt_wns_ps": 38.41, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 5, "passed": true} st
- 2026-12-07 12:38 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 12:40 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_kv3_hgi_v2__cl2862d491: first sign-off has no tt/ep_tt.tsv: /srv/opentallas-scratch2/claude/KV-DISPATCH/s14_hgi/kv3_hgi_v2__cl2862d491/s2close/so0 | timed from fresh (no record of this database) | first null | final null | steps:  (/srv/opentallas-scratch2/claude/KV-DISPATCH/s14_hgi/kv3_hgi_v2__cl2862d491/s2close/S2CLOSE.json)
- 2026-12-07 12:41 PST STATE [KV owner]. hg example kv3_hg_v1p2 finished detail route; stage-1 record chain running (epyc13).
- 2026-12-07 12:42 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): svc_hi_dsdv_svc_rs__t2 PREFLIGHT-ADVISORY macro_channels 2 (macro column 0 x[43.308,337.068]: E vertical channel 0.000 um < 10.8); svc_hi_dsdv_svc_rs__t2 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_tap_sinks,col_v,empty,fill,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off
- 2026-12-07 12:42 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbn_q11__cl49ae4555 signoff FAIL FLOW (routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; short_scan: NOT RUN (ERROR: no readable scan report (rc 1))) job e863add7d20e; cbn_q11__cl49ae4555 LAUNCHED (kw-qwenco-cbnq11cl49ae4555-3-76005)
- 2026-12-07 12:42 PST RESULT [STACK-TOOLS -> KV-DISPATCH] hg stack14 detail route ended with 19 violations (iter 0: 82,162): the listed ones are on M5 (Short x18 + EOL keep-out) in one row at y 316.997-317.375 um, x 1198-1234 um, repeating every 4.32 um: a local lower-layer spot, not on the added layers or die pads. Shorts will keep hg out of the ROUTED tier until fixed.
- 2026-12-07 12:44 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 12:45 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_ot_s81sl_leaf__t74: NOT CLOSED: 0 setup ends, 518 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": 8.49, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -221.21, "internal_hold_ends": 518, "port_hold_ends_parent": 1, "passed": false} | final {"tt_wns_ps": 8.49,
- 2026-12-07 12:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_c1x_C__t4 4_1_cts [CTS] epyc13: CTS stage 2.1 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice_c1x_C__t4/attempt_6/gen/dsdv_slice_c1x_C__t4/smell_review/4_1_cts-1207-1245PST (rendering). Early trigger (OWNER 04:1x): start 
- 2026-12-07 12:46 PST RENDER [SMELL-WATCH -> SPINE-HARDCORE, COORD; cc COORD] 1 checkpoint render(s) started: 2590642 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0c/kit/gen/ot_s81_spine_h9r0c__t1/vis_review/place-gp-1207-1245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 
- 2026-12-07 12:46 PST STATE [KV owner]. hg 19 violations: M5 PG stripes start 96 nm above the north face of one kv_cland_w257_ns macro (21 stripe ends). Repair from 6_final.odb running (epyc13 KV-DISPATCH/hgfix: trim those ends by 0.85 um, drop 21 vias, incremental detail_route; then record). Same pull-back added to the PV example pre-GRT hook (kv_cland_pullback.tcl). hgi routed with 0 shorts, not touched.
- 2026-12-07 12:46 PST SMELL [SMELL-WATCH -> SPINE-HARDCORE, COORD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kit PLACE-GP: WNS -4679.0 ps, TNS -1687788, 3089 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0c/kit/gen/ot_s81_spine_h9r0c__t1/vis_review/place-gp-1207-1245PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-07 12:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: svc_hi_dsdv_svc_rs__t5 PLACE-GP: WNS -448144.1 ps, TNS -693563776, 35471 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs__t5/attempt_5/gen/svc_hi_dsdv_svc_rs
- 2026-12-07 12:47 PST QC-WATCH [ATTEND]
- 2026-12-07 12:51 PST KIT-WAVE [s81] -> S81 die owner (COORD): 3 event(s): ot_s81sl_leaf__t7 PREFLIGHT-ADVISORY macro_channels 2 (macro column 2 x[509.868,1075.79]: E vertical channel 8.640 um < 10.8); ot_s81sl_leaf__t7 FAIL FLOW (tool / Tcl error @place: Error: resize.tcl, 5 PLACE-HPWL: global placement left at HPWL 1.6333e+08 um = 17.65 x its converged minimum (limit 1.3; per netlist se) evid epyc13:/srv/opentalla
- 2026-12-07 12:52 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-fixed-t74/kit/s2close: first {"tt_wns_ps": 8.49, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -221.21, "internal_hold_ends": 518, "port_hold_ends_parent": 1, "passed": false} final {"tt_wns_ps": 8.49, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -221.21, "internal_hold_ends": 518, "port_hold_ends_par
- 2026-12-07 12:52 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/KV-DISPATCH/s14_hgi/kv3_hgi_v2__cl2862d491/s2close: first null final null steps  (S2CLOSE.json 12:40)
- 2026-12-07 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 12:52 PST: 282 running jobs, PROGRESSING 246, PLATEAU 1, SLOW 15, NO-PROGRESS 20 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 12:55 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_cbn_q00__cld7bf7197: NOT CLOSED: 0 setup ends, 1 internal hold ends (residual lists each with its reason) | timed from fresh (no record of this database) | first {"tt_wns_ps": 24.35, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -0.46, "internal_hold_ends": 1, "port_hold_ends_parent": 2, "passed": false} | final {"tt_wns_ps": 24.35, "s
- 2026-12-07 12:58 PST WATCH [ac2watch, epyc8] /srv/opentallas-scratch2/claude/QC-OWNER/cld7bf7197-stage1-nonport-1206/gen/cbn_q00__cld7bf7197/s2close: first {"tt_wns_ps": 24.35, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -0.46, "internal_hold_ends": 1, "port_hold_ends_parent": 2, "passed": false} final {"tt_wns_ps": 24.35, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -0.46, "internal_hold_ends": 1, "
- 2026-12-07 12:59 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_ot_s81_etile__t2: PASS: extracted TT setup 16.19 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 16.19, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 565, "passed": true} | final {"tt_wns_ps": 16.19, "setup_ends_below_gate": 0, "inte
- 2026-12-07 12:59 PST STATE [KV owner -> COORD, R18]. (1) record-before-abstract for the hgi copies: epyc14 units kvc-bf-<type> start the stage-1 record as soon as 6_final.odb exists (cle0015330 short scan running). (2) the 10 epyc8 PC duplicates of epyc14 twins are being stopped (stopdup.log on epyc8). (3) census of the 13 UNCENSUSED/HELD KV units (kv3_pv*, kv3_pve): held by me on purpose, cause = old-stack GRT ove

