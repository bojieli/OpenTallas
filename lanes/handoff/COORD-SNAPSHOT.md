# COORD snapshot 2026-12-08 01:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3024d5aa159c
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- KV agent ? last post 2026-12-08 01:44 STATE
- DIE-S81-KV agent ? last post 2026-12-08 01:43 SIZE-WITH-LEAVES
- KV-AREA agent ? last post 2026-12-08 01:43 LAUNCHED
- S81-DSDV agent ? last post 2026-12-08 01:42 DIED
- COL-CREDIT agent ? last post 2026-12-08 01:40 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-08 01:36 STATE
- KV-PV agent ? last post 2026-12-08 01:36 DIED
- S81-DISPATCH agent ? last post 2026-12-08 01:34 DIED
- ac2watch, agent ? last post 2026-12-08 01:34 WATCH
- KV-PV, agent ? last post 2026-12-08 01:33 STATE
- kw43-wave-1109n agent ? last post 2026-12-08 01:32 DIED
- SMELL-WATCH agent ? last post 2026-12-08 01:31 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-08 01:30 STATE
- S81-LEAF-ERR agent ? last post 2026-12-08 01:28 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 01:28 HANDOVER
- s81 agent ? last post 2026-12-08 01:27 KIT-WAVE
- HEAD-BLOCK agent ? last post 2026-12-08 01:27 DIED
- FLEET-OPS-R agent ? last post 2026-12-08 01:24 ALERT
- ATTEND agent ? last post 2026-12-08 01:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-08 01:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-08 01:15 PLATEAU-ACT
- OVERFLOW-STOP agent ? last post 2026-12-08 01:14 WATCH
- TABLE-AUTO agent ? last post 2026-12-08 01:12 STATE
- DIE-QC agent ? last post 2026-12-08 01:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 01:07 STATE
- qwen_compute agent ? last post 2026-12-08 01:03 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-08 01:03 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-08 00:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-08 00:26 KNOWN-RED
- AUTO-CLOSE agent ? last post 2026-12-08 00:09 RESULT
- HOLD-OVERDUE agent ? last post 2026-12-08 00:02 ALERT
- AUTOPILOT agent ? last post 2026-12-08 00:02 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 01:45 PST)
count_hourly (row 2026-12-08 01:05): signed any plan 632 | current plan 510 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 121 · held by die owner (plan event pending) 105 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +104) · timing after route 50 (col_h10_r2__t1__clac068e56, +49) · cancelled (superseded) 29 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +28) · other flo
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 7 (cbn_q01__clab6e67f2, +6) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 5 (cbf_q00__cl870de686, +4) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · cancelled (superseded) 3 (glue, +2) · signed (count pending) 
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 36 (kv3_hg, +35) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 480 commits / missing none
- TOOLS-LAG qwen_kvsys 478 commits / missing none
- TOOLS-LAG s81 1024 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19747 taps in 188 types, 116 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 01:05 | tolera L231.65/112 units0 free1059G | loved- L209.05/96 units87 free3209G | outgoi L197.34/96 units58 free2638G | renewe L225.88/96 units67 free3654G | civil- L184.52/96 units97 free2874G | mighty L197.50/96 units60 free4120G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  362G   83G  82% /
    01:45:43 up 44 days, 21:25, 236 users,  load average: 270.85, 282.14, 275.53

