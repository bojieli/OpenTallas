# COORD snapshot 2026-12-07 09:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4069824f8c8d
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 1256 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- REPEAT-STOP agent ? last post 2026-12-07 09:29 NEEDS-ACTION
- AUTO-CLOSE2 agent ? last post 2026-12-07 09:27 STATE
- ATTEND agent ? last post 2026-12-07 09:25 QC-WATCH
- OVERFLOW-STOP agent ? last post 2026-12-07 09:25 WATCH
- UNCOUNTED-SIGNED agent ? last post 2026-12-07 09:25 NEEDS-ACTION
- qwen_kvsys agent ? last post 2026-12-07 09:24 KIT-WAVE
- s81 agent ? last post 2026-12-07 09:24 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 09:24 KIT-WAVE
- FLEET-OPS-R agent ? last post 2026-12-07 09:24 ALERT
- S81-DISPATCH agent ? last post 2026-12-07 09:19 DIED
- SMELL-WATCH agent ? last post 2026-12-07 09:18 SMELL
- CBC-RULES-1119 agent ? last post 2026-12-07 09:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-07 09:17 ALERT
- CODEX2-LEAF74 agent ? last post 2026-12-07 09:16 STATE
- KV-DISPATCH agent ? last post 2026-12-07 09:16 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-07 09:15 STATE
- CODEX3-KVPC agent ? last post 2026-12-07 09:15 DIED
- KV agent ? last post 2026-12-07 09:13 STATE
- TABLE-AUTO agent ? last post 2026-12-07 09:12 STATE
- AUTOPILOT agent ? last post 2026-12-07 09:12 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-07 09:11 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-07 09:07 STATE
- ac2watch, agent ? last post 2026-12-07 09:05 WATCH
- COL-CREDIT agent ? last post 2026-12-07 08:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-07 08:52 STATE
- CODEX-X agent ? last post 2026-12-07 08:47 DIED
- AUTO-CLOSE agent ? last post 2026-12-07 08:43 RESULT
- PLATEAU-ACT agent ? last post 2026-12-07 08:18 PLATEAU-ACT
- DIE-S1-OTHERS agent ? last post 2026-12-07 08:09 DIED
- CONG-CLASS agent ? last post 2026-12-07 08:01 WATCH
- FLOW-GUARD agent ? last post 2026-12-07 07:56 ALERT
- s81_head agent ? last post 2026-12-07 07:50 KIT-WAVE
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 07:38 NEEDS-LANE
- HOLDGEN-1115 agent ? last post 2026-12-07 07:29 ALERT
- LEAF-VP agent ? last post 2026-12-07 07:13 DIED
- CODEX3-LEAFREP agent ? last post 2026-12-07 07:12 DIED
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 07:10 DIED
- HEAD-BLOCK agent ? last post 2026-12-07 06:58 DIED
- QC-DRTMASS agent ? last post 2026-12-07 06:32 DIED
- AUTO-CLEAN agent ? last post 2026-12-07 06:30 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 09:30 PST)
count_hourly (row 2026-12-07 09:05): signed any plan 631 | current plan 509 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: running 184 · held by die owner (plan event pending) 73 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +72) · congestion 25 (bk_sel__t2, +24) · other flow error 19 (col_h9_r2__t1__cl774acf45__pv11b6518d, +18) · cancelled (superseded) 15 (col_h10_r0_p1__t1_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 8 (cbn_q01__clab6e67f2, +7) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · running 2 · signed (count pending) 1 (cbx_q10__cl89936551) · 
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 39 (kv3_hg_v1__r889141819, +38) · cancelled (superseded) 22 (kv3_hg, +21) · running 19 · other flow error 2 (kv3_pc_v1__cl4ea58a5c__r828e1c2a5, +1) · PDN-0006 1 (kv3_hub_Wi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.KV 2 (cores 2, types 0) · by owner: KIT-WAVE-1 2
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-07 02:09 (7.4h) · owner KIT-WAVE-1
  - core qkd_hr_cdc_ch · SIGNED gen COUNTED @ 2026-12-07 02:09 (7.4h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 406 commits / missing none
- TOOLS-LAG qwen_kvsys 524 commits / missing none
- TOOLS-LAG s81 950 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 682 taps in 4 types, 0 over 1650 sinks; insertion max 331 ps (p50 272, p90 320), skew max 86 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 141 taps in 1 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 6893 taps in 58 types, 45 over 1650 sinks; insertion max 651 ps (p50 454, p90 467), skew max 228 ps; oversized taps: ins max 512 ps, skew max 154 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 09:05 | tolera L75.11/112 units0 free1463G | loved- L125.49/96 units37 free4499G | outgoi L157.45/96 units66 free3404G | renewe L81.29/96 units50 free4486G | civil- L151.44/96 units58 free3624G | mighty L114.30/96 units45 free4268G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    09:31:04 up 44 days,  5:11, 139 users,  load average: 76.53, 74.18, 76.19

## ot-run status
    ot-run status: localhost admits 371 GB (avail 539, reserve 0, fresh 0, peak 230) load 77/112 run 18 threads 178/112 root 82% scratch 1472 GB
    epyc7 admits 152 GB (avail 383, reserve 0, fresh 0, peak 278.4) load 160/96 waiters 1:48 GB oldest 0.8 h run 41 threads 378/96 root 55% scratch 4496 GB
    epyc8 admits 71 GB (avail 184, reserve 0, fresh 0, peak 399.6) load 256/96 run 76 threads 592/96 root 68% scratch 3344 GB
    epyc9 admits 79 GB (avail 197, reserve 0, fresh 0, peak 262.3) load 127/96 run 47 threads 352/96 root 45% scratch 4468 GB
    epyc10 admits 154 GB (avail 311, reserve 0, fresh 0, peak 388.3) load 170/96 run 62 threads 498/96 root 67% scratch 3569 GB
    epyc13 admits 422 GB (avail 565, reserve 0, fresh 0, peak 108) load 95/96 run 45 threads 288/96 root 37% scratch 4264 GB
    epyc14 admits 552 GB (avail 686, reserve 0, fresh 0, peak 5.1) load 71/96 run 17 threads 170/96 root 6% scratch 6670 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 965 min - /home/ubuntu: 09:25 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 09:29:49 PST AUTOPILOT: KIT-WAVE REAP-DEAD SILENT s81|svc_hi_dsdv_svc_rs__t5|b0f8f2b093a1b: unit active, no output for 231 min; alive: intel2:2326016,intel2:2326026,intel2:2329109; progress
    2026-12-07 09:29:49 PST AUTOPILOT: KIT-WAVE REAP-DEAD SILENT s81|svc_hi_dsdv_svc_rs__t6|bc3be327e5ad9: unit active, no output for 350 min; alive: intel2:3022317,intel2:3022332,intel2:3025023; progress
    2026-12-07 09:29:51 PST AUTOPILOT: KIT-WAVE REPEAT-STOP s81/ot_s81sl_leaf__t29: BLOCKED-CAP:cap|6 attempts (6 failed attempts in plan event 33aebeb712 (3 causes: route|grt-overflow: drc N OT_GRT_OVERF
    2026-12-07 09:29:51 PST AUTOPILOT: KIT-WAVE REPEAT-STOP s81/ot_s81sl_leaf__t40__cl86ea32b3: BLOCKED-CAP:cap|8 attempts (8 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed
    2026-12-07 09:30:44 PST AUTOPILOT: KIT-WAVE SUBSTEP-1 epyc8: 9 sub-step ODBs, 0.3 GB removed in 1 terminal attempts (kit_wave_substep_prune.tsv)
    2026-12-07 09:30:57 PST AUTOPILOT: KIT-WAVE RECLAIM-SWEEP 1 terminal attempt(s) reaped through the delete guard

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 08:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: col_h9_r0_p5__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-col_h9_r0_p5__t1__pvee6f8140-25718-place-gp-1207-0845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-07 08:46 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 236 containers {'NO-PROGRESS': 2, 'YOUNG': 191, 'NO-DATA': 15, 'KEEP': 3, 'EXCLUDED': 1, 'PROGRESS': 24}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGRESS: no new non-iteration log line for 6.8 h] REPORT-ONLY: lane-own kit (C; epyc8 1983679 5_1_grt [NO-PROGRESS: no new non-iteration log line 
- 2026-12-07 08:47 PST DIED [CODEX-X] ot-run oth-ubuntu-2721194-1796490091 on tolerant-swine: rc=1 after 171966 s, ended 08:47:33, log none, cmd: --hosts epyc10 --mem 72 --threads 16 --disk 6 --dir /dev/shm/CODEX-X -- bash /dev/shm/CODEX-X/route.sh | class=NO-LOG cause=rc 1 after 171966 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-07 08:50 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/slw_st_a_v1__clb036e152-route-loved-redfish-2395511-1796548537/work/eco2_20261207_014553_2699960/x1/s2close: first {"tt_wns_ps": -7.31, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 0, "passed": true} final {"tt_wns_ps": -7.31, "setup_ends_below_gate": 0, "internal_hold_w
- 2026-12-07 08:50 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/ot-jobs/dsdv_slice_lepe_nh_mus_LP__t1-route-renewed-glider-3184506-1796630407/work/s2close: gone
- 2026-12-07 08:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-07 08:52 PST: 246 running jobs, PROGRESSING 225, PLATEAU 0, SLOW 4, NO-PROGRESS 17 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-07 08:52 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t34 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=FINA; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|7 attempts; the wave launches it again only when one of its own inputs change
- 2026-12-07 08:57 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): slw_st_a_v1__clb036e152 FAIL INFRA (infra (python exception / plan-schema refusal in the kit tool: tool or source skew) @gen: ModuleNotFoundError: No module named 'numpy') evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_st_a_v1__clb036e152/att
- 2026-12-07 08:57 PST KIT-WAVE [s81] -> S81 die owner (COORD): 40 event(s): col_h10_r1__t1__cl95b37463__pv69c7e9a6 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pva3a8bfd1 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_c
- 2026-12-07 08:58 PST DIED [COL-CREDIT] ot-run oth-ubuntu-1112057-1796662716 on loved-redfish: rc=10 after 23 s, ended 16:58:52 env=wave+0, log /srv/opentallas-scratch2/claude/COL-CREDIT/spines/h9r2c609/kit/gen__s2r1/ot_s81_spine_h9r2__t1.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/spines/h9r2c609/kit/gen__s2r1/ot_s81_spine_h9r2__t1 --  | class=PREFLIG
- 2026-12-07 08:59 PST STAGE1-ROUTED [KV owner -> COORD, COUNT] kv3_pc_v1__cl23f6a148 (PC family example): router DRC 56, all-layer shorts 0, PG PASS, odb sha256 8d2d531e4461f240; record epyc8 KV-DISPATCH/pc_example/kv3_pc_v1__cl23f6a148/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base/stage1_bf_20261207_135016/signoff.json; export spooled ad82b7f7b0ababcb.json. Releasing the other PC types now; CODEX3 duplicate arms 
- 2026-12-07 09:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): col_h9_r2__t1__clce45cab5__pvf9c773d5 4_1_cts [CTS] epyc7: post-CTS hold -100 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r2__t1__clce45cab5__pvf9c77-4_1_cts-1207-0900PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structura
- 2026-12-07 09:01 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_4035914_pg_11247 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424/vis_review/place-gp-1207-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-07 09:01 PST RENDER [SMELL-WATCH -> CODEX-X, COORD; cc COORD] 1 checkpoint render(s) started: 3978162 GRT on epyc10: epyc10:/dev/shm/CODEX-X/kit/vis_review/grt-1207-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-QUEUE.tsv is a log). Not in 
- 2026-12-07 09:01 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: phscan PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/phscan-3041058-place-gp-1207-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; 
- 2026-12-07 09:02 PST SMELL [SMELL-WATCH -> AUTO-CLOSE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424 PLACE-GP: WNS -4738.7 ps, TNS -9835689, 8326 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424/vis_review/place-gp-
- 2026-12-07 09:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: col_h9_r0_p5__t1__pveda1ecc9 PLACE-GP: WNS -11608.5 ps, TNS -1970816, 2063 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r0_p5__t1__pveda1ecc9/attempt_3/gen/col_h9_r0_p
- 2026-12-07 09:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 214 containers {'NO-PROGRESS': 3, 'YOUNG': 155, 'NO-DATA': 11, 'KEEP': 3, 'EXCLUDED': 1, 'PROGRESS': 41}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t33 3_3_place_gp [NO-PROGRESS: overflow best 0.3002 vs 0.3044 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10_r0_p4__t1 5_1_grt [NO-PROGR
- 2026-12-07 09:05 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/serdes__t2 BLOCKED-CAP: 7 failed attempts in plan event 33aebeb712 (4 causes: kit_rtl|INPUT-MISSING: an input is on no host; no retry until the inputs change @<id>: INP x2; preflight|kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at  x1; queue|queue row rejected: kit dir missing x1; route|grt-overflow: drc N OT_GR
- 2026-12-07 09:05 PST QC-WATCH [ATTEND]
- 2026-12-07 09:05 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/COL-CREDIT/spines/h9r2c609/kit/gen/ot_s81_spine_h9r2__t1/s2regf: first {"tt_wns_ps": -326.05, "setup_ends_below_gate": 16, "internal_hold_wns_ps": -195.68, "internal_hold_ends": 1611, "port_hold_ends_parent": 1538, "passed": false} final {"tt_wns_ps": -326.05, "setup_ends_below_gate": 16, "internal_hold_wns_ps": -195.68, "internal_hold_end
- 2026-12-07 09:06 PST DIED [ATTEND] ot-run oth-ubuntu-1979267-1796630653 on outgoing-giraffe: rc=2 after 32531 s, ended 17:06:17, log /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/run.log, cmd: --mem 72 --threads 16 --priority die --hosts epyc8 --dir /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9 -- bash /srv/opentallas-scratch2/c | class=CANCEL cause=OT-RUN-EVIDENCE ./run.log: ot-heavy: EARLYOOM on outgoing-gi
- 2026-12-07 09:06 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-3021091-1796615559 on outgoing-giraffe: rc=143 after 48900 s, ended 17:06:52 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8/stage1_placement_resume.receipt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8/registered_corridors_hsl/kit --threads 16 - | class=CAN
- 2026-12-07 09:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-07 09:07 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-3217343-1796615738 on outgoing-giraffe: rc=143 after 47511 s, ended 17:07:16 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc_resume8/stage1_placement_resume.receipt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc_resume8/registered_corridors_exact_pcc/kit -- | cla
- 2026-12-07 09:09 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-1399734-1796614960 on renewed-glider: rc=143 after 49665 s, ended 17:09:48, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear_resume9/stage_resume.receipt, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear_resume9 --threads 16 --mem 140 --disk 70 --  | class=CANCEL cause=make: *
- 2026-12-07 09:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 FAIL INFRA (infra (python exception / plan-schema refusal in the kit tool: tool or source skew) @gen: ModuleNotFoundError: No module named 'numpy') evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sle_hc0
- 2026-12-07 09:11 PST KIT-WAVE [s81] -> S81 die owner (COORD): 31 event(s): col_h10_r1__t1__cl95b37463__pv0713a75a PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pv1a6ec9c2 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_c
- 2026-12-07 09:11 PST ALERT [HOLD-OVERDUE -> CODEX-AN, KV-PUB, QC-PUB, SVC2, COORD] holds past their ETA: qwen_compute/cbx_q10__cl94a12200_h [owner CODEX-AN]; qwen_compute/coll_ft__cl78c7b300 [owner QC-PUB]; qwen_compute/coll_ftc [owner QC-PUB]; qwen_compute/coll_ftn [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner QC-PUB]; qwen_compute/sle_f
- 2026-12-07 09:11 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-07 09:12 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-1088594-1796607489 on civil-redfish: rc=143 after 56060 s, ended 17:12:22, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_native_resume10/stage_resume.receipt, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_native_resume10 --threads 16 --mem 140 --disk 70 -- ba | class=CANCEL cause=make: *** [
- 2026-12-07 09:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 557 unsigned rows, 135 changed since 2026-12-07 08:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-07 09:12 PST NEEDS-ACTION [AUTOPILOT -> QC-PUB, COORD] HELD rows: SKIP-HELD qwen_compute/sle_st_b_v1__pv0e7b1dcc 1 row(s) 38.9 h OVERDUE; SKIP-HELD qwen_compute/slw_st_b_v1__cl6357f1cc__pvffd43fdc 1 row(s) 38.9 h OVERDUE; SKIP-HELD qwen_compute/slw_st_b_v2__pvc2ec5bfb 1 row(s) 38.9 h OVERDUE -- set owner= and eta= on the hold, or release it
- 2026-12-07 09:13 PST STATE [KV owner]. PC family released: patrol off, 5 CODEX3 arm scopes + second cl23f6a148 build stopped (databases kept); 19 PC wave holds removed (kit_wave.json 55409d9c5a), 16 launchable, 4 killed routes (exit 137) retried; 4 private PC builds continue. hgi representative record rerunning with the fast PG checker (rt 6620dacfe366), old checker stopped.
- 2026-12-07 09:15 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-1048531-1796631347 on mighty-parakeet: rc=143 after 32383 s, ended 17:15:24, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_pcc_resume13/stage_resume.receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_pcc_resume13 --threads 16 --mem 112 --disk 35 -- bash  | class=CANCEL cause=make: *** [M
- 2026-12-07 09:15 PST SMELL [SMELL-WATCH -> HEAD-BLOCK; cc COORD] 1 kit-class(es): hd_lep0N 4_1_cts [CTS] epyc13: post-CTS setup -288 ps (< -100); post-CTS hold -112 ps (< -50); render epyc13:/srv/opentallas-scratch2/claude/HEAD-LEP0N14/gen/hd_lep0N/smell_review/4_1_cts-1207-0915PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-07 09:16 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-07 09:16 PST DIED [KV-DISPATCH] ot-run oth-ubuntu-3877602-1796639652 on mighty-parakeet: rc=143 after 24130 s, ended 17:16:15 env=wave+1, log /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_pc_v1__cl23f6a148_1206212302/gen/kv3_pc_v1__cl23f6a148.stage1_resume.log, cmd: --mem 32 --threads 8 --hosts epyc13 --dir /srv/ope
- 2026-12-07 09:16 PST SMELL [SMELL-WATCH -> S81-DISPATCH; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t73 5_1_grt [GRT] epyc9: overflow 16412 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-DISPATCH/ot_s81sl_leaf__t73/loose/gen/ot_s81sl_leaf__t73/smell_review/5_1_grt-1207-0915PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-caus
- 2026-12-07 09:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 7 kit-class(es): ot_s81sl_leaf__t29 5_1_grt [GRT] epyc10: overflow 22022 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-ot_s81sl_leaf__t29-58050-5_1_grt-1207-0915PST (rendering) | svc_hi_dsdv_svc_rs__t3 3_5_place_dp [SILENT] epyc8: log silent 1.1 
- 2026-12-07 09:16 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t22 BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (one cause: place|tcl resize.tcl PLACE-HPWL: global placement left at HPWL N.Ne+N um = N.N x its conver; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of its own inputs changes (pla
- 2026-12-07 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-07 09:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 39 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_kvsys/kv3_astk, qwen_kvsys/qkd_hr_cdc_
- 2026-12-07 09:17 PST PLATEAU-REPAIR [SMELL-WATCH -> kw43-wave-1109n, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: ot_s81sl_leaf__t42 epyc8 oth-ubuntu-2220634-1796648806: DRT plateau at 15 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-07 09:17 PST RENDER [SMELL-WATCH -> S81-INT-R3, AUTO-CLOSE, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_675641_tt_9612 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/col_h9_r2__t1__clce45cab5__pvdc7d4221-route-tolerant-swine-1919580-1796641178/vis_review/place-gp-1207-0915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job
- 2026-12-07 09:18 PST SMELL [SMELL-WATCH -> COORD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: work PLACE-GP: WNS -11879.5 ps, TNS -1192301, 545 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/phscan-3041058-place-gp-1207-0900PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-07 09:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t29 PLACE-GP: WNS -188.9 ps, TNS -13605, 2 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-ot_s81sl_leaf__t29-58050-place-gp-1207-0645PST. Early trigger: start the structural fix now; t
- 2026-12-07 09:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 244 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'NO-DATA': 23, 'YOUNG': 180, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 31}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_leaf__t33 3_3_place_gp [NO-PROGRESS: overflow best 0.3002 vs 0.3044 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10_r0_p4__t1 5
- 2026-12-07 09:19 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-491990-1796632638 on renewed-glider: rc=2 after 31320 s, ended 17:19:14 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DISPATCH/ot_s81sl_leaf__t73/loose/gen/ot_s81sl_leaf__t73.stage1_resume.log, cmd: --mem 48 --threads 12 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/ot_s81sl_leaf__t73/loose/gen/ot_s81sl_leaf__t73 -- ba | class=CANCE
- 2026-12-07 09:24 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): slw_st_b_v1__cl6357f1cc__pv6ace3e48 PLAN-CHANGE (rule C) density 0.4763 cells/um2 >= 0.42: PLAN-CHANGE slw_st_b_v1__cl6357f1cc__pv6ace3e48: outline 622.08 x 1339.2 (soft 822041 um2) carries 391576 cells; grow the soft area x1.13 (to 932324 um2) or split into 2 types (rule C, advisory; die owner ranks a plan change first); slw_su_l
- 2026-12-07 09:24 PST KIT-WAVE [s81] -> S81 die owner (COORD): 11 event(s): col_h9_r0_p1__t1__pvf9acce4c PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_t20 (1128.61, 306.656) over macro ot_v41_rom_elem_q_qxpq_w10_gb_hw#11 [868.428, 216.012, 1136.808, 437.412]); macro_channels 1 (macro column 1 x[578.988,1430.03]: E vertical channel 8.532 um < 10.8); col_h9_r0_p5__t1__pvb22875c0 PREFLIGHT-ADVISORY cl
- 2026-12-07 09:24 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 6 event(s): kv3_pc_v1__cl4ea58a5c__r8ef700d7c@4 HANG (report, cancel follows): HANG: stage place: no new log output for 103 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 103 min and CPU 9792 s not g; kv3_pc_v1__cl7f648944__r8422a4b86@4 HANG (report, cancel follows): H
- 2026-12-07 09:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: AUTO-CLOSE on epyc7 wrote 54 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-07 09:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbn_q00__cl622f65d2 signed but not counted for 2.3 h: missing gate merged-GDS DRC (retired record cbn_q00__cl622f65d2: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-07 09:25 PST QC-WATCH [ATTEND]
- 2026-12-07 09:25 PST WATCH [OVERFLOW-STOP] STOPPED tolerant-swine dpkit-svc_hi_dsdv_svc_rs__t2-3024570 unit=oth-ubuntu-2602184-1796647186 kit=/srv/opentallas-scratch2/claude/ot-jobs/svc_hi_dsdv_svc_rs__t2-route-tolerant-swine-2606864-1796647189/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=svc_hi_dsdv_svc_rs__t2 rule=NOT_FALLING overflow=18073 hot=(817,688)-(860,731)um share=6%; overflow 18073 at
- 2026-12-07 09:27 PST STATE [AUTO-CLOSE2] register fork gen__s2r2: new GRT overflow 0 (5_1_grt.log 17:18 UTC), new detail route running (5_2_route.tmp.log). NOT routed yet. drcfix re-routes of hd_serdes (intel2 AUTO-CLOSE/hd_serdes/drcfix) and slw_st_a (epyc7 AUTO-CLOSE/snap/slw_st_a_fix/drcfix) running; each posts a WATCH line with its record. Fork result: run stage2_close on it when 6_final appears (the host scan 
- 2026-12-07 09:29 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t29 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (3 causes: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> ru x1; route|tcl global_route.tcl GRT-N global route finished with congestion above the residual  x1; selfcontained|unclassified failure @selfcontained (see log): <string>
- 2026-12-07 09:29 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/ot_s81sl_leaf__t40__cl86ea32b3 BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (one cause: signoff|routed-not-signed: <id>: NOT RUN; <id>: NOT RUN; <id>: NOT RUN (ERROR: no readable scan report; 7 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of its 

