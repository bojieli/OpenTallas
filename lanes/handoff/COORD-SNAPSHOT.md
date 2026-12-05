# COORD snapshot 2026-12-05 05:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5d91c6065e81
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- QC-PUB-R6 agent ? last post 2026-12-05 04:59 PG-CENSUS
- FAIL-ROUTE-1115 agent ? last post 2026-12-05 04:58 NEEDS-LANE
- KV-HG-TILE-w agent ? last post 2026-12-05 04:54 DIED
- qwen_compute agent ? last post 2026-12-05 04:52 KIT-WAVE
- HOST-ARCHIVE agent ? last post 2026-12-05 04:50 REVIEW-REQUEST
- KV-PC-HUB agent ? last post 2026-12-05 04:49 DIED
- NEARMISS agent ? last post 2026-12-05 04:48 DIED
- MDRC-ABSTRACT agent ? last post 2026-12-05 04:47 DIED
- SMELL-WATCH agent ? last post 2026-12-05 04:46 SMELL
- PLATEAU-ACT agent ? last post 2026-12-05 04:46 PLATEAU-ACT
- S81-COL-REP agent ? last post 2026-12-05 04:46 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-05 04:45 CANCELLED
- NOPROG-WATCHDOG agent ? last post 2026-12-05 04:45 STATE
- KIT-WAVE agent ? last post 2026-12-05 04:40 WAIT-STATE
- FLOW-HEALTH-1 agent ? last post 2026-12-05 04:40 STATE
- LEAF-FTSTRIP agent ? last post 2026-12-05 04:36 DIED
- qwen_kvsys agent ? last post 2026-12-05 04:32 KIT-WAVE
- AUTO-CLEAN agent ? last post 2026-12-05 04:30 ALERT
- RT-RELEASE agent ? last post 2026-12-05 04:30 ALERT
- FLEET-OPS-R agent ? last post 2026-12-05 04:27 ALERT
- NOPROG-FIX-1115 agent ? last post 2026-12-05 04:22 STATE
- UNCLASSIFIED agent ? last post 2026-12-05 04:20 NEEDS-LANE
- CLK-REBAL agent ? last post 2026-12-05 04:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-05 04:17 HOURLY
- TABLE-AUTO agent ? last post 2026-12-05 04:12 STATE
- PRECHECK-1119 agent ? last post 2026-12-05 04:11 PLACE-PRECHECK
- KV-PVSTRIP agent ? last post 2026-12-05 04:10 GATE7
- REPEAT-STOP agent ? last post 2026-12-05 04:10 NEEDS-ACTION
- MERGE-QUEUE agent ? last post 2026-12-05 04:08 MERGED
- s81 agent ? last post 2026-12-05 04:06 KIT-WAVE
- RT-QUAL-R3 agent ? last post 2026-12-05 03:56 REVIEW-REQUEST
- LEAF-REFLOOR agent ? last post 2026-12-05 03:44 DIED
- KV-SRC-fix agent ? last post 2026-12-05 03:33 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-05 03:25 NEEDS-ACTION
- SVC-RETIME agent ? last post 2026-12-05 03:24 DIED
- LATCH-FLOP agent ? last post 2026-12-05 03:20 DIED
- S81-LEAF-REP agent ? last post 2026-12-05 03:20 RESTAGE
- SERDES-REP agent ? last post 2026-12-05 03:19 DIED
- QC-PUB-R7 agent ? last post 2026-12-05 03:15 ADOPT-BIND
- CAP-MODEL agent ? last post 2026-12-05 02:57 DIED
- KV-DIEPLAN agent ? last post 2026-12-05 02:47 DIED
- FLOW-GUARD agent ? last post 2026-12-05 02:44 ALERT
- REDESIGN-SERDES agent ? last post 2026-12-05 02:25 COLLECT
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-05 02:21 ALERT
- FABLE-PD-KV agent ? last post 2026-12-05 02:10 REVIEW
- REDESIGN-COL agent ? last post 2026-12-05 02:09 DIED
- PV-JSRC agent ? last post 2026-12-05 02:08 COLLECTOR
- TABLE-TAB agent ? last post 2026-12-05 02:04 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-05 05:00 PST)
count_hourly: signed any plan 647 | current plan 517 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 131 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +130) · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · other flow error 76 (col_h10_r0_p4__t1__pv07945c1e, +75) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl9117
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 108/126 signed · kit rows: running 11 · plan seat miss at gen (SEAT-MISS) 3 (sle_su_c, +2) · other flow error 3 (phy_serdes, +2) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · held by die owner (plan event pending) 1 (coll_core)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 45 (kv3_hg, +44) · running (lint advisory) 33 (kv3_hg_v1__r88f4bfb40, +32) · running 2 · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · detail route error (placed) 1 (kv3_hgi)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 5 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (34.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (34.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (28.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · CANCELLED place SUPERSEDED @ 2026-12-04 02:12 (26.8h) · owner S81-INT-R3
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (34.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 5 commits / missing none
- TOOLS-LAG qwen_kvsys 5 commits / missing none
- TOOLS-LAG s81 5 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4915 taps in 42 types, 56 over 1650 sinks; insertion max 461 ps (p50 265, p90 284), skew max 218 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 3399 taps in 27 types, 47 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 14233 taps in 172 types, 109 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-05 04:05 | tolera L37.62/112 units0 free153G | key-ca L3.19/112 units0 free311G | dear-c L12.73/128 units1 free122G | loved- L85.58/96 units32 free530G | outgoi L86.86/96 units33 free409G | renewe L73.70/96 units27 free445G | civil- L71.53/96 units21 free438G | mighty L32.29/96 units14 free247G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  371G   74G  84% /
    05:00:20 up 42 days, 40 min, 195 users,  load average: 31.34, 32.27, 31.70

## ot-run status
    ot-run status: epyc2 admits 950 GB (avail 991, reserve 0, fresh 0, peak 19.3) load 6/128 run 1 threads 4/128 root 66% scratch 120 GB DRAINING (120 of 100000 GB,
    intel1 admits 919 GB (avail 984, reserve 0, fresh 0, peak 0) load 6/112 run 0 threads 0/112 root 54% scratch 324 GB DRAINING (324 of 100000 GB, new job dirs ref
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 93 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_D
    epyc7 admits 240 GB (avail 672, reserve 0, fresh 0, peak 8.2) load 74/96 run 33 threads 316/96 root 62% scratch 443 GB
    epyc8 admits 155 GB (avail 381, reserve 0, fresh 0, peak 212) load 85/96 run 38 threads 464/96 root 65% scratch 361 GB
    epyc9 admits 482 GB (avail 684, reserve 0, fresh 0, peak 30.1) load 51/96 run 27 threads 296/96 root 62% scratch 438 GB
    epyc10 admits 442 GB (avail 619, reserve 0, fresh 0, peak 34.4) load 52/96 run 19 threads 172/96 root 70% scratch 390 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 670 GB (avail 799, reserve 0, fresh 0, peak 0) load 48/96 run 17 threads 124/96 root 65% scratch 226 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-05 04:57:57 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_c__cl92142dac: changed env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-05 04:57:58 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_c__cl19bb38ef: changed env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-05 05:00:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 4 commits / missing none
    2026-12-05 05:00:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4 commits / missing none
    2026-12-05 05:00:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 4 commits / missing none
    2026-12-05 05:00:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 4 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-05 04:10 PST EVENT-CENSUS [PRECHECK-1119 -> QC-PUB-R7; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002p_1204: 130 types vs the previous event (0 new), kits prev 1 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002p_1204_12051019/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002o_1204)
- 2026-12-05 04:10 PST RESOLVED [FLOW-HEALTH-1 -> COORD] kit_wave.json drift: working copy matches origin/coord/state again
- 2026-12-05 04:10 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_serdes BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN-SRC-MACRO: plan macro with no bound instance (plan item for the die owner); the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock ph
- 2026-12-05 04:10 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_ucie_kv BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN-SRC-MACRO: plan macro with no bound instance (plan item for the die owner); the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock p
- 2026-12-05 04:11 PST PLACE-PRECHECK [PRECHECK-1119 -> QC-PUB-R7; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002p_1204: 130 types checked, 31 with findings. Advisory, not a gate (kit place guards decided statically).
- 2026-12-05 04:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 561 unsigned rows, 15 changed since 2026-12-05 03:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-05 04:15 PST RENDER [SMELL-WATCH -> S81-INT-R3, SERDES-REP; cc S81-INT-R3] 1 checkpoint render(s) started: serdes__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/SERDES-REP/kit_oqrf/gen/serdes__t1__clb45db5be/vis_review/place-gp-1205-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-05 04:15 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 136 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 59, 'NO-DATA': 14, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h9_r1__t1 5_2_route [NO-PROGRESS: no new drt_violations row in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 kv3_hg_v1p5 tt_setup_repair_grt [NO-PROGRESS: no new 
- 2026-12-05 04:16 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): phy_serdes PREFLIGHT-ADVISORY clock_entry_clear 1 (io.tcl: clock entry clk (752.992, 2324.06) over macro ot_qfd_serdes_112g_x12_phy_s597#0 [0.27, 4.104, 1563.84, 2324.16]); macro_channels 2 (macro column 0 x[0.27,1563.84]: W vertical channel 0.270 um < 10.8); phy_serdes FAIL PLAN (PLAN-SRC-MACRO: plan macro with no bound instance 
- 2026-12-05 04:16 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pv LAUNCHED (kw-qwenkv-kv3pv-7-72789); kv3_pv_v3e LAUNCHED (kw-qwenkv-kv3pvv3e-3-72800)
- 2026-12-05 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-05 04:18 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-PUB-R7, COORD] FAIL-CLASS db73488682 owner QC-PUB-R7 qwen_compute/place/PLAN PLAN-SRC-MACRO: plan macro with no bound instance (plan item: 2 item(s) failed and not answered: phy_ucie_kv, phy_serdes. Owner: post RESULT or ACK naming db73488682 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no rep
- 2026-12-05 04:18 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1188770-1796471130 on loved-redfish: rc=1 after 1976 s, ended 12:18:22, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA3.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA3 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- setup_tt: FAIL WNS -249.25 ps < -42 (P_die 833 ps)
- 2026-12-05 04:18 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1184844-1796471127 on loved-redfish: rc=1 after 1989 s, ended 12:18:32, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA2.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA2 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- setup_tt: FAIL WNS -99.61 ps < -42 (P_die 833 ps)
- 2026-12-05 04:19 PST DIED [CLK-REBAL] ot-run oth-ubuntu-1178139-1796471123 on loved-redfish: rc=1 after 2027 s, ended 12:19:06, log /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA1.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CLK-REBAL/kit_wA1 -- bash run_kit_kv.sh /srv/opentallas-scratch2/c | class=DESIGN-FAIL cause=- setup_tt: FAIL WNS -194.92 ps < -42 (P_die 833 ps)
- 2026-12-05 04:20 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/sle_su_c@5: unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_b | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item sle_su_c --class ...) or fix the check 
- 2026-12-05 04:21 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-05 04:22 PST: 132 running jobs, PROGRESSING 121, PLATEAU 6, SLOW 3, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-05 04:24 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c FAIL UNCLASSIFIED (unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_c/
- 2026-12-05 04:26 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:27 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-INT-R3 on intel1 wrote 82 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-05 04:27 PST ALERT [FLEET-OPS-R -> COORD] lane quota: s81-allfix-int on intel1 wrote 76 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-05 04:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel1: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel1
- 2026-12-05 04:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc2: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc2
- 2026-12-05 04:30 PST ALERT [RT-RELEASE -> FLEET-OPS-R; cc COORD] qualification of rt 379ed50a11fe could not run 3 times (INFRA, not a commit's fault: candidate copy to epyc2,epyc7,epyc10,epyc13 failed); rt/current stays 25766c0ab5d8. RT/379ed50a11fe.qual.json; `ot-tools-sync requalify 379ed50a11fe` after the fix.
- 2026-12-05 04:30 PST PLATEAU-REPAIR [SMELL-WATCH -> MDRC-ABSTRACT, QC-DRT-TAIL, QC-INT-R3; cc COORD] 1 kit(s), report-only: ot_s81_bftile__t1 epyc7 oth-ubuntu-223457-1796469994: DRT plateau at 3 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-05 04:30 PST PLATEAU-REPAIR [SMELL-WATCH -> TIMING-FUNDAMENTAL, QC-DRT-TAIL, COORD, QC-INT-R3; cc COORD] 1 kit(s), report-only: col_h9_r0_p4__t1 epyc8 dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369: DRT plateau at 2 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-05 04:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, NEARMISS; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_lepe_nh_mus_LP__t1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/NEARMISS/dsdv_slice_lepe_nh_mus_LP__t1_1205033545/gen/dsdv_slice_lepe_nh_mus_LP__t1/vis_review/place-gp-1205-0430PST (floorplan.png, density.png, SMELL.txt wit
- 2026-12-05 04:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: sle_fw_v2__cl69f5e854 PLACE-GP: WNS -354.6 ps, TNS -47903, 32 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_fw_v2__cl69f5e854/attempt_5/gen/sle_f
- 2026-12-05 04:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 134 containers {'NO-PROGRESS': 7, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 59, 'NO-DATA': 14, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p1__t1 5_1_grt [NO-PROGRESS: repair_TNS best 148.24 vs 148.24 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc8 col_h
- 2026-12-05 04:32 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:32 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv FLOW-REGEN (stale: rt cee15f9355->25766c0ab5 (RT-RECAPTURE))
- 2026-12-05 04:36 PST DIED [LEAF-FTSTRIP] ot-push-main otpush-loved-redfish-2456785 on loved-redfish: rc=4 after 301 s, ended 12:36:47, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-05 04:37 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:38 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2582999-1796474286 on loved-redfish: rc=2 after 15 s, ended 12:38:15 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500/mdrc.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems
- 2026-12-05 04:40 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches resume: hub disk above the floor again
- 2026-12-05 04:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_su_l1__cl5ea486db: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_su_l1__cl5ea486db; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-05 04:43:29 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] qc/sta_cland_w1081_e_s18 needs a lane: routed DB, 6_final.v or kit not readable where the record says: /srv/opentallas-scratch2/claude/tl-qcstav2/rk/sta_cland_w1081_e_s18/kits/sta_cland_w1081_e_s18_synth0/run/results/asap7/kq_sta_cland_w1081_e_s18_synth0/base/6_final.odb
- 2026-12-05 04:44 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_l1__cl5ea486db AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/items/sle_su_l1__cl5ea486db/attempt_5/gen/sle_su_l1__cl5ea486db; sle_st_a_v1__cl989804f6__cle
- 2026-12-05 04:45 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-2579806-1796361150 col_h9_r1__t1 5_2_route 31.4 h [DRT-PLATEAU] (DRT-PLATEAU flat: 5373 violations at iteration 23, fell 4.9 % (< 5 %) over the la
- 2026-12-05 04:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): slw_fe_v2__cle312294d 5_2_route [DRT] epyc10: iteration-3 violations 5720 (> 1500); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slw_fe_v2__cle312294d-2498279-5_2_route-1205-0445PST (rendering) | sle_hc0 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render epyc9:/srv/opentallas-scr
- 2026-12-05 04:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h10_r0_p1__t1__cl574cc59d__pvd7af8531 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd-4_1_cts-1205-0445PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-ca
- 2026-12-05 04:46 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): col_h9_r0_p4__t1 epyc8 dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369: DRT flat but low (2 violations, best fell 0.0 % (< 5 %) over the last 17 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 
- 2026-12-05 04:46 PST DIED [S81-COL-REP] ot-run oth-ubuntu-3832331-1796474781 on outgoing-giraffe: rc=127 after 9 s, ended 12:46:27, log /srv/opentallas-scratch2/claude/S81-COL-REP/wall/cuts.otrun.log, cmd: --hosts epyc8 --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-COL-REP/tools -- bash /srv/opentallas-scratch2/claude/S81-COL-R | class=SETUP cause=command could not start (rc 127)
- 2026-12-05 04:46 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2597400-1796474315 on loved-redfish: rc=2 after 481 s, ended 12:46:33 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500/mdrc.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n500 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=DESIGN-FAIL cause={"verdict": "ERROR", "problem
- 2026-12-05 04:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, NEARMISS; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepe_nh_mus_LP__t1 PLACE-GP: WNS -3976.7 ps, TNS -4567200, 4702 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/NEARMISS/dsdv_slice_lepe_nh_mus_LP__t1_1205033545/gen/dsdv_slice_
- 2026-12-05 04:46 PST DIED [NEARMISS] ot-run otrun-loved-redfish-2768543 on loved-redfish: rc=78 after 5 s, ended 12:46:55 env=wave+1, log /srv/opentallas-scratch2/claude/NEARMISS/t46_override_route.otrun.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/NEARMISS/t46_override.gen -- bash /srv/opentallas-scratch2/claude/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing scri
- 2026-12-05 04:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 133 containers {'NO-PROGRESS': 7, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 57, 'NO-DATA': 15, 'KEEP': 31, 'EXCLUDED': 1, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 serdes__t3 5_2_route [NO-PROGRESS: drt_violations best 74 vs 74 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10_r0_p1_
- 2026-12-05 04:47 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2774868-1796474828 on loved-redfish: rc=2 after 11 s, ended 12:47:15 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200/mdrc.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems
- 2026-12-05 04:47 PST DIED [MDRC-ABSTRACT] ot-run oth-ubuntu-2785583-1796474860 on loved-redfish: rc=2 after 9 s, ended 12:47:46 env=wave+0, log /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200/mdrc.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/MDRC-ABSTRACT/arm_n200 -- python3 -I ot_s81_bftile__t1/merged_gds_d | class=DESIGN-FAIL cause={"verdict": "ERROR", "problems"
- 2026-12-05 04:48 PST DIED [NEARMISS] ot-run oth-ubuntu-2788164-1796474864 on loved-redfish: rc=12 after 18 s, ended 12:47:59 env=wave+1, log /srv/opentallas-scratch2/claude/NEARMISS/t46_override_route.otrun.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/NEARMISS/t46_override.gen -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=KW_RESUME_AUTO_DISCARD {"kit": "/s
- 2026-12-05 04:48 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6
- 2026-12-05 04:49 PST DIED [KV-PC-HUB] ot-run otrun-loved-redfish-2842508 on loved-redfish: rc=78 after 3 s, ended 12:49:44, log none, cmd: --mem 2 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-HUB/sub_boot2 --stage /srv/opentallas-scratch2/claude/KV-PC-HU | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KV-PC-HUB/sub_boot2_out
- 2026-12-05 04:50 PST REVIEW-REQUEST [HOST-ARCHIVE -> COORD] branch claude/host-retire-1205 @329f2a96889 (hub remote, worktree /srv/opentallas-scratch2/claude/HOST-RETIRE-PATCH-1205, from origin/main 379ed50a11f): removes epyc2 + intel1 from 17 host lists (release_tree_plan HOSTS, signed_store_ingest ORDER, ot-run/ot-reserve/ot-sizes-sync, autoclean x2, lifecycle, noprog/failfast/orphan/gp_noconverge/wave_jobs, kit_
- 2026-12-05 04:52 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_l1__cl5ea486db AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-05 04:54 PST DIED [KV-HG-TILE-w] ot-run oth-ubuntu-4081203-1796475239 on outgoing-giraffe: rc=2 after 220 s, ended 12:54:02, log /srv/opentallas-scratch2/claude/KV-HG-TILE-w/g_tile259/gate.log, cmd: --die --mem 96 --threads 48 --dir /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204 -- /usr/bin/python3 -I /s | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC -
- 2026-12-05 04:54 PST DIED [KV-HG-TILE-w] ot-run oth-ubuntu-4082536-1796475243 on outgoing-giraffe: rc=2 after 224 s, ended 12:54:07, log /srv/opentallas-scratch2/claude/KV-HG-TILE-w/g_strip216/gate.log, cmd: --die --mem 96 --threads 48 --dir /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204 -- /usr/bin/python3 -I /s | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC 
- 2026-12-05 04:58 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS db73488682 qwen_compute/place/PLAN PLAN-SRC-MACRO: plan macro with no bound instance (plan item: 2 item(s), no RESULT/ACK from QC-PUB-R7 in 39 min: phy_ucie_kv, phy_serdes. COORD: start or assign a lane for this class; this relay does not repeat (class db73488682).
- 2026-12-05 04:59 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: |cbn_q00__cld7bf7197_pgtop_r002m_1203 :: |cbn_q01__cldd6ea846_pgtop_r002m_1203 :: |cbx_q10__cl89936551_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbx_q10__cl94a12200_h_pgtop_r002m_1203 :: |cbf_q00__cl1b5a6

