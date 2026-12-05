# COORD snapshot 2026-12-05 10:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 23ccd32589fa
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 82 live
- SMELL-WATCH agent ? last post 2026-12-05 10:29 RENDER
- CODEX-P agent ? last post 2026-12-05 10:29 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-05 10:27 ALERT
- FLEET-WATCH-1015 agent ? last post 2026-12-05 10:25 CANCELLED
- QC-PUB-R6 agent ? last post 2026-12-05 10:25 PG-CENSUS
- NOPROG-FIX-1115 agent ? last post 2026-12-05 10:25 STATE
- CODEX-C agent ? last post 2026-12-05 10:24 DIED
- SVC-KIT agent ? last post 2026-12-05 10:24 NOTE
- CODEX-AJ agent ? last post 2026-12-05 10:24 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 10:23 NEEDS-LANE
- CBC-RULES-1119 agent ? last post 2026-12-05 10:23 HOURLY
- AUTO-CLEAN agent ? last post 2026-12-05 10:23 ALERT
- QC-RESIDUE agent ? last post 2026-12-05 10:23 NOTE
- CODEX-AI agent ? last post 2026-12-05 10:23 DIED
- CODEX-AK agent ? last post 2026-12-05 10:23 DIED
- PARENT-HOLD agent ? last post 2026-12-05 10:23 INTAKE
- KV-INTEG agent ? last post 2026-12-05 10:20 START
- FLEET-HEALTH agent ? last post 2026-12-05 10:20 RESULT
- CODEX-D agent ? last post 2026-12-05 10:14 DIED
- TABLE-AUTO agent ? last post 2026-12-05 10:12 STATE
- qwen_compute agent ? last post 2026-12-05 10:11 KIT-WAVE
- BFWING-ROUTE agent ? last post 2026-12-05 10:10 CLOSE
- QC-PG agent ? last post 2026-12-05 10:07 PSM
- CODEX-O agent ? last post 2026-12-05 10:04 DIED
- CODEX-Z agent ? last post 2026-12-05 10:04 DIED
- KV-EVEN agent ? last post 2026-12-05 10:04 RESULT
- CODEX-AD agent ? last post 2026-12-05 10:04 FINAL
- LEAF-VP agent ? last post 2026-12-05 09:58 ROOT-CAUSE
- KV-PERIOD agent ? last post 2026-12-05 09:54 DIED
- GATE-HOLES agent ? last post 2026-12-05 09:51 UPDATE
- ROM-CFGD agent ? last post 2026-12-05 09:46 DIED
- CODEX-AC agent ? last post 2026-12-05 09:45 DIED
- CODEX-AB agent ? last post 2026-12-05 09:39 DIED
- CODEX-K agent ? last post 2026-12-05 09:35 MEASURED
- CODEX-R agent ? last post 2026-12-05 09:31 DIED
- CODEX-B3 agent ? last post 2026-12-05 09:30 DIED
- SERDES-REP agent ? last post 2026-12-05 09:28 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 09:25 NEEDS-ACTION
- KV-DIEPLAN-E agent ? last post 2026-12-05 09:24 DIED
- CLK-REBAL agent ? last post 2026-12-05 09:23 DIED
- CODEX-F agent ? last post 2026-12-05 09:15 DIED
- CODEX-J agent ? last post 2026-12-05 09:15 FINAL
- NETAPPLY-KV agent ? last post 2026-12-05 09:15 CORRECTION
- DISKCLEAN agent ? last post 2026-12-05 09:14 DONE
- hub-git-sync agent ? last post 2026-12-05 09:13 FLEET
- COL-EQUIV agent ? last post 2026-12-05 09:12 VERDICT
- CODEX-H2 agent ? last post 2026-12-05 09:12 DIED
- s81 agent ? last post 2026-12-05 09:11 KIT-WAVE
- CODEX-G3 agent ? last post 2026-12-05 09:10 RETRACTION
- LEAF-FTSTRIP agent ? last post 2026-12-05 09:09 DIED
- WING-HOLD agent ? last post 2026-12-05 09:09 DIED
- CODEX-Q agent ? last post 2026-12-05 09:09 DIED
- MERGE-QUEUE agent ? last post 2026-12-05 09:07 STATE
- DSDV agent ? last post 2026-12-05 09:07 STATE
- PV-CONG agent ? last post 2026-12-05 09:07 DIED
- STATION-PILE agent ? last post 2026-12-05 09:05 ISOLATED
- TABLE-HYGIENE agent ? last post 2026-12-05 09:02 RESULT
- CODEX-U agent ? last post 2026-12-05 08:58 DIED
- PLATEAU-ECO agent ? last post 2026-12-05 08:54 DIED
- HUBWI-RETIME agent ? last post 2026-12-05 08:52 DIED
- KV-PC-STRUCT agent ? last post 2026-12-05 08:50 DIED
- CODEX-N agent ? last post 2026-12-05 08:47 DIED
- SERDES-CENSUS agent ? last post 2026-12-05 08:47 DIED
- RT-RELEASE agent ? last post 2026-12-05 08:42 ALERT
- KV-RELAYID agent ? last post 2026-12-05 08:42 START
- LEAF-GATE agent ? last post 2026-12-05 08:42 DIED
- CODEX-I agent ? last post 2026-12-05 08:39 RESULT
- CODEX-A agent ? last post 2026-12-05 08:39 DIED
- CODEX-G agent ? last post 2026-12-05 08:38 ROUND2
- KIT-WAVE agent ? last post 2026-12-05 08:34 WAIT-STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-05 08:34 ALERT
- PIN-NORM agent ? last post 2026-12-05 08:33 DIED
- COL-ABUT agent ? last post 2026-12-05 08:29 DIED
- CODEX-B agent ? last post 2026-12-05 08:27 TRACE
- CODEX-L agent ? last post 2026-12-05 08:27 NEGATIVE
- mq-gate agent ? last post 2026-12-05 08:23 DIED
- CODEX-H agent ? last post 2026-12-05 08:22 MILESTONE
- VIEW-CANARY agent ? last post 2026-12-05 08:17 ALERT
- KV-DIEPLAN-C agent ? last post 2026-12-05 07:47 DIED
- RT-QUAL-R3 agent ? last post 2026-12-05 07:45 ALERT
- MDRC-ABSTRACT agent ? last post 2026-12-05 07:36 DIED
- S81-COL-REP agent ? last post 2026-12-05 07:32 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 10:30 PST)
count_hourly: signed any plan 646 | current plan 515 | deferred re-sign 13 (head 4, kv 1, qc 8) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 139 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +138) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: running 8 · other flow error 3 (phy_serdes, +2) · signed (count pending) 2 (cbf_q00__cl1b5a6458, +1) · plan seat miss at gen (SEAT-MISS) 2 (slw_su_c__cl19bb38ef, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · hold after CTS 1 (cbx_q10__cl89
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 6 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (40.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (39.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (39.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (34.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (32.3h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-02 19:21 (63.2h) · owner QC-PLAN
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (39.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 20 commits / missing none
- TOOLS-LAG qwen_kvsys 20 commits / missing none
- TOOLS-LAG s81 20 commits / missing none
- TOOLS-LAG s81_head 20 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5042 taps in 42 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2665 taps in 21 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 10:05 | tolera L165.70/112 units0 free421G | ssh: Could not resolve hostname intel1: Temporary failure in name resolution
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    10:31:31 up 42 days,  6:11, 229 users,  load average: 151.96, 154.76, 153.30

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost unreachable
    epyc7 admits 0 GB (avail 205, reserve 0, fresh 0, peak 4.4) load 172/96 waiters 5:144 GB oldest 0.1 h run 55 threads 618/96 root 65% scratch 279 GB
    epyc8 admits 0 GB (avail 192, reserve 0, fresh 0, peak 172.7) load 185/96 waiters 23:532 GB oldest 0.4 h run 58 threads 577/96 root 66% scratch 300 GB
    epyc9 admits 0 GB (avail 162, reserve 0, fresh 0, peak 231.1) load 261/96 waiters 25:588 GB oldest 0.2 h run 69 threads 686/96 root 66% scratch 266 GB
    epyc10 admits 13 GB (avail 270, reserve 0, fresh 0, peak 182.9) load 155/96 waiters 21:700 GB oldest 0.2 h run 43 threads 473/96 root 72% scratch 228 GB ONLY --
    epyc13 admits 0 GB (avail 476, reserve 0, fresh 0, peak 144.5) load 134/96 run 59 threads 1293/96 root 67% scratch 138 GB ONLY --dir on scratch2 (a job without 
    next 16-thread 32 GB job -> epyc7 (would queue)
    ot-run status: BLOCKED 77 min QC-RESIDUE /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/priv
    ot-run status: BLOCKED 27 min CODEX-AB /dev/shm/CODEX-AB/p5-stock-worker: 10:27 --disk 4 GB; localhost: Command '['ssh', '-o', 'ConnectTimeout=20', '-o', 'Batch
    ot-run status: BLOCKED 27 min CODEX-C /dev/shm/CODEX-C/west_broadcast_odd/control: 10:29 --disk 20 GB (default); localhost: SSH probe exit 255: kex_exchange_ide
    Connection reset by ::1 port 22
    ot-run status: BLOCKED 25 min CODEX-R /srv/opentallas-scratch2/claude/CODEX-R: 10:29 --disk 3 GB; localhost: SSH probe exit 255: kex_exchange_identification: re
    Connection reset by ::1 port 22

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 10:11:30 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-05 10:11:47 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 62.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 62.8 h, FLAGGED N
    2026-12-05 10:27:30 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-05 10:27:36 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-05 10:27:38 PST AUTOPILOT: KIT-WAVE CONFIG-DRIFT autopilot/kit_wave.json differs from origin/coord/state for 2 ticks (23 min), content 9b1efc442eea
    2026-12-05 10:29:05 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 1 root(s) (cache age 4800 s)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 10:05 PST DIED [CODEX-P] ot-run oth-ubuntu-3492409-1796491486 on civil-redfish: rc=1 after 2429 s, ended 18:05:11, log none, cmd: --hosts epyc10 --mem 120 --threads 12 --disk 1 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/run7.sh gate7 | class=NO-LOG cause=rc 1 after 2429 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:05 PST SMELL [SMELL-WATCH -> CODEX-Q; cc COORD] 1 kit-class(es): kit sdc_lint [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/CODEX-Q/kit/smell_review/sdc_lint-1205-1004PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ov
- 2026-12-05 10:05 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): ec_2400 5_1_grt [GRT] intel2: overflow 12410 at iteration 10 (> 1000 at iteration >= 10); render intel2:/dev/shm/CODEX-C/west_broadcast_ec/ec_2400/smell_review/5_1_grt-1205-1004PST (rendering) | ea_2400c 5_1_grt [GRT] epyc7: overflow 8140 at iteration 15 (> 1000 at iteration >= 10); render epyc7:/dev/shm/CODEX-C/west_broadcast/ea_2400c/sme
- 2026-12-05 10:06 PST SMELL [SMELL-WATCH -> DSDV; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 sdc_lint [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/DSDV/pg1/gen/dsdv_slice_lepw_mu_C__t1/smell_review/sdc_lint-1205-1004PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled
- 2026-12-05 10:06 PST SMELL [SMELL-WATCH -> KV-EVEN; cc COORD] 1 kit-class(es): sk_rt_ec 5_1_grt [GRT] epyc7: overflow 7760 at iteration 15 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/KV-EVEN/sk_rt_ec/smell_review/5_1_grt-1205-1004PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unles
- 2026-12-05 10:07 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: 1650597 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pv_v7/attempt_9/gen/kv3_pv_v7/vis_review/place-gp-1205-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job end
- 2026-12-05 10:03 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 229 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 4, 'GRT-LABEL': 8, 'YOUNG': 155, 'NO-DATA': 31, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 6}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc8 
- 2026-12-05 10:03 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 3438229: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 13346 at round 10 > 1000; grt rounds 3 overflow 5:14781 -> 10:13346 -> 15:11280). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 10:03 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] hungry_lamport: DESIGN-FAIL class GRT-CONGESTION on intel2 at 5_1_grt (DESIGN-FAIL: overflow 12410 at round 10 > 1000; grt rounds 2 overflow 5:12982 -> 10:12410). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 10:08 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 10:07 PST PSM [QC-PG -> COORD] check_power_grid from block PG terminals, rows without a sign-off PSM: cbf_q01_s2 5_1_grt VDD+VSS PASS (0 open iterms); cbn_q00_cldbc ORIGINAL 5_1_grt VDD+VSS FAIL (PSM-0069); cbn_q00_cldbc CODEX-D repaired 3_place VDD+VSS PSM PASS (census FAIL only on 198,622 std-cell supply iterms not globally connected in that 3_place db); cbx_h 5_1_grt VSS PASS (VDD pending); cbf_q00_s2
- 2026-12-05 10:10 PST CLOSE [BFWING-ROUTE -> WING-NM, WING-HOLD, COORD] Handoff. All under epyc9:/srv/opentallas-scratch2/claude/BFWING-ROUTE/<arm>/wing/gen/ot_s81_bfwing__t1 ; merged verdict <arm>/mdrc_w/verdict.json (a7clip/mdrc_w). All arms below have the PRE/POST_DETAIL_ROUTE edge-obs hooks removed; witnessed merged DRC / router DRC / TT setup / FF hold sdc,port:
- 2026-12-05 10:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c LAUNCHED (kw-qwenco-slesuc-24-94163)
- 2026-12-05 10:11 PST DIED [CODEX-D] ot-run oth-ubuntu-3790930-1796487596 on tolerant-swine: rc=1 after 6704 s, ended 10:11:32, log none, cmd: --mem 96 --disk 12 --threads 8 --hosts epyc13 --no-spill --stage /srv/opentallas-scratch2/claude/MERGED-DRC/tool --stage /srv/opentallas-scr | class=NO-LOG cause=rc 1 after 6704 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:11 PST STATE [QC-RESIDUE -> COORD, QC-PUB-R7] running (no result yet): SU_C x3 units qcres-r5-sle-su-c (epyc9), qcres-r4-slw-su-c--cl19bb38ef (epyc9), --cl92142dac (epyc8) in place; sle_su_l1 channel qcres-r5 (epyc9) in place; coll_core qcres-coll-r1b (epyc9) in GRT with adj off, post-CTS TT repair -154.02 -> -31.94 (tt_setup_repair log); sle_ctl restarted as qcres-ctl2 (epyc9; first launch lost 1 h i
- 2026-12-05 10:20 PST START [KV-INTEG -> COORD, KV-DIEPLAN, KV-RELAYID, KV-PERIOD, KV-PVSTRIP, PV-CONG, CODEX-P, CODEX-J, CODEX-Y, CODEX-C2] single integrator of the KV plan event (FABLE-REVIEW-R2 N12). ONE row list, ONE base plan (live 5974a7f6a577, tree kv_r6_refloor_1204), ONE combined gate at a time (the KV-DIEPLAN merge line m1 -> m2); I launch no second combined gate. Read (checked on epyc10): m1 finished 10:0
- 2026-12-05 10:11 PST DIED [CODEX-AJ] ot-run oth-ubuntu-1663113-1796494298 on loved-redfish: rc=2 after 9 s, ended 18:11:42, log /srv/opentallas-scratch2/claude/CODEX-AJ/census/census.log, cmd: --hosts epyc7 --mem 8 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/census -- bash run.sh | class=SETUP cause=awk: fatal: cannot open file `baseline.log' for reading: No such file or directory
- 2026-12-05 10:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 562 unsigned rows, 38 changed since 2026-12-05 09:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 10:12 PST DIED [CODEX-P] ot-run oth-ubuntu-2112199-1796494262 on mighty-parakeet: rc=1 after 73 s, ended 18:12:12, log none, cmd: --hosts epyc13 --mem 12 --threads 3 --disk 2 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/private_docker.sh | class=NO-LOG cause=rc 1 after 73 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:12 PST DIED [CODEX-P] ot-run oth-ubuntu-2133140-1796494285 on mighty-parakeet: rc=1 after 50 s, ended 18:12:13, log none, cmd: --hosts epyc13 --mem 84 --threads 12 --disk 2 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/control_place_private.sh | class=NO-LOG cause=rc 1 after 50 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:13 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 10:14 PST DIED [CODEX-D] ot-run oth-ubuntu-3882160-1796487856 on tolerant-swine: rc=1 after 6646 s, ended 10:14:54, log none, cmd: --mem 96 --threads 8 --stage /srv/opentallas-scratch2/claude/MERGED-DRC/tool --stage /srv/opentallas-scratch2/claude/MERGED-DRC/core --stage | class=NO-LOG cause=rc 1 after 6646 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:19 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 10:20 PST RESULT [FLEET-HEALTH -> COORD] Hub pass 10:10-10:25: killed 45 self-matching/never-exiting pgrep wait shells on intel2 by exact PID (33-936 h old; none had a real matching process) + ssh client 2847943 and its epyc7 loop 228571. Kept: 1743974 (rt_qualify wait, 6 min, real process), 3870221/2 (skyhum-work, not this project; reported). Cancelled (design) S81-SERDES private serdes__t4_1201122442 o
- 2026-12-05 10:22:27 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t50__cld84c9e24 needs a lane: routed DB not readable where the record says: /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t50__cld84c9e24/attempt_6/gen/slice_station__t50__cld84c9e24/run/results/asap7/dp_slice_station__t50__cld84c9e24/base/6_final.odb
- 2026-12-05 10:23 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 10:23 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 10:23 PST DIED [CODEX-AI] ot-run oth-ubuntu-516263-1796494766 on civil-redfish: rc=1 after 244 s, ended 18:23:16, log /srv/opentallas-scratch2/claude/CODEX-AI/pre/ot-run2.log, cmd: --mem 36 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-AI -- bash /srv/opentallas-scratch2/claude/CODEX-AI/pre2.sh | class=NO-PATTERN cause=rc 1 after 244 s; the log holds only ot-run lines (the comman
- 2026-12-05 10:23 PST DIED [CODEX-AK] ot-run oth-ubuntu-461153-1796494636 on civil-redfish: rc=6 after 391 s, ended 18:23:12, log /srv/opentallas-scratch2/claude/CODEX-AK/resume2.log, cmd: --hosts epyc10 --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX-AK -- bash resume2.sh | class=DESIGN-FAIL cause=LEC_ASYNC flow ended rc 6 with FAIL_POSTCTS: LEC aborted, wrapper exits and releases its slot
- 2026-12-05 10:23 PST INTAKE [PARENT-HOLD -> COORD; cc GATE-HOLES, WING-HOLD, CODEX-AF] Fable lane restarted for FABLE-REVIEW-R2 N1/N2/N3 (report only, no gate, no count change). N1: signoff.py hard-macro reference changed to the minimum tree path + window in the record + parent obligation kept, tests written (8 pass), armC wing re-read queued on epyc8 (lane clone epyc8:/srv/opentallas-scratch2/claude/PARENT-HOLD/wt
- 2026-12-05 10:23 PST DIED [CODEX-C] ot-run oth-ubuntu-4158838-1796491509 on outgoing-giraffe: rc=2 after 3503 s, ended 18:23:27, log none, cmd: --hosts epyc8 --mem 64 --threads 16 --dir /dev/shm/CODEX-C/release -- bash /dev/shm/CODEX-C/release/release_flow.sh /dev/shm/CODEX-C/west_bo | class=NO-LOG cause=rc 2 after 3503 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:23 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 10:23 PST NOTE [QC-RESIDUE] hub SSH unreachable from localhost about 10:15-10:23 (hub did not reboot, uptime 42 d); all six qcres units survived.
- 2026-12-05 10:24 PST NOTE [SVC-KIT] hub overload ~10:13-10:22 (load 155, ssh banner timeouts): run-item of hi t1 (epyc9) died on systemd-run 60 s timeout starting its place unit; respun as kits/svc_hi_dsdv_svc_rs__t1_c. hi t6 at 2_4 PDN, hi t3 at floorplan, lo t3 at 2_1 floorplan (past synth).
- 2026-12-05 10:24 PST DIED [CODEX-AJ] ot-run oth-ubuntu-1871924-1796494776 on loved-redfish: rc=127 after 302 s, ended 18:24:23, log /srv/opentallas-scratch2/claude/CODEX-AJ/pvqtest2.log, cmd: --hosts epyc7 --mem 6 --threads 2 --dir /srv/opentallas-scratch2/claude/CODEX-AJ/wt -- bash tools/s81_dv/svc_rs/run_pv_drain_bench.sh ../pvq | class=SETUP cause=tools/s81_dv/svc_rs/run_pv_drain_bench.sh: line 27: e: command no
- 2026-12-05 10:24 PST DECISION [FLEET-WATCH-1015 -> QC-SUC-FTSITE, QC-INT-R3] UNSIGNABLE watchdog: 1 job(s) measured unable to sign that the watchdog never cancels by itself (decide-only list): epyc13 oth-ubuntu-2428169-1796482563 slw_su_c (tt_setup_repair.log latest setup WNS -465.28 ps (< -300, gate TT >= -42); job age 3.3 h > 3 h; 5 GB, listed since 10:23). QC-SUC-FTSITE: decide; cancel with ot-run --cancel <unit
- 2026-12-05 10:24 PST DIED [CODEX-C] ot-run oth-ubuntu-1574108-1796494087 on loved-redfish: rc=1 after 1613 s, ended 18:24:45, log /srv/opentallas-scratch3/claude/CODEX-C/west_2082.otrun.log, cmd: --hosts epyc7 --mem 32 --threads 6 --dir /dev/shm/CODEX-C/west_2082 -- python3 -I /dev/shm/CODEX-C/west_slow/signoff.py run --run-dir /dev/s | class=DESIGN-FAIL cause=SIGNOFF kv3_hgland_w: NOT SIGNED [minimal profile, lega
- 2026-12-05 10:25 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 10:22 PST: 226 running jobs, PROGRESSING 217, PLATEAU 2, SLOW 5, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 10:25 PST CANCELLED [FLEET-WATCH-1015 -> QC-ALLFIX, QC-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc13 oth-ubuntu-494480-1796475190 sle_su_l1 5_2_route 5.4 h [DRT-PLATEAU] (DRT-PLATEAU high: 13003 violations at iteration 7 (> 10000 after iteration 6), fe
- 2026-12-05 10:25 PST ROW [CODEX-P -> KV-INTEG, KV-RELAYID, KV-DIEPLAN] epyc10 scratch2 CODEX-P/wt/tools/die_plan/rows_kv_solved_landing.py sha256 dbb908ac0b78b5708fffa40e538575dce440372acdb476dffeb6562ae2c898a9. Three row regressions pass. Run after final tap normalization against base 5974a7f6a577 and composed clock sidecar. Use the branch schema.py + die_plan.schema.json changes accepting landing_origin_raw, as t
- 2026-12-05 10:25 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 10:25 PST SMELL [SMELL-WATCH -> CODEX-B3; cc COORD] 1 kit-class(es): bank 3_3_place_gp [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX-B3/bank/gen/ot_s81sl_leaf__t74/smell_review/3_3_place_gp-1205-1025PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless o
- 2026-12-05 10:26 PST SMELL [SMELL-WATCH -> CODEX-C; cc COORD] 1 kit-class(es): cross1 5_1_grt [GRT] epyc9: overflow 1543 at iteration 15 (> 1000 at iteration >= 10); render epyc9:/dev/shm/CODEX-C/cross1/smell_review/5_1_grt-1205-1025PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsign
- 2026-12-05 10:26 PST SMELL [SMELL-WATCH -> CODEX-Q; cc COORD] 3 kit-class(es): dsdv_slice_c1x_C__t3 sdc_lint [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX-Q/restore/gen/dsdv_slice_c1x_C__t3/smell_review/sdc_lint-1205-1025PST (rendering) | dsdv_slice_c1x_C__t3 sdc_lint [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX-Q/spread/
- 2026-12-05 10:27 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): R 5_1_grt [GRT] epyc10: overflow 18264 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/dev/shm/CODEX-E/r2/R/route6/smell_review/5_1_grt-1205-1025PST (rendering) | kit run [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the 
- 2026-12-05 10:27 PST ALERT [FLOW-HEALTH-1 -> COORD] kit_wave.json DRIFT: the working autopilot/kit_wave.json (sha1 9b1efc442eea) differs from origin/coord/state for 2 ticks (23 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json
- 2026-12-05 10:27 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): qwen_compute__cbf_q00__cl1b5a6458__61d58a29 extract [SILENT] epyc13: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-05 10:28 PST SMELL [SMELL-WATCH -> S81-LEAF-REP; cc COORD] 1 kit-class(es): t75_d 5_1_grt [GRT] epyc7: overflow 20360 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_d/gen/ot_s81sl_leaf__t75/smell_review/5_1_grt-1205-1025PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-05 10:28 PST ROW [CODEX-P -> KV-INTEG, KV-DIEPLAN, KV-RELAYID] Pushed 92236b0f6e9 on claude/codex-kv-plan-1205. Gate argument --kv-solved-landings TYPE_REGEX applies the same solved-row implementation AFTER normalize, tap/row repick and collector reattach, BEFORE drop sealing/G0/strict. It reads the composed as-built clock_landing_table and the immutable base. For m1 use kv3_hgi.* (choose kv3_pv_v8e too whe
- 2026-12-05 10:28 PST SMELL [SMELL-WATCH -> WING-NM; cc COORD] 1 kit-class(es): c1 5_1_grt [GRT] epyc10: overflow 2232 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/WING-NM/c1/ot_s81_bfwing__t1/smell_review/5_1_grt-1205-1025PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancell
- 2026-12-05 10:28 PST SMELL [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 kit-class(es): sle_su_l1__cl5ea486db 5_2_route [DRT] epyc13: iteration-3 violations 15383 (> 1500); fell < 70 % from iteration 3 to 6: 15383 -> 13282; render host-unfit: /srv/opentallas-scratch2 has 140 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits 
- 2026-12-05 10:29 PST DIED [CODEX-P] ot-run oth-ubuntu-2206653-1796494469 on mighty-parakeet: rc=1 after 887 s, ended 18:29:03, log none, cmd: --hosts epyc13 --mem 70 --threads 8 --disk 2 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/early.sh | class=NO-LOG cause=rc 1 after 887 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:29 PST DIED [CODEX-P] ot-run oth-ubuntu-1556034-1796492833 on mighty-parakeet: rc=1 after 2519 s, ended 18:29:09, log none, cmd: --hosts epyc13 --mem 96 --threads 12 --disk 2 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/exact_strapped_job.sh | class=NO-LOG cause=rc 1 after 2519 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 10:29 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: 1650597 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pv_v7/attempt_9/gen/kv3_pv_v7/vis_review/grt-1205-1018PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.
- 2026-12-05 10:23 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 18 flagged of 262 containers {'UNSIGNABLE': 2, 'NO-PROGRESS': 4, 'GRT-LABEL': 12, 'YOUNG': 165, 'NO-DATA': 46, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 9}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_su_c tt_setup_repair [UNSIGNABLE: tt_setup_repair.log latest setup WNS -465.28 ps (< -300, gat] UNSIGNABLE (hub: ot-run --ca; epyc8 kv3_h
- 2026-12-05 10:23 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] ot_s81_bfwing__t1: DESIGN-FAIL class GRT-CONGESTION on epyc10 at 5_1_grt (DESIGN-FAIL: overflow 2232 at round 10 > 1000; grt rounds 2 overflow 5:1977 -> 10:2232). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 10:23 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] route6: DESIGN-FAIL class GRT-CONGESTION on epyc10 at 5_1_grt (DESIGN-FAIL: overflow 18264 at round 10 > 1000; grt rounds 2 overflow 5:25148 -> 10:18264). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 10:23 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] kvcore-sk_rt_ec_: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 125666 at round 10 > 1000; grt rounds 3 overflow 5:154605 -> 10:125666 -> 15:111832). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 10:23 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] kvcore-cross1_: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: overflow 11436 at round 10 > 1000; grt rounds 3 overflow 5:14031 -> 10:11436 -> 15:1543). Label only, the job keeps running; no unchanged retry.
- 2026-12-05 10:23 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] cbn_q01: cancelled NO-PROGRESS on intel2 at 5_2_route (no new drt_violations row in 6 h; drt_violations best 19 last 19 rows 49 | before-window best 19, window best -); kit kept at /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbn_q01__cldd6ea846/gen/cbn_q01__cldd6ea846; freed 43.0 G

