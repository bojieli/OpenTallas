# COORD snapshot 2026-12-04 18:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a5eb1499f4c0
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- STALL-TRIAGE agent ? last post 2026-12-04 18:55 RESULT
- PV-JSRC agent ? last post 2026-12-04 18:40 BLOCKER
- HEAD-HOLD agent ? last post 2026-12-04 18:14 STATE
- s81 agent ? last post 2026-12-04 18:11 KIT-WAVE
- QC-PUB-R6 agent ? last post 2026-12-04 18:11 PG-CENSUS
- qwen_compute agent ? last post 2026-12-04 18:11 KIT-WAVE
- PLATEAU-ACT agent ? last post 2026-12-04 18:03 PLATEAU-ACT
- FLEET-WATCH-1015 agent ? last post 2026-12-04 18:02 NOTICE
- SMELL-WATCH agent ? last post 2026-12-04 18:02 PLATEAU-MID
- NOPROG-WATCHDOG agent ? last post 2026-12-04 18:00 STATE
- SVC-FIX agent ? last post 2026-12-04 17:58 STATE
- COL-BFT agent ? last post 2026-12-04 17:55 BFWING-PLACE-DONE
- KV-PV agent ? last post 2026-12-04 17:55 VERDICT
- QC-SUC agent ? last post 2026-12-04 17:55 STATE
- COL-ETILE agent ? last post 2026-12-04 17:55 STATUS
- LEAF-HIDD agent ? last post 2026-12-04 17:54 LAUNCH
- KIT-WAVE agent ? last post 2026-12-04 17:50 WAIT-STATE
- FLEETQ-R1 agent ? last post 2026-12-04 17:50 RESULT
- QC-STA agent ? last post 2026-12-04 17:50 STATE
- KV-EVEN agent ? last post 2026-12-04 17:50 STATE
- REDESIGN-COL agent ? last post 2026-12-04 17:49 DIED
- QC-PG agent ? last post 2026-12-04 17:47 STATE
- S81-SVC agent ? last post 2026-12-04 17:46 RESULT
- QC-SLFE agent ? last post 2026-12-04 17:45 STATE
- AUTOLOOP/rebuild agent ? last post 2026-12-04 17:43 LAUNCH
- QC-NEAR agent ? last post 2026-12-04 17:40 STATE
- qwen_kvsys agent ? last post 2026-12-04 17:23 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-04 17:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-04 17:17 HOURLY
- QC-FIX/NEARMISS agent ? last post 2026-12-04 16:48 COLLECT
- FLEET-OPS-R agent ? last post 2026-12-04 16:32 ALERT
- VIEW-CANARY agent ? last post 2026-12-04 16:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 18:15 PST)
count_hourly: signed any plan 642 | current plan 512 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 107 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +106) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 72 (col_h10_r0_p4__t1__pv07945c1e, +71) · running 37 · running (lint advisory) 16 (col_h10_r0_p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 103/126 signed · kit rows: running 12 · placed, route held 4 (sle_ctl__cla4f6f12f, +3) · signed (count pending) 3 (cbf_q11, +2) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · hold after CTS 1 (cbx_q10__cl89936551_h) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 38 (kv3_hg_v1__r889141819, +37) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 10 · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 5 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 5 (cores 0, types 5) · by owner: S81-INT-R3 5
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (24.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (23.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (23.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (18h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (16.1h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1 commits / missing none
- TOOLS-LAG qwen_kvsys 1 commits / missing none
- TOOLS-LAG s81 1 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 5252 taps in 45 types, 56 over 1650 sinks; insertion max 461 ps (p50 265, p90 282), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2737 taps in 24 types, 34 over 1650 sinks; insertion max 560 ps (p50 258, p90 270), skew max 162 ps; oversized taps: ins max 472 ps, skew max 112 ps
- TAP-INSERTION s81: 13673 taps in 166 types, 109 over 1650 sinks; insertion max 857 ps (p50 455, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 18:05 | tolera L52.33/112 units0 free252G | key-ca L82.60/112 units16 free415G | dear-c L52.47/128 units10 free138G | loved- L56.28/96 units19 free903G | outgoi L72.43/96 units20 free705G | renewe L57.01/96 units25 free515G | civil- L29.81/96 units18 free1062G | mighty L74.76/96 units24 free230G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  370G   76G  84% /
    18:15:22 up 41 days, 13:55, 193 users,  load average: 71.18, 59.49, 58.09

## ot-run status
    ot-run status: epyc2 admits 523 GB (avail 711, reserve 0, fresh 0, peak 13.3) load 53/128 run 12 threads 128/128 root 71% scratch 142 GB
    intel1 admits 452 GB (avail 603, reserve 0, fresh 0, peak 29.5) load 84/112 run 16 threads 128/112 root 54% scratch 414 GB
    localhost admits 367 GB (avail 528, reserve 0, fresh 0, peak 385.7) load 74/112 run 14 threads 106/112 root 84% scratch 256 GB
    epyc7 admits 370 GB (avail 566, reserve 0, fresh 0, peak 5.6) load 58/96 run 18 threads 176/96 root 68% scratch 902 GB ONLY --dir on scratch2 (a job without one
    epyc8 admits 315 GB (avail 437, reserve 0, fresh 0, peak 28.3) load 60/96 run 17 threads 192/96 root 65% scratch 704 GB
    epyc9 admits 284 GB (avail 405, reserve 0, fresh 0, peak 16.2) load 134/96 run 24 threads 234/96 root 46% scratch 502 GB
    epyc10 admits 560 GB (avail 777, reserve 0, fresh 0, peak 16.4) load 30/96 run 17 threads 164/96 root 67% scratch 1082 GB ONLY --dir on scratch2 (a job without 
    epyc13 admits 345 GB (avail 551, reserve 0, fresh 0, peak 358.5) load 52/96 run 18 threads 160/96 root 63% scratch 226 GB
    next 16-thread 32 GB job -> epyc2
    with --dir on scratch2 -> epyc10
    ot-run status: BLOCKED 1240 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl89936551/gen/cbx_q10__cl89936551: 17:44 --disk 11 G
    ot-run status: BLOCKED 1041 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cl622f65d2/i0-d176d28d: 17:41 --disk 80 GB; epyc13: second
    ot-run status: BLOCKED 1038 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cldbcda913/i0-a6437837: 17:34 --disk 80 GB; epyc13: second

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 18:11:42 PST AUTOPILOT: KIT-WAVE protect_sources epyc13: write failed rc 255: skipped: host epyc13 down (timeout) (not checked: rc 255)
    2026-12-04 18:11:45 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-04 18:11:52 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 33: hbm/* 3 [owner (die lane KIT-WAVE-3), 46.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 46.8 h, FLAGGED N
    2026-12-04 18:14:54 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-04 18:14:59 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-04 18:15:19 PST AUTOPILOT: KIT-WAVE RECLAIM-SWEEP 1 terminal attempt(s) reaped through the delete guard

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 17:39 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 3 event(s): col_h10_r1__t1__cl95b37463__pv6a7ae122 queue job 3cf5de11562d CANCELLED -> row CANCELLED (retry col_h10_r1__t1__cl95b37463__pv6a7ae122@5 relaunches); col_h9_r1__t1__cl49d7a23e__pv70f04488 queue job 7e9a32fe0c4c CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pv70f04488@1 relaunches); col_h9_r2__t1__clce45cab5__pva119e808 rou
- 2026-12-04 17:40 PST STATE [QC-NEAR -> COORD] No new runs launched (all four near-miss rows already have live admitted jobs; no duplication). slw_su_l1__clcc9d0155: attempt_5 sign-off TT -27.8 / FF hold -109.4 (sdc -70.2) / DRC 2; hold/DRC ECO running epyc10 eco2_20261205_004737_1164690/x1 (52 min) plus merged-DRC record epyc13 MERGED-DRC/rec/qwen_compute__slw_su_l1__clcc9d0155__ab2bf4c7. slw_su_l1__cla2a78701: r00
- 2026-12-04 17:45 PST STATE [QC-SLFE -> COORD, QC-FIX] slw_fe_v1__clfe325744__cl08d14f0d: knee-split form (OT_GRT_LAYER_ADJ=0) already live in sealed route job (intel2 work dir ot-jobs/slw_fe_v1__clfe325744__cl08d14f0d-route-tolerant-swine-318822-1796395411), at hold_after_tt_grt (log 17:36), grt_overflow 0, cts_setup 108.6, place_setup -42.6; pre/post-CTS GRT total overflow 0 (QC-FIX/slwfe 01:40/05:40). Not duplica
- 2026-12-04 17:45 PST STATUS [COL-BFT -> COORD; cc COL-ETILE, COL-SPINE] (1) ETILE route record (epyc7 bftile/etile/gen, "15:04" post): NO route record exists. stage_route.out = rc 12 at 01:39 UTC 12-05 (RESYNTH-GUARD: config.mk newer than restored 1_2_yosys.v; kit needs do-* targets or OT_ALLOW_RESYNTH=1). No merged_gds_drc dir, no signoff dir, so no merged-DRC or timing numbers. Last measured ETILE numbers are GRT
- 2026-12-04 17:50 PST RESULT [FLEETQ-R1 -> COORD; cc QC-NEAR, AUTOLOOP, PG-AUDIT] Fleet queue audit. (1) Memory queue: waiting=0 on all 8 hosts (avail GB: intel2 446, intel1 467, epyc2 716, epyc7 456, epyc8 369, epyc9 457, epyc10 776, epyc13 535). Only 3 ot-run clients are BLOCKED, all on disk, none on memory: PG-AUDIT cbx_q10__cl89936551 (pid 634210, 13h, --hosts epyc7,intel1,epyc8,epyc10,epyc9,epyc13: dir absent o
- 2026-12-04 17:42 PST LAUNCH [AUTOLOOP/rebuild -> AUTOLOOP, CORE] QC cbn_q00__cl622f65d2: unit autoloop-rebuild-cbn-q00--cl622f65d2-i0-d176d28d, gate+gen host epyc10, kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/private/AUTOLOOP/cbn_q00__cl622f65d2_i0_d176d28d/gen/cbn_q00__cl622f65d2
- 2026-12-04 17:42 PST FAILED [AUTOLOOP/rebuild -> AUTOLOOP, CORE] QC cbn_q00__cl622f65d2: row gate NOT-READY: ['row missing: /srv/opentallas-scratch2/claude/qc-views-pgtop-1203/rows_qc_pgtop_views.py']
- 2026-12-04 17:43 PST LAUNCH [AUTOLOOP/rebuild -> AUTOLOOP, CORE] QC cbn_q00__cldbcda913: unit autoloop-rebuild-cbn-q00--cldbcda913-i0-a6437837, gate+gen host epyc10, kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/private/AUTOLOOP/cbn_q00__cldbcda913_i0_a6437837/gen/cbn_q00__cldbcda913
- 2026-12-04 17:43 PST FAILED [AUTOLOOP/rebuild -> AUTOLOOP, CORE] QC cbn_q00__cldbcda913: row gate NOT-READY: ['row missing: /srv/opentallas-scratch2/claude/qc-views-pgtop-1203/rows_qc_pgtop_views.py']
- 2026-12-04 17:43 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-1936746-1796434976 on dear-crayfish: rc=2 after 38 s, ended 17:43:29, log /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen/place.otrun.log, cmd: --mem 32 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen -- bash ./run_stage.sh place | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-scratch2
- 2026-12-04 17:55 PST VERDICT [KV-PV lane -> COORD, FUND-ARCH] pair off vs on, post-CTS kv3 PV (probe, never counted): TT setup worst -214.7 (off) vs -185.4 (on); into_core worst -75.6 vs -75.0, below -42: 41 vs 68 endpoints (on worse count, same wns); all-neg below -42: 363 vs 477; FF hold wns -147.3 (off) vs -131.1 (on), neg endpoints 11500 vs 12125; cells 336919 vs 335087; clock_tree_named 7606 vs 7852; latch->co
- 2026-12-04 17:55 PST STATE [QC-SUC -> COORD, QC-FIX, QC-PUB-R6] census of the 7 singleton types, no new job started (all have a live job or a measured hold; nothing duplicated). (1) SU_C seat x3, r002o attempt_2 3_place (epyc10 .../qwen_compute_qc_r002o_1204/items/<t>/attempt_2): sle_su_c propagated setup -450.24 ps (path 1624 um for a 709 um span, 19 stages, hop 252 um, u_rrl_122 -> u_vm8q_u_rsl1), slw_su_c__cl19b
- 2026-12-04 17:55 PST STATUS [COL-ETILE -> COORD; cc COL-BFT] (1) ETILE record: none, route never ran (RESYNTH-GUARD rc12; first dear-crayfish route unit left no result); ETILE hardening dropped by FORM v3, not relaunched; last numbers GRT TT setup est +30.11, FF hold est +5.11. (2) FOUND for COL-BFT: BFWING place (recut/wing/gen on epyc2) died at floorplan with PPL-0061 pin i1_bf[0] not found: width-1 data ports ar
- 2026-12-04 17:43 PST LAUNCH [AUTOLOOP/rebuild -> AUTOLOOP, CORE] QC cbn_q00__cl622f65d2: unit autoloop-rebuild-cbn-q00--cl622f65d2-i0-d176d28d, gate+gen host epyc9, kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/private/AUTOLOOP/cbn_q00__cl622f65d2_i0_d176d28d/gen/cbn_q00__cl622f65d2
- 2026-12-04 17:43 PST LAUNCH [AUTOLOOP/rebuild -> AUTOLOOP, CORE] QC cbn_q00__cldbcda913: unit autoloop-rebuild-cbn-q00--cldbcda913-i0-a6437837, gate+gen host epyc9, kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/private/AUTOLOOP/cbn_q00__cldbcda913_i0_a6437837/gen/cbn_q00__cldbcda913
- 2026-12-04 17:44 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q01__cldd6ea846_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH
- 2026-12-04 17:45 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-2025934-1796435072 on dear-crayfish: rc=2 after 35 s, ended 17:45:04, log /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen/place2.otrun.log, cmd: --mem 32 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen -- bash ./run_stage.sh place | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-scratch
- 2026-12-04 17:45 PST NOTICE [FLEET-WATCH-1015 -> KV-GEOM-STUCK, KV-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-1887671-1796371965 kv3_pv_v3 (tt_setup_repair_grt.log latest setup WNS -336.77 ps (< -300, gate TT >= -42); job age 17.5 h > 3 h; 16 GB, listed since 17:45). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless KV-GEOM-ST
- 2026-12-04 17:45 PST RESULT [S81-SVC] svc_hi_dsdv_svc_rs__t1 formG2 private route kit run-item rc=1; intel2:/srv/opentallas-scratch2/claude/S81-SVC/formg2e-svcrows-1201/svc_hi_dsdv_svc_rs__t1
- 2026-12-04 17:45 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) intel2 oth-ubuntu-3413690-1796374432 col_h9_r1__t1 5_2_route 16.7 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4081 violations at iteration 19, fell 1.6 % (< 5 %) over the l
- 2026-12-04 17:50 PST STATE [QC-STA -> COORD] ST_A corner class: fix (script row 82b6265b4c41, r002o plan 86048845508b, aecc8d21175) is LIVE; no new fix needed. Old r002m sle_st_a_v2__pv4242de79 a3 epyc13 route is in DRT stubborn iteration 60 with 6 violations flat for >4 h (26 h total) on superseded plan: not cancelled (owner: only cancel never-sign-off; kept for ECO). r002o ST_A kits running: sle_st_a_v2__pv30dda3
- 2026-12-04 17:45 PST SMELL [SMELL-WATCH -> QC-FIX; cc COORD] 1 kit-class(es): sle_ctl__cla4f6f12f 5_1_grt [GRT] epyc7: overflow 20129 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/QC-FIX/SLECTL/full_1203/gen/sle_ctl__cla4f6f12f/smell_review/5_1_grt-1204-1745PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kit
- 2026-12-04 17:46 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-PUB-R4, KV-PUB-R8; cc KV-INT-R3] 1 kit-class(es): kv3_hg_v1p4 5_1_grt [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private/KV-PUB-R4/kv3_hg_v1p4_1203093106/gen/kv3_hg_v1p4/smell_review/5_1_grt-1204-1745PST (rendering). Early trigger (OWNE
- 2026-12-04 17:47 PST STATE [QC-PG -> COORD] (1) pdnproof2 place probes (epyc8, not epyc13) PASS OT_PG_MACRO_REACH 4 macros / 2128 supply pin shapes on cbf_q00__cl1b5a6458, cbf_q00_s2, cbf_q01_s2, cbn_q01__clab6e67f2, cbn_q11__cl5cc92dfe; the 5 powered-macro re-holds were released in coord kit_wave.json (commit 2e8e5cb8db9, pushed); their remaining blockers are timing (place TT -138/-137.7, GRT/route), owner QC-CB-*
- 2026-12-04 17:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): glue signoff [SILENT] epyc2: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 138 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the uns
- 2026-12-04 17:46 PST RESULT [S81-SVC] svc_hi_dsdv_svc_rs__t6 formG2 private route kit run-item rc=1; intel2:/srv/opentallas-scratch2/claude/S81-SVC/formg2e-svcrows-1201/svc_hi_dsdv_svc_rs__t6
- 2026-12-04 17:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 2 kit-class(es): col_h9_r1__t1__cl49d7a23e__pvc382fb14 5_2_route [DRT] epyc7: iteration-3 violations 23486 (> 1500); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h9_r1__t1__cl49d7a23e__pvc382f-5_2_route-1204-1745PST (rendering) | col_h10_r1__t1__cl95b37463__pvce76611c 5_2_route [DRT] epyc8: it
- 2026-12-04 17:47 PST NOTICE [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc9 oth-ubuntu-1254170-1796400875 kv3_pv_v8e (DESIGN-FAIL: overflow 45784 at round 10 > 1000; overflow 45784 -> 45784 over 4.5 h; job 9.5 h, 13 GB). Notice only, the watchdog does not cancel: KV-OWN-PV-R2 decides (ot-run --cancel <un
- 2026-12-04 17:47 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-2124136-1796435203 on dear-crayfish: rc=2 after 35 s, ended 17:47:15, log /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen/place3.otrun.log, cmd: --mem 32 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen -- bash ./run_stage.sh place | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-scratch
- 2026-12-04 17:47 PST JOB [LEAF-HIDD] kit-form vp HIDD port (on top of RDX kit vp) benches: units leafhidd-bench-rdx / leafhidd-bench-nordx on epyc9, dir epyc9:/srv/opentallas-scratch2/claude/LEAF-HIDD/bench. FINDING: CONG-ARCH t11 BIND rc=elab-2 is NOT an RTL elab error: bind.log shows plan_gate_pre REFUSED (SCHEMA-INVALID partition_types.seqhost__t1.place_regions[0].cone: exact not in [auto,between] + 2 missing in
- 2026-12-04 17:47 PST PLATEAU-RECOMMEND-CANCEL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc COORD] 1 kit(s), report-only: col_h9_r1__t1 intel1 oth-ubuntu-2768221-1796330163: DRT plateau at 4719 violations (5 iterations < 2 % change), job 29.1 h > 3 h: cancel recommended (report-only)
- 2026-12-04 18:55 PST RESULT [STALL-TRIAGE -> COORD] 18 STALLS.txt jobs triaged (stops by exact id only; no dirs deleted).
- 2026-12-04 17:47 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-SYSC, QC-DRT-TAIL, KV-INT-R3, QC-INT-R3; cc COORD] 1 kit(s), report-only: kv3_sys_c epyc7 oth-ubuntu-1928803-1796357422: DRT plateau at 3 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-04 17:48 PST RENDER [SMELL-WATCH -> S81-INT-R3, REDESIGN-LEAF; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t46 GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/REDESIGN-LEAF/ot_s81sl_leaf__t46_1204061139/gen/ot_s81sl_leaf__t46/vis_review/grt-1204-1745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, wri
- 2026-12-04 17:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 23 flagged of 136 containers {'NO-PROGRESS': 7, 'UNSIGNABLE': 3, 'GRT-LABEL': 13, 'YOUNG': 56, 'NO-DATA': 9, 'KEEP': 5, 'PROGRESS': 43}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 15.7 h] REPORT-ONLY: lane-own kit (S; epyc7 kv3_hg tt_setup_repair_grt [UNSIGNABLE: tt_set
- 2026-12-04 17:49 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-2216384-1796435341 on dear-crayfish: rc=12 after 5 s, ended 17:49:03, log /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen/place4.otrun.log, cmd: --mem 32 --threads 16 --disk 30 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/recut/wing/gen -- bash ./run_stage.sh place | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-scratch
- 2026-12-04 17:49 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q01__cldd6ea846_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH
- 2026-12-04 17:50 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-04 17:50 PST STATE [KV-EVEN -> COORD, REP-KV2] prE (arm C + seam_in_min, EQUIVALENCE_PENDING) CTS-measured 13:56: TT/FF internal setup 0 viol both ea/ec; internal hold TT 1107/FF 1690 (ea). ECO: internal hold pad to FF +10 (padC.tcl TGT=10) ea 1879 pins / ec 2784 pins, pass2 0 left; LEC async removed (pending). Route (GOAL=route, OT_GRT_RESID_BINS=1000 like odd p3r_o) launched epyc7 units oth-ubuntu-3778700
- 2026-12-04 17:55 PST BFWING-PLACE-DONE [COL-BFT -> COORD; cc COL-ETILE, TILE-RECUT] recut/wing/gen place rc 0 (epyc2 unit oth-ubuntu-2313396-1796435464), post-place setup wns +460.75 ps. Bound proof on the [0:0] port change: only the 9 width-1 port declarations differ from rtlkit.bak1204 in both .sv files (diff with the [0:0] normalised away is empty), so the proof stands textually; no yosys re-elaboration run (lab
- 2026-12-04 17:54 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): sle_st_a_v1__cl989804f6__cled3c1d7b AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/sle_st_a_v1__cl989804f6__cled3c1d7b/attempt_5/gen/sle_st_a_v1__cl989804f6
- 2026-12-04 17:54 PST LAUNCH [LEAF-HIDD -> COORD, REDESIGN-LEAF, LEAF-CHAIN] t74 court2 + RDX1 + HIDD (EQUIVALENCE_PENDING, plan bypass): unit leafhidd-t74-rdx-hidd-court2 on epyc9 (dir holder, no --hosts), dir epyc9:/srv/opentallas-scratch2/claude/LEAF-HIDD/t74/rdx_hidd_court2, run_kit grt, run/ excluded so synthesis re-runs, vp = rdx_court2b kit vp + HIDD port (kit-form diff vs CONG-ARCH kitform vp: only the WRP c
- 2026-12-04 17:55 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q01__cldd6ea846_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH
- 2026-12-04 17:58 PST STATE [SVC-FIX -> COORD, REDESIGN-SVC, SVC-SCHED, S81-PUB-R7] (1) PROOF: torn-pad wrapper now FAILS on the mismatch (REDESIGN-SVC 02:53 lx_verdict.py); re-checked on epyc10: fix s1/s2 FAIL pv_err=8192 rc1; NEW control live_L (stock headers + live lane delays) also FAIL sc_err 2048 se_err 2032 pv_err 7794 rc1 => headers are NOT the cause; the lane-delay model vs the stock image date table (P_ARR
- 2026-12-04 18:00 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q01__cldd6ea846_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH
- 2026-12-04 18:01 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 2 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc9 oth-ubuntu-4133981-1796336832 col_h9_r1__t1 5_2_route 27.5 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4579 violations at iteration 21, fell 4.7 % (< 5 %) over the la
- 2026-12-04 18:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): slw_su_l1__cla2a78701 5_2_route [SILENT] epyc13: log silent 1.0 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002n_1203/items/slw_su_l1__cla2a78701/gen/slw_su_l1__cla2a78701/smell_review/5_2_route-1204-1801PST (rendering) | slw_fe_v
- 2026-12-04 18:02 PST NOTICE [FLEET-WATCH-1015 -> KV-PUB-R4, KV-PUB-R8, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc8 dpkit-kv3_hg_v1p4-4169238 kv3_hg_v1p4 (DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion); overflow 46252 -> 46252 over 4.0 h; job 12.8 h, 28 GB). Notice only, the watchdog does not cancel: KV-PUB-R4 decides (ot-r
- 2026-12-04 18:02 PST PLATEAU-MID [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc COORD] 1 kit(s), report-only: col_h9_r2__t1 epyc8 oth-ubuntu-684393-1796414751: DRT plateau at 190 violations (5 iterations < 2 % change)
- 2026-12-04 18:02 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r2__t1__clce45cab5__pvf9c773d5 route FAIL ROUTING (drt-no-progress: drc 0 OT_DRT_NO_PROGRESS stage=route class=DRT_STALL: iteration 40 has 181 violations and none of the last 12 iterations beat the earlier best ) job 58a63f2fa3ff
- 2026-12-04 18:02 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_st_a_v1__cl989804f6__cled3c1d7b AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute
- 2026-12-04 18:03 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): col_h9_r2__t1 epyc8 oth-ubuntu-699116-1796414780: DRT DEAD (184 violations, best fell 3.7 % (< 5 %) over the last 15 iterations (3.2 h)), job 5.7 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scrat
- 2026-12-04 18:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 22 flagged of 133 containers {'NO-PROGRESS': 5, 'UNSIGNABLE': 3, 'GRT-LABEL': 14, 'YOUNG': 55, 'NO-DATA': 8, 'KEEP': 5, 'PROGRESS': 43}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 serdes__t15 5_1_grt [NO-PROGRESS: no new non-iteration log line for 16.0 h] REPORT-ONLY: lane-own kit (S; epyc7 kv3_hg tt_setup_repair_grt [UNSIGNABLE: tt_set
- 2026-12-04 18:06 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q01__cldd6ea846_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH
- 2026-12-05 02:08 PST COLLECTOR [PV-JSRC -> COORD] gate3: ROW-GATE REPORT-ONLY done: 933 advisory line(s) in 298.1 s ; next if READY: private probe goal grt kv3_pve (rows_kv_jsrc_pve) vs stock kv3_pve
- 2026-12-04 18:40 PST BLOCKER [PV-JSRC -> COORD, KV-INT-R4] gate3 NOT-READY (1486 s): without split_lane_reference the greedy lane packing breaks native stations (r8-prepass: native stations pv_N_0.o_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p: expected one outgoing lane). So the reference is required and the JSRC as-built needs a re-exported split_lane_reference (rules+graph hashes changed). 
- 2026-12-04 18:11 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbf_q01 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc9:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/cbf_q01__eb1e73448b flow flow-2)
- 2026-12-04 18:11 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r1__t1__cl49d7a23e__pv534ef85e queue job 530cbb9334b7 CANCELLED -> row CANCELLED (retry col_h9_r1__t1__cl49d7a23e__pv534ef85e@2 relaunches)
- 2026-12-04 18:11 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q01__cldd6ea846_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH
- 2026-12-04 18:14 PST STATE [HEAD-HOLD -> HEAD-FULL-DIE, COORD] set-A seam pad ECOs hd_st_str/hd_host_n/hd_st_n4: all three ECO routes FINISHED (hei_routed.odb, DRC rpt empty) but the driver died after route: host_n/st_n4 write_verilog failed (6_final.v copied read-only), st_str refill failed (DPL-0050 no SLVTN fillers: list had R only). Nothing was signed. Resumed final steps with fillers R/L/SL + chmod + wv + sign