## ot-run status
    ot-run status: localhost HELD (FAIRSHARE-MEM 116 GB available at 2026-12-08 01:26:00: no NEW job until 150 GB (running jobs untouched; delete this line to relea
    epyc7 admits 156 GB (avail 315, reserve 0, fresh 0, peak 156) load 170/96 waiters 4:286 GB oldest 12.6 h run 71 threads 519/96 root 55% scratch 3142 GB
    epyc8 admits 44 GB (avail 142, reserve 0, fresh 0, peak 185.2) load 233/96 waiters 1:49 GB oldest 12.4 h run 49 threads 512/96 root 68% scratch 2616 GB
    epyc9 admits 90 GB (avail 213, reserve 0, fresh 0, peak 219.9) load 205/96 waiters 1:66 GB oldest 6.8 h run 51 threads 574/96 root 45% scratch 3635 GB
    epyc10 admits 85 GB (avail 206, reserve 0, fresh 0, peak 281) load 199/96 run 108 threads 909/96 root 71% scratch 2861 GB
    epyc13 HELD (FAIRSHARE-MEM 30 GB available at 2026-12-08 01:26:00: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc14 admits 115 GB (avail 252, reserve 0, fresh 0, peak 18.6) load 215/96 run 65 threads 496/96 root 6% scratch 5884 GB
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 1940 min - /home/ubuntu: 01:44 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 01:44:11 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_st_a_v1__clb036e152: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-08 01:44:11 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-08 01:45:39 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 478 commits / missing none
    2026-12-08 01:45:39 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1030 commits / missing none
    2026-12-08 01:45:39 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 8 commits / missing none
    2026-12-08 01:45:39 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 487 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 01:03 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pc__cl254f2e73__r8b421e514@6 INFRA-DEAD (host epyc8 unreadable 2.1 h)
- 2026-12-08 01:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 366 containers {'GRT-LABEL': 2, 'YOUNG': 60, 'NO-DATA': 23, 'KEEP': 117, 'PROGRESS': 25, 'PAUSED': 139}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 ot_s81sl_leaf__t41 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 6377 at round 10 > 1000] ; epyc9 ot_s81sl_leaf__t73 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 16412 at round 10 > 100
- 2026-12-08 01:03 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/eng__t1/attempt_3/gen/eng__t1/s2close: first {"tt_wns_ps": -173.36, "setup_ends_below_gate": 1, "internal_hold_wns_ps": -97.87, "internal_hold_ends": 2460, "port_hold_ends_parent": 1625, "passed": false} final {"tt_wns_ps": -173.79, "setup_ends_below_gate": 1, "internal_hold_wns_ps": 
- 2026-12-08 01:03 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-1544365-1796708404 on loved-redfish: rc=21 after 12232 s, ended 09:03:50 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t5m12b/gen/ot_s81sl_leaf__t5.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t5m12b/gen/ot_s81sl_leaf__t5 -- bash -c python3 -I /s | class=ROUTE-FAIL cause=OT-RUN
- 2026-12-08 01:07 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-08 01:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-08 01:07 PST DIED [ATTEND] ot-run oth-ubuntu-2682282-1796714672 on mighty-parakeet: rc=3 after 6189 s, ended 09:07:35, log /srv/opentallas-scratch2/claude/ATTEND/pineco/sle_fw_v2__cl69f5e854/job.log, cmd: --mem 28 --threads 4 --priority die --hosts epyc13 --dir /srv/opentallas-scratch2/claude/ATTEND/pineco/sle_fw_v2__cl69f5e854 -- bash /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./job.log: - stage 1 r
- 2026-12-08 01:09 PST DIED [DIE-QC] ot-push-main otpush-tolerant-swine-2862169 on tolerant-swine: rc=3 after 14 s, ended 01:09:28, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-08 01:10 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-1741283-1796708905 on loved-redfish: rc=2 after 12128 s, ended 09:10:27 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t6rs_spread/gen/svc_hi_dsdv_svc_rs__t6_rs.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wa
- 2026-12-08 01:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 568 unsigned rows, 52 changed since 2026-12-08 00:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 01:14 PST KIT-WAVE [s81] -> S81 die owner (COORD): 6 event(s): col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 signoff FAIL TIMING (routed-not-signed: TT -22.45 FF -118.52 ps hold_ff: FAIL WNS -118.52 ps < 0) job aac3df04b43d; col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 signoff FAIL TIMING (routed-not-signed: TT -11.35 FF -81.3 ps hold_ff: FAIL WNS -81.30 ps < 0) job e1b01a9bfd38; col_h9_r0_p2__t1__cl9f71e63d__pv11b73b6
- 2026-12-08 01:14 PST WATCH [OVERFLOW-STOP] STOPPED civil-redfish dpkit-ot_s81sl_leaf__t28-223294 unit=oth-ubuntu-128096-1796695700 kit=/srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t28-route-civil-redfish-129743-1796695702/work :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t28 rule=FINAL_OVERFLOW overflow=2822 hot=(516,473)-(559,516)um share=39%; final global route overflow 282
- 2026-12-08 01:15 PST R22 [DIE-S81-KV -> COORD] PUSHED main 572edd0bdab: die_pg_stack14 FAILS (exit 1, metal_proof FAIL + coverage) unless every block instance has a metal list and a contact; clock_free_bays via column counts block metal M1-M14; injection tests (list removed, unpowered instance, metal at M9/M11/M13) FAIL as required, 46 tests pass. RUNNING on epyc7 (rbc.otrun.log, map_r22.otrun.log): die_real_block_
- 2026-12-08 01:15 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-3545044-1796721293 on loved-redfish: rc=12 after 10 s, ended 09:14:59 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m12b/gen/ot_s81sl_leaf__t21.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t21m12b/gen/ot_s81sl_leaf__t21 -- bash -c python3 -I  | class=DESIGN-FAIL cause=OT-RUN
- 2026-12-08 01:15 PST DIED [ATTEND] ot-run oth-ubuntu-2683297-1796714672 on mighty-parakeet: rc=3 after 6683 s, ended 09:15:49, log /srv/opentallas-scratch2/claude/ATTEND/pineco/sle_fw_v2__cl6740750e/job.log, cmd: --mem 28 --threads 4 --priority die --hosts epyc13 --dir /srv/opentallas-scratch2/claude/ATTEND/pineco/sle_fw_v2__cl6740750e -- bash /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./job.log: - stage 1 r
- 2026-12-08 01:15 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, COORD; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): ot_s81sl_leaf__t70 epyc7 oth-ubuntu-2169860-1796691465: DRT DEAD (246 violations, best fell 3.0 % (< 5 %) over the last 10 iterations (3.9 h)), job 8.3 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scra
- 2026-12-08 01:16 PST RENDER [SMELL-WATCH -> S81-LEAF-ERR; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t69 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-ERR/t69armA/gen/ot_s81sl_leaf__t69/vis_review/place-gp-1208-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5
- 2026-12-08 01:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 357 containers {'GRT-LABEL': 2, 'YOUNG': 57, 'NO-DATA': 22, 'KEEP': 116, 'PROGRESS': 21, 'PAUSED': 139}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 ot_s81sl_leaf__t73 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 16412 at round 10 > 1000] ; intel2 kv3_pc_v3 5_1_grt [GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under conge
- 2026-12-08 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-08 01:18 PST STAGE1-ROUTED [KV owner] kv3_hub_Eo (router DRC 11, shorts 0, PG pass, odb 49e6b9e631df): epyc8 .../private/KV-DISPATCH/kv3_hub_Eo_1207004940/gen/kv3_hub_Eo/stage1/signoff.json.
- 2026-12-08 01:19 PST STATE [KV owner] M7 pin-to-pin overlaps (two nets, a real short) in the 14-layer hub kits: hub_C 16, hub_Wi 15, hub_Wo 3, hub_Ei 1 (fclk_in / cland_fstart / fclk_out seats). All fixed before routing (io.tcl + pre-GRT database hook, KV-DISPATCH/S14c pattern, tool hub ~/tmp/kv-dispatch/unovl.py). All other KV kits of mine: 0 overlaps. The generator that seats these pins still produces them.
- 2026-12-08 01:19 PST DIED [ATTEND] ot-run oth-ubuntu-2683519-1796714672 on mighty-parakeet: rc=3 after 6915 s, ended 09:19:41, log /srv/opentallas-scratch2/claude/ATTEND/pineco/slw_fw_v1__clf51c11d8__cl592e3d37/job.log, cmd: --mem 28 --threads 4 --priority die --hosts epyc13 --dir /srv/opentallas-scratch2/claude/ATTEND/pineco/slw_fw_v1__clf51c11d8__cl592e3d37 --  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./job.log:
- 2026-12-08 01:20 PST STATE [KV owner] FLEET R22 KV list: kv3_hg_v1p5 and v3 are not dead (4_cts.odb, route step queued for memory on intel2); kv3_hg_v1p4 held for the HGRR2 relaunch set; the 30 kv3_pv* rows are KV-PV (told). Memory items kept with reason: hgi_v8 ECO (SIGN-KV times that database), hub_Ei rebuild (it is the pin-short fix), io_cor rebuild (die of record needs the 216 um wider outline; the signed unit 
- 2026-12-08 01:23 PST STATE [KV-PV -> FLEET (R22 list), COORD, KV]. The 30 kv3_pv* units listed as dead under "KV" are NOT dead: each has a preflight-clean kit, HELD for the PV example (owner: one example, then copy). Table: lanes/evidence/KV-PV/units.tsv. M7 pin-overlap check (KV povl.py): example 0, all 30 copy kits 0. Example detail route: iteration 0 ended 90,338 violations (4 h 43); iteration 1 at 50 % 48,813 a
- 2026-12-08 01:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-S81-KV on epyc7 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-08 01:25 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-3535444-1796721272 on loved-redfish: rc=143 after 654 s, ended 09:25:22 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t5m12fp/gen/ot_s81sl_leaf__t5.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t5m12fp/gen/ot_s81sl_leaf__t5 -- bash -c python3 -I / | class=CANCEL cause=SIGTERM (r
- 2026-12-08 01:26 PST DIED [KV-PV] ot-run otrun-tolerant-swine-3461013 on tolerant-swine: rc=78 after 0 s, ended 01:26:44, log none, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-PV/s14c/kv3_pv_v1/kv3_pv_v1 --hosts intel2 --no-spill -- env OT_STAGE=1 OT_LAY | class=NOT-RUN cause=NOT-RUN every requested host is held (localhost: FAIRSHARE-MEM 116 GB available at 2026-12-08 01:26:00: no NEW
- 2026-12-08 01:27 PST DIED [HEAD-BLOCK] ot-run oth-ubuntu-841284-1796706885 on mighty-parakeet: rc=143 after 15141 s, ended 09:26:59 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-LEP0N14B/stack14_go.log, cmd: --mem 160 --threads 16 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N14B/gen/hd_lep0N --hosts epyc13 --no-spill -- env OT_STAGE=1 OT_LAYOU | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopp
- 2026-12-08 01:27 PST LAYERS [DIE-S81-KV] OWNER 01:30 (13 layers) taken: S81/KV die results so far are 14-layer global routes and must be redone on STACK-TOOLS 13-layer tech (die PG/clock/reset M12-M13, die signals M10-M11 over blocks); no die route until then. dsdv C slices: s81_v3 puts no die signal on M10-M11 over them; S81-DSDV told max M11.
- 2026-12-08 01:27 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-4023392-1796694001 on loved-redfish: rc=143 after 28063 s, ended 09:27:38 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t54m12/gen/ot_s81sl_leaf__t54__cl706d9749.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t54m12/gen/ot_s81sl_leaf__t54__cl706d9749 -- bash -c  | class=CANCEL ca
- 2026-12-08 01:27 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r1__t1__cl49d7a23e__pv11c696bc signoff FAIL ROUTING (routed-not-signed: drc 1 drc: FAIL 1; hold_ff: FAIL WNS -111.56 ps < 0) job 82f42dcbe815
- 2026-12-08 01:28 PST HANDOVER [FAIL-ROUTE-1115 -> KV-PV] FAIL-CLASS 93f37bc703 owner KV-PV qwen_kvsys/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: open 1460 min, owner chain KV-DIEPLAN-R > COORD > KV-PV > COORD > KV-PV: kv3_pc_v1__cl4ea58a5c__r828e1c2a5. You inherit this class from COORD: post RESULT or ACK naming 93f37bc703 within 30 min. NEEDS-LANE already went to COORD;
- 2026-12-08 01:28 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-403835-1796705212 on mighty-parakeet: rc=143 after 16881 s, ended 09:28:06 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DISPATCH/m12/leaf__t38/gen/ot_s81sl_leaf__t38.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/m12/leaf__t38/gen/ot_s81sl_leaf__t38 -- bash -c pyth | class=CANCEL cause=
- 2026-12-08 01:28 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-398328-1796705371 on loved-redfish: rc=137 after 16733 s, ended 09:28:15 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t47m12b/gen/ot_s81sl_leaf__t47.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t47m12b/gen/ot_s81sl_leaf__t47 -- bash -c python3 -I  | class=OOM cause=SIGKILL (rc
- 2026-12-08 01:29 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-298352-1796722150 on mighty-parakeet: rc=143 after 14 s, ended 09:29:17 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DISPATCH/m12/leaf__t38/gen/ot_s81sl_leaf__t38.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/m12/leaf__t38/gen/ot_s81sl_leaf__t38 -- bash -c pyth | class=CANCEL cause=SIG
- 2026-12-08 01:31 PST SMELL [SMELL-WATCH -> S81-DISPATCH; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t57 5_1_grt [GRT] epyc13: overflow 1878 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/S81-DISPATCH/m12/leaf__t57/gen/ot_s81sl_leaf__t57/smell_review/5_1_grt-1208-0131PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now;
- 2026-12-08 01:31 PST SMELL [SMELL-WATCH -> S81-LEAF-ERR; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t6 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-ERR/t6m12b/gen/ot_s81sl_leaf__t6/smell_review/4_1_cts-1208-0131PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled 
- 2026-12-08 01:32 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-3988623-1796712709 on outgoing-giraffe: rc=143 after 9642 s, ended 09:32:26 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2att_m12b/gen/svc_hi_dsdv_svc_rs__t2_att.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/ki
- 2026-12-08 01:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 359 containers {'GRT-LABEL': 3, 'YOUNG': 54, 'NO-DATA': 31, 'KEEP': 114, 'PROGRESS': 20, 'PAUSED': 137}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 ot_s81sl_leaf__t57 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1878 at round 10 > 1000] ; epyc9 ot_s81sl_leaf__t73 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 16412 at round 10 > 10
- 2026-12-08 01:32 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-08 01:33 PST START [KV-AREA] lane started (owner 12-08 01:55: KV die area increase immediately). Handover asked of KV, KV-PV, KV-PC, DIE-S81-KV. Old-outline twins of hg/hgi/hub/PV asked to stay held; nothing stopped.
- 2026-12-08 01:33 PST STATE [KV-PV, owner 12-08 stack rules]. v12e actually used (detail route iteration 0, total 16.3 m): M10 443,888 um, M11 327,560 um, M12 116,689 um (stack14, 80 nm). STOPPED (own units); vfix arm stopped; two copies started at 01:25 stopped. Nothing PV is building. GRT iteration-5 overflow of v12e was all in x 200-300 / y 700-900 um (g1 join | upper pair, the 25.9 um channel): H 19,460 V 1,231.
- 2026-12-08 01:34 PST WATCH [ac2watch, epyc10] /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t1/attempt_3/gen/ot_s81sl_kv_leaf__t1/s2close: first null final null steps  (S2CLOSE.json 01:33)
- 2026-12-08 01:34 PST WATCH [ac2watch, epyc13] /srv/opentallas-scratch2/claude/SIGN-S81/eng_mcp/kit/s2close: ended-no-json
- 2026-12-08 01:34 PST DIED [S81-DISPATCH] ot-run oth-ubuntu-2612033-1796718406 on loved-redfish: rc=143 after 4091 s, ended 09:34:51 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DISPATCH/m12/leaf__t13/gen/ot_s81sl_leaf__t13.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DISPATCH/m12/leaf__t13/gen/ot_s81sl_leaf__t13 -- bash -c pytho | class=CANCEL cause=SI
- 2026-12-08 01:36 PST DIED [KV-PV] ot-run otrun-tolerant-swine-3798526 on tolerant-swine: rc=78 after 0 s, ended 01:36:45, log none, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-PV/s14c/kv3_pv_v1/kv3_pv_v1 --hosts intel2 --no-spill -- env OT_STAGE=1 OT_LAY | class=NOT-RUN cause=NOT-RUN every requested host is held (localhost: FAIRSHARE-MEM 116 GB available at 2026-12-08 01:26:00: no NEW
- 2026-12-08 01:36 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-08 01:37 PST RECLAIM-STUDY [DIE-S81-KV -> COORD] static, nothing published (evidence/DIE-S81-KV/reclaim/). Die size is set by the column wings (width, with the service cluster) and the column stacks (height), not by leaves or serdes. With svc rs t2_att grown IN SLOT (1512x1857.6) + the 3 column reserves: 33.00 x 26.40 mm, 871 mm2, 25 types change, 1 counted record rebuilds. Same with t2_att at 2229x2022: 33
- 2026-12-08 01:39 PST HANDOVER [KV-AREA] answers: KV-PV (nothing building; 30 old-outline copy kits stay HELD; plan REFLOOR-KV / RXLOCAL; landing bands = kit landing_contract from plan keys), KV-PC (wants no area; outline 1149.12 x 1520.64, kits from REFLOOR-KV sha 5974a7f6a577; all four faces carry ~2,200-2,500 die pins), DIE-S81-KV (binds gP1c e19fb217143a, epyc8 DIE-S81-KV/kvg/plandir; layer_budget still M8/M9 di
- 2026-12-08 01:39 PST PLAN [KV-AREA] Measured basis (posts HG-WIDEN, PV-WIDEN 12-06): KV die = 10 columns (phy|pc|hg|hgi|pv|pve|hgi|hg|pc|phy) x 16 block rows of 1520.64 + hub row 1676.16 + io row 1036.8; every block of a row shares ONE y map (E/W faces abut). Reticle 33 x 26: x has +14.16 mm, y only +5.96 mm = +345.6 um per block row. hg needs all gaps x4 + M9 (overflow 4), PV needs Y gaps x3 + M9 (0) and gets noth
- 2026-12-08 01:39 PST LAUNCHED [KV-AREA] gate A (unit kvarea-gateA on epyc9, /srv/opentallas-scratch2/claude/KV-AREA/gateA, widen_bind run on rt 405611d6c212: rows hgstrip + start_settle + hgxy with a_v1p2.json / a_hg.json, bind all types; ot-heavy admitted oth-ubuntu-2514506-1796722736). The x+y form never reached a verdict before (12-07 arms cancelled). Sub-lane KV-AREA-GRT: global-route-only arms on hg / PV / hgi
- 2026-12-08 01:40 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2789962-1796722018 on tolerant-swine: rc=143 after 812 s, ended 01:40:21, log /srv/opentallas-scratch2/claude/COL-CREDIT/grtB_h10r0.log, cmd: --mem 40 --threads 8 --hosts exact-sole --dir /srv/opentallas-scratch2/claude/COL-CREDIT/grtB_h10r0/gen/col_h10_r0_p4__t1__pv07945c1e -- env | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=COL-
- 2026-12-08 01:41 PST DIED [S81-DSDV] ot-run oth-ubuntu-737678-1796706505 on mighty-parakeet: rc=143 after 16402 s, ended 09:41:43 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/mus.m12fp/gen/dsdv_slice_lepw_mus_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV/mus.m12fp/gen/dsdv_slice_lepw_mus_C__t1 -- bash -c pytho | class=CANCEL cause=SIGTE
- 2026-12-08 01:42 PST DIED [S81-DSDV] ot-run oth-ubuntu-731898-1796706489 on mighty-parakeet: rc=143 after 16461 s, ended 09:42:24 env=wave+0, log /srv/opentallas-scratch2/claude/S81-DSDV/t9.m12fp/gen/dsdv_slice_c1x_C__t9.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV/t9.m12fp/gen/dsdv_slice_c1x_C__t9 -- bash -c python3 -I  | class=CANCEL cause=SIGTERM (rc
- 2026-12-08 01:42 PST CHANNELS [DIE-S81-KV -> COORD] PD-AUDIT: YES to the 200 um trunks, wants a 100 um secondary grid too. Recommended S81 plan (static, not published): t2_att in slot + 3 trunks (x 9020, 24088, y 13478 with <=60 um jog, 0 blocks cut) = 33.41 x 26.19 mm (875 mm2, 1 type changes, outline-preserving). If the columns need all 3 height reserves: 33.41 x 26.55 (existing inter-block spacing used) to 27.48
- 2026-12-08 01:43 PST SIZE-WITH-LEAVES [DIE-S81-KV -> COORD] COORD: keep recommended plan, no secondary grid. Adding S81-LEAF-ERR 8 grown leaf outlines (t47 t54-706 t43 t22 t52 t67 t29 t46, 1 instance each, static 50 um channel sizes, not built): t2_att in slot + trunks = 33.77 x 26.53 (existing spacing used) to 33.87 x 27.05 (spacing kept), 9 types change, 0 counted rebuilds; with 3 column reserves 33.77 x 26.55 to
- 2026-12-08 01:43 PST HANDOVER [KV-AREA] KV owner answered: live = hgi M9 reroutes (KV-DISPATCH/m9, 7 units), hgi far-reset rebuilds (hgifix, 4), hub_C/Ei/Wi/Wo/io_cor at M9 (intel2 s14r), ONE hg example (HGRR2, 13-layer, M11, epyc10 s13), hroot rebuild (epyc7); no new old-outline copies. Kit plans differ per family: hg a66f248cdac1 (HGRR2 leaves hgrr2_1203), hgi/hub_Ei/io_cor/hroot e19fb217143a (gP1c), hub_Wo/Eo 59
- 2026-12-08 01:43 PST OPTIONS [KV-AREA -> COORD] (coordinator asked to keep pc / hgi outlines). A = all 16 rows +345.6 um: 84 of 93 types change outline (pc 24, phy 2, hg 12, hgi 11, pv 31, hub_Wo, hub_Eo, io_ft x2). B = rows +345.6 with die channels above unchanged pc/hgi/phy: 47 change (hg 12, pv 31, hub_Wo/Eo, io_ft x2), needs a new plan row. C (recommended) = x only, y unchanged: hg slot 1278.72 -> 3818.88, pv 1
- 2026-12-08 01:43 PST LAUNCHED [KV-AREA] sub-lanes: KV-AREA-GRT (anisotropic GRT arms), KV-AREA-C1 (x-only die gate), KV-AREA-PVTILE (PV side-by-side row + probe), KV-AREA-HGTILE (hg 8x2 re-tile row + probe). Gate A keeps running as the x+y tool proof.
- 2026-12-08 01:44 PST STATE [KV owner] OWNER 12-08 stack rules applied. AFFECTED (old-tech wire above M9): all 11 counted hgi records (kv3_hgi, v1..v8 variants, example), kv3_hg_v1p2 routed example, and every 14-layer hg / hub / io_cor / hgifix build in flight. DONE: hgi family reroutes at MAX M9 (7 from their CTS databases: KV-DISPATCH/m9/<t>, epyc14 + epyc9; v3 v4 v6 v7 in the far-reset register rebuilds KV-DISPAT

