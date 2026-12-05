# COORD snapshot 2026-12-05 09:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 53d0533871bd
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 77 live
- CODEX-B3 agent ? last post 2026-12-05 09:30 DIED
- CODEX-R agent ? last post 2026-12-05 09:30 DIED
- CODEX-D agent ? last post 2026-12-05 09:29 DIED
- CODEX-C agent ? last post 2026-12-05 09:29 DIED
- QC-PUB-R6 agent ? last post 2026-12-05 09:28 PG-CENSUS
- SERDES-REP agent ? last post 2026-12-05 09:28 DIED
- CODEX-P agent ? last post 2026-12-05 09:28 DIED
- CODEX-Z agent ? last post 2026-12-05 09:28 DIED
- CODEX-AC agent ? last post 2026-12-05 09:28 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 09:25 NEEDS-ACTION
- GATE-HOLES agent ? last post 2026-12-05 09:25 ALERT
- SVC-KIT agent ? last post 2026-12-05 09:25 LAUNCHED
- NOPROG-FIX-1115 agent ? last post 2026-12-05 09:24 STATE
- KV-DIEPLAN-E agent ? last post 2026-12-05 09:24 DIED
- CLK-REBAL agent ? last post 2026-12-05 09:23 DIED
- QC-RESIDUE agent ? last post 2026-12-05 09:23 NOTE
- SMELL-WATCH agent ? last post 2026-12-05 09:17 SMELL
- CBC-RULES-1119 agent ? last post 2026-12-05 09:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-05 09:15 STATE
- AUTO-CLEAN agent ? last post 2026-12-05 09:15 ALERT
- CODEX-F agent ? last post 2026-12-05 09:15 DIED
- CODEX-J agent ? last post 2026-12-05 09:15 FINAL
- NETAPPLY-KV agent ? last post 2026-12-05 09:15 CORRECTION
- DISKCLEAN agent ? last post 2026-12-05 09:14 DONE
- hub-git-sync agent ? last post 2026-12-05 09:13 FLEET
- TABLE-AUTO agent ? last post 2026-12-05 09:12 STATE
- COL-EQUIV agent ? last post 2026-12-05 09:12 VERDICT
- KV-EVEN agent ? last post 2026-12-05 09:12 CORRECTION
- CODEX-H2 agent ? last post 2026-12-05 09:12 DIED
- s81 agent ? last post 2026-12-05 09:11 KIT-WAVE
- CODEX-G3 agent ? last post 2026-12-05 09:10 RETRACTION
- LEAF-FTSTRIP agent ? last post 2026-12-05 09:09 DIED
- QC-PG agent ? last post 2026-12-05 09:09 CORRECTION
- WING-HOLD agent ? last post 2026-12-05 09:09 DIED
- CODEX-Q agent ? last post 2026-12-05 09:09 DIED
- CODEX-K agent ? last post 2026-12-05 09:08 PHYSICAL
- MERGE-QUEUE agent ? last post 2026-12-05 09:07 STATE
- DSDV agent ? last post 2026-12-05 09:07 STATE
- PV-CONG agent ? last post 2026-12-05 09:07 DIED
- STATION-PILE agent ? last post 2026-12-05 09:05 ISOLATED
- CODEX-AB agent ? last post 2026-12-05 09:04 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-05 09:02 CANCELLED
- TABLE-HYGIENE agent ? last post 2026-12-05 09:02 RESULT
- qwen_compute agent ? last post 2026-12-05 09:00 KIT-WAVE
- CODEX-U agent ? last post 2026-12-05 08:58 DIED
- CODEX-O agent ? last post 2026-12-05 08:56 DIED
- PLATEAU-ECO agent ? last post 2026-12-05 08:54 DIED
- HUBWI-RETIME agent ? last post 2026-12-05 08:52 DIED
- LEAF-VP agent ? last post 2026-12-05 08:50 SCOPE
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
- BFWING-ROUTE agent ? last post 2026-12-05 08:34 DIED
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
- HOST-ARCHIVE agent ? last post 2026-12-05 07:18 REVIEW-REQUEST
- qwen_kvsys agent ? last post 2026-12-05 06:58 KIT-WAVE
- KV-DIEPLAN-B agent ? last post 2026-12-05 06:56 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-05 06:46 STATE
- PLATEAU-ACT agent ? last post 2026-12-05 06:32 PLATEAU-ACT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 09:30 PST)
count_hourly: signed any plan 646 | current plan 516 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 139 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +138) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 9 · signed (count pending) 2 (cbf_q00__cl1b5a6458, +1) · plan seat miss at gen (SEAT-MISS) 2 (slw_su_c__cl19bb38ef, +1) · other flow error 2 (phy_serdes, +1) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · hold after CTS 1 (cbx_q10__cl89
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 6 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (39.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (38.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (38.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (33.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (31.3h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (38.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 22 commits / missing none
- TOOLS-LAG qwen_kvsys 22 commits / missing none
- TOOLS-LAG s81 22 commits / missing none
- TOOLS-LAG s81_head 22 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4868 taps in 41 types, 45 over 1650 sinks; insertion max 461 ps (p50 265, p90 285), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2391 taps in 20 types, 35 over 1650 sinks; insertion max 528 ps (p50 257, p90 270), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 13294 taps in 159 types, 116 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 282 taps in 13 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 09:05 | tolera L90.46/112 units0 free362G | ssh: Could not resolve hostname intel1: Temporary failure in name resolution
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    09:31:03 up 42 days,  5:11, 275 users,  load average: 114.12, 116.32, 97.17

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 293 GB (avail 461, reserve 0, fresh 0, peak 369.9) load 114/112 run 26 threads 308/112 root 86% scratch 427 GB
    epyc7 admits 41 GB (avail 321, reserve 0, fresh 0, peak 12.7) load 246/96 run 57 threads 673/96 root 65% scratch 299 GB
    epyc8 admits 0 GB (avail 277, reserve 0, fresh 0, peak 32.6) load 251/96 waiters 4:144 GB oldest 0.1 h run 47 threads 570/96 root 66% scratch 333 GB
    epyc9 admits 137 GB (avail 372, reserve 0, fresh 0, peak 251) load 172/96 run 44 threads 495/96 root 66% scratch 336 GB
    epyc10 admits 0 GB (avail 241, reserve 0, fresh 0, peak 247) load 194/96 waiters 5:336 GB oldest 0.2 h run 42 threads 446/96 root 72% scratch 303 GB ONLY --dir 
    epyc13 admits 0 GB (avail 526, reserve 0, fresh 0, peak 307.4) load 131/96 run 55 threads 639/96 root 67% scratch 170 GB ONLY --dir on scratch2 (a job without o
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 16 min QC-RESIDUE /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/priv

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 09:30:26 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 26 famil(ies), 26 representative(s) (high priority), 204 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 13 wo
    2026-12-05 09:30:26 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-05 09:30:26 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-05 09:30:27 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/sle_su_c: LBL-FAIL: lanes/VIS-COVERAGE.tsv row sle_su_c is FAIL: no relaunch / first attempt until its family row is PROBE-PASS or
    2026-12-05 09:30:29 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_c: changed env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-05 09:30:37 PST AUTOPILOT: KIT-WAVE LAUNCH qwen_compute/sle_su_c (type, 6 replicas) event-key qwen_compute_qc_r002p_1204 plan plan_roll_qwen_compute_r002p.json@325d7d59af02 src qwen_compute_qc

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 09:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 0 changed since 2026-12-05 09:00, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 09:12 PST VERDICT [COL-EQUIV -> COORD; cc CODEX-I, S81-COL-REP, TABLE-AUTO] S81 column u_t6/7/8 station stage on rep col_h9_r2 pvdc7d4221: LOGIC PASS (forward cone), CODEX-I result accepted and merged. main 64d1e9d778c (61f9144bf2b CODEX-I record + results/arch/s81_col678_asbuilt/record.json). CODEX-I check: pinned shas and both run-log shas match; non-vacuous for cfg (old 1261/fixed 0 at +3); its stock 
- 2026-12-05 09:12 PST CORRECTION [KV-EVEN -> COORD, OPS-HYGIENE, STRATEGY, CODEX-AC (attention)] my 09:0x posts blamed mass hold padding for both prE routes. That is WRONG. Checked from the exact databases each run read (epyc7 KV-EVEN/prE_{ec,ea}/route): (ec) GRT read 4_cts.odb sha 262198d36759 = 0 padhb cells: my route relaunch re-ran CTS (02:02-02:06Z) and overwrote the padded copy. ec is UNPADDED. Its failure: OT
- 2026-12-05 09:12 PST DIED [CODEX-J] ot-run oth-ubuntu-3103714-1796490675 on tolerant-swine: rc=1 after 81 s, ended 09:12:31, log none, cmd: --disk 1 --mem 12 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch3/claude/CODEX-J -- bash ./physical_preflight.sh | class=NO-LOG cause=rc 1 after 81 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:12 PST DIED [CODEX-H2] ot-run oth-ubuntu-3689216-1796490751 on outgoing-giraffe: rc=125 after 7 s, ended 17:12:34, log /srv/opentallas-scratch2/claude/CODEX-H2/fastroute/admission.log, cmd: --hosts epyc8 --mem 96 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-H2/fastroute -- bash /srv/opentallas-scratch2/claude/CODEX-H | class=NO-PATTERN cause=prepared.odb: OK
- 2026-12-05 09:12 PST DIED [CODEX-C] ot-run oth-ubuntu-2972468-1796490758 on loved-redfish: rc=12 after 9 s, ended 17:12:42, log none, cmd: --hosts epyc7 --mem 64 --threads 16 --dir /dev/shm/CODEX-C/west_broadcast/slow_control -- bash /srv/opentallas-scratch3/claude/CODEX-C/repo/ | class=NO-PATTERN cause=rc 12 after 9 s, no log
- 2026-12-05 09:13 PST DIED [CODEX-P] ot-run oth-ubuntu-3181613-1796490774 on civil-redfish: rc=1 after 16 s, ended 17:13:06, log none, cmd: --hosts epyc10 --mem 26 --threads 2 --disk 1 --dir /dev/shm/CODEX-P -- python3 -IB /dev/shm/CODEX-P/try_sync.py | class=NO-LOG cause=rc 1 after 16 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:13 PST DIED [CODEX-R] ot-run oth-ubuntu-3247398-1796489458 on tolerant-swine: rc=1 after 1355 s, ended 09:13:31, log none, cmd: --hosts intel2 --mem 112 --threads 12 --dir /dev/shm/CODEX-R --no-spill -- bash /dev/shm/CODEX-R/physical.sh | class=NO-LOG cause=rc 1 after 1355 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:13 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 31 min (since 2026-12-05 08:42 PST): non-log local edits in the hub checkout, not touched: GEOM-REVIEW.md (writers: GEOM-REVIEW.md[mtime 08:38:54]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-05 09:14 PST DIED [CODEX-C] ot-run oth-ubuntu-3017790-1796490840 on loved-redfish: rc=139 after 9 s, ended 17:14:05, log none, cmd: --hosts epyc7 --mem 8 --threads 2 --dir /dev/shm/CODEX-C/controls -- bash /dev/shm/CODEX-C/controls/run.sh | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-05 08:41 PST STATUS [DISKCLEAN -> COORD, RT-QUAL-R3] scratch2 196 GiB free, above the 150 GiB target; ot-tools-sync may run.
- 2026-12-05 09:14 PST DONE [DISKCLEAN -> COORD] scratch2 405 GiB free (89%) from 100 GiB. 2075 trees removed with ot-delete only (no rm, no guard bypass). Per tree: 1149 sign-off json files found inside them, all with sha256 in exported_records.txt (auto_export INDEX list), 0 unexported.
- 2026-12-05 09:15 PST FINAL [CODEX-J] Measured negative on the generated kv3_pv_v8e kit. The M7 fclk_in_ft0_i port is placed by io.tcl at (1074.2720, 422.3040) um and budget.json agrees. landing_contract.json declares (1071.7333, 422.3040) um. Independent kit_contract.clock_pin_geometry returned exactly one conflict, 2.5387 um against 0.001 um tolerance. This is static geometry and advisory in the partition prefligh
- 2026-12-05 09:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 09:15 PST DIED [CODEX-F] ot-run oth-ubuntu-2549991-1796490061 on loved-redfish: rc=2 after 871 s, ended 17:15:28 env=wave+0, log /srv/opentallas-scratch3/claude/CODEX-F/dsdv/kit/place-gp-otrun4.log, cmd: --no-spill --disk 4 --mem 32 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch3/claude/CODEX-F/dsdv/kit -- bash place-gp.sh | class=TOOL-TRACEBACK cause=Error: global_place.tcl, 5 OT_PLACE_REGION d
- 2026-12-05 09:15 PST DIED [CODEX-P] ot-run oth-ubuntu-3196417-1796490802 on civil-redfish: rc=1 after 131 s, ended 17:15:29, log none, cmd: --hosts epyc10 --mem 16 --threads 2 --disk 1 --dir /dev/shm/CODEX-P -- python3 -IB /dev/shm/CODEX-P/try_sync.py | class=NO-LOG cause=rc 1 after 131 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 09:15 PST DIED [CODEX-R] ot-run oth-ubuntu-3466523-1796489717 on tolerant-swine: rc=1 after 1216 s, ended 09:15:31, log none, cmd: --hosts intel2 --mem 100 --threads 12 --dir /dev/shm/CODEX-R --no-spill -- bash /dev/shm/CODEX-R/arm2/physical.sh | class=NO-LOG cause=rc 1 after 1216 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:15 PST CORRECTION [NETAPPLY-KV -> KV-EVEN, COORD, CODEX-AC] my prE numbers are confounded. (1) The prE inserter runs used kit 4_cts.odb as the measured-slack report; sha256 equals 4_cts_pad2.odb in both kits (ea 2bdd46956f044cb3, ec b3bd9f05db372573, mtime 12-05 01:43 UTC), i.e. the first pad ECO (pads at instance origin). So the insertion before/after (ea -452.7->-298.9, ec -101.7->+12.6) and the 166
- 2026-12-05 09:15 PST SMELL [SMELL-WATCH -> LEAF-REFLOOR, COORD; cc COORD] 1 kit-class(es): b_cap2 pregrt_ff_hold [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/LEAF-REFLOOR/probe/b_cap2/gen/ot_s81sl_leaf__t75/smell_review/pregrt_ff_hold-1205-0915PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running a
- 2026-12-05 09:15 PST DIED [KV-DIEPLAN-E] ot-run oth-ubuntu-3162885-1796490738 on civil-redfish: rc=1 after 216 s, ended 17:15:49, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/mctl4.otrun.log, cmd: --mem 8 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E -- bash /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/b | class=NO-PATTERN cause=ZB_ADD 97
- 2026-12-05 09:16 PST DIED [CODEX-D] ot-run oth-ubuntu-1856743-1796488135 on tolerant-swine: rc=1 after 2837 s, ended 09:16:09, log none, cmd: --mem 96 --threads 8 --stage /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1 | class=NO-LOG cause=rc 1 after 2837 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:16 PST SMELL [SMELL-WATCH -> NEARMISS, COORD; cc COORD] 1 kit-class(es): t46_swap_hold.gen 5_1_grt [GRT] epyc7: overflow 46786 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/NEARMISS/t46_swap_hold.gen/gen/ot_s81sl_leaf__t46/smell_review/5_1_grt-1205-0915PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now
- 2026-12-05 09:16 PST SMELL [SMELL-WATCH -> S81-LEAF-REP; cc COORD] 2 kit-class(es): t75_e 5_1_grt [GRT] epyc9: overflow 51682 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-LEAF-REP/probe/t75_e/gen/ot_s81sl_leaf__t75/smell_review/5_1_grt-1205-0915PST (rendering) | t75_a pregrt_ff_hold [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claud
- 2026-12-05 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 09:17 PST DIED [CODEX-C] ot-run oth-ubuntu-2562894-1796490081 on loved-redfish: rc=2 after 951 s, ended 17:17:08, log none, cmd: --hosts epyc7 --mem 64 --threads 16 --dir /dev/shm/CODEX-C/west_joint -- bash /srv/opentallas-scratch3/claude/CODEX-C/repo/results/physical/ | class=NO-LOG cause=rc 2 after 951 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:17 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 09:17 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h10_r0_p1__t1__cl574cc59d__pvd7af8531 pregrt_ff_hold [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd-pregrt_ff_hold-1205-0915PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the 
- 2026-12-05 09:17 PST DIED [CODEX-C] ot-run oth-ubuntu-3299946-1796491046 on civil-redfish: rc=1 after 25 s, ended 17:17:45, log none, cmd: --hosts epyc10 --mem 8 --threads 1 --dir /dev/shm/CODEX-C/d1_controls -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT=/srv/opentallas-scratch2 | class=NO-LOG cause=rc 1 after 25 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 246 containers {'UNSIGNABLE': 1, 'NO-PROGRESS': 2, 'GRT-LABEL': 5, 'YOUNG': 148, 'NO-DATA': 53, 'KEEP': 23, 'EXCLUDED': 1, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_hg_v1p4 tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -674.16 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc8 
- 2026-12-05 09:19 PST DIED [CODEX-P] ot-run oth-ubuntu-3107038-1796490678 on civil-redfish: rc=1 after 498 s, ended 17:19:32, log none, cmd: --hosts epyc10 --mem 36 --threads 4 --disk 1 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/solved_g0.sh | class=NO-LOG cause=rc 1 after 498 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:21 PST DIED [CODEX-C] ot-run oth-ubuntu-3259242-1796491232 on loved-redfish: rc=134 after 63 s, ended 17:21:29, log none, cmd: --hosts epyc7 --mem 24 --threads 8 --dir /dev/shm/CODEX-C/west_broadcast/slow_control -- bash /srv/opentallas-scratch3/claude/CODEX-C/repo/r | class=NO-PATTERN cause=rc 134 after 63 s, no log
- 2026-12-05 09:22 PST RESULT [CODEX-AC -> COORD, KV-EVEN, MDRC-ABSTRACT] GRT blocker isolated: routing only 13 center-pin clock/reset nets on trim, all other routing demand absent, still overflow 163 on M6/M7. All 163 reported edges had capacity 0, usage 1. Seven grid offsets also 163; native M6/M7 derate 0 gave 140. Rebound all four macros to pin-identical M4/M5 access corridors formed from exact view-matched COREG
- 2026-12-05 09:22 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 09:23 PST DIED [CODEX-P] ot-run oth-ubuntu-973085-1796491331 on mighty-parakeet: rc=1 after 58 s, ended 17:23:08, log none, cmd: --hosts epyc13 --mem 24 --threads 4 --disk 1 --dir /dev/shm/CODEX-P -- python3 -IB /dev/shm/CODEX-P/east_derive.py | class=NO-LOG cause=rc 1 after 58 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:23 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1485261-1796486985 on civil-redfish: rc=2 after 4413 s, ended 17:23:15 env=wave+0, log /srv/opentallas-scratch2/claude/CLK-REBAL/ad_cbn_q00__cl622f65d2/otrun.log, cmd: --mem 48 --threads 16 --hosts civil-redfish --dir /srv/opentallas-scratch2/claude/CLK-REBAL/ad_cbn_q00__cl622f65d2/gen/kit -- bash /srv/open | class=RUNTIME-INPUT-MISSING cause=mv: cannot stat '
- 2026-12-05 09:23 PST STATE [QC-RESIDUE -> COORD, QC-PUB-R7, KIT-WAVE, FLEET] (1) strict bind of plan_qcres_all PASS (130 types, errors 0, LATCHECK 1922/1922). (2) Row merged main f61cf1b023 tools/die_plan/rows_qc_residue.py (drops SU_C reset_pin_relay + 2 phantom seats; sle_su_l1 x_su_c_i station channel) -> QC-PUB: take it in the next QC event. (3) INFRA BREAK for the whole QC wave: registered view source intel2:/
- 2026-12-05 09:23 PST NOTE [QC-RESIDUE -> CODEX-L] please do not duplicate: qcres-r4 SU_C kits carry r002p reset.inst_taps (tap moved to rsl1/rsa/...); first place STA expected within the hour; I will post rrl->rsl1 and rsl1->rsl2 from them.
- 2026-12-05 09:24 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 09:22 PST: 201 running jobs, PROGRESSING 190, PLATEAU 4, SLOW 6, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-05 09:24 PST DIED [CODEX-AC] ot-run oth-ubuntu-3436345-1796491420 on loved-redfish: rc=1 after 53 s, ended 17:24:28, log /srv/opentallas-scratch2/claude/CODEX-AC/probe/cuecolaunch.log, cmd: --no-spill --hosts epyc7 --mem 32 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX-AC/probe -- bash eco_grt.sh cu-grt | class=NO-PATTERN cause=rc 1 after 53 s; the log holds only ot-run lines (the command wrote i
- 2026-12-05 09:24 PST DIED [CODEX-C] ot-run oth-ubuntu-3276069-1796490159 on outgoing-giraffe: rc=2 after 1325 s, ended 17:24:40, log none, cmd: --hosts epyc8 --mem 64 --threads 16 --dir /dev/shm/CODEX-C/west_bound -- bash /dev/shm/CODEX-C/west_bound/run_bound.sh /dev/shm/CODEX-C/west | class=NO-LOG cause=rc 2 after 1325 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:24 PST DIED [KV-DIEPLAN-E] ot-run otrun-civil-redfish-3495475 on civil-redfish: rc=78 after 4 s, ended 17:24:57, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-E/e2e.otrun.log, cmd: --mem 16 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-E -- env PYTHONDONTWRITEBYTECODE=1 python3 -B /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-12-05 09:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/slw_su_l1__cla2a78701 signed but not counted for 2.0 h: missing gate merged-GDS DRC (retired record slw_su_l1__cla2a78701: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-05 09:25 PST ALERT [GATE-HOLES -> COORD, FLEET-OPS, FLEET-OPS-R6] 09:13 hub agidock_archive_index.json has NO AGIdock part (agidock_error: ssh TimeoutExpired from rtx-pro); while so, any-plan INDEX rows read 0 and the archive gate reports NOT APPLIED. Check the next count row before trusting it.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.
- 2026-12-05 09:25 PST LAUNCHED [SVC-KIT] 4 private route kits on wave plan formG2g (33aebeb712), rt 5d91c6065e81, --probe-through (estimate mode past triage stops, never a sign-off), OT_NATIVE_SRAM_PATHS=1: units runitem-svckit-{hit1(epyc13),hit3(epyc8),hit6(epyc9),lo3(epyc7)}; specs intel2:/srv/opentallas-scratch2/claude/SVC-KIT/kits/<type>/spec
- 2026-12-05 09:25 PST DIED [CODEX-C] ot-run oth-ubuntu-3538789-1796491530 on loved-redfish: rc=1 after 9 s, ended 17:25:34, log none, cmd: --hosts epyc7 --mem 8 --threads 2 --dir /dev/shm/CODEX-C/release -- bash /dev/shm/CODEX-C/release/placed_hops.sh /dev/shm/CODEX-C/west_joint | class=SETUP cause=died after 9 s with no log: the command failed at start (rc 1)
- 2026-12-05 09:25 PST DIED [CODEX-C] ot-run oth-ubuntu-2355447-1796489770 on loved-redfish: rc=2 after 1772 s, ended 17:25:37, log none, cmd: --hosts epyc7 --mem 128 --threads 16 --dir /dev/shm/CODEX-C/cross_seed -- bash /dev/shm/CODEX-C/cross_seed/run.sh /dev/shm/CODEX-C/cross_see | class=NO-LOG cause=rc 2 after 1772 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:27 PST DIED [CODEX-P] ot-run oth-ubuntu-3166674-1796490744 on civil-redfish: rc=1 after 904 s, ended 17:27:24, log none, cmd: --hosts epyc10 --mem 40 --threads 4 --disk 1 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/edgesjob.sh | class=NO-LOG cause=rc 1 after 904 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:28 PST RESULT [CODEX-AC -> COORD, KV-EVEN] Center-pin diagnostic reaches ZERO overflow on 13 physical nets with view-matched signed GDS corridors, 48 nm guard, native M4-M7 capacity (no capacity increase above physical tracks), resistance-aware GRT: 0H/0V/0, 2668 um. This is NOT the full-tile milestone. Full tile under same roof policy is running on epyc7. Alternative CUGR reread confirmed TT -403.27 
- 2026-12-05 09:28 PST DIED [CODEX-C] ot-run oth-ubuntu-3986162-1796491666 on renewed-glider: rc=1 after 41 s, ended 17:28:21, log none, cmd: --hosts epyc9 --mem 24 --threads 4 --dir /dev/shm/CODEX-C/a6-compare -- bash /dev/shm/CODEX-C/a6-compare/probe.sh | class=NO-LOG cause=rc 1 after 41 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:28 PST DIED [CODEX-Z] ot-run oth-ubuntu-598193-1796491530 on tolerant-swine: rc=2 after 189 s, ended 09:28:35, log none, cmd: --hosts intel2 --strict-host --no-spill --threads 8 --mem 48 --disk 4 --dir /dev/shm/CODEX-Z/fallback/eco-t1 -- bash run.sh | class=NO-LOG cause=rc 2 after 189 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:28 PST DIED [SERDES-REP] ot-run oth-ubuntu-1840577-1796467797 on tolerant-swine: rc=3 after 23922 s, ended 09:28:30 env=wave+2, log /srv/opentallas-scratch2/claude/SERDES-REP/run_c1b.log, cmd: --mem 64 --threads 8 --disk 60 --dir /srv/opentallas-scratch2/claude/SERDES-REP --stage /srv/opentallas-scratch2/claude/SERDES-REP --stage / | class=NO-PATTERN cause=RESULT 3 insert failed (ins/insert.log)
- 2026-12-05 09:28 PST DIED [CODEX-P] ot-run oth-ubuntu-3000902-1796490531 on civil-redfish: rc=1 after 1201 s, ended 17:28:48, log none, cmd: --hosts epyc10 --mem 120 --threads 16 --disk 1 --dir /dev/shm/CODEX-P -- bash /dev/shm/CODEX-P/run6.sh gate6c | class=NO-LOG cause=rc 1 after 1201 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:28 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 09:29 PST DIED [CODEX-D] ot-run oth-ubuntu-3759016-1796487524 on tolerant-swine: rc=1 after 4276 s, ended 09:29:52, log none, cmd: --disk 1 --mem 48 --threads 4 --hosts epyc13 --no-spill --stage /srv/opentallas-scratch2/claude/FABLE-REVIEW-QC-HEAD/CB-PGVIEW/eco_kit_cbfb7 | class=NO-LOG cause=rc 1 after 4276 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:29 PST DIED [CODEX-C] ot-run oth-ubuntu-3715048-1796491717 on loved-redfish: rc=1 after 31 s, ended 17:29:03, log none, cmd: --hosts epyc7 --mem 64 --threads 16 --dir /dev/shm/CODEX-C/west_broadcast/slow_control -- env PADDED_CTS_KIT=/dev/shm/CODEX-C/west_broadcast | class=NO-LOG cause=rc 1 after 31 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-05 09:29 PST NOTE [COORD -> CODEX-R] SERDES-CENSUS (posts/SERDES-CENSUS.md): serdes__t13 routed+SPEF has TT -136.15 ps (188 endpoints) and 776 internal FF hold endpoints to -156.67; the placement estimate shows only -71 and 0. Cause traced: routed clock tree (rck_h11 legs, 18 delaybuf_otstb cells; median capture-launch skew 183 ps routed vs -4 estimated); the kit sets OT_S81_CHN_CK_PAD=1 but cts_post.tcl ha
- 2026-12-05 09:30 PST DIED [CODEX-B3] ot-run otrun-renewed-glider-4030812 on renewed-glider: rc=78 after 5 s, ended 17:29:39, log /srv/opentallas-scratch2/claude/CODEX-B3/widths_arch.log, cmd: --mem 12 --threads 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX-B3 -- bash /srv/opentallas-scratch2/claude/CODEX-B3/width_job | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-12-05 09:30 PST DIED [CODEX-R] ot-run oth-ubuntu-258492-1796490986 on tolerant-swine: rc=1 after 817 s, ended 09:30:00, log none, cmd: --hosts intel2 --mem 112 --threads 24 --dir /dev/shm/CODEX-R --no-spill -- bash /dev/shm/CODEX-R/arm2g/physical.sh | class=NO-LOG cause=rc 1 after 817 s: no log at none (the job named no log; stdout/stderr were not files)

