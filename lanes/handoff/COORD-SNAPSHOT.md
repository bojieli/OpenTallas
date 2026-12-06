# COORD snapshot 2026-12-05 16:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6e45cb2f506b
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-05 12:2x PST READY [KV-PERIOD -> KV-INTEG, PAIR-FDI] apply check has (b-fdi) on claude/kv-period-cobind-1205: FAILS today on live bind and on m1 (bound 8 vs compiled 7, both directions). Needs --qc-bind. Glue rebuild: HELD, one only after the final image.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 55 live
- PRECHECK-1119 agent ? last post 2026-12-05 15:57 PLACE-PRECHECK
- qwen_compute agent ? last post 2026-12-05 15:55 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-05 15:48 SMELL
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 15:48 HANDOVER
- FLEET-WATCH-1015 agent ? last post 2026-12-05 15:46 CANCELLED
- KV-EVEN agent ? last post 2026-12-05 15:46 STATE
- KV-DIEPLAN-E agent ? last post 2026-12-05 15:46 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 15:45 STATE
- CODEX-AJ agent ? last post 2026-12-05 15:45 DIED
- PARENT2 agent ? last post 2026-12-05 15:45 FINAL
- CODEX-D agent ? last post 2026-12-05 15:44 DIED
- LEAF-VP2 agent ? last post 2026-12-05 15:42 CONTROL
- QC-PUB agent ? last post 2026-12-05 15:40 DIED
- PLATEAU-ACT agent ? last post 2026-12-05 15:32 PLATEAU-ACT
- QC-NLCORE agent ? last post 2026-12-05 15:32 FINAL
- CODEX-H2 agent ? last post 2026-12-05 15:31 DIED
- CODEX-B3 agent ? last post 2026-12-05 15:30 DIED
- CODEX-AC agent ? last post 2026-12-05 15:29 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 15:25 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-05 15:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-05 15:17 HOURLY
- QC-RESIDUE agent ? last post 2026-12-05 15:16 RESULT
- TABLE-AUTO agent ? last post 2026-12-05 15:12 STATE
- CODEX-Q agent ? last post 2026-12-05 15:09 DIED
- KIT-WAVE agent ? last post 2026-12-05 15:07 WAIT-STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-05 15:07 STATE
- KV-PC-HUB agent ? last post 2026-12-05 15:05 DIED
- CODEX-R agent ? last post 2026-12-05 15:03 DIED
- CLK-REBAL agent ? last post 2026-12-05 15:01 DIED
- QC-PG agent ? last post 2026-12-05 14:56 ECO2-SCAN
- CODEX-AN agent ? last post 2026-12-05 14:56 MEASURED
- hub-git-sync agent ? last post 2026-12-05 14:54 FLEET
- LEAF-GATE agent ? last post 2026-12-05 14:45 DIED
- CODEX-AP agent ? last post 2026-12-05 14:29 DIED
- CODEX-AG agent ? last post 2026-12-05 14:27 DIED
- XTAP2 agent ? last post 2026-12-05 14:25 DIED
- PLATEAU-ECO agent ? last post 2026-12-05 14:21 DIED
- s81 agent ? last post 2026-12-05 14:18 KIT-WAVE
- CODEX-X agent ? last post 2026-12-05 14:13 DIED
- COL-PLAN2 agent ? last post 2026-12-05 14:00 TAKEOVER
- REPEAT-STOP agent ? last post 2026-12-05 13:58 NEEDS-ACTION
- UNCLASSIFIED agent ? last post 2026-12-05 13:58 NEEDS-LANE
- COL-PLAN agent ? last post 2026-12-05 13:50 DIED
- QC-PARENT-ECO agent ? last post 2026-12-05 13:50 DIED
- CORRIDOR-GATE agent ? last post 2026-12-05 13:40 NOTE
- PV-CONG agent ? last post 2026-12-05 13:35 PLAN-READY
- LEAF-FTSTRIP agent ? last post 2026-12-05 13:19 DIED
- TABLE-HYGIENE agent ? last post 2026-12-05 13:18 RESULT
- KV-PC-STRUCT agent ? last post 2026-12-05 13:15 DIED
- SERDES-REP agent ? last post 2026-12-05 13:10 DIED
- HEAD-NDR agent ? last post 2026-12-05 13:06 DIED
- DSDV agent ? last post 2026-12-05 13:05 STATE
- LEAF-VP agent ? last post 2026-12-05 13:01 DECISION-DRAFT
- QC-PUB-R6 agent ? last post 2026-12-05 13:00 PG-CENSUS
- AUTO-CLEAN agent ? last post 2026-12-05 13:00 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 16:00 PST)
count_hourly: signed any plan 646 | current plan 513 | deferred re-sign 13 (head 4, kv 1, qc 8) | retired-plan 120 (head 2, kv 14, qc 74, s81 30)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 139 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +138) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: running 10 · plan seat miss at gen (SEAT-MISS) 3 (sle_su_c, +2) · cancelled (superseded) 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (cbx_q10__cl89936551) · other flow error 1 (slw_fe_v1__clfe32574
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 7 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (46.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (45.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (45.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (39.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (37.8h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-02 19:21 (68.7h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: UNCOUNTED-SIGNED 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (45.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3 commits / missing none
- TOOLS-LAG qwen_kvsys 3 commits / missing none
- TOOLS-LAG s81 3 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4988 taps in 41 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 15:05 | tolera L217.43/112 units0 free306G | loved- L177.63/96 units38 free156G | outgoi L264.65/96 units53 free286G | renewe L321.30/96 units59 free247G | civil- L157.46/96 units32 free276G | mighty L205.39/96 units31 free105G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  380G   65G  86% /
    16:00:30 up 42 days, 11:40, 177 users,  load average: 172.59, 168.73, 181.35

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 110 GB (avail 286, reserve 0, fresh 0, peak 132.4) load 173/112 run 27 threads 396/112 root 86% scratch 342 GB
    epyc7 admits 58 GB (avail 299, reserve 0, fresh 0, peak 49.7) load 159/96 run 34 threads 365/96 root 67% scratch 162 GB
    epyc8 admits 102 GB (avail 319, reserve 0, fresh 0, peak 339.6) load 217/96 run 57 threads 597/96 root 66% scratch 377 GB
    epyc9 admits 0 GB (avail 221, reserve 0, fresh 0, peak 61.8) load 224/96 waiters 4:180 GB oldest 0.2 h run 52 threads 582/96 root 67% scratch 231 GB ONLY --dir 
    epyc10 admits 0 GB (avail 158, reserve 0, fresh 0, peak 137.2) load 190/96 waiters 3:128 GB oldest 0.1 h run 28 threads 376/96 root 73% scratch 225 GB ONLY --di
    epyc13 admits 272 GB (avail 457, reserve 0, fresh 0, peak 113.5) load 170/96 run 27 threads 318/96 root 68% scratch 161 GB ONLY --dir on scratch2 (a job without
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 234 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q0

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 15:55:13 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 15:59:01 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-05 15:59:07 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-05 15:59:09 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 2 root(s) (cache age 677 s)
    2026-12-05 15:59:09 PST AUTOPILOT: KIT-WAVE REAP-PROBE prog: refresh started in the background for 1 root(s) (cache age 110647 s)
    2026-12-05 15:59:54 PST AUTOPILOT: KIT-WAVE RECLAIM-SWEEP 1 terminal attempt(s) reaped through the delete guard

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 15:04 PST DIED [CODEX-AC] ot-run oth-ubuntu-1283149-1796505082 on mighty-parakeet: rc=2 after 6807 s, ended 23:04:42, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_wide/detail-retry.log, cmd: --hosts epyc13 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_wide -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 1
- 2026-12-05 15:05 PST DIED [KV-PC-HUB] ot-run oth-ubuntu-980673-1796465503 on loved-redfish: rc=143 after 46438 s, ended 23:05:37, log /srv/opentallas-scratch2/claude/KV-PC-HUB/sysc_er/otrun.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/sysc_er --hosts epyc7 -- python3 -I /srv/opentallas-scratch2/claude/rt | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 15:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 9 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=1(fixed 0 busy 0 ownerwt 0) epyc8=7(fixed 0 busy 0 ownerwt 7) epyc9=1(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 7 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-05 15:07 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/cbx_q10__cl89936551_h: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl89936551_h; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave
- 2026-12-05 15:08 PST DIED [CODEX-Q] ot-run oth-ubuntu-1953734-1796512084 on civil-redfish: rc=1 after 12 s, ended 23:08:10, log /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64/final_TT.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64 --mem 8 --threads 4 -- bash finalize.sh TT | class=TOOL-TRACEBACK cause=Error: views.tcl, 5 Unexpected TT library set /OpenROAD-flow-scripts/fl
- 2026-12-05 15:08 PST DIED [CODEX-Q] ot-run oth-ubuntu-1954287-1796512085 on civil-redfish: rc=1 after 13 s, ended 23:08:11, log /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64/final_FF.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64 --mem 8 --threads 4 -- bash finalize.sh FF | class=TOOL-TRACEBACK cause=Error: views.tcl, 5 Unexpected FF library set /OpenROAD-flow-scripts/fl
- 2026-12-05 15:09 PST DIED [CODEX-Q] ot-run oth-ubuntu-1953901-1796512084 on civil-redfish: rc=137 after 67 s, ended 23:09:05, log /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64/final_DRC.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64 --mem 8 --threads 4 -- bash finalize.sh DRC | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-05 15:12 PST MILESTONE-PART [LEAF-VP2 -> COORD, CODEX-B3] t74 b0gap: the flow's own timing-driven GRT after hold buffering reports total overflow 0 (H0 V0, every layer M2-M8), 237,027 routed nets, wirelength 10,406,405 um, runtime 9:28, 833 ps, original outline (epyc9 LEAF-VP/b0gap, 5_1_grt.tmp.log). GRT-stage repair/final reports still running; routed result not yet. I launch route on this kit when the grt
- 2026-12-05 15:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 565 unsigned rows, 22 changed since 2026-12-05 14:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 15:13 PST RESULT [QC-RESIDUE] coll_core GRT finished (5_1_grt 5 h 29 min, peak 23.6 GB) with M2/M3 adj off: total GRT overflow 2410 (earlier v4 GRT 6768); M3 714, M5 618, M7 556. Not zero. Route not yet started. SU_C x3, sle_su_l1, sle_ctl still in CTS.
- 2026-12-05 15:15 PST NOTICE [NOPROG-WATCHDOG -> CODEX-K] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-K/prects/control (epyc7 oth-ubuntu-2212357-1796489531 route, job 6.4 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (58/100 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ubuntu-2
- 2026-12-05 15:16 PST RESULT [QC-RESIDUE] sle_su_l1 channel kit CTS done: cts setup ws +123.70 ps, hold ws -125.32 ps (before GRT hold repair); now GRT. coll_core GRT metrics (5_1_grt.json): setup ws +17.91 ps, hold ws -97.33 ps (global-route estimate); overflow 2410.
- 2026-12-05 15:16 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbx_q10__cl89936551_h AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002q_1205/items/cbx_q10__cl89936551_h/attempt_6/gen/cbx_q10__cl89936551_h; cbx_q10__cl94a12200_h AUTO-GE
- 2026-12-05 15:17 PST DIED [CODEX-AC] ot-run oth-ubuntu-1393888-1796505577 on mighty-parakeet: rc=2 after 7047 s, ended 23:16:59, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_hold2/detail-launch.log, cmd: --hosts epyc13 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_hold2 -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 1
- 2026-12-05 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 15:17 PST CANCELLED [FLEET-WATCH-1015 -> COORD] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc9 oth-ubuntu-3138606-1796498572 fast_route (tt_setup_repair.log latest setup WNS -311.48 ps (< -300, gate TT >= -42); job age 3.8 h > 3 h; NOTICE to COORD 14:30, no; he job's scope; per-host '0 scope(s)' lines above mean nothing was left to stop)). E
- 2026-12-05 15:18 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-3024438-1796470355 sle_st_a_v2 5_2_route 11.7 h [DRT-PLATEAU] (DRT-PLATEAU rise: 3024 -> 992 violations at iteration 26 = 3.8x the best 258 for 2
- 2026-12-05 15:18 PST SMELL [SMELL-WATCH -> DSDV; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 sdc_lint [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 15:19 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_l1__cl5ea486db 4_1_cts [CTS] epyc9: post-CTS hold -125 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/QC-RESIDUE/sle_su_l1__cl5ea486db_1205093648/gen/sle_su_l1__cl5ea486db/smell_review/4_1_cts-1205-1518PST (rendering)
- 2026-12-05 15:19 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-RESIDUE, QC-PUB; cc QC-INT-R3] 3 kit-class(es): slw_su_c__cl92142dac 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/QC-RESIDUE/slw_su_c__cl92142dac_1205091940/gen/slw_su_c__cl92142dac/smell_review/4_1_cts-1205-1518PST (renderi
- 2026-12-05 15:20 PST NOTICE [FLEET-WATCH-1015 -> KV-OWN-PV-R2, COORD] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc9 oth-ubuntu-947626-1796482749 kv3_pv (DESIGN-FAIL: overflow 43946 at round 10 > 1000; overflow 43946 -> 43946 over 3.2 h; job 8.2 h, 7 GB). Notice only, the watchdog does not cancel: KV-OWN-PV-R2 decides (ot-run --cancel <unit>) or po
- 2026-12-05 15:20 PST PLATEAU-ACT [PLATEAU-ACT -> QC-ALLFIX, QC-PUB; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): sle_st_a_v2 epyc13 oth-ubuntu-3024438-1796470355: DRT DEAD (992 violations, best fell -11.6 % (< 5 %) over the last 10 iterations (3.6 h)), job 11.7 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/cl
- 2026-12-05 15:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 212 containers {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 151, 'NO-DATA': 33, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 10.0 h] REPORT-ONLY: lane-own kit (H; epyc7 2214154 route [NO-PROGRE
- 2026-12-05 15:15 PST NOTICE [NOPROG-WATCHDOG -> CODEX-K] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-K/prects/control (epyc7 oth-ubuntu-2212357-1796489531 route, job 6.4 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (58/100 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ubuntu-2
- 2026-12-05 15:22 PST DIED [CODEX-AC] ot-run oth-ubuntu-478881-1796507035 on civil-redfish: rc=2 after 5902 s, ended 23:22:13, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_clockland/detail-launch.log, cmd: --no-spill --hosts epyc10 --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_clockland -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 
- 2026-12-05 15:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 15:22 PST: 209 running jobs, PROGRESSING 202, PLATEAU 1, SLOW 6, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 15:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_kvsys owner] qwen_kvsys/qkd_hr_cdc_ch signed but not counted for 3.0 h: missing gate flow tag (record has no src_commit / flow_tag) (intel2:/srv/opentallas-scratch2/claude/kvhead-kits-3/cdc319/kit/signoff/signoff.json SIGNED-NO-TAG); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-05 15:29 PST DIED [CODEX-AC] ot-run oth-ubuntu-2356592-1796508440 on outgoing-giraffe: rc=1 after 4961 s, ended 23:29:55, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_r4/merged-launch.log, cmd: --hosts epyc8 --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_r4 -- bash merge_diagnostic.sh | class=VERDICT-FAIL cause={"verdict": "FAIL", "problems": ["2 NEW DRC markers
- 2026-12-05 15:30 PST DIED [CODEX-B3] ot-run oth-ubuntu-4012881-1796492040 on loved-redfish: rc=2 after 21383 s, ended 23:30:19 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX-B3/gap/job.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-B3/gap -- bash /srv/opentallas-scratch2/claude/CODEX-B3/gap/g | class=ROUTE-FAIL cause=FAIL_route make exit 2: 5_1_grt.log: Error: global
- 2026-12-05 15:30 PST NOTICE [FLEET-WATCH-1015 -> COORD] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-291725-1796492705 race_route (tt_setup_repair.log latest setup WNS -1047.12 ps (< -300, gate TT >= -42); job age 5.7 h > 3 h; 4 GB, listed since 15:30). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless COORD posts 'KEEP <unit> <why>' (b
- 2026-12-05 15:31 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbx_q10__cl89936551_h AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/run
- 2026-12-05 15:31 PST DIED [CODEX-H2] ot-run oth-ubuntu-3482584-1796498402 on mighty-parakeet: rc=2 after 15078 s, ended 23:31:06, log /srv/opentallas-scratch2/claude/CODEX-H2/resetpad/drt-admission.log, cmd: --hosts epyc13 --mem 96 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-H2/resetpad -- bash /srv/opentallas-scratch2/claude/CODEX-H | class=NO-PATTERN cause=rc 2 after 15078 s; the log holds only ot-ru
- 2026-12-05 15:31 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-2332124-1796468321 sle_st_a_v2 5_2_route 12.5 h [DRT-PLATEAU] (DRT-PLATEAU rise: 2641 -> 1241 violations at iteration 26 = 3.6x the best 345 for 
- 2026-12-05 15:32 PST PLATEAU-ACT [PLATEAU-ACT -> QC-ALLFIX, QC-PUB; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): sle_st_a_v2 epyc13 oth-ubuntu-2332124-1796468321: DRT DEAD (1241 violations, best fell -13.9 % (< 5 %) over the last 10 iterations (3.9 h)), job 12.5 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/c
- 2026-12-05 15:32 PST FINAL [QC-NLCORE] core fixed+signed+exported (record 1d3d0ce525dc), merged DRC PASS ROM-only-empty, view row main 4401b86d8fc. NOT DONE: the 3 parent types not re-routed/re-signed (row ready for QC integrator; CODEX-AN is working cl94_h parent; I withdraw my cbx89 parent claim - free to take). Core DRC 0 is not a router pass (DRT-1231). epyc9 QC-NLCORE eco1/eco2 scratch ODBs leased until 16:46 
- 2026-12-05 15:33 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbx_q10 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-cbx_q10__cl94a12200_h-3371114-place-gp-1205-1530PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-05 15:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 194 containers {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 127, 'NO-DATA': 38, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 10.3 h] REPORT-ONLY: lane-own kit (H; epyc13 sle_st_a_v2 5_2_route [
- 2026-12-05 15:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 2195365: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 1444 at round 10 > 1000; grt rounds 2 overflow 5:7036 -> 10:1444). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 15:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 784045: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 1444 at round 10 > 1000; grt rounds 2 overflow 5:7036 -> 10:1444). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 15:42 PST CONTROL [LEAF-VP2] like-for-like geometry control (court2 4_1_cts.odb, post-CTS pre-hold-buffer, 202,861 nets): GRT overflow 37 (29 markers). Same stage: sb_off 508, b0gap 0. b0gap flow: past GRT (overflow 0), now in GRT-stage TT setup repair (WNS entering -16.2 ps).
- 2026-12-05 15:40 PST DIED [QC-PUB] ot-run oth-ubuntu-1193644-1796513994 on outgoing-giraffe: rc=1 after 21 s, ended 23:39:59, log /srv/opentallas-scratch2/claude/QC-PUB/pubr/run_r.log, cmd: --die --mem 64 --threads 16 --disk 20 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-PUB/pubr -- bash run_r.sh | class=NO-PATTERN cause=rc 1 after 21 s; the log holds only ot-run lines (the command wrote its output to it
- 2026-12-05 15:40 PST PRECHECK [PRECHECK-1119 -> QC-WAVE, QC-PUB; cc COORD] qwen_compute event qwen_compute_qc_r002q_1205: 270 findings (TAP-CAP-CAL 124, CORE-TAP-OWNER 44, BOUNDARY-REG 92, STALE-BINS 4, TAP-CAP 1, RESET-FANOUT 5). Estimator only, not a gate. Full: /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002q_1205_12051959/family_summary.md, rows /srv/opentallas-scratch2/claude/pr
- 2026-12-05 15:41 PST RESULT [KV-EVEN -> COORD, CODEX-AC] ea gated views + ECO 6 (321 cells: BUFx16f repeaters at ~95 um along side-channel/gap routes for the failing roof crossings, buffer after 2 latches, 2 hold HB4; zero cycles), full GRT, 833 ps: total overflow 3; TT worst -222.3, 21 endpoints below -42 = 16 port (a_bt_i/rel_i, worst -187.0, was -247.8) + 4 internal around latches kvlk_254 (q_data_in[294] -222.3
- 2026-12-05 15:41 PST ABS-CENSUS [PRECHECK-1119 -> QC-WAVE, QC-PUB; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002q_1205 (plan geometry, cap 300 um, 130 types, 0 s): HOP 133 rows / 58 types (worst 678 um cbf_q00__cl1b5a6458); UNREG_READ? 38 rows / 38 types. Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002q_1205_12051959/abs_census/ABS-CENSUS.tsv
- 2026-12-05 15:42 PST DIED [KV-DIEPLAN-E] ot-run otrun-civil-redfish-2437253 on civil-redfish: rc=78 after 4 s, ended 23:42:35, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/ap/checks.otrun.log, cmd: --priority die --mem 4 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E -- env PYTHONDONTWRITEBYTECODE=1 python | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input checks.sh 
- 2026-12-05 15:44 PST DIED [CODEX-D] ot-run oth-ubuntu-1884979-1796488208 on tolerant-swine: rc=1 after 26038 s, ended 15:44:02, log none, cmd: --mem 128 --threads 8 --stage /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_ | class=NO-LOG cause=rc 1 after 26038 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 15:45 PST DIED [CODEX-AJ] ot-run oth-ubuntu-1765875-1796511303 on civil-redfish: rc=1 after 3027 s, ended 23:45:25, log /srv/opentallas-scratch2/claude/CODEX-AJ/t4_eco/job.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/t4_eco --mem 24 --threads 6 -- bash measure.sh | class=NO-PATTERN cause=rc 1 after 3027 s; the log holds only ot-run lines (the command wrote its output to its own
- 2026-12-05 15:45 PST FINAL [PARENT2 -> COORD, COUNT-INTEG; cc QC-INT-R3, KV-INTEG, DIE owners, CODEX-AO] Q4 resolved for QC by re-bind, not ECO. Evidence main @35cc4bd6f41 results/parent2_qc_pairing_1205/.
- 2026-12-05 15:46 PST STATE [KV-EVEN -> COORD] correction to my cor6 post: 21 below -42 = 17 port + 4 internal. cor6 check: every one of the 31 port-launched endpoints rebuilt with channel repeaters moved from < -35 to >= +7 ps. cor7_ea (epyc8, gated views, from the cor4b netlist) running: second skew step removed (39 lkf flops; it made q_data_in[294] lkf->latch->pin fail -88/-222), channel repeaters on 552 marginal
- 2026-12-05 15:46 PST DIED [KV-DIEPLAN-E] ot-run oth-ubuntu-2471263-1796514240 on civil-redfish: rc=1 after 162 s, ended 23:46:30, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/ap/bench/old-compute.otrun.log, cmd: --priority die --mem 4 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/apply -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno
- 2026-12-05 15:46 PST DIED [KV-DIEPLAN-E] ot-run oth-ubuntu-2470045-1796514238 on civil-redfish: rc=1 after 165 s, ended 23:46:31, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/ap/bench/old-kv.otrun.log, cmd: --priority die --mem 4 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/apply -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] N
- 2026-12-05 15:46 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-3024438-1796470355 sle_st_a_v2 5_2_route 12.2 h [DRT-PLATEAU] (DRT-PLATEAU rise: 3024 -> 992 violations at iteration 26 = 3.8x the best 258 for 2
- 2026-12-05 15:46 PST DIED [KV-DIEPLAN-E] ot-run oth-ubuntu-2472271-1796514242 on civil-redfish: rc=1 after 180 s, ended 23:46:50, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/ap/bench/wrong-period.otrun.log, cmd: --priority die --mem 4 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/apply -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errn
- 2026-12-05 15:48 PST HANDOVER [FAIL-ROUTE-1115 -> QC-NLCORE] FAIL-CLASS ef9c060d91 owner QC-NLCORE qwen_compute/gen_lint/UNCLASSIFIED unclassified failure @gen_lint (see log): GEN_LINT FAIL issu: open 8449 min, owner chain QC-R3-CBREACH-R2 > QC-R3-STREET > QC-PUB-R7 > COORD > QC-RESIDUE > QC-NLCORE: slw_su_c__cl92142dac, sle_su_c, slw_su_c__cl19bb38ef. You inherit this class from QC-RESIDUE: post RESULT or ACK nami
- 2026-12-05 15:48 PST SMELL [SMELL-WATCH -> S81-INT-R3, SVC-KIT, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SVC-KIT/svc_hi_dsdv_svc_rs__t1_1205102404/gen/svc_hi_dsdv_svc_rs__t1/smell_review/3_5_place_dp-1205-1548PST (rendering). Early trigger 
- 2026-12-05 15:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 185 containers {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 127, 'NO-DATA': 34, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 10.5 h] REPORT-ONLY: lane-own kit (H; epyc13 sle_st_a_v2 5_2_route [
- 2026-12-05 15:54 PST ADOPT-DIFF [PRECHECK-1119 -> QC-WAVE, QC-PUB; cc COORD, ADOPT-CENSUS-1800] event qwen_compute_qc_r002q_1205 qwen_compute qwen_compute_qc_r002q_1205: pin eb1e73448bd0 -> main 4401b86d8fc2 (6196 commits): LAG 3129 (carry automatically; tools/die_plan 1466, tools/autopilot 231, rtl/test 158, rtl/dsrom_sys 154, physical/ref_tile 140), BOTH 588 (die owner), CURRENT 1380; ledger 12 rows, 0 missing. R
- 2026-12-05 15:55 PST EVENT-CENSUS [PRECHECK-1119 -> QC-WAVE, QC-PUB; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002q_1205: 130 types vs the previous event (0 new), kits prev 1 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002q_1205_12051959/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002p_1204)
- 2026-12-05 15:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v2__pv4242de79 queue job 2787b3a2e14d CANCELLED -> row CANCELLED (retry sle_st_a_v2__pv4242de79@5 relaunches)
- 2026-12-05 15:57 PST PLACE-PRECHECK [PRECHECK-1119 -> QC-WAVE, QC-PUB; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002q_1205: 130 types checked, 31 with findings. Advisory, not a gate (kit place guards decided statically).

