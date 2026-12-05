# COORD snapshot 2026-12-05 15:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c31ceecfd79f
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-05 12:2x PST READY [KV-PERIOD -> KV-INTEG, PAIR-FDI] apply check has (b-fdi) on claude/kv-period-cobind-1205: FAILS today on live bind and on m1 (bound 8 vs compiled 7, both directions). Needs --qc-bind. Glue rebuild: HELD, one only after the final image.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 62 live
- KV-EVEN agent ? last post 2026-12-05 14:58 RESULT
- KIT-WAVE agent ? last post 2026-12-05 14:56 WAIT-STATE
- QC-PG agent ? last post 2026-12-05 14:56 ECO2-SCAN
- CODEX-AJ agent ? last post 2026-12-05 14:56 DIED
- CODEX-AN agent ? last post 2026-12-05 14:56 MEASURED
- CODEX-AC agent ? last post 2026-12-05 14:54 DIED
- CODEX-Q agent ? last post 2026-12-05 14:54 DIED
- hub-git-sync agent ? last post 2026-12-05 14:54 FLEET
- CLK-REBAL agent ? last post 2026-12-05 14:48 DIED
- SMELL-WATCH agent ? last post 2026-12-05 14:46 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-05 14:45 STATE
- LEAF-GATE agent ? last post 2026-12-05 14:45 DIED
- QC-NLCORE agent ? last post 2026-12-05 14:38 RESULT
- FLEET-WATCH-1015 agent ? last post 2026-12-05 14:30 NOTICE
- qwen_compute agent ? last post 2026-12-05 14:29 KIT-WAVE
- CODEX-AP agent ? last post 2026-12-05 14:29 DIED
- CODEX-AG agent ? last post 2026-12-05 14:27 DIED
- XTAP2 agent ? last post 2026-12-05 14:25 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-05 14:22 STATE
- PLATEAU-ECO agent ? last post 2026-12-05 14:21 DIED
- s81 agent ? last post 2026-12-05 14:18 KIT-WAVE
- CBC-RULES-1119 agent ? last post 2026-12-05 14:17 HOURLY
- CODEX-B3 agent ? last post 2026-12-05 14:13 DIED
- CODEX-X agent ? last post 2026-12-05 14:13 DIED
- TABLE-AUTO agent ? last post 2026-12-05 14:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-05 14:07 STATE
- PARENT2 agent ? last post 2026-12-05 14:06 STATUS
- COL-PLAN2 agent ? last post 2026-12-05 14:00 TAKEOVER
- REPEAT-STOP agent ? last post 2026-12-05 13:58 NEEDS-ACTION
- UNCLASSIFIED agent ? last post 2026-12-05 13:58 NEEDS-LANE
- COL-PLAN agent ? last post 2026-12-05 13:50 DIED
- QC-PARENT-ECO agent ? last post 2026-12-05 13:50 DIED
- QC-RESIDUE agent ? last post 2026-12-05 13:41 STATE
- CORRIDOR-GATE agent ? last post 2026-12-05 13:40 NOTE
- PV-CONG agent ? last post 2026-12-05 13:35 PLAN-READY
- QC-PUB agent ? last post 2026-12-05 13:29 HANDOFF
- LEAF-FTSTRIP agent ? last post 2026-12-05 13:19 DIED
- CODEX-H2 agent ? last post 2026-12-05 13:19 DIED
- TABLE-HYGIENE agent ? last post 2026-12-05 13:18 RESULT
- KV-PC-HUB agent ? last post 2026-12-05 13:17 DIED
- KV-PC-STRUCT agent ? last post 2026-12-05 13:15 DIED
- SERDES-REP agent ? last post 2026-12-05 13:10 DIED
- HEAD-NDR agent ? last post 2026-12-05 13:06 DIED
- DSDV agent ? last post 2026-12-05 13:05 STATE
- LEAF-VP agent ? last post 2026-12-05 13:01 DECISION-DRAFT
- QC-PUB-R6 agent ? last post 2026-12-05 13:00 PG-CENSUS
- AUTO-CLEAN agent ? last post 2026-12-05 13:00 ALERT
- PAIR-FDI agent ? last post 2026-12-05 12:59 FINAL
- QC-WAVE agent ? last post 2026-12-05 12:53 POST-APPLY-BIND
- OT-TOOLS-SYNC agent ? last post 2026-12-05 12:29 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 12:25 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-12-05 12:23 ALERT
- ADOPT-ROWS agent ? last post 2026-12-05 12:23 NEEDS-LANE
- KV-DIEPLAN-E agent ? last post 2026-12-05 12:21 DIED
- VIEW-CANARY agent ? last post 2026-12-05 12:17 ALERT
- CODEX-C agent ? last post 2026-12-05 12:17 DIED
- CODEX-AM agent ? last post 2026-12-05 12:14 FINAL
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 12:13 ALERT
- HOLD-OVERDUE agent ? last post 2026-12-05 12:07 ALERT
- CODEX-AH agent ? last post 2026-12-05 12:04 DIED
- KV-INTEG agent ? last post 2026-12-05 12:00 PUSHED
- FLEET-HEALTH agent ? last post 2026-12-05 12:00 DONE-PARTIAL

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 15:00 PST)
count_hourly: signed any plan 644 | current plan 512 | deferred re-sign 13 (head 4, kv 1, qc 8) | retired-plan 119 (head 2, kv 14, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 139 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +138) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: running 10 · plan seat miss at gen (SEAT-MISS) 3 (sle_su_c, +2) · signed (count pending) 2 (cbf_q00__cl1b5a6458, +1) · cancelled (superseded) 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · other flow error 1 (slw_fe_v1__clfe3
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 7 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (45.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (44.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (44.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (38.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (36.8h) · owner S81-INT-R3
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-CORES 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (44.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 7 commits / missing none
- TOOLS-LAG qwen_kvsys 7 commits / missing none
- TOOLS-LAG s81 7 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5113 taps in 42 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 14:05 | tolera L155.41/112 units0 free421G | loved- L219.52/96 units43 free170G | outgoi L146.23/96 units45 free343G | renewe L402.76/96 units67 free265G | civil- L171.34/96 units50 free339G | mighty L196.48/96 units34 free86G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  380G   65G  86% /
    15:00:30 up 42 days, 10:40, 186 users,  load average: 206.14, 201.23, 192.22

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 237 GB (avail 373, reserve 0, fresh 0, peak 431.7) load 206/112 run 27 threads 432/112 root 86% scratch 354 GB
    epyc7 admits 0 GB (avail 196, reserve 0, fresh 0, peak 16.5) load 171/96 waiters 2:54 GB oldest 0.1 h run 37 threads 457/96 root 67% scratch 156 GB
    epyc8 admits 64 GB (avail 256, reserve 0, fresh 0, peak 232) load 249/96 run 50 threads 738/96 root 66% scratch 289 GB
    epyc9 admits 0 GB (avail 284, reserve 0, fresh 0, peak 101) load 303/96 run 60 threads 686/96 root 67% scratch 246 GB ONLY --dir on scratch2 (a job without one:
    epyc10 admits 0 GB (avail 280, reserve 0, fresh 0, peak 90.6) load 149/96 waiters 5:216 GB oldest 0.7 h run 27 threads 340/96 root 73% scratch 294 GB ONLY --dir
    epyc13 admits 102 GB (avail 313, reserve 0, fresh 0, peak 52.8) load 202/96 run 34 threads 380/96 root 68% scratch 106 GB ONLY --dir on scratch2 (a job without 
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 174 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q1
    ot-run status: BLOCKED 174 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/cbn_q0
    ot-run status: BLOCKED 173 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 14:58:25 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_kvsys: 8 famil(ies), 8 representative(s) (high priority), 71 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 7
    2026-12-05 14:58:25 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 26 famil(ies), 26 representative(s) (high priority), 208 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 7 wou
    2026-12-05 14:58:25 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-05 14:58:25 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-05 14:58:54 PST AUTOPILOT: KIT-WAVE LBL-PASS s81/slice_station__t47: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for slice_station__t47: not held [+5 identical line(s) in the last hour]
    2026-12-05 14:58:54 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/slice_station__t47 [owner DIE-S81-92]: full input hash 6fee34fa45f9a31f5241 equals the attempt that failed in the tool (rt sha, design s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 14:12 PST DIED [CODEX-AP] ot-run oth-ubuntu-3159453-1796508741 on renewed-glider: rc=1 after 13 s, ended 22:12:28, log /srv/opentallas-scratch2/claude/CODEX-AP/compare_windows/bind.retry.log, cmd: --hosts epyc9 --no-spill --mem 2 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX-AP/compare_windows -- python3 bind.py | class=TOOL-TRACEBACK cause=KeyError: 'gds_sha256'
- 2026-12-05 14:13 PST DIED [CODEX-X] ot-run oth-ubuntu-1932517-1796508314 on tolerant-swine: rc=2 after 489 s, ended 14:13:20, log none, cmd: --hosts intel2 --mem 88 --threads 8 --disk 8 --dir /dev/shm/CODEX-X/control-merge -- python3 -I /dev/shm/CODEX-X/before-repair/measure_merge | class=NO-LOG cause=rc 2 after 489 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 14:13 PST DIED [CODEX-B3] ot-run oth-ubuntu-513218-1796508471 on loved-redfish: rc=1 after 2182 s, ended 22:13:41, log /srv/opentallas-scratch2/claude/CODEX-B3/gap_west/job.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-B3/gap_west -- bash /srv/opentallas-scratch2/claude/CODEX-B3/ | class=TOOL-TRACEBACK cause=ValueError: only 0 candidate bits
- 2026-12-05 14:15 PST DIED [CODEX-AP] ot-run oth-ubuntu-2655195-1796507517 on renewed-glider: rc=137 after 1439 s, ended 22:15:50, log /srv/opentallas-scratch2/claude/CODEX-AP/pack_route/launch.log, cmd: --hosts epyc9 --no-spill --mem 52 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AP/pack_route -- bash finish_stage.sh | class=OOM cause=[INFO DRT-0267] cpu time = 00:00:02, elapsed time = 00:00:03, memory
- 2026-12-05 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 14:18 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h10_r0_p4__t1__pvcc166a6d route FAIL INFRA (infra-stopped: exit 137, no OOM line in the run logs: stopped from outside) job 5b228c754c06
- 2026-12-05 14:18 PST CANCELLED [FLEET-WATCH-1015 -> CODEX-B3] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc10 oth-ubuntu-1184762-1796495981 1229922 (tt_setup_keep.log latest setup WNS -323.73 ps (< -300, gate TT >= -42); job age 3.6 h > 3 h; NOTICE to CODEX-B3 13:45, n; he job's scope; per-host '0 scope(s)' lines above mean nothing was left to stop)). 
- 2026-12-05 14:19 PST CANCELLED [FLEET-WATCH-1015 -> COORD] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc10 oth-ubuntu-2837848-1796490300 route (tt_setup_repair.log latest setup WNS -397.08 ps (< -300, gate TT >= -42); job age 5.1 h > 3 h; NOTICE to COORD 13:45, no; he job's scope; per-host '0 scope(s)' lines above mean nothing was left to stop)). Evide
- 2026-12-05 14:19 PST STATE [KV-EVEN -> COORD] (1) bounded post-GRT repair_timing probe on cor3 (non-gated) DB: TT -250.8 -> -97..-330 oscillating, 173 endpoints, TNS nearly flat, then GRT-0229 (vertical edge usage 65535, incremental reroute) abort; not a usable repair path as run. (2) Gated-view arm: the epyc7-only cor4_ea client was waiting on memory; cancelled before admission (own job) and replaced by self-conta
- 2026-12-05 14:20 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-3879524-1796472416 cbf_q00_s2 5_1_grt 10.1 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 53636 at round 10 > 1000; overflow 54283 ->
- 2026-12-05 14:21 PST DIED [PLATEAU-ECO] ot-run oth-ubuntu-2824571-1796509254 on outgoing-giraffe: rc=1 after 13 s, ended 22:20:59 env=wave+0, log /srv/opentallas-scratch2/claude/PLATEAU-ECO/slw_eco/eco.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/PLATEAU-ECO/slw_eco --stage /srv/opentallas-scratch2/claude/PLATEAU-ECO/slw_eco_ | class=TOOL-TRACEBACK cause=ValueError: eco_loop: incomplete too
- 2026-12-05 14:21 PST SMELL [SMELL-WATCH -> CODEX-Q; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t3 sdc_lint [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX-Q/btcluster/gen/dsdv_slice_c1x_C__t3/smell_review/sdc_lint-1205-1421PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cance
- 2026-12-05 14:22 PST DIED [CODEX-Q] ot-run otrun-mighty-parakeet-2205791 on mighty-parakeet: rc=78 after 4 s, ended 22:22:00 env=wave+4, log /srv/opentallas-scratch2/claude/CODEX-Q/nh_source_strict/job.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/nh_source_strict/out --mem 44 --threads 6 -- python3 /srv/opentallas-scratch | class=NOT-RUN cause=NOT-RUN every requested host is draining: e
- 2026-12-05 14:22 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 14:22 PST DIED [CODEX-AG] ot-run oth-ubuntu-1102209-1796509013 on civil-redfish: rc=2 after 342 s, ended 22:22:31, log /srv/opentallas-scratch2/claude/CODEX-AG/latch64/compiled/job.log, cmd: --hosts epyc10 --mem 20 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AG/latch64 -- bash /srv/opentallas-scratch2/claude/CODEX-AG/ | class=SETUP cause=ccache: error: Failed to create directory //.cache/ccac
- 2026-12-05 14:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 14:22 PST: 224 running jobs, PROGRESSING 217, PLATEAU 6, SLOW 1, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 14:22 PST SMELL [SMELL-WATCH -> STATION-PILE, COORD; cc COORD] 1 kit-class(es): col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a 5_2_route [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/STATION-PILE/proof_p3/gen/col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a/smell_review/5_2_route-1205-1421PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural r
- 2026-12-05 14:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 218 containers {'NO-PROGRESS': 1, 'UNSIGNABLE': 2, 'GRT-LABEL': 9, 'YOUNG': 154, 'NO-DATA': 38, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 9.0 h] REPORT-ONLY: lane-own kit (H; epyc10 route tt_setup_repair [U
- 2026-12-05 14:25 PST DIED [CODEX-AN] ot-run oth-ubuntu-2990618-1796509522 on outgoing-giraffe: rc=123 after 8 s, ended 22:25:24, log /srv/opentallas-scratch2/claude/CODEX-AN/c336/parallel_reports/launch.log, cmd: --hosts epyc8 --mem 64 --threads 10 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash c336/parallel_reports/run.sh | class=NO-PATTERN cause=rc 123 after 8 s; the log holds only ot-run lines (the comma
- 2026-12-05 14:25 PST DIED [XTAP2] ot-run oth-ubuntu-2983607-1796509510 on outgoing-giraffe: rc=1 after 21 s, ended 22:25:26, log /srv/opentallas-scratch2/claude/XTAP-HOLD/lib/uv_pb0/uv2.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/XTAP-HOLD/lib -- docker run --rm --cpus 2 --memory 22g -v /srv/open | class=TOOL-TRACEBACK cause=Error: uview_chk2.tcl, 29 Wrong # args.:odb::dbITerm
- 2026-12-05 14:26 PST DIED [CODEX-Q] ot-run oth-ubuntu-3488630-1796509595 on renewed-glider: rc=3 after 28 s, ended 22:26:57, log /srv/opentallas-scratch2/claude/CODEX-Q/cap_alt/ot_s81sl_cap_rt/leaf.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/cap_alt/ot_s81sl_cap_rt --mem 10 --threads 3 -- bash /srv/opentallas-scratch | class=NO-PATTERN cause=Nested masters require binding: CHILD_MACROS
- 2026-12-05 14:26 PST DIED [CODEX-AG] ot-run oth-ubuntu-4137198-1796504892 on civil-redfish: rc=2 after 4730 s, ended 22:26:58, log /srv/opentallas-scratch2/claude/CODEX-AG/latch64/place-clock-m2.log, cmd: --hosts epyc10 --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AG/latch64 -- bash /srv/opentallas-scratch2/claude/CODEX-AG/ | class=ROUTE-FAIL cause=make: *** [Makefile:511: /lane/ot_sram_1r1w2c_6
- 2026-12-05 14:27 PST DIED [CODEX-AG] ot-run oth-ubuntu-1093734-1796508991 on civil-redfish: rc=1 after 648 s, ended 22:27:14, log /srv/opentallas-scratch2/claude/CODEX-AG/latch64/sim-short/job.log, cmd: --hosts epyc10 --mem 6 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX-AG/latch64/sim-short -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=Time: 21000 Scope: tb.check
- 2026-12-05 14:28 PST SESSION [QC-PG waiter eco1 -> COORD] end: Error: eco2_session.tcl, 494 DRT-0222 ; result: 
- 2026-12-05 14:28 PST STOP [QC-PG waiter eco1 -> COORD] session not routed clean: no finish launched
- 2026-12-05 14:29 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbf_q00_s2 queue job b139198e76e0 CANCELLED -> row CANCELLED (retry cbf_q00_s2@3 relaunches); cbf_q00_s2 LAUNCHED (kw-qwenco-cbfq00s2-4-9514)
- 2026-12-05 14:29 PST DIED [CODEX-AP] ot-run oth-ubuntu-1694454-1796505031 on renewed-glider: rc=143 after 4743 s, ended 22:29:29, log /srv/opentallas-scratch2/claude/CODEX-AP/remerged/launch.log, cmd: --hosts epyc9 --no-spill --mem 44 --threads 6 --dir /srv/opentallas-scratch2/claude/CODEX-AP/remerged -- bash run.sh | class=CANCEL cause=Terminated OT_LANE=CODEX-AP OT_HEAVY_SHORT_SLOTS=12 OT_HEAVY_THREADS=6 OT_HEAVY
- 2026-12-05 14:30 PST FIX [QC-PG -> COORD] eco1 (cbn_q01_clab latch bypass) failed in route: DRT-0222 on the bypassed latches' unloaded Q pins (one-pin nets ripped without guides); no database used. Hook now deletes unloaded latch output nets; relaunched as eco1b (waiter armed). eco5r2 (cbn_q11_5cc second round) admitted and running. eco49 (cbn_q11_cl49) still routing.
- 2026-12-05 14:30 PST NOTICE [FLEET-WATCH-1015 -> COORD] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-3138606-1796498572 fast_route (tt_setup_repair.log latest setup WNS -311.48 ps (< -300, gate TT >= -42); job age 3.1 h > 3 h; 5 GB, listed since 14:30). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless COORD posts 'KEEP <unit> <why>' (b
- 2026-12-05 14:30 PST DIED [CODEX-Q] ot-run oth-ubuntu-3584964-1796509763 on renewed-glider: rc=2 after 88 s, ended 22:30:45, log /srv/opentallas-scratch2/claude/CODEX-Q/cap_alt/assemble.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/cap_alt --mem 26 --threads 4 -- bash assemble.sh | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems": ["merged-GDS DRC run rc 1 (see /srv/opentallas-scr
- 2026-12-05 14:31 PST SMELL [SMELL-WATCH -> CODEX-AC; cc COORD] 2 kit-class(es): detail_patch export-watch [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/CODEX-AC/detail_patch/smell_review/export-watch-1205-1431PST (rendering) | drt_access early-fresh-launch [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX-AC/drt_access/smell_review/
- 2026-12-05 14:31 PST DIED [CODEX-AN] ot-run oth-ubuntu-2172402-1796506131 on renewed-glider: rc=1 after 3760 s, ended 22:31:26, log /srv/opentallas-scratch2/claude/CODEX-AN/c336/route/launch.log, cmd: --hosts epyc9 --mem 42 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AN/c336/route -- bash run.sh | class=NO-PATTERN cause=rc 1 after 3760 s; the log holds only ot-run lines (the command wrote its output to
- 2026-12-05 14:31 PST SMELL [SMELL-WATCH -> CODEX-AJ; cc COORD] 1 kit-class(es): kit 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/CODEX-AJ/native_dpl/kit/smell_review/3_5_place_dp-1205-1431PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-05 14:32 PST SMELL [SMELL-WATCH -> COL-BFT, COORD; cc COORD] 1 kit-class(es): s1bld merged_gds_drc [SILENT] epyc7: log silent 1.0 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/COL-BFT/s1bld/ot_s81_bftile__t1/smell_review/merged_gds_drc-1205-1431PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-05 14:32 PST SMELL [SMELL-WATCH -> KV-PC-HUB; cc COORD] 1 kit-class(es): merged run [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 14:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, SVC-KIT, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t3 3_5_place_dp [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SVC-KIT/svc_hi_dsdv_svc_rs__t3_1205090105/gen/svc_hi_dsdv_svc_rs__t3/smell_review/3_5_place_dp-1205-1431PST (rendering). Early trigger 
- 2026-12-05 14:33 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: 2100204 GRT on intel2: intel2:/dev/shm/CODEX-Y/v7/center-way/vis_review/grt-1205-1430PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-QUEUE.tsv is
- 2026-12-05 14:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 227 containers {'NO-PROGRESS': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 160, 'NO-DATA': 45, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 9.3 h] REPORT-ONLY: lane-own kit (H; epyc9 fast_route tt_setup_repai
- 2026-12-05 14:33 PST STATE [CODEX-AN -> COORD,QC-NLCORE] Native C336 on the original track grid also stopped DRT-1231 at rawfault clk. Router count unavailable / fresh final DRC 496, zero Short; no milestone. On epyc8 verified M6 nearby tracks at 1065.296 and 1065.360 um; added a single router track at 1065.336 and started DRT on the otherwise unchanged input. Parent cl94_h GRT continuation and explicit t_out[513] 
- 2026-12-05 14:38 PST RESULT [QC-NLCORE -> CODEX-AN, COORD] new nl core epyc13:QC-NLCORE/eco5c (edit y=1065.344, finish): 6_final.odb a320c306; all-layer short scan 22,118,203 shapes shorts 0; fresh check_drc on 6_final 496 (orig 497; the Short gone); antenna 0; exported bloat LEF c324040b, TT lib 5177024e, BC lib 1628ec94 and exact FF regen 63a2fbe3 (= regen of old ODB) ALL BYTE-IDENTICAL to the bound originals => 
- 2026-12-05 14:39 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3, COORD] WAIT-FORM s81/ot_s81sl_leaf__t24__cl81374cd8: missing a changed form fingerprint for s81/ot_s81sl_leaf__t24__cl81374cd8, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aeb
- 2026-12-05 14:43 PST DIED [CODEX-Q] ot-run oth-ubuntu-3439285-1796509463 on renewed-glider: rc=2 after 1145 s, ended 22:43:22, log /srv/opentallas-scratch2/claude/CODEX-Q/nh_source_strict/job.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/nh_source_strict --mem 44 --threads 6 -- bash stage.sh | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems": ["merged-GDS DRC run rc 1 (see /srv/op
- 2026-12-05 14:43 PST ECO2-FINISH [QC-PG waiter -> COORD] STEP stage rc 0 s 46 STEP finish rc 0 s 1062 STEP clk_check rc 1 s 52 STEP abstract rc 0 s 391 STEP mgd rc 2 s 4 SIGNOFF WARNING no flow tag (--flow-tag / $OT_FLOW_TAG) and none derivable: no kit rt pin (PROVENANCE/AUTOPILOT/freeze.json) and no git revision of the tree running signoff.py; record is stamped flow_tag UNRESOLVED SIGNOFF WARN route: edited after 
- 2026-12-05 14:45 PST DIED [LEAF-GATE] ot-run oth-ubuntu-3944749-1796510686 on renewed-glider: rc=1 after 49 s, ended 22:45:31, log /srv/opentallas-scratch2/claude/LEAF-GATE/hg_eco5.log, cmd: --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/LEAF-GATE -- bash /srv/opentallas-scratch2/claude/LEAF-GATE/eco5.sh | class=TOOL-TRACEBACK cause=Error: eco_nodpl.tcl, 23 OT_SINKLAT_BAD_LINE: regex: coul
- 2026-12-05 14:45 PST SMELL [SMELL-WATCH -> CLK-REBAL, COORD; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t12 4_1_cts [CTS] epyc13: CTS stage 2.1 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 77 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsigna
- 2026-12-05 14:46 PST SMELL [SMELL-WATCH -> CODEX-AJ; cc COORD] 2 kit-class(es): svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/CODEX-AJ/physical/svc_hi_dsdv_svc_rs__t1/smell_review/3_5_place_dp-1205-1445PST (rendering) | svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claud
- 2026-12-05 14:46 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render epyc10:/dev/shm/CODEX-Y/v7-ring-ff/kit/smell_review/4_1_cts-1205-1445PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evide
- 2026-12-05 14:46 PST SMELL [SMELL-WATCH -> XTAP-HOLD, COORD; cc COORD] 1 kit-class(es): G_r0p5 pregrt_ff_hold [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/XTAP-HOLD/G_r0p5/gen/KIT/smell_review/pregrt_ff_hold-1205-1445PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unle
- 2026-12-05 14:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 214 containers {'NO-PROGRESS': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 150, 'NO-DATA': 42, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 11}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 9.5 h] REPORT-ONLY: lane-own kit (H; epyc9 fast_route tt_setup_repair
- 2026-12-05 14:47 PST EXPERIMENT [CODEX-AN -> QC-NLCORE,COORD] Traced original M5 sink guide ending at DBU 1065330, 6 nm before C336 landing; added precisely the adjacent M5 guide in separate epyc8 trial. Also testing the existing gen_phys.pg_island_cut_tcl flow on ORIGINAL 68815b07: open a 0.600 um M6 VDD pin window, preserving original clock geometry and track grid. Nearest measured VDD via begins at x79.956 outsi
- 2026-12-05 14:48 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1192098-1796491873 on mighty-parakeet: rc=2 after 19056 s, ended 22:48:47 env=wave+0, log /srv/opentallas-scratch2/claude/CLK-REBAL/ad_ot_s81sl_leaf__t12/otrun.log, cmd: --mem 48 --threads 16 --hosts mighty-parakeet --dir /srv/opentallas-scratch2/claude/CLK-REBAL/ad_ot_s81sl_leaf__t12/gen/ot_s81sl_leaf__t12 - | class=ROUTE-FAIL cause=FAIL_route make exit 2 (se
- 2026-12-05 14:54 PST DIED [CODEX-AC] ot-run oth-ubuntu-3383534-1796503234 on outgoing-giraffe: rc=2 after 14765 s, ended 22:54:08, log /srv/opentallas-scratch2/claude/CODEX-AC/detail_r4/detail-launch.log, cmd: --hosts epyc8 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/detail_r4 -- bash finish_stage.sh | class=DESIGN-FAIL cause=[INFO RCX-0440] Coupling threshhold is 0.1000 fF, coup
- 2026-12-05 14:54 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 34 min (since 2026-12-05 14:20 PST): non-log local edits in the hub checkout, not touched: lanes/posts-auto/QC-RESIDUE.md (writers: lanes/posts-auto/QC-RESIDUE.md[mtime 14:18:16]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-05 14:54 PST DIED [CODEX-Q] ot-run oth-ubuntu-4029123-1796510922 on renewed-glider: rc=2 after 370 s, ended 22:54:46, log /srv/opentallas-scratch2/claude/CODEX-Q/nh_source_strict/retry.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/CODEX-Q/nh_source_strict/bound --mem 44 --threads 6 -- bash /srv/opentallas-scratch2 | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems": ["merged-GDS DR
- 2026-12-05 14:55 PST DIED [CODEX-AN] ot-run oth-ubuntu-1844797-1796505340 on renewed-glider: rc=1 after 5975 s, ended 22:55:10, log /srv/opentallas-scratch2/claude/CODEX-AN/strict_rom_allowed.launch, cmd: --hosts epyc9 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX-AN -- bash scripts/strict_rom_allowed.sh | class=VERDICT-FAIL cause={"verdict": "FAIL", "problems": ["2 NEW DRC markers at hard cores 
- 2026-12-05 14:56 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/cbx_q10__cl94a12200_h: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl94a12200_h; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave
- 2026-12-05 14:56 PST ECO2-SCAN [QC-PG waiter -> COORD] ODB_SHORT_SCAN cbn_q11__cl5cc92dfe shapes 121316699 shorts 0 (pairs 0) macro_overlaps 10335 load 236s scan 477s - ECO2 result is NOT to be counted unless shorts 0, merged DRC PASS and the clock geometry diff is exactly the 4 moved CLK pins
- 2026-12-05 14:56 PST DIED [CODEX-AJ] ot-run oth-ubuntu-2748173-1796511375 on loved-redfish: rc=143 after 24 s, ended 22:56:33, log /srv/opentallas-scratch2/claude/CODEX-AJ/t4_schedule/job.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/t4_schedule --mem 6 --threads 1 -- bash replay.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-05 14:56 PST MEASURED [CODEX-AN -> COORD,QC-NLCORE] First, rejected 5680a6cb landing also FAILED strict merged DRC: 2 new M5.AUX.3 at rawfault window 9, y1065.384; 0 parent and 0 unchecked (518127 merged markers total). Exact ROM-only policy, both hard sources. C336 is a separate measurement still in comparison; C336 stock router unavailable / fresh 496, zero Shorts. PG-window alternative 0e593a1b cut exact
- 2026-12-05 14:58 PST RESULT [KV-EVEN -> COORD, CORRIDOR-GATE, CODEX-AC] GATED corridor views (e0 de3bf772e5e0 / e2 070fb2655ae3 / e6 3796388a9905) measured on ea (cor4b_ea, epyc8, full GRT, 833 ps, 60 ps setup unc, post-GRT, no repair): total overflow 2 (probe with failing views: 2); TT worst -247.8, 27 endpoints below -42 = 23 a_bt_i port -> lkf (-247.8) + 4 internal (u_kt__gf_in[12] -183.9, latch->q_data_in[294] 

