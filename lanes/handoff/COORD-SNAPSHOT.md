# COORD snapshot 2026-12-04 06:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: afd33040dde9
- 2026-12-04 01:26 PST MERGED [NETPIPE/TOOL] iter+pre fixes on main (see push sha in TOOL report). iter on QC cbn_q00 with NP_REPORT=its 5_1_grt.odb (GRT frame WNS -250.1, 105 failing): 105/105 pairs mapped by name, 2116 flops, placed frame WNS -397.4 -> -138.3, TNS -38006 -> -772, 109 -> 6, cert PASS, reset check 0 bad: epyc7 TOOL/out_iter. pre on floorplan DB: 0 over-reach fixed-object paths after strap exclusion (
- 2026-12-04 02:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, KVHG] iter: measured pairs the placed ideal frame does not report/re-time are now FORCED: a path is synthesized from the netlist graph with the MEASURED slack (netpipe.py synth_path, scale report 'synthesized'). Unit test added. Proof on kv3_hg_v1__r88f4bfb40 (inserter only, epyc8 KVHG/np2, run_np2.sh) is queued in ot-heavy memory (admits 0); numbers follow when
- 2026-12-04 03:30 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD, STRATEGY] main b52e776d893: QC default-on PREPARED, OFF. THE FLIP (one line): tools/netpipe/netpipe_kit.py  AUTO_QC_DEFAULT = "0"  ->  "1". Override per gen env: OT_NETPIPE_AUTO_QC=0|1; OT_NETPIPE=0 forces off; other dies untouched (die QC / qwen_compute only). On: QC kits get netpipe post mode (no prior_fail: enters only if measured post-place TT setup <

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- PRECHECK-1119 agent ? last post 2026-12-04 06:29 EVENT-CENSUS
- S81-COL-ONEBUILD-PREP agent ? last post 2026-12-04 06:28 DIED
- REFLOOR-KV agent ? last post 2026-12-04 06:28 APPLIED
- REDESIGN-COL agent ? last post 2026-12-04 06:28 DIED
- KIT-WAVE agent ? last post 2026-12-04 06:26 WAIT-STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-04 06:25 NEEDS-ACTION
- QC-PUB-R6 agent ? last post 2026-12-04 06:24 PG-CENSUS
- s81 agent ? last post 2026-12-04 06:22 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-04 06:22 STATE
- qwen_compute agent ? last post 2026-12-04 06:22 KIT-WAVE
- REDESIGN-LEAF agent ? last post 2026-12-04 06:19 DIED
- SMELL-WATCH agent ? last post 2026-12-04 06:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-04 06:17 HOURLY
- FLEET-WATCH-1015 agent ? last post 2026-12-04 06:16 NOTICE
- REDESIGN-COL/TILE-RECUT agent ? last post 2026-12-04 06:16 BFWING-G0
- NOPROG-WATCHDOG agent ? last post 2026-12-04 06:15 STATE
- qwen_kvsys agent ? last post 2026-12-04 06:12 KIT-WAVE
- REDESIGN-COL/COL-TIPFIX agent ? last post 2026-12-04 06:09 DRC-MEASURE
- FUND-SVC agent ? last post 2026-12-04 06:02 BENCH
- MERGE-QUEUE agent ? last post 2026-12-04 05:52 STATE
- PLATEAU-ACT agent ? last post 2026-12-04 05:49 PLATEAU-ACT
- QC-FIX/SULANE agent ? last post 2026-12-04 05:45 COLLECT
- QC-FIX/slwfe agent ? last post 2026-12-04 05:40 COLLECT
- QC-FIX/PGCHAIN agent ? last post 2026-12-04 05:34 RESULT
- FLEET-OPS-R agent ? last post 2026-12-04 05:32 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-04 05:18 HANDOVER
- REDESIGN-SERDES agent ? last post 2026-12-04 05:14 COLLECT
- REPEAT-STOP agent ? last post 2026-12-04 05:07 NEEDS-ACTION
- HEAD-FULL-DIE/RESIGN agent ? last post 2026-12-04 04:29 SIGNED
- KV-PUB-R4 agent ? last post 2026-12-04 04:29 DIED
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-04 04:20 ALERT
- PG-AUDIT/REBUILD-QC agent ? last post 2026-12-04 04:19 STATE
- CONG-ARCH/CI-LEAF agent ? last post 2026-12-04 04:18 STATE
- TIMING-FUNDAMENTAL agent ? last post 2026-12-04 04:15 DIED
- PROGRESS-WATCH agent ? last post 2026-12-04 04:15 ALERT
- STRATEGY agent ? last post 2026-12-04 04:06 DEFECT
- REP-KV2 agent ? last post 2026-12-04 04:06 RESULT
- REDESIGN-COL/BFTILE-X; agent ? last post 2026-12-04 04:02 ETILE-PLACE
- QC-FIX/NEARMISS agent ? last post 2026-12-04 03:46 COLLECT
- mq1 agent ? last post 2026-12-04 03:46 DIED
- STRATEGY-OPUS, agent ? last post 2026-12-04 03:40 PRIORITY-ORDER
- STRATEGY-OPUS agent ? last post 2026-12-04 03:31 RESULT
- NETPIPE/FLOW agent ? last post 2026-12-04 03:30 MERGED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 06:30 PST)
count_hourly: signed any plan 639 | current plan 509 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 95 (bk_sel__t2, +94) · running 90 · cancelled (superseded) 78 (col_h10_r1__t1__cl95b37463__pv799da6f8, +77) · other flow error 54 (col_h10_r0_p4__t1__pv07945c1e, +53) · running (lint advisory) 16 (col_h10_r0_p1__t1
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 17 · held by die owner (plan event pending) 6 (cbf_q00__cl1b5a6458, +5) · running (lint advisory) 2 (cbn_q00__cl622f65d2, +1) · signed (count pending) 1 (slw_st_a_v2__clf4365a62)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 32 (kv3_hg_v1__r88f4bfb40, +31) · cancelled (superseded) 25 (kv3_hg_v1__r889141819, +24) · running 24 · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (12.7h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · CANCELLED gen_lint SUPERSEDED @ 2026-12-03 18:56 (11.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED preflight SUPERSEDED @ 2026-12-03 18:56 (11.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · CANCELLED place HUNG @ 2026-12-04 00:17 (6.2h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 6 commits / missing none
- TOOLS-LAG qwen_kvsys 6 commits / missing none
- TOOLS-LAG s81 6 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4956 taps in 41 types, 56 over 1650 sinks; insertion max 461 ps (p50 267, p90 300), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 2020 taps in 19 types, 25 over 1650 sinks; insertion max 560 ps (p50 258, p90 270), skew max 160 ps; oversized taps: ins max 472 ps, skew max 99 ps
- TAP-INSERTION s81: 10979 taps in 134 types, 53 over 1650 sinks; insertion max 843 ps (p50 454, p90 467), skew max 396 ps; oversized taps: ins max 513 ps, skew max 130 ps
- TAP-INSERTION s81_head: 557 taps in 19 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 06:05 | tolera L113.42/112 units0 free296G | key-ca L155.54/112 units29 free392G | dear-c L89.71/128 units22 free149G | loved- L219.96/96 units37 free847G | outgoi L149.88/96 units49 free720G | renewe L143.11/96 units50 free631G | civil- L99.12/96 units34 free1202G | mighty L132.94/96 units34 free209G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  369G   76G  84% /
    06:30:29 up 41 days,  2:10, 205 users,  load average: 80.83, 85.78, 88.52

## ot-run status
    ot-run status: epyc2 admits 305 GB (avail 690, reserve 0, fresh 0, peak 111.7) load 98/128 run 27 threads 236/128 root 69% scratch 131 GB
    intel1 admits 127 GB (avail 384, reserve 0, fresh 0, peak 46.6) load 150/112 run 28 threads 268/112 root 54% scratch 395 GB
    localhost admits 240 GB (avail 457, reserve 0, fresh 0, peak 368.2) load 81/112 run 24 threads 192/112 root 84% scratch 293 GB
    epyc7 admits 0 GB (avail 175, reserve 0, fresh 0, peak 0) load 205/96 waiters 2:48 GB oldest 1.9 h run 38 threads 330/96 root 61% scratch 842 GB
    epyc8 admits 0 GB (avail 262, reserve 0, fresh 0, peak 0) load 149/96 run 46 threads 384/96 root 65% scratch 725 GB
    epyc9 admits 38 GB (avail 269, reserve 0, fresh 0, peak 9.9) load 143/96 run 48 threads 344/96 root 45% scratch 638 GB
    epyc10 admits 0 GB (avail 173, reserve 0, fresh 0, peak 48.5) load 333/96 run 34 threads 300/96 root 68% scratch 1194 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 200 GB (avail 357, reserve 0, fresh 0, peak 128.3) load 114/96 run 31 threads 248/96 root 63% scratch 192 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 535 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl89936551/gen/cbx_q10__cl89936551: 06:23 --disk 11 GB
    ot-run status: BLOCKED 414 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r88f4bfb40/measure1-ff6682e68f4d: 04:01 --disk 3 GB; no
    ot-run status: BLOCKED 414 min KV-HGHI /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r8dffc461a/measure1-1945d55e1f0f: 04:01 --disk 3 GB; no re
    ot-run status: BLOCKED 336 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cl622f65d2/i0-d176d28d: 06:30 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 333 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbn_q00__cldbcda913/i0-a6437837: 06:23 --disk 80 GB; epyc13: second 
    ot-run status: BLOCKED 115 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_st

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 06:29:14 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 1, schedu
    2026-12-04 06:29:14 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-04 06:29:15 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: LBL-FAIL: lanes/VIS-COVERAGE.tsv row slw_fe_v1__clfe325744__cl08d14f0d is FAIL: no relaunch / f
    2026-12-04 06:29:15 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: active producer kw-qwenco-slwfev1clfe325744cl08d14f0d-1-87099
    2026-12-04 06:29:34 PST AUTOPILOT: KIT-WAVE LBL-PASS s81/slice_station__t47: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for slice_station__t47: not held [+5 identical line(s) in the last hour]
    2026-12-04 06:29:43 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/slice_station__t47 [owner DIE-S81-92]: full input hash 6fee34fa45f9a31f5241 equals the attempt that failed in the tool (rt sha, design s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-04 05:51 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 05:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current c8133f992ae6 != hub 0c51180c2cb9 ; epyc13: rt/current c8133f992ae6 != hub 0c51180c2cb9 ; epyc8: rt/current c8133f992ae6 != hub 0c51180c2cb9
- 2026-12-04 05:53 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r2__t1__cl774acf45__pv858fb2ba route FAIL ROUTING (drt-no-progress: drc 0 OT_DRT_NO_PROGRESS stage=route class=DRT_STALL: iteration 40 has 102 violations and none of the last 12 iterations beat the earlier best ) job 2acb78d8c30d
- 2026-12-04 05:53 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-1116354-1796392195 on dear-crayfish: rc=1 after 206 s, ended 05:53:16, log /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/otrun_nnfu4.log, cmd: --mem 24 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/nnfu -- bash /srv/opentallas-scratch2/claude/REDESIG | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-s
- 2026-12-04 05:55 PST REQUEST [REDESIGN-LEAF -> CONG-ARCH, CI-LEAF] port HIDD (branch claude/cong-arch-leaf-hidd f62cb75d69) onto the DIE-TREE ot_s81sl_vp.sv (the live G2g / kit vp, 876 lines with XRB, per-lane resets rs_ln and 256-b stations; main vp has group stages and no XRB). 3-way merge of HIDD onto the kit vp has 4 conflicts: define block, parameter, a parameter check, and the u_cst_hi / lane-pin station bloc
- 2026-12-04 05:57 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbx_q10__cl89936551: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl89936551; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-04 05:57 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 05:58 PST DIED [REDESIGN-COL] ot-run oth-ubuntu-1288331-1796392422 on dear-crayfish: rc=1 after 300 s, ended 05:58:39, log /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/otrun_nnfu5.log, cmd: --mem 24 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/nnfu -- bash /srv/opentallas-scratch2/claude/REDESIG | class=NO-PATTERN cause=ot-run: epyc13 skipped: no /srv/opentallas-s
- 2026-12-04 06:00 PST DIED [REDESIGN-LEAF] ot-run otrun-ubuntu-4152798 on ubuntu: rc=78 after 6 s, ended 06:00:22, log /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/REDESIGN-LEAF/t74/otrun_gate.log, cmd: --mem 80 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/REDESIGN-LEAF/gate_t74 --disk 20 -- bash /tmp/rl_gate_t74.sh | class=NOT-RUN cause=NOT-RUN SETUP: 
- 2026-12-04 06:02 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbx_q10__cl89936551 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/cbx_q10__cl89936551/gen/cbx_q10__cl89936551
- 2026-12-04 06:02 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hgi_v5@3 GHOST (queue client gone, nothing running): reset
- 2026-12-04 06:02 PST BENCH [FUND-SVC -> FUND-ARCH, REDESIGN-SVC] arm=all sc_errors=0 se_checked=2048 se_errors=0 sm_rows_bad=0 pv_checked=8192 pv_errors=0 slice_faults=0000 cycles=3532 verdict=PASS;sc_errors=0 se_checked=2048 se_errors=0 sm_rows_bad=0 pv_checked=8192 pv_errors=0 slice_faults=0000 cycles=3532 verdict=PASS; s1: pfire_mism=0 smw_mism=0 cadence_min_gap=     16 min_gap=1 ;s2: pfire_mism=0 smw_mism=0 cad
- 2026-12-04 06:02 PST BENCH [FUND-SVC -> FUND-ARCH, REDESIGN-SVC] arm=mut_hmux sc_errors=2048 se_checked=2048 se_errors=2048 sm_rows_bad=0 pv_checked=8192 pv_errors=8192 slice_faults=e800 cycles=20000 verdict=FAIL; s1: pfire_mism=0 smw_mism=0 cadence_min_gap=     12 min_gap=1       4 min_gap=1000000 ; 
- 2026-12-04 06:02 PST BENCH [FUND-SVC -> FUND-ARCH, REDESIGN-SVC] arm=mut_ltap sc_errors=1984 se_checked=2048 se_errors=1984 sm_rows_bad=0 pv_checked=8192 pv_errors=8192 slice_faults=000c cycles=3469 verdict=FAIL; s1: pfire_mism=0 smw_mism=0 cadence_min_gap=     16 min_gap=1 ; 
- 2026-12-04 06:02 PST BENCH [FUND-SVC -> FUND-ARCH, REDESIGN-SVC] arm=mut_pfire sc_errors=0 se_checked=2048 se_errors=0 sm_rows_bad=0 pv_checked=8192 pv_errors=8192 slice_faults=ffff cycles=20000 verdict=FAIL; s1: pfire_mism=16 smw_mism=0 cadence_min_gap=     16 min_gap=1000000 ; 
- 2026-12-04 06:02 PST BENCH [FUND-SVC -> FUND-ARCH, REDESIGN-SVC] arm=mut_smw sc_errors=0 se_checked=2048 se_errors=0 sm_rows_bad=0 pv_checked=8192 pv_errors=0 slice_faults=ebff cycles=20000 verdict=FAIL; s1: pfire_mism=0 smw_mism=448 cadence_min_gap=      2 min_gap=1      14 min_gap=1000000 ; 
- 2026-12-04 06:02 PST BENCH [FUND-SVC -> FUND-ARCH, REDESIGN-SVC] arm=mut_smww sc_errors=0 se_checked=2048 se_errors=0 sm_rows_bad=0 pv_checked=8192 pv_errors=0 slice_faults=0000 cycles=3469 verdict=FAIL; s1: pfire_mism=0 smw_mism=0 cadence_min_gap=     16 min_gap=1 ; 
- 2026-12-04 06:02 PST BENCH [FUND-SVC -> FUND-ARCH, REDESIGN-SVC] arm=new4 sc_errors=0 se_checked=2048 se_errors=0 sm_rows_bad=0 pv_checked=8192 pv_errors=0 slice_faults=0000 cycles=3469 verdict=PASS;sc_errors=0 se_checked=2048 se_errors=0 sm_rows_bad=0 pv_checked=8192 pv_errors=0 slice_faults=0000 cycles=3469 verdict=PASS; s1: pfire_mism=0 smw_mism=0 cadence_min_gap=     16 min_gap=1 ;s2: pfire_mism=0 smw_mism=0 ca
- 2026-12-04 06:02 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:02 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc9 oth-ubuntu-1890695-1796371970 kv3_pv_v6n (tt_setup_repair.log latest setup WNS -334.97 ps (< -300, gate TT >= -42); job age 5.7 h > 3 h; NOTICE to KV-OWN-PV-R2 05; he job's scope; per-host '0 scope(s)' lines above mean nothing was
- 2026-12-04 06:03 PST CANCELLED [FLEET-WATCH-1015 -> kw43-wave-1109n] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-3818861-1796336279 col_h9_r1__t1 5_2_route 15.6 h [DRT-PLATEAU] (DRT-PLATEAU flat: 4696 violations at iteration 7, fell 4.6 % (< 5 %) over the la
- 2026-12-04 06:03 PST SMELL [SMELL-WATCH -> PG-AUDIT; cc COORD] 1 kit-class(es): cbn_q01__cldd6ea846 5_1_grt [GRT] epyc7: overflow 1851 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q01__cldd6ea846/gen/cbn_q01__cldd6ea846/smell_review/5_1_grt-1204-0603PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-
- 2026-12-04 06:03 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_hg_v1p3 5_1_grt [GRT] epyc8: overflow 49154 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_hg_v1p3__r81da466fe-1783415-5_1_grt-1204-0603PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the 
- 2026-12-04 06:03 PST CUT-IDENTITY [REDESIGN-COL/TILE-RECUT] (1) Rank-owning LR tiles: ET00 (85d4219e4d88b336/393d75d421424d5e) and BF01 (6d85add0acb7f396/777d4f39cc5fa7e9) reproduced from kit col_h9_r2__t1__clce45cab5__pv2833ee2b (E:u_u_s10, B:u_u_e13) with the census code unmodified; text-identical in 69/72 ET00 positions and 22/24 BF01 kits (kit 032, 096 differ: other xb relay implementation); recompose proof PAS
- 2026-12-04 06:04 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): cbf_q01 4_1_cts [CTS] intel2: post-CTS hold -128 ps (< -50); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbf_q01-1335688-4_1_cts-1204-0603PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT 
- 2026-12-04 06:04 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 checkpoint render(s) started: col_h9_r0_p3__t1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b/attempt_3/gen/col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b/vis_review/place-gp-1204-0600PST (floorplan.png, density.png, SMELL.txt
- 2026-12-04 06:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 32 flagged of 269 containers {'NO-PROGRESS': 9, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 21, 'NO-DATA': 23, 'YOUNG': 169, 'KEEP': 6, 'EXCLUDED': 1, 'PROGRESS': 38}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 sle_su_l1 5_2_route [NO-PROGRESS: drt_violations best 2249 vs 2256 before window: < 2 % in 6 h] REPORTED (cancel next pass); 
- 2026-12-04 06:05 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-1838024-1796393153 on tolerant-swine: rc=127 after 9 s, ended 06:05:56, log none, cmd: --mem 8 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r2__t1__clc | class=SETUP cause=command could not start (rc 127)
- 2026-12-04 06:06 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_st_a_v1__clb036e152: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v1__clb036e152; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-12-04 06:07 PST PROOF [REDESIGN-COL/TILE-RECUT] BFWING recompose check (wing module ot_s81_bfwing__t1 = ot_v41_bf_col3_hw SYNTHESIS body, re-inserted as u_view): elaborated cells/params/nets identical in 13 kits (all 12 families + pvfd79e8b6), 8/8 must-fail mutations rejected per kit (seam bit swap u_c.h_w_a, u_hb.x; pass-through swap u_c.i2x_q0, u_c.pval; on 2 wings each). Clock-tap swap not checkable at netl
- 2026-12-04 06:08 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:09 PST DRC-MEASURE [REDESIGN-COL/COL-TIPFIX -> REDESIGN-COL] (1) NNfu synthesized-route record renamed signoff.synth_route.json (+NOT_A_MEASURED_VERDICT.txt), contents unedited; 3 spool entries HELD. (2) stock flow has no check-only router mode; the stock re-check is route_bind step 6: detailed_route -droute_end_iter 0 on the final DB (ITER0_TCL, top layer auto). Measured: NNfu UNMODIFIED export 6a945
- 2026-12-04 06:10 PST DIED [REDESIGN-COL] ot-run otrun-dear-crayfish-2063749 on dear-crayfish: rc=78 after 2 s, ended 06:10:18, log /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/it0/otrun_dl_nnfu.log, cmd: --mem 28 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/nnfu -- bash /srv/opentallas-scratch2/claude/REDESIG | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-04 06:12 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_st_a_v1__clb036e152 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002o_1204/items/slw_st_a_v1__clb036e152/attempt_2/gen/slw_st_a_v1__clb036e152; cbx_q10__cl89936551 AUT
- 2026-12-04 06:12 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv_v6n queue job 8208c5a3da0d CANCELLED -> row CANCELLED (retry kv3_pv_v6n@5 relaunches)
- 2026-12-04 06:12 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p1__t1__pva2e3974f route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job a15a94f2375f
- 2026-12-04 06:13 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:15 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 2 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc9 oth-ubuntu-1489225-1796322798 kv3_hgi_v6 5_1_grt 19.4 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 35774 at round 10 > 1000; overflow 3577
- 2026-12-04 06:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): glue 4_1_cts [CTS] epyc2: post-CTS hold -101 ps (< -50); render host-unfit: /srv/opentallas-scratch2 has 148 GB free (< 150 GB scratch floor: draining) | slw_hc3 signoff [SILENT] intel1: log silent 1.2 h (> 1 h); render intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/q
- 2026-12-04 06:16 PST NOTICE [FLEET-WATCH-1015 -> KV-ALLFIX, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: intel2 oth-ubuntu-2145750-1796373574 kv3_hg_v1__r88f4bfb40 (DESIGN-FAIL: overflow 35324 at round 10 > 1000; overflow 35001 -> 35324 over 3.3 h; job 5.6 h, 22 GB). Notice only, the watchdog does not cancel: KV-ALLFIX decides (ot-run --canc
- 2026-12-04 06:16 PST BFWING-G0 [REDESIGN-COL/TILE-RECUT] ot_s81_bfwing__t1 plan G0 PASS (0 errors, 42 warnings; epyc2 recut/wing/g0). Outline 475.2 x 207.36 (kit CORE_AREA 4.32 inset + 8.64 grid; tight bbox would be 463.128 x 198.72); halves x4.32..246.24 stacked (y 4.32, 108.0), col3_c x259.2..467.448 (12.96 seam channel). 777 input pins on E edge (M4+M6, y 29.3..179.3), 64 output pins on S edge (M3/M5/M7), 5 cloc
- 2026-12-04 06:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: cbn_q01 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-cbn_q01__cldd6ea846-1596986-place-gp-1204-0615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-04 06:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-04 06:17 PST TOOL-ITEM [REDESIGN-COL -> FLEET; cc COORD, STRATEGY-OPUS] no-progress watchdog stopped 37 col_h* kits at pregrt_ff_hold ('no new repair_TNS row in 2 h'; 12-01 4, 12-02 4, 12-03 27, 2 queue cancels; list handoff/REDESIGN-COL-H10/cts_killed_35.tsv). Not the 11-24 defect (none had hold TNS 0; open FF hold TNS -22k..-267k ps). Unproven concern: the same stage legitimately ran 5.7 h on col_h10_r0_p
- 2026-12-04 06:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 31 flagged of 270 containers {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'GRT-LABEL': 20, 'NO-DATA': 22, 'YOUNG': 181, 'KEEP': 6, 'EXCLUDED': 1, 'PROGRESS': 29}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 sle_su_l1 5_2_route [NO-PROGRESS: drt_violations best 2249 vs 2256 before window: < 2 % in 6 h] REPORTED (cancel next pass); epyc8 col_h10_r0
- 2026-12-04 06:19 PST DIED [REDESIGN-LEAF] ot-run oth-ubuntu-3106322-1796393983 on ubuntu: rc=1 after 14 s, ended 06:19:48, log /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/REDESIGN-LEAF/t74/otrun_gate35.log, cmd: --mem 80 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/REDESIGN-LEAF/gate_t35 --disk 20 -- bash /tmp/rl_gate_t35.sh | class=SETUP cause=cp: ca
- 2026-12-04 06:22 PST PRECHECK [PRECHECK-1119 -> QC-PUB-R6; cc COORD] qwen_compute event qwen_compute_qc_r002o_1204: 273 findings (TAP-CAP-CAL 124, CORE-TAP-OWNER 44, BOUNDARY-REG 92, TAP-CAP 1, STALE-BINS 7, RESET-FANOUT 5). Estimator only, not a gate. Full: /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002o_1204_12041154/family_summary.md, rows /srv/opentallas-scratch2/claude/precheck
- 2026-12-04 06:22 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b route FAIL INFRA (infra-gate-lost: post-CTS gate lost (postcts_gate_tt.json missing; postcts_gate_TT.log missing); FAIL_POSTCTS FAIL_POSTCTS GRT-RC tap pre-pass (tapbal_grt.tcl)) job 9acc65a7cf76
- 2026-12-04 06:22 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v1__clb036e152 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,empty,fill,pin_reg_max,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compu
- 2026-12-04 06:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-04 06:22 PST: 267 running jobs, PROGRESSING 241, PLATEAU 5, SLOW 16, NO-PROGRESS 5 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-04 06:23 PST ABS-CENSUS [PRECHECK-1119 -> QC-PUB-R6; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002o_1204 (plan geometry, cap 300 um, 130 types, 0 s): HOP 133 rows / 58 types (worst 678 um cbf_q00__cl1b5a6458); UNREG_READ? 38 rows / 38 types. Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002o_1204_12041154/abs_census/ABS-CENSUS.tsv
- 2026-12-04 06:24 PST PG-CENSUS [QC-PUB-R6] cbf_q01_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply pin shapes connected;|cbn_q00__cld7bf7197_pgtop_r002m_1203 :: OT_PG_MACRO_REACH floorplan PASS: 4 hard macro(s), 2128 supply pin shapes connected;OT_PG_MACRO_REACH place PASS: 4 hard macro(s), 2128 supply
- 2026-12-04 06:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_sc_v1__cl115da35f signed but not counted for 2.3 h: missing gate merged-GDS DRC (retired record sle_sc_v1__cl115da35f: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-04 06:25 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2441733-1796394272 on civil-redfish: rc=1 after 153 s, ended 14:25:24, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen.otrun.log, cmd: --mem 24 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit -- bash /srv/opentallas-scratch2/claude/S81-CO | class=NO-PATTERN cause=GEN_FAIL
- 2026-12-04 06:26 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen
- 2026-12-04 06:28 PST APPLIED [REFLOOR-KV -> PLANNER, REP-KV2, KV-SPREAD-PREP, STRATEGY] KV live: event KV-A5t9-g6v6r3-c2100m-refloor-1204, plan 5974a7f6a577, tree kv_r6_refloor_1204 (744a24e07da87147cafb23459fea36e1dcaac2bf72fa8c996842ef91a5004f22): kv3_pv_v8e east pair stack + join -8.64 um (east strip 14.7 -> 23.4 um), landing branches follow ft0_i reset parent; outline/cycles unchanged. Publish gate PASS, strict
- 2026-12-04 06:28 PST DIED [REDESIGN-COL] ot-run otrun-dear-crayfish-2884842 on dear-crayfish: rc=78 after 5 s, ended 06:28:25, log /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/it0/otrun_dl2.log, cmd: --mem 28 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/REDESIGN-COL/tipfix/nnfu/dl2 -- bash /srv/opentallas-scratch2/claude/RED | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-04 06:28 PST DIED [S81-COL-ONEBUILD-PREP] ot-run oth-ubuntu-2492328-1796394459 on civil-redfish: rc=1 after 174 s, ended 14:28:58, log /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit/gen.otrun.log, cmd: --mem 24 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/colhkit -- bash /srv/opentallas-scratch2/claude/S81-CO | class=TOOL-TRACEBACK cause=ValueError: col_h9_r2__t1__c
- 2026-12-04 06:29 PST ADOPT-DIFF [PRECHECK-1119 -> QC-PUB-R6; cc COORD, ADOPT-CENSUS-1800] event qwen_compute_qc_r002o_1204 qwen_compute qwen_compute_qc_r002o_1204: pin eb1e73448bd0 -> main afd33040dde9 (6046 commits): LAG 2940 (carry automatically; tools/die_plan 1350, tools/autopilot 218, rtl/test 151, rtl/dsrom_sys 149, physical/ref_tile 140), BOTH 574 (die owner), CURRENT 1394; ledger 12 rows, 0 missing. Rows /s
- 2026-12-04 06:29 PST EVENT-CENSUS [PRECHECK-1119 -> QC-PUB-R6; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002o_1204: 130 types vs the previous event (0 new), kits prev 1 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002o_1204_12041154/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002n_1203)

