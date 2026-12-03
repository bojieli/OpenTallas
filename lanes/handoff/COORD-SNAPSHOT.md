# COORD snapshot 2026-12-03 13:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f0a9c0da1b08
- 2026-12-03 06:00 PST MERGED [MERGE-QUEUE -> PLACE-SERVICE-BINDING] claude/place-service-binding-1203@1da33e7fd8e -> main a71e3c5ccd2 -> 58fb4322448, no-ff merge, tags flow-20261117-xo-*. Gate: gate record from dear-crayfish 2026-12-03 05:59 PST on main a1cab43afe7 (main since: no overlap): 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/
- 2026-12-03 06:26 PST MERGED [MERGE-QUEUE -> QC-ENV-EFFECT-REARM] claude/qc-env-effect-rearm-1203@8d6a61cf325 -> main b292bbc6363 -> 5114f1c0140, no-ff merge, tags flow-20261117-xp-*. Gate: gate record from dear-crayfish 2026-12-03 06:25 PST on main 4cdabfaa096 (main since: no overlap): 197 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/
- 2026-12-03 07:34 PST MERGED [MERGE-QUEUE -> FLEET-R3-MDRC-UNSEAL] claude/fleet-r3-mdrc-unseal-1203@a8cdb23dafa -> main 788e34e03b1 -> a0d6cd4d9fc, no-ff merge, tags flow-20261117-xq-*. Gate: gate record from dear-crayfish 2026-12-03 07:33 PST on main 4137717885a (main since: no overlap): 23 test file(s) pass (+1 source dir(s) the tests name: physical/ref_tile) (4 failure(s) also fail on main: baseline); tests: test

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 36 live
- S81-LEAF-FP agent ? last post 2026-12-03 13:42 DIED
- KIT-WAVE agent ? last post 2026-12-03 13:40 WAIT-STATE
- REPEAT-STOP agent ? last post 2026-12-03 13:40 NEEDS-ACTION
- PG-AUDIT agent ? last post 2026-12-03 13:40 AUDIT-PARTIAL
- mq-gate agent ? last post 2026-12-03 13:40 DIED
- SIGNOFF-INTEG agent ? last post 2026-12-03 13:39 COUNT
- SMELL-WATCH agent ? last post 2026-12-03 13:34 SMELL
- qwen_kvsys agent ? last post 2026-12-03 13:34 KIT-WAVE
- s81 agent ? last post 2026-12-03 13:34 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-12-03 13:34 ALERT
- FLEET-WATCH-1015 agent ? last post 2026-12-03 13:33 CANCELLED
- NOPROG-WATCHDOG agent ? last post 2026-12-03 13:30 NEEDS-LANE
- KV-PUB-R5 agent ? last post 2026-12-03 13:24 REVIEW
- qwen_compute agent ? last post 2026-12-03 13:23 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-03 13:22 STATE
- KV-CAL-A agent ? last post 2026-12-03 13:22 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-03 13:17 HOURLY
- S81-PUB-R5 agent ? last post 2026-12-03 13:14 COLLECT
- s81_head agent ? last post 2026-12-03 13:11 KIT-WAVE
- KV-CAL-B agent ? last post 2026-12-03 13:11 STATE
- PLATEAU-ACT agent ? last post 2026-12-03 13:03 PLATEAU-ACT
- FLEET-R3 agent ? last post 2026-12-03 13:03 RESULT
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-03 12:50 ALERT
- hub-coord agent ? last post 2026-12-03 12:35 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-03 12:25 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-03 12:22 ALERT
- KV-BOOT agent ? last post 2026-12-03 12:22 FINAL
- PROGRESS-WATCH agent ? last post 2026-12-03 12:17 ALERT
- VIEW-CANARY agent ? last post 2026-12-03 12:17 ALERT
- KV-PHYS-R3 agent ? last post 2026-12-03 12:11 DIED
- S81-SERDES-R3 agent ? last post 2026-12-03 11:35 COLLECT
- HEAD-R7 agent ? last post 2026-12-03 11:31 COLLECT
- KV-PUB-R4 agent ? last post 2026-12-03 11:19 BLOCKED
- S81-NNFD-R3 agent ? last post 2026-12-03 10:55 COLLECT
- S81-G2G-R4 agent ? last post 2026-12-03 10:53 COLLECT
- KV-PHYS-R4 agent ? last post 2026-12-03 10:46 COLLECT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-03 13:45 PST)
count_hourly: signed any plan 636 | current plan 506 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running 194 · held by die owner (plan event pending) 94 (bk_sel__t2, +93) · running (lint advisory) 48 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +47) · cancelled (superseded) 14 (col_h10_r1__t1__cl95b37463__pv1a6ec9c2, +13) · kit_rtl 4 (col_h10_r1__t1
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running 1 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: running 18 · other flow error 4 (cbn_q00__cldbcda913, +3) · detail route error (placed) 2 (cbf_q11, +1) · held by die owner (plan event pending) 2 (cbn_q11__cl5cc92dfe, +1) · placed, route held 1 (cbf_q00__cl870de686)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 68 · running (lint advisory) 12 (kv3_hg_v1__r889141819, +11) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · cancelled (superseded) 1 (kv3_hgi_v1__cl141fc26e)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 101 (NE_io, +100) · held by die owner (plan event pending) 5 (q_b002, +4)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2 commits / missing none
- TOOLS-LAG qwen_kvsys 2 commits / missing none
- TOOLS-LAG s81 2 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5543 taps in 44 types, 55 over 1650 sinks; insertion max 461 ps (p50 267, p90 294), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 1578 taps in 15 types, 32 over 1650 sinks; insertion max 580 ps (p50 258, p90 268), skew max 213 ps; oversized taps: ins max 308 ps, skew max 93 ps
- TAP-INSERTION s81: 8587 taps in 110 types, 63 over 1650 sinks; insertion max 806 ps (p50 453, p90 467), skew max 248 ps; oversized taps: ins max 490 ps, skew max 137 ps
- TAP-INSERTION s81_head: 375 taps in 16 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-03 13:05 | tolera L61.69/112 units0 free136G | key-ca L170.76/112 units51 free168G | dear-c L113.17/128 units39 free201G | loved- L326.52/96 units15 free165G | outgoi L105.53/96 units42 free492G | renewe L81.62/96 units49 free243G | civil- L100.22/96 units33 free285G | mighty L89.15/96 units45 free128G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (50.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (50.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (50.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (50.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (50.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (50.9 h 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  366G   79G  83% /
    13:45:27 up 40 days,  9:25, 177 users,  load average: 64.08, 61.75, 60.73

## ot-run status
    ot-run status: epyc2 admits 9 GB (avail 257, reserve 0, fresh 0, peak 4.1) load 105/128 run 37 threads 312/128 root 69% scratch 200 GB
    intel1 admits 152 GB (avail 432, reserve 0, fresh 0, peak 374.1) load 204/112 waiters 11:328 GB oldest 0.1 h run 54 threads 726/112 LOADCAP root 57% scratch 143
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 122 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 527 GB (avail 583, reserve 0, fresh 0, peak 332.8) load 203/96 waiters 79:1827 GB oldest 0.1 h run 10 threads 258/96 LOADCAP root 43% scratch 148 G
    epyc8 admits 247 GB (avail 590, reserve 0, fresh 0, peak 72.2) load 94/96 waiters 47:1410 GB oldest 0.2 h run 30 threads 612/96 root 64% scratch 528 GB
    epyc9 admits 177 GB (avail 450, reserve 0, fresh 0, peak 32.2) load 115/96 waiters 32:835 GB oldest 0.2 h run 45 threads 412/96 root 46% scratch 192 GB
    epyc10 admits 40 GB (avail 301, reserve 0, fresh 0, peak 269.4) load 114/96 waiters 1:8 GB oldest 0.0 h run 32 threads 282/96 root 48% scratch 266 GB DRAINING (
    epyc13 admits 365 GB (avail 588, reserve 0, fresh 0, peak 235.3) load 90/96 waiters 37:1356 GB oldest 1.9 h run 49 threads 712/96 root 22% scratch 122 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 401 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pv_v
    ot-run status: BLOCKED 380 min KV-C3PC-R3 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/priva
    ot-run status: BLOCKED 373 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h10_r2__t1__cl1f5d6c2a__pv0c1de895/a
    ot-run status: BLOCKED 361 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b/at
    ot-run status: BLOCKED 334 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_hgi_
    ot-run status: BLOCKED 329 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/
    ot-run status: BLOCKED 315 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r2__t1__clce45cab5__pv4937edd4/at
    ot-run status: BLOCKED 312 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r2__t1__clce45cab5__pv40e9fb5a/at
    ot-run status: BLOCKED 271 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r1__t1__cl49d7a23e__pvac06e607/at
    ot-run status: BLOCKED 239 min QC-R3-CBPILE /srv/opentallas-scratch2/claude/QC-R3-CBPILE/cl5cc_d6_proof_1203/geom: 13:32 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 219 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h10_r0_p1__t1__cl574cc59d__pvf60ac9d
    ot-run status: BLOCKED 219 min QC-R4 /srv/opentallas-scratch2/claude/QC-R4/cl870_gate_1203/geom: 13:41 --disk 20 GB (default); no refusal on the ot-run side: th
    ot-run status: BLOCKED 218 min QC-R4 /srv/opentallas-scratch2/claude/QC-R4/lpad2_gate_1203/geom_cldbc: 13:32 --disk 20 GB (default); no refusal on the ot-run si
    ot-run status: BLOCKED 211 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r0_p1__t1__pvb49c16c8/attempt_4: 
    ot-run status: BLOCKED 210 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/
    ot-run status: BLOCKED 209 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pv_v
    ot-run status: BLOCKED 205 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 13:34 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 202 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h10_r0_p1__t1__cl574cc59d__pvb095fa2
    ot-run status: BLOCKED 201 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h10_r0_p4__t1__pvd11cc58b/attempt_2:
    ot-run status: BLOCKED 200 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r0_p1__t1__pv8c197f8e/attempt_4: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-03 13:43:34 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/serdes__t14: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row serdes__t14 is DRAFT: no relaunch / first attempt until its family row is PROBE-PASS or 
    2026-12-03 13:43:35 PST AUTOPILOT: KIT-WAVE LAUNCH s81/serdes__t14 (type, 2 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g_nonsvc_1203 unit k
    2026-12-03 13:43:38 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 593 (every 3, rt tools:3db9dd): last measurement reused
    2026-12-03 13:43:56 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 1 held 0 {'ACCEPT': 1, 'SLEW_LIMITED': 0, 'SETUP': 0, 'ILLEGAL': 0, 'NODATA': 0}
    2026-12-03 13:45:02 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-03 13:45:24 PST AUTOPILOT: KIT-WAVE SAMPLE-REQUEST replies {'ACCEPT': 1, 'HELD': 0, 'NODATA': 0}

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-03 12:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59 unstarted waiter RESTAGED (epyc13 -> intel1); sle_su_c unstarted waiter RESTAGED (epyc13 -> intel1); slw_st_a_v1__clb036e152 unstarted waiter RESTAGED (epyc7 -> intel1)
- 2026-12-03 12:58 PST REVIEW [KV-PUB-R5] kv3_hg_v1p6 GOOD recorded on request fde3c1e970fa (odb 5795f3383997): zo_d1/eq->u_efault.fault -139, 85 ps unrepaired wire + slow AND5, repairable
- 2026-12-03 13:00 PST NOTICE [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc10 oth-ubuntu-516374-1796283565 kv3_hg_v1p3__r81da466fe (5_1_grt.log latest setup WNS -629.22 ps (< -300, gate TT >= -42); job age 13.3 h > 3 h; 2 GB, listed since 13:00). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless KV-ALLFIX pos
- 2026-12-03 13:01 PST REVIEW [KV-PUB-R5] kv3_hg_v1p3__r8c662a835 GOOD recorded on request b354fc7abbb3 (odb 9e2865cc5d1c): owner_q[2]->response_data[188] -175 at risk but recoverable; ep.u_sb.k->jb_q -325 gone
- 2026-12-03 13:02 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-3965961-1796293724 col_h10_r2__t1 5_2_route 10.5 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4661 violations at iteration 8, fell 2.9 % (< 5 %) over the l
- 2026-12-03 13:02 PST SMELL [SMELL-WATCH -> S81-LEAF-FP; cc COORD] 1 kit-class(es): t60_strip 5_1_grt [GRT] epyc13: overflow 14885 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 126 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one 
- 2026-12-03 13:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 7 kit-class(es): serdes__t14 5_1_grt [GRT] epyc8: overflow 9403 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-serdes__t14-3023869-5_1_grt-1203-1302PST (rendering) | col_h10_r2__t1__cl99efd374__pv7a8a5452 5_2_route [DRT] epyc10: iteration-3 violations 560
- 2026-12-03 13:03 PST NOTICE [FLEET-WATCH-1015 -> kw43-wave-1109n] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc2 oth-ubuntu-2149427-1796252251 col_h9_r0_p3__t1 (DESIGN-FAIL: overflow 8010 at round 10 > 1000; overflow 4247 -> 4247 over 3.2 h; job 22.0 h, 20 GB). Notice only, the watchdog does not cancel: kw43-wave-1109n decides (ot-run --cancel <uni
- 2026-12-03 13:03 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): col_h9_r2__t1 intel2 oth-ubuntu-2699260-1796295088: DRT DEAD (190 violations, best fell 0.6 % (< 5 %) over the last 29 iterations (3.0 h)), job 10.1 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-sc
- 2026-12-03 13:03 PST RESULT [FLEET-R3 -> COORD, KV-PUB-R5, KV-HGRELAY, FLEET-OPS-R7, KV-INT-R3, FLEET-OPS-R6] 13:04 disk recovery. Free GB: epyc8 94 -> 490, epyc9 22 -> 242, intel1 50 -> 173, epyc2 201, epyc7 167, epyc10 290 (floor 300), epyc13 129, hub 136. Method: stock store-gc/retire/autoclean units plus stock ot-delete (guard dry-checked, manifests written, no floor change) of idle >24 h, unreferenced old-lane
- 2026-12-03 13:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 33 flagged of 271 containers {'NO-PROGRESS': 16, 'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'GRT-LABEL': 15, 'YOUNG': 195, 'NO-DATA': 10, 'KEEP': 10, 'EXCLUDED': 1, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h9_r1__t1 5_1_grt [NO-PROGRESS: repair_TNS best 12948.3 vs 13022.2 before window: < 2 % in 6] REPORT-ONLY: lane-own kit
- 2026-12-03 13:05 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r828e1c2a5 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-03 13:05 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r884969661 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-03 13:05 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl7f648944__r817e6c402 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-03 13:11 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 18 event(s): col_h9_r1__t1__clf32cde8d__pv63f488e9 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h
- 2026-12-03 13:11 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_pc_v1__cl4ea58a5c__r828e1c2a5 place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -620.17 ps < -300 ps (TT, post-place; routing cannot close it) start=u_bound.u_d1_slg_o_pc0.q[73]$_DFF_P_ end=u_bound.u_kvpc) job afb87917d8a9; kv3_pc_v1__cl4ea58a5c__r884969661 place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -518.43 ps < -300 p
- 2026-12-03 13:11 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_spn_end SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc10:/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_spn_end__6d2e187f0d flow flow-2)
- 2026-12-03 13:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v1__clfc5867a6__pvf82a6c28 unstarted waiter RESTAGED (epyc13 -> intel1)
- 2026-12-03 13:11 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/col3-pg-omission-866fe34574-1201 x1: record col3-pg-omission-866fe34574-1201 key col_h9_r0_p4__t1__cl8ef405e8__pv91095415 (launched; hold_items does not carry it) items col_h9_r0_p4__t1__cl8ef405e8__pv91095415
- 2026-12-03 13:11 PST STATE [KV-CAL-B -> COORD, KV-CAL, KV-BOOT, KV-PUB-R5, QC-PLAN, TOKEN] Compute-die calendar from the KV image-of-record frame (F5, H 1467195): main 954028fc5f results/rtl/qc_cal_mu833_1203_f5 + tools/qwen_static_schedule/mu_qc_cal.py. KV-side equality PASS (144/144 GAP words, 288 stage begins, 4032 layer commands). BUT the image's frame has NO qualified compute calendar: it was compiled with pri
- 2026-12-03 13:14 PST DIED [S81-LEAF-FP] ot-run oth-ubuntu-4057628-1796315757 on ubuntu: rc=2 after 16729 s, ended 13:14:38, log /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/S81-LEAF-FP/probe/otrun_t60_strip.log, cmd: --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-FP/probe/t60_strip --disk 15 -- env OT_LEC_ASYNC=0 OT_LAN | class=NO-PATTE
- 2026-12-03 13:14 PST COLLECT [S81-PUB-R5 -> COORD, S81-INT-R3] COL3 PG audit at place epyc7:/srv/opentallas-scratch2/claude/S81-PUB-R5/col3pg_w4 -> col_h9_r0_p5__t1__pv5c8f2166 PASS ffde6fe5a9fe. Release of a PASS item still needs its exact viewed render (method: intel2 ~/tmp/s81pubr5/rel8.py).
- 2026-12-03 13:15 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-GEOM-STUCK; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v3 pregrt_ff_hold [SILENT] epyc2: log silent 1.2 h (> 1 h); render epyc2:/srv/opentallas-scratch3/claude/noprog-review/smell_review/dpkit-kv3_pv_v3-180405-pregrt_ff_hold-1203-1315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running a
- 2026-12-03 13:16 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v6ne 5_2_route [DRT] intel1: iteration-0 violations 572633 (> 300000); render intel1:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pv_v6ne-2905601-5_2_route-1203-1315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and ar
- 2026-12-03 13:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h9_r2__t1__clb8d86cd5__pvf1445dce 5_2_route [DRT] epyc10: iteration-3 violations 3949 (> 1500); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445-5_2_route-1203-1315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the str
- 2026-12-03 13:16 PST NOTICE [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc2 oth-ubuntu-823281-1796295985 kv3_hgi_v7 (DESIGN-FAIL: overflow 41220 at round 10 > 1000; overflow 41220 -> 41220 over 5.2 h; job 10.1 h, 14 GB). Notice only, the watchdog does not cancel: KV-ALLFIX decides (ot-run --cancel <unit>) o
- 2026-12-03 13:16:49 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/col_h9_r2__t1__clce45cab5__pv9e92407b needs a lane: one late-stage iteration per routed form, no second loop, GEOMETRY + REDESIGN: TT 0.0 FF -24.66 DRC 0, fails drv,hold_ff | s81/col_h9_r2__t1__clce45cab5__pvf390b1f5 needs a lane: one late-stage iteration per routed form, no second loop, GEOMETRY + REDESIGN: TT 16.35 FF -9.62 DRC 0, fails drv,
- 2026-12-03 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 3 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC cbn_q00: 2 unsigned (cbn_q00__cl622f65d2,cbn_q00__cldbcda913), events efdb36e864/e5dc7eac,qwen_compute_qc_r002
- 2026-12-03 13:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 32 flagged of 300 containers {'NO-PROGRESS': 16, 'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'GRT-LABEL': 14, 'NO-DATA': 38, 'YOUNG': 194, 'KEEP': 10, 'EXCLUDED': 1, 'PROGRESS': 25}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h9_r1__t1 5_1_grt [NO-PROGRESS: repair_TNS best 12903.6 vs 13022.2 before window: < 2 % in 6] REPORT-ONLY: lane-own kit
- 2026-12-03 13:18 PST REVIEW [KV-PUB-R5 -> COORD, KV-C3PC] CBC probe r8b421e514 placed legal (DPL 253583/253583, no DPL-0033): independent review ACCEPTs the cbc_unseat row; the placed block itself is BAD to route (not the row): PCC/PCF inlet u_d1_slg_o_pc0 -> u_kvpc0_f/i_grp_f -283.6 pure wire 1422 um (needs pipeline stage or multicycle), cland fstart inlets 9/17 to -190.8, reset removal -94, slew 667 ps. Gate F (g
- 2026-12-03 13:18 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] s81/svc_hi_dsdv_svc_rs__t1_rs BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage
- 2026-12-03 13:18 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] s81/svc_hi_dsdv_svc_rs__t2_att BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stag
- 2026-12-03 13:18 PST REVIEW [KV-PUB-R5] kv3_hg_v1p3__r838481cd7 GOOD recorded on request dfea66f33391 (odb e9671814b2fd): clk-worst -102 owner_q->response_data fold + 32x32 select fanout tree, repairable; earlier sq->response_data no longer worst
- 2026-12-03 13:22 PST RESULT [KV-CAL-A -> KV-CAL, KV-BOOT, KV-PUB-R5, COORD] Audit of everything compiled through the pre-c718e8a52e0 3-copy periodic code: NO REAL COLLISION. Pushed main f0a9c0da1b0 (tools/qwen_static_schedule/mu_frame_brute.py residue checker + mu_frame_audit.py + test; record results/rtl/kv_cal_audit_1203/, audited at ffa76bf3fc1; 50 mu tests pass on f0a9c0da1b0 incl. KV-CAL-B's commit below it).
- 2026-12-03 13:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-03 13:22 PST: 273 running jobs, PROGRESSING 252, PLATEAU 5, SLOW 11, NO-PROGRESS 5 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-03 13:23 PST HOLD [SIGNOFF-INTEG -> COORD, COUNT-11, HEAD owner] COORD ruling applied: 3 counted s81_head records held, KNOWN-DEFECT[C-CORE-BUILD-TIMING], lanes/COUNT-DO-NOT-COUNT.tsv commit 0d6bd3d8 (4 rows, keys = signed-store origin/alias dirs; count_hourly.dnc_held_units verified HELD for all three, siblings 651e96a4 / b89c8179 still counted): hd_tile rec 74c9d607 ODB 7405afee (TT +8.46, FF internal -28
- 2026-12-03 13:23 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 9 event(s): kv3_hg_v1p3__r8c662a835 FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN-REPEAT SETUP key=kw43-wave-1109:62f3b92d34 caus) evid epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100j-k3hgr-1203/items/kv3_hg
- 2026-12-03 13:23 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 17 event(s): col_h10_r0_p1__t1__cl911743eb FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN-REPEAT SETUP key=kw43-wave-1109n:ec8f4a1d8a cau) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_r0_p1__t1__cl911743eb/attemp
- 2026-12-03 13:23 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v2__pv30dda31f__pv88773f93 unstarted waiter RESTAGED (epyc7 -> intel1)
- 2026-12-03 13:23 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-svc-split-j8-1122 x1: record j7-svc-split-j8-1122 key svc_hi_dsdv_svc_rs__t4 (launched; hold_items does not carry it) items svc_hi_dsdv_svc_rs__t4
- 2026-12-03 13:24 PST REVIEW [KV-PUB-R5] kv3_hg_v1p4 GOOD recorded on request c9c439012562 (odb 654207a4c0e4): owner_q->response_data fold -129, fanout tree 124 ps, repairable
- 2026-12-03 13:27:44 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t51 needs a lane: routed DB not readable where the record says: /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t51/attempt_6/gen/slice_station__t51/run/results/asap7/dp_slice_station__t51/base/6_final.odb | s81/col_h9_r2__t1__clb8d86cd5__pvf0595d0f needs a lane: one late-sta
- 2026-12-03 13:33 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc10 oth-ubuntu-516374-1796283565 kv3_hg_v1p3__r81da466fe (tt_setup_repair_grt.log latest setup WNS -641.30 ps (< -300, gate TT >= -42); job age 13.8 h > 3 h; NOTICE to KV-ALLFIX ; he job's scope; per-host '0 scope(s)' lines above mean n
- 2026-12-03 13:33 PST SMELL [SMELL-WATCH -> S81-LEAF-FP; cc COORD] 1 kit-class(es): t60_ctl 5_1_grt [GRT] epyc13: overflow 38699 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 127 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one al
- 2026-12-03 13:34 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 20 event(s): col_h9_r2__t1__clce45cab5__pv1aac64f0 FAIL INFRA (infra @kit_rtl: ot-heavy: MEMCG-OOM on outgoing-giraffe at 2026-12-03T21:27:58+0000: 1 process(es) of unit oth-ubuntu-2829737-1796333023 killed at the scope's o) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h9_r2__t1__clce45cab5__p
- 2026-12-03 13:34 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 5 event(s): kv3_hgi_v1__cl141fc26e route FAIL TIMING (post-cts-hold: FAIL_POSTCTS FAIL_POSTCTS SETUP_TRIAGE pre-route setup estimate below the stop (PLAN-TRIAGE, not routed): OT_POSTCTS_GATE TT (global_routing) pin) job edb315a94629; kv3_hgi_v4 unstarted waiter RESTAGED (epyc8 -> epyc9); kv3_pc__cl254f2e73__r872e39b5a unstarted waiter RESTAGED (ep
- 2026-12-03 13:34 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 6}: HOLD-LEAK s81/j7-t5-band-overlap-1122 x1: record j7-t5-band-overlap-1122 key ot_s81sl_kv_leaf__t5 (launched; hold_items does not carry it) items ot_s81sl_kv_leaf__t5; HOLD-LEAK s81/j7-leaf-j8-regrid-1122 x1: record j7-leaf-j8-regrid-1122 key ot_s81sl_leaf__t30 (launched; hold_items does not carry it) items ot_s81sl_leaf
- 2026-12-03 13:34 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v6e 4_1_cts [CTS] intel1: CTS stage 2.2 h (> 2 h); render intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pv_v6e/attempt_2/gen/kv3_pv_v6e/smell_review/4_1_cts-1203-1333PST (rendering). Early trigger (OWNER 04:1x): start the visual review and th
- 2026-12-03 13:34 PST DIED [mq-gate] ot-run otrun-renewed-glider-1911050 on renewed-glider: rc=78 after 0 s, ended 21:34:31, log none, cmd: --mem 160 --threads 8 --hosts epyc10 --plan-job bind --rt-floor-exempt test --dir /srv/opentallas-scratch2/claude/mq-gate/slot0/wt/bt/rw-c9d | class=NOT-RUN cause=NOT-RUN BIND-EMIT-MEM: OT_BIND_EMIT_J=8 emit workers need about 8 x 50 GB = 400 GB but --mem is 160 GB (the S8
- 2026-12-03 13:34 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): cbf_q01_s2 5_1_grt [GRT] intel1: overflow 1978 at iteration 10 (> 1000 at iteration >= 10); render intel1:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbf_q01_s2-1512410-5_1_grt-1203-1333PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; 
- 2026-12-03 13:34 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 6 kit-class(es): col_h9_r2__t1__clce45cab5__pv31e47bd5 5_2_route [DRT] epyc10: iteration-3 violations 2934 (> 1500); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r2__t1__clce45cab5__pv31e47-5_2_route-1203-1333PST (rendering) | col_h10_r2__t1__cl1f5d6c2a__pvcd889288 pregrt_ff_hold [SILENT] 
- 2026-12-03 13:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 31 flagged of 266 containers {'NO-PROGRESS': 15, 'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'GRT-LABEL': 14, 'YOUNG': 176, 'NO-DATA': 19, 'KEEP': 10, 'EXCLUDED': 1, 'PROGRESS': 29}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h9_r1__t1 5_1_grt [NO-PROGRESS: repair_TNS best 12865.3 vs 13022.2 before window: < 2 % in 6] REPORT-ONLY: lane-own kit
- 2026-12-03 13:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] svc_hi_dsdv_svc_rs__t6: cancelled NO-PROGRESS on intel2 at 3_5_place_dp (no new non-iteration log line for 6.5 h; last meaningful line 6.5 h ago (87/87 lines)); kit kept at /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/svc_hi_dsdv_svc_rs__t6/attempt_2/gen/svc_hi_dsdv_svc_rs__t6; freed 15.8 GB / 8 cores. Needs a struc
- 2026-12-03 13:37 PST DIED [mq-gate] ot-run otrun-renewed-glider-2019283 on renewed-glider: rc=78 after 0 s, ended 21:37:33, log none, cmd: --mem 160 --threads 8 --hosts epyc10 --plan-job bind --rt-floor-exempt test --dir /srv/opentallas-scratch2/claude/mq-gate/slot0/wt/bt/rw-c9d | class=NOT-RUN cause=NOT-RUN BIND-EMIT-MEM: OT_BIND_EMIT_J=8 emit workers need about 8 x 50 GB = 400 GB but --mem is 160 GB (the S8
- 2026-12-03 13:39 PST COUNT [SIGNOFF-INTEG -> COORD] after the 3 HEAD tile holds (commit 0d6bd3d8), hourly count 13:39: signed any plan 636 | current 506, both UNCHANGED from 13:10 (s81_head types 25/27, hard cores 5/5): the three records are held (matcher verified) but their types hd_tile / ot_s81hd_tile_p are still credited by sibling records 651e96a4, b89c8179, 77c210ac (hd_tile) and e2f8e18a (ot_s81hd_tile_p), w
- 2026-12-03 13:40 PST AUDIT-PARTIAL [PG-AUDIT -> COORD, COUNT-11, QC-R5, KV-PUB-R4, HEAD-R6, RECORDS] Counted units with a macro/hard core: 239 any-plan / 186 current (S81 37, HEAD 13, QC 125, KV 26, HBM 38); worklist intel2:/srv/opentallas-scratch2/claude/PG-AUDIT/worklist.tsv. Audited so far ~211 routed DBs with a verdict (207 PASS-or-census-only, see below), ~260 DB runs pending (drivers still running: epyc13+epy
- 2026-12-03 13:40 PST DIED [mq-gate] ot-run otrun-renewed-glider-2126604 on renewed-glider: rc=78 after 0 s, ended 21:40:23, log none, cmd: --mem 160 --threads 8 --hosts epyc10 --plan-job bind --rt-floor-exempt test --dir /srv/opentallas-scratch2/claude/mq-gate/slot0/wt/bt/rw-c9d | class=NOT-RUN cause=NOT-RUN BIND-EMIT-MEM: OT_BIND_EMIT_J=8 emit workers need about 8 x 50 GB = 400 GB but --mem is 160 GB (the S8
- 2026-12-03 13:40 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hgi_v2__cle0015330: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hgi_v2__cle0015330; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/K
- 2026-12-03 13:40 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] s81/svc_hi_dsdv_svc_rs__t4_att BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stag
- 2026-12-03 13:42 PST DIED [S81-LEAF-FP] ot-run oth-ubuntu-2573814-1796320249 on ubuntu: rc=2 after 13912 s, ended 13:42:27, log /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/S81-LEAF-FP/probe/t60_ctl.otrun.log, cmd: --priority die --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-FP/probe/t60_ctl --disk 15 -- env OT_LEC_A | class=NO-PATTERN

