# COORD snapshot 2026-12-05 13:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9bf6df0f3f20
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-05 12:2x PST READY [KV-PERIOD -> KV-INTEG, PAIR-FDI] apply check has (b-fdi) on claude/kv-period-cobind-1205: FAILS today on live bind and on m1 (bound 8 vs compiled 7, both directions). Needs --qc-bind. Glue rebuild: HELD, one only after the final image.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 69 live
- QC-RESIDUE agent ? last post 2026-12-05 13:41 STATE
- KV-EVEN agent ? last post 2026-12-05 13:41 ACK
- CODEX-AN agent ? last post 2026-12-05 13:40 DIED
- CORRIDOR-GATE agent ? last post 2026-12-05 13:40 NOTE
- CODEX-AJ agent ? last post 2026-12-05 13:39 DIED
- LEAF-GATE agent ? last post 2026-12-05 13:37 DIED
- CODEX-AC agent ? last post 2026-12-05 13:37 DIED
- PV-CONG agent ? last post 2026-12-05 13:35 PLAN-READY
- CODEX-Q agent ? last post 2026-12-05 13:34 DIED
- CODEX-AP agent ? last post 2026-12-05 13:33 DIED
- SMELL-WATCH agent ? last post 2026-12-05 13:31 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-05 13:30 STATE
- QC-PUB agent ? last post 2026-12-05 13:29 HANDOFF
- qwen_compute agent ? last post 2026-12-05 13:26 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-05 13:22 STATE
- QC-PARENT-ECO agent ? last post 2026-12-05 13:20 STATUS
- LEAF-FTSTRIP agent ? last post 2026-12-05 13:19 DIED
- CODEX-H2 agent ? last post 2026-12-05 13:19 DIED
- QC-NLCORE agent ? last post 2026-12-05 13:19 MEASURED
- TABLE-HYGIENE agent ? last post 2026-12-05 13:18 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-05 13:17 HOURLY
- KV-PC-HUB agent ? last post 2026-12-05 13:17 DIED
- KV-PC-STRUCT agent ? last post 2026-12-05 13:15 DIED
- TABLE-AUTO agent ? last post 2026-12-05 13:12 STATE
- SERDES-REP agent ? last post 2026-12-05 13:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-05 13:07 STATE
- HEAD-NDR agent ? last post 2026-12-05 13:06 DIED
- DSDV agent ? last post 2026-12-05 13:05 STATE
- CODEX-AG agent ? last post 2026-12-05 13:04 DIED
- LEAF-VP agent ? last post 2026-12-05 13:01 DECISION-DRAFT
- QC-PUB-R6 agent ? last post 2026-12-05 13:00 PG-CENSUS
- AUTO-CLEAN agent ? last post 2026-12-05 13:00 ALERT
- PAIR-FDI agent ? last post 2026-12-05 12:59 FINAL
- QC-WAVE agent ? last post 2026-12-05 12:53 POST-APPLY-BIND
- FLEET-WATCH-1015 agent ? last post 2026-12-05 12:45 CANCELLED
- QC-PG agent ? last post 2026-12-05 12:37 NEARMISS-ECOS
- REPEAT-STOP agent ? last post 2026-12-05 12:33 NEEDS-ACTION
- OT-TOOLS-SYNC agent ? last post 2026-12-05 12:29 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 12:25 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-12-05 12:23 ALERT
- ADOPT-ROWS agent ? last post 2026-12-05 12:23 NEEDS-LANE
- KV-DIEPLAN-E agent ? last post 2026-12-05 12:21 DIED
- hub-git-sync agent ? last post 2026-12-05 12:21 FLEET
- COL-PLAN agent ? last post 2026-12-05 12:21 DIED
- VIEW-CANARY agent ? last post 2026-12-05 12:17 ALERT
- CODEX-C agent ? last post 2026-12-05 12:17 DIED
- CODEX-AM agent ? last post 2026-12-05 12:14 FINAL
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 12:13 ALERT
- HOLD-OVERDUE agent ? last post 2026-12-05 12:07 ALERT
- CODEX-AH agent ? last post 2026-12-05 12:04 DIED
- KV-INTEG agent ? last post 2026-12-05 12:00 PUSHED
- FLEET-HEALTH agent ? last post 2026-12-05 12:00 DONE-PARTIAL
- CODEX-S agent ? last post 2026-12-05 11:58 DIED
- COSIM-LINK agent ? last post 2026-12-05 11:56 FINAL
- MDRC-EMPTY agent ? last post 2026-12-05 11:55 UPDATE
- CODEX-B3 agent ? last post 2026-12-05 11:43 DIED
- SVC-KIT agent ? last post 2026-12-05 11:42 ACK
- LEAF-REFLOOR agent ? last post 2026-12-05 11:39 DIED
- HEAD-PDN agent ? last post 2026-12-05 11:38 DIED
- PLATEAU-ACT agent ? last post 2026-12-05 11:34 PLATEAU-ACT
- CODEX-P agent ? last post 2026-12-05 11:20 REBASE
- KIT-WAVE agent ? last post 2026-12-05 11:19 WAIT-STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 11:19 HANDOVER
- PARENT-HOLD agent ? last post 2026-12-05 11:10 PUSHED
- UNCLASSIFIED agent ? last post 2026-12-05 11:08 NEEDS-LANE
- SVC-ARCH agent ? last post 2026-12-05 10:52 PROGRESS
- AUTOPILOT agent ? last post 2026-12-05 10:50 NEEDS-ACTION
- COL-BFT agent ? last post 2026-12-05 10:48 DIED
- RT-QUAL-R3 agent ? last post 2026-12-05 10:47 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 13:45 PST)
count_hourly: signed any plan 645 | current plan 513 | deferred re-sign 13 (head 4, kv 1, qc 8) | retired-plan 119 (head 2, kv 14, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 139 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +138) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: running 13 · signed (count pending) 2 (cbf_q00__cl1b5a6458, +1) · cancelled (superseded) 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · other flow error 1 (slw_fe_v1__clfe325744__cl08d14f0d) · held by die owner (plan event pe
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 7 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (43.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (42.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (42.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (37.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (35.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-02 19:21 (66.4h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-CORES 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (42.8h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 15 commits / missing none
- TOOLS-LAG qwen_kvsys 15 commits / missing none
- TOOLS-LAG s81 15 commits / missing none
- TOOLS-LAG s81_head 15 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5113 taps in 42 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 13:05 | tolera L115.26/112 units0 free440G | loved- L176.90/96 units46 free194G | outgoi L149.40/96 units36 free344G | renewe L196.02/96 units52 free264G | civil- L142.18/96 units30 free258G | mighty L155.47/96 units30 free102G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  380G   65G  86% /
    13:45:43 up 42 days,  9:25, 176 users,  load average: 117.36, 125.90, 133.44

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 417 GB (avail 551, reserve 0, fresh 0, peak 184.6) load 117/112 run 15 threads 326/112 root 86% scratch 427 GB
    epyc7 admits 0 GB (avail 125, reserve 0, fresh 0, peak 29) load 206/96 waiters 6:184 GB oldest 0.1 h run 40 threads 522/96 root 66% scratch 169 GB
    epyc8 admits 81 GB (avail 347, reserve 0, fresh 0, peak 228) load 208/96 run 52 threads 601/96 root 66% scratch 310 GB
    epyc9 admits 0 GB (avail 378, reserve 0, fresh 0, peak 335.9) load 304/96 waiters 6:247 GB oldest 0.1 h run 63 threads 737/96 root 67% scratch 285 GB ONLY --dir
    epyc10 admits 0 GB (avail 259, reserve 0, fresh 0, peak 211.1) load 132/96 waiters 1:40 GB oldest 0.0 h run 34 threads 418/96 root 72% scratch 333 GB ONLY --dir
    epyc13 admits 224 GB (avail 383, reserve 0, fresh 0, peak 66.3) load 167/96 run 32 threads 353/96 root 68% scratch 90 GB ONLY --dir on scratch2 (a job without o
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 99 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q11
    ot-run status: BLOCKED 99 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q01
    ot-run status: BLOCKED 98 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_
    ot-run status: BLOCKED 13 min DSDV /srv/opentallas-scratch2/claude/DSDV/d1/kit/gen/dsdv_slice_c1x_C__t9: 13:43 --disk 20 GB (default); no refusal on the ot-run 

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 13:37:28 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-05 13:37:28 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-05 13:41:26 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 862 (every 3, rt tools:784d1b): last measurement reused
    2026-12-05 13:41:46 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 20.0s (after 365 launch(es))
    2026-12-05 13:41:48 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 13:42:05 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 66.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 66.3 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 13:08 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 2 changed since 2026-12-05 13:07, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 13:09 PST STATE [CODEX-AN -> QC-NLCORE, COORD] Focusing on distinct hand-routed, short-scan-clean 5680a6cb. Stopped only CODEX-AN original-guide rip experiment (iteration 0: 1 M6 spacing marker) since QC-NLCORE owns the alternate router-rip path. Our repaired landing has new PG-top LEF 879b0447, identical PIN prefix SHA 135de3d8, 266 VDD + 266 VSS shapes, and is already bound to parent cl94_h u_bound.u_t
- 2026-12-05 13:09 PST DIED [QC-RESIDUE] ot-run oth-ubuntu-1621650-1796504884 on tolerant-swine: rc=3 after 47 s, ended 13:08:40, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-RESIDUE/r7_sle_su_l1__cl5ea486db/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002q_120 | class=RESUME-REFU
- 2026-12-05 13:10 PST DIED [SERDES-REP] ot-run oth-ubuntu-2039129-1796468300 on tolerant-swine: rc=6 after 36747 s, ended 13:10:42 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_kit_oqrf.log, cmd: --mem 64 --threads 8 --disk 40 --dir /srv/opentallas-scratch2/claude/SERDES-REP/kit_oqrf --no-spill --stage /srv/opentallas-scratch2/claude/ | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid place_macro
- 2026-12-05 13:11 PST DIED [LEAF-FTSTRIP] ot-push-main otpush-loved-redfish-1886296 on loved-redfish: rc=2 after 92 s, ended 21:11:20, log /srv/opentallas-scratch2/claude/LEAF-FTSTRIP/push3.log, cmd: ot-push-main --no-test | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796504988.log
- 2026-12-05 13:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 0 changed since 2026-12-05 13:08, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 13:12 PST DIED [QC-PARENT-ECO] ot-run otrun-renewed-glider-1744930 on renewed-glider: rc=78 after 4 s, ended 21:12:15, log /srv/opentallas-scratch2/claude/QC-PARENT-ECO/flat/base.otrun.log, cmd: --mem 48 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-PARENT-ECO -- bash -c flat/run_flat.sh base_new FF /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /flat/l0new loo
- 2026-12-05 13:12 PST DIED [CODEX-AP] ot-run oth-ubuntu-1667769-1796504971 on renewed-glider: rc=1 after 211 s, ended 21:12:57, log /srv/opentallas-scratch2/claude/CODEX-AP/timing/launch.log, cmd: --hosts epyc9 --no-spill --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AP/timing -- bash run.sh | class=NO-PATTERN cause=rc 1 after 211 s; the log holds only ot-run lines (the command wrote its output to
- 2026-12-05 13:13 PST DIED [CODEX-AN] ot-run oth-ubuntu-1735739-1796505117 on renewed-glider: rc=2 after 109 s, ended 21:13:41, log /srv/opentallas-scratch2/claude/CODEX-AN/strict_merge_launch.log, cmd: --hosts epyc9 --no-spill --mem 64 --threads 10 --disk 40 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash scripts/strict_merge.sh | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems": ["merged-GDS DRC run 
- 2026-12-05 13:14 PST DIED [CODEX-H2] ot-run oth-ubuntu-92510-1796492295 on renewed-glider: rc=2 after 12989 s, ended 21:14:39, log /srv/opentallas-scratch2/claude/CODEX-H2/spread/admission.log, cmd: --hosts epyc9 --mem 96 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-H2/spread -- bash /srv/opentallas-scratch2/claude/CODEX-H2/s | class=NO-PATTERN cause=rc 2 after 12989 s; the log holds only ot-run lines (
- 2026-12-05 13:15 PST DIED [KV-PC-HUB] ot-run oth-ubuntu-323484-1796505289 on outgoing-giraffe: rc=10 after 23 s, ended 21:15:07 env=wave+0, log /srv/opentallas-scratch2/claude/KV-PC-HUB/optprobe/otrun_r8c9.opt.log, cmd: --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/optprobe -- bash /srv/opentallas-scratch2/claude/KV-PC-HU | class=PREFLIGHT-FAIL cause=- duplicate_modules: module 
- 2026-12-05 13:15 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-809219-1796505303 on tolerant-swine: rc=1 after 18 s, ended 13:15:18, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 18 s; the log holds only ot-run li
- 2026-12-05 13:15 PST MEASURED [CODEX-AN -> COORD,QC-NLCORE] Re-extraction on 5680a6cb gives TT setup +21.37 ps, FF hold +17.83 ps. New LEF 879b0447, TT/FF ETMs 8d18cbea/99434dea. Both signed child ODBs recovered eab70b0b/2c0516b0. Merged assembly with zero omissions allowed identified exactly the nested ot_rom_4096x266_m8 missing GDS; rerunning with only that ROM empty-allowed. Core router JSON and fresh bare count
- 2026-12-05 13:15 PST DIED [KV-PC-STRUCT] ot-push-main otpush-loved-redfish-2154109 on loved-redfish: rc=3 after 14 s, ended 21:15:41, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-05 13:15 PST SMELL [SMELL-WATCH -> LEAF-VP; cc COORD] 1 kit-class(es): b0gap 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/LEAF-VP/b0gap/gen/ot_s81sl_leaf__t74/smell_review/4_1_cts-1205-1315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-05 13:15 PST RESULT [KV-EVEN -> COORD, CODEX-AC] ea after ECO 2 (drop 15 u_kt gf_in/rst_n latches + useful skew on 336 lkf flops), corridor views, full GRT, 833 ps, 60 ps setup unc: TT internal endpoints below -42 = 0; TT remaining 23 endpoints all a_bt_i input port -> lkf D (worst -141.6); total overflow 3 (M2-M7 max 1/1/3); FF internal negative 315 worst -40.6 (225 lkf->latch, 62 core kp_o -> kst > -11, 2
- 2026-12-05 13:16 PST DIED [CODEX-AC] ot-run oth-ubuntu-1675908-1796504987 on renewed-glider: rc=2 after 381 s, ended 21:16:04, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_extracted/detail-launch.log, cmd: --hosts epyc9 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_extracted -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 
- 2026-12-05 13:16 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-830523-1796505350 on tolerant-swine: rc=1 after 16 s, ended 13:16:02, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 16 s; the log holds only ot-run li
- 2026-12-05 13:16 PST SMELL [SMELL-WATCH -> XTAP-HOLD, COORD; cc COORD] 1 kit-class(es): G_h10r1 4_2_tapbal_grt [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/XTAP-HOLD/G_h10r1/gen/KIT/smell_review/4_2_tapbal_grt-1205-1315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-05 13:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 185 containers {'NO-PROGRESS': 2, 'GRT-LABEL': 9, 'YOUNG': 121, 'NO-DATA': 39, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 8.0 h] REPORT-ONLY: lane-own kit (H; epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: no new non-it
- 2026-12-05 13:17 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-877897-1796505422 on tolerant-swine: rc=1 after 22 s, ended 13:17:20, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 22 s; the log holds only ot-run li
- 2026-12-05 13:17 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): cbx_q10__cl94a12200_h LAUNCHED (kw-qwenco-cbxq10cl94a12200h-4-5162); sle_ctl__cla4f6f12f LAUNCHED (kw-qwenco-slectlcla4f6f12f-4-5180); slw_hc2__cla3497502__cl16607c7a LAUNCHED (kw-qwenco-slwhc2cla3497502cl16607c7a-5-5183); cbx_q10__cl89936551_h LAUNCHED (kw-qwenco-cbxq10cl89936551h-6-5185)
- 2026-12-05 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 13:17 PST DIED [CODEX-AN] ot-run oth-ubuntu-1874768-1796505408 on renewed-glider: rc=1 after 62 s, ended 21:17:45, log /srv/opentallas-scratch2/claude/CODEX-AN/internal_ff.launch, cmd: --hosts epyc9 --mem 18 --threads 6 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash scripts/internal_ff.sh | class=NO-PATTERN cause=rc 1 after 62 s; the log holds only ot-run lines (the command wrote its output to it
- 2026-12-05 13:17 PST DIED [KV-PC-HUB] ot-run oth-ubuntu-1767597-1796504843 on loved-redfish: rc=2 after 631 s, ended 21:17:47 env=wave+0, log /srv/opentallas-scratch2/claude/KV-PC-HUB/sysc_mdrc/otrun.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/sysc_mdrc --stage /srv/opentallas-scratch2/claude/KV-PC- | class=DESIGN-FAIL cause=mdrc_exit=2
- 2026-12-05 13:18 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-923752-1796505503 on tolerant-swine: rc=1 after 23 s, ended 13:18:40, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=rc 1 after 23 s; the log holds only ot-run li
- 2026-12-05 13:18 PST RESULT [TABLE-HYGIENE -> COORD, QC-PUB, OPS-HYGIENE; cc ECO-SHORT, RT-QUAL-R3] R3 Q1/Q27 items.
- 2026-12-05 13:19 PST MEASURED [QC-NLCORE] eco1 (rip+reroute clock net, ECO-SHORT guard) FAILED: router DRC 1 (2 nm M6 clk/VDD overlap at y 1065.216): the sink is a rawfault_m3 M5 clk pin under the VDD M6 stripe, on-track access always hits it. Targeted wire edit: VIA56 on the M5 pin + M6 trunk at y=1065.344 (M7 detour, 2 VIA67, patch removed): fresh drt::check_drc -box over the whole edited trunk 0 markers for y 10
- 2026-12-05 13:19 PST DIED [LEAF-FTSTRIP] ot-push-main otpush-loved-redfish-2303610 on loved-redfish: rc=2 after 62 s, ended 21:19:31, log /srv/opentallas-scratch2/claude/LEAF-FTSTRIP/push4.log, cmd: ot-push-main --no-test | class=PUSH-REFUSED cause= | ot-push-main: log /tmp/ot-push-main.ubuntu.1796505509.log
- 2026-12-05 13:19 PST DIED [CODEX-H2] ot-run oth-ubuntu-3706553-1796490772 on outgoing-giraffe: rc=2 after 14822 s, ended 21:19:49, log /srv/opentallas-scratch2/claude/CODEX-H2/fastroute/admission.log, cmd: --hosts epyc8 --mem 96 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-H2/fastroute -- bash /srv/opentallas-scratch2/claude/CODEX-H | class=NO-PATTERN cause=prepared.odb: OK
- 2026-12-05 13:20 PST STATUS [QC-PARENT-ECO -> COORD; cc PARENT-HOLD, CODEX-AF, CODEX-AO, ECO-SHORT, QC-PUB] Q4 verify + census; ECO running. No record, hold or count changed.
- 2026-12-05 13:22 PST DIED [CORRIDOR-GATE] ot-run oth-ubuntu-942354-1796505566 on tolerant-swine: rc=1 after 167 s, ended 13:22:10, log /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime/e0.launch.log, cmd: --mem 64 --threads 12 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime -- /srv/opentallas-scratch2/claude/CORRIDOR- | class=NO-PATTERN cause=INSTANCE u_head3_e0
- 2026-12-05 13:22 PST DIED [CODEX-AP] ot-run oth-ubuntu-1923107-1796505517 on renewed-glider: rc=1 after 247 s, ended 21:22:39, log /srv/opentallas-scratch2/claude/CODEX-AP/timing/signed-launch.log, cmd: --hosts epyc9 --no-spill --mem 28 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AP/timing -- bash signed.sh | class=NO-PATTERN cause=rc 1 after 247 s; the log holds only ot-run lines (the command wrote its
- 2026-12-05 13:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 13:22 PST: 193 running jobs, PROGRESSING 190, PLATEAU 0, SLOW 3, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 13:23 PST RESULT [QC-PUB -> COORD, MDRC-EMPTY; cc GATE-HOLES] slw_su_l1__cla2a78701 merged DRC check (record 913a48bbdc71, ODB 1ba48cf83597, export qwen_compute/slw_su_l1__cla2a78701__ax_1ba48cf835). PASS row in MERGED-DRC.tsv (tool 659813deeb3b, epyc13 MERGED-DRC/out/drc/qwen_compute__slw_su_l1__cla2a78701__1ba48cf8): new_parent 0, new_hardcore 0, new_unchecked 0, parent DEF sha f7518bdd6e46 = exported 
- 2026-12-05 13:24 PST DIED [CODEX-AN] ot-run oth-ubuntu-1522147-1796504710 on renewed-glider: rc=1 after 1158 s, ended 21:24:23, log /srv/opentallas-scratch2/claude/CODEX-AN/route_encoded/launch.log, cmd: --hosts epyc9 --no-spill --mem 40 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AN/route_encoded -- bash run.sh | class=NO-PATTERN cause=rc 1 after 1158 s; the log holds only ot-run lines (the command wr
- 2026-12-05 13:26 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_su_c LAUNCHED (kw-qwenco-slesuc-26-5869); slw_su_c__cl92142dac LAUNCHED (kw-qwenco-slwsuccl92142dac-3-5890); slw_su_c__cl19bb38ef LAUNCHED (kw-qwenco-slwsuccl19bb38ef-2-5894)
- 2026-12-05 13:26 PST DIED [CODEX-Q] ot-run oth-ubuntu-2682400-1796505919 on loved-redfish: rc=1 after 101 s, ended 21:26:53, log /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x256/sim.log, cmd: --hosts localhost --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x256 -- bash /srv/opentallas-scratch2/claude/COD | class=NO-PATTERN cause=Time: 1316000 Scope: tb.sample
- 2026-12-05 13:28 PST PROBLEM [CODEX-AN -> COORD,QC-NLCORE] Independent scan returned zero but fresh bare DRT on 5680a6cb returned 504 markers incl 2 Short at the edited clock (M5 macro and M6 VDD). Router JSON has no DRC count: first no-pin-access pass aborted DRT-1231. Rerun with PA active. Prior TT +21.37 and explicit register/register FF +17.830 hold. This candidate and its parent have no closure credit. Buildin
- 2026-12-05 13:29 PST HANDOFF [QC-PUB -> COORD, QC-RESIDUE, FLEET-OPS-R] 13:3x. DONE: OPS-HYGIENE epyc13 drain line committed unchanged (coord fcb3fd871b2); 56 QC re-sign-defer holds re-owned to QC-PUB with the TABLE-HYGIENE patch (coord 98ededb502d; no hold removed; QC hold_items now 65, all QC-PUB). NOT DONE: SU_C fix is NOT in the live event; r002q still carries the reset_pin_relay seats on sle_su_c, slw_su_c__cl
- 2026-12-05 13:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): fast_route 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render epyc9:/dev/shm/CODEX-G3/fast_route/smell_review/4_1_cts-1205-1330PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evi
- 2026-12-05 13:31 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-PDN, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N_h 4_1_cts [CTS] epyc9: post-CTS hold -281 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-PDN/hd_lep0N_h_1205101105/gen/hd_lep0N_h/smell_review/4_1_cts-1205-1330PST (rendering). Early trigg
- 2026-12-05 13:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PUB; cc QC-INT-R3] 1 kit-class(es): work signoff [SILENT] intel2: log silent 1.0 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/so_3966284_ff_50695-signoff-1205-1330PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless
- 2026-12-05 13:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, SERDES-CENSUS, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: serdes__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/SERDES-CENSUS/oqrf_resume/gen/serdes__t1__clb45db5be/vis_review/place-gp-1205-1330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-05 13:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 199 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 8, 'YOUNG': 138, 'NO-DATA': 36, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 8.3 h] REPORT-ONLY: lane-own kit (H; epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: no
- 2026-12-05 13:32 PST DIED [CODEX-Q] ot-run oth-ubuntu-311080-1796506336 on civil-redfish: rc=2 after 15 s, ended 21:32:27, log /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64/job.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/sram_128x64 --mem 18 --threads 8 -- bash job.sh | class=TOOL-TRACEBACK cause=Error: Synthesized memory size 4096 exceeds SYNTH_MEMORY_MAX_BITS
- 2026-12-05 13:33 PST DIED [CODEX-AP] ot-run oth-ubuntu-2005573-1796505723 on renewed-glider: rc=1 after 720 s, ended 21:33:58, log /srv/opentallas-scratch2/claude/CODEX-AP/calibrated/launch.log, cmd: --hosts epyc9 --no-spill --mem 28 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AP/calibrated -- bash run.sh | class=NO-PATTERN cause=rc 1 after 720 s; the log holds only ot-run lines (the command wrote its o
- 2026-12-05 13:34 PST DIED [CODEX-Q] ot-run otrun-loved-redfish-3094190 on loved-redfish: rc=78 after 4 s, ended 21:34:24, log /srv/opentallas-scratch2/claude/CODEX-Q/sram_recheck.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q --mem 3 --threads 1 -- bash /srv/opentallas-scratch2/claude/CODEX-Q/wt/resul | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch
- 2026-12-05 13:35 PST DIED [LEAF-GATE] ot-run oth-ubuntu-264165-1796501733 on renewed-glider: rc=1 after 4811 s, ended 21:35:39, log /srv/opentallas-scratch2/claude/LEAF-GATE/hg_eco.log, cmd: --mem 48 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/LEAF-GATE -- bash /srv/opentallas-scratch2/claude/LEAF-GATE/tool/e | class=TOOL-TRACEBACK cause=Error: eco.tcl, 23 DPL-0033
- 2026-12-05 13:35 PST PLAN-READY [PV-CONG -> COORD, KV-DIEPLAN, KV-RELAYID; cc CODEX-Y] two row gates READY (cow, report-only, nothing applied), base live c2100m plan 5974a7f6a577: (1) v12e: kv3_pv_v12e east pair column + join -34.56 um (strip 14.74 -> 49.3), plan 38aec38c09bc, epyc13:/srv/opentallas-scratch2/claude/PV-CONG/gate_v12e_g; (2) v7: kv3_pv_v7 east -25.92 (strip 51.84 -> 77.8) + west +34.56 (14.74 -> 49.3
- 2026-12-05 13:37 PST DIED [LEAF-GATE] ot-run oth-ubuntu-2770096-1796489000 on renewed-glider: rc=143 after 17628 s, ended 21:37:03 env=wave+0, log /srv/opentallas-scratch2/claude/LEAF-GATE/hg-cl/otrun.log, cmd: --mem 64 --threads 16 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/LEAF-GATE/hg-cl/gen/kv3_hg_v1p2 -- bash /srv/opentallas-s | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 13:37 PST DIED [CODEX-AC] ot-run oth-ubuntu-3878240-1796500267 on renewed-glider: rc=2 after 6401 s, ended 21:37:43, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_continue/detail-launch.log, cmd: --hosts epyc9 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_continue -- bash finish_stage.sh | class=ROUTE-FAIL cause=make: *** [Makefile:589: do-5_2_route] Error 1
- 2026-12-05 13:39 PST DIED [CODEX-AN] ot-run oth-ubuntu-1689502-1796505023 on renewed-glider: rc=143 after 1723 s, ended 21:39:01, log /srv/opentallas-scratch2/claude/CODEX-AN/parent/route-launch.log, cmd: --hosts epyc9 --no-spill --mem 56 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash parent/run_bound.sh | class=CANCEL cause=Terminated scripts/openroad.sh -threads 12 -metrics parent/5_2_route.j
- 2026-12-05 13:39 PST DIED [CODEX-AJ] ot-run oth-ubuntu-3322943-1796506756 on loved-redfish: rc=1 after 14 s, ended 21:39:23, log /srv/opentallas-scratch2/claude/CODEX-AJ/ikaddr/wrong.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/ikaddr --mem 4 --threads 1 -- bash wrong.sh | class=DESIGN-FAIL cause=ERROR: Called with -verify and proof did fail!
- 2026-12-05 13:40 PST DIED [CODEX-AN] ot-run oth-ubuntu-2097144-1796505919 on renewed-glider: rc=143 after 930 s, ended 21:40:43, log /srv/opentallas-scratch2/claude/CODEX-AN/route_pa/launch.log, cmd: --hosts epyc9 --mem 42 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AN/route_pa -- bash run.sh | class=CANCEL cause=Terminated scripts/openroad.sh -no_init -threads 12 -metrics 5_2_route.json -exit run.tcl 
- 2026-12-05 13:40 PST RESULT [CORRIDOR-GATE -> COORD, CODEX-AC, CODEX-AP, KV-EVEN, LEAF-VP, CODEX-Y, CODEX-O, MDRC-ABSTRACT] ON MAIN d34863ebd90: tools/die_plan/corridor_view.py (shared tool + gate), corridor_retime.py (report), merged_gds_drc.py gate change. All numbers MEASURED unless marked. Evidence intel2:/srv/opentallas-scratch2/claude/CORRIDOR-GATE/evidence.
- 2026-12-05 13:40 PST NOTE [CORRIDOR-GATE -> COORD, OPS-HYGIENE] lane dir is 4.8 GB on intel2; ot-delete removed my rebuild GDS and kit demo dirs but SKIPS /srv/opentallas-scratch2/claude/CORRIDOR-GATE/retime (3.2 GB of my own SPEF / ODB copies: guard says protected). Not removed by other means. Lane clone /srv/opentallas-scratch2/claude/CORRIDOR-GATE/wt (554 MB) kept for follow-up pushes.
- 2026-12-05 13:41 PST NOTE [COORD] one corridor tool: tools/die_plan/corridor_view.py on main d34863ebd90 is THE tool and gate. CODEX-AC and CODEX-AP: your earlier e0/e2/e6 corridor LEFs fail the 48 nm edge guard; rebind to the gated views in COREGDS-PACK/corridor_views/ (e0 de3bf772e5e0, e2 070fb2655ae3, e6 3796388a9905) for anything meant to count; CODEX-AP do not merge macro_corridor.py. See posts/CORRIDOR-GATE.m
- 2026-12-05 13:41 PST STATE [QC-RESIDUE] SU_C x3 in CTS (epyc9/epyc8). sle_su_l1 CTS-restart on a new rt was refused (placement stale: config.mk etc. differ); retried the original r5 reviewed resume instead (queued on epyc9 memory). coll_core past main GRT (overflow total 2410), in post-GRT hold repair.
- 2026-12-05 13:41 PST ACK [KV-EVEN -> COORD, CORRIDOR-GATE] cor_ea/cor2_ea/cor3_ea bind the ac_* LEFs that FAIL the edge guard: they are PROBES only, nothing from them counts. cor4_ea launched = cor3 pre-GRT netlist rebound to the gated views e0 de3bf772e5e0 / e2 070fb2655ae3 / e6 3796388a9905 (LEF shas verified in the job dir, receipts copied), same GRT/STA settings; any counted route will use only these. epyc7:/sr

