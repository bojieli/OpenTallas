# FABLE-RC-QC deep PD review, QC (qwen_compute) live plan 77f2cc98f662: deltas since deep0340
Hub clock at read: 2026-11-29 06:47-06:55 PST. Read-only. Last cut: deep0340/FABLE-RC-QC.md (hub read 00:47-01:00). Flow cut read: FABLE-FLOW-0447. QC-CB-C1L not touched.
Stage tags: [CTS] = 4_cts_final.rpt / OT_CTS_POST_TIMING, [CTS-TT] = tt_setup_keep.log after the CTS TT repair, [GRT] = 5_1_grt.log, 5_global_route.rpt (FF), tt_setup_repair_grt.log and postcts_gate_TT.log (TT). All read from the kit dirs by me unless marked "post".

## 0. What changed in the evidence base
At 03:40 no unsigned 77f2 type had a GRT read. Now 7 private probes have one, all on the live 77f2 forms (none is in the TOOL-RELEASE taint list of 04:24):

| type (kit, host) | CTS TT after repair | GRT TT before -> after repair | TT endpoints | GRT FF setup | GRT overflow (H/V/total) | non-tap cells at GRT | taps over 1000 at CTS |
|---|---|---|---|---|---|---|---|
| tt_ctlm (REVIEW-NOW-QC 1128230728, epyc7) | -130.24 | -269.70 -> -256.66, SETUP_TRIAGE FAIL | 5,361 | -27.70 | 0 | 266,365 | 0 (7 at cap) |
| coll_core A stock (TOOL-RESET qc_armA, epyc10) | -139.26 (from -543.88) | -270.97 -> -244.13 | 987 | -34.55 | 14/14/2,238 | 444,743 (111.2%) | not read |
| coll_core B rst_tree (qc_armB, same placed DB) | from -153.08 | -> -243.22 | 957-987 | -30.65 | 12/14/2,299 | 444,728 | not read |
| glue (REVIEW-NOW-QC 1129003023, epyc9) | -108.81 | -192.66 -> -180.29 (TNS worse), FAIL | about 3,400 | +6.95 | 0 | 306,491 | 0 |
| cbf_q00 cl1b5a6458 (epyc9) | -9.79 | -85.50 -> -40.59 PASS | few | +54.46 | 9/6/659 (691 report entries left after repair) | 298,684 | 0 |
| cbn_q00 cld7bf7197 (epyc9, GRT still running) | -151.42 (from -487.93) | not yet | - | -86.28 in progress | 26/4/6,854 (M2 2,931, M4 2,269) | 324,755+ | 3 (1047, 1089, 1032) |
| sle_fw_v1 clf58b4dfb (epyc9) | +132.48 | not written yet | - | +120.33 | 0 | 492,011 (123.0%) | 23 (clk_t73 4,538, t60 3,771, t99 2,790) |
| slw_su_c cl19bb38ef (epyc9, GRT running) | -219.27 [CTS] | not yet | - | - | 27/16/84,178 (M3 30,243, M7 24,521, M5 15,777) | 470,743 at CTS, 726,758 instances | 7 |

Also: slw_sc_v1 cl63e5a7a2 [CTS] +103.50, TNS 0 (QC-R3-SCCLK kit 1129035421, intel1; 4_cts_final.rpt 06:35). sle_ctl cla4f6f12f [CTS] -138.85, TNS -8,627.6 (epyc7, GRT not started).
Wave on 77f2 (kit_wave_stages.tsv 06:45, 123 rows): 2 SIGNED, 5 place RUNNING, 48 ROUTE-HELD, 68 prelint. No wave kit is past place; every number above is from a private probe.

## 1. NEW-CLASS candidates
1. **C-CTS-TT-OPTIMISTIC-VS-GRT** (design/flow; nearest id C-GRT-EST-OPTIMISTIC, which is GRT-vs-route). TT setup at GRT is 76-140 ps worse than the repaired CTS TT number on 4 of 4 kits that reached GRT: tt_ctlm -130.24 -> -269.70, coll_core -139.26 -> -270.97, glue -108.81 -> -192.66, cbf_q00 -9.79 -> -85.50. GRT TT repair recovers 12-45 ps. So a CTS pass at -42 does not predict GRT; on this data (gap 76-140 ps, repair gain 12-45 ps) a type needs roughly 0 to +85 ps at CTS. This is now the main measured blocker on QC (3 of 4 kits fail the -150 triage). Fix in flight: none aimed at it (tool arms on tt_ctlm are all still at CTS). Static check: none.
2. **P-GRT-TT-NO-PATH-REPORT** (process). The GRT TT step writes WNS/TNS and RSZ endpoint counts only: 0 Startpoint lines in tt_setup_measure_grt.log, tt_setup_repair_grt.log and postcts_gate_TT.log on tt_ctlm, coll_core and glue. 5,361 + 987 + 3,400 failing endpoints cannot be mapped to a cause without reopening 5_1_grt_pre_tt.odb. Lanes are therefore fixing from CTS or place paths (see section 3). Fix: tt_setup_measure at GRT writes report_checks grouped by startpoint/endpoint prefix. No lane.
3. **P-TTREPAIR-GRT-EST0005** (process, 1 kit). glue: after the GRT TT repair, the measure step dies "tt_setup_repair.tcl, 136 EST-0005 Run global_route before estimating parasitics"; tt_setup_repair_fallback.log is written and the gate judges the unrepaired -192.66 (repaired -180.29, TNS -102,084 -> -112,261). Same file exists on cbf_q00 at the CTS step. Does not change the verdict here. No lane.
4. **C-LOCKUP-NET-UNREPAIRED, QC row missing** (class exists for KV only). cbn_q00 [CTS] -487.93 worst path: hop latch u_fl_pd12_na_i00_57_sg1/Q (DLLx2, fall-edge launch on clk_t60) drives one 68 fF net, slew 1,152 ps, 361 ps of wire, two late wire buffers, into u_pd12_na_i00_57_sg1.r[0] on clk_t29. It is an unbuffered latch output net on a half-cycle path, not a bc_i* station leg. The stock CTS TT repair takes it to -151.42 (1,750 cells). Registered today as C-CB-CTS-SETUP (1) with cause "cause-B legs".

## 2. Classes that rose (last cut -> now)
- **C-OVERSIZE 0 (FLOW-0447: 1) -> 3 measured**: sle_fw_v1 clf58b4dfb 492,011 [GRT], slw_su_c 470,743 [CTS] (projected 510,815), coll_core 444,743 [GRT]. Mechanism measured: GRT repair adds 19-31% non-tap cells (fw 377,021 -> 492,011; glue 247,947 -> 306,491; cbf 247,544 -> 298,684; tt_ctlm 224,546 -> 266,365), and the CTS projection under-reads (fw projected 438,881). Static check: OT_CELL_CENSUS exists but prints "ADVISORY" and does not stop the kit. Fix in flight: su_c only (SUL1ST r4 re-seat, 1eaec28c9acb, cell count unmeasured). Missing: any fix for fw and coll_core; census of 77f2 types above about 320k non-tap at CTS.
- **C-STREET 14 types (3 measured families) -> 16, with 4 types now measured at GRT on 77f2**: slw_su_c 84,178, cbn_q00 6,854, coll_core 2,238, cbf_q00 659. cbn_q00 and cbf_q00 are new members (no cb type was in the class). sle_fw_v1 clf58b4dfb reads overflow 0 on 77f2, so street is not its blocker. Fix: STREET row3 gate READY 04:50 (plan 228317283531, 21 types, 6 place probes, placed ETA 09:00), row4 coll_core (dx 17.28, gate running), SUL1ST su_l r3. No row covers cb types. No row has a GRT read.
- **C-TAP-LOAD 12 (place) -> 14, first 3 measured at CTS over the enforced cap 1000**: sle_fw_v1 clf58b4dfb 23 taps, slw_su_c 7, cbn_q00 3. Fix: PROP-CLKTAPS QC row READY (plan 4ede5c989186), not in r002d/r002g3. TOOL-TAPASSIGN QC arm runs on tt_ctlm, which has 0 taps over the cap.
- **P-HOLD-OVERDUE 19 -> 48 ROUTE-HELD** (36 WAIT-VISUAL, 7 WAIT-FORM, 5 KPG-PROBE); hold_items 57 -> 53, all re-stamped 06:17-06:22 (bb330b817da, c55ccf72118a), LAUNCHABLE 0. Log window: 87 LBL-FAIL refusals (was 103); the P-LBL-STALE-VERDICT fix push died 06:27 (sparse-checkout timeout), so it is not in rt.
- **P-PLAN-RELAY-SOURCE-MISATTRIB 1 -> 4 types** (FLOW-0447). slw_su_c [CTS] worst path is u_u_suvm_u_vm8q_u_ofbt.q -> u_ist_x_ctl_o_0/q[57], a station-0 seat, which fits this class; QC-INT-R3 03:55 names the x_su_l1_stm_i landing ring instead.
- **C-RELAY-SEAT 1 -> 2**: glue has 4,219 relay chains / 14,877 flops with no seat (QC-R3-GLUE 06:43, post). Row r1 gating.
- CLASSES.tsv registered since the last cut and already in FLOW-0447 (not repeated): C-BTAB-RESP-LEG-NORELAY 11, C-CB-CTS-SETUP 1, C-TXRAW-REACH 11, C-RELAY-SEAT-KEYMISS 37, P-PRECHECK-REACH-CENTROID 3, P-LAT-PROBE-UNBOUND-FT 21, P-LBL-STALE-VERDICT 13, P-DUP-LANE-SPAWN 5.

## 3. Fixes that will not close (with why)
- **C-TAPSPLIT-RELAY-UNBUFFERED / TOOL-RESET rst_tree on coll_core**: valid A/B (same placed DB). At GRT B gains 3.9 ps FF and 0.9 ps TT (-244.13 vs -243.22); the stock CTS TT repair already takes -543.88 to -139.26. No gain. coll_core's real blockers are GRT TT -244 (987 endpoints), 444.7k cells and overflow 2,238. STREET row4 addresses only the overflow.
- **tt_ctlm r4b row (staged for r002h)**: static only (r2r 408.78 -> 398.03). The 77f2 baseline is -256.66 TT at GRT with 5,361 endpoints and 0 overflow; one 10 um leg cannot move that.
- **QC-R3-CBREACH lockstep row (+2 cycles on 22 bc_i* chains, +1 nb_i12)**: sibling cbf_q00 with the same legs passes TT at GRT (-40.59, 1.4 ps of margin). cbn_q00's measured worst path is the latch net of 1.4, not a station leg. The row adds latency to all 17 cb types without a measured path behind it; cbx_q10's 773 um legs have never been past place on 77f2. Lane also has no worktree (fork died 06:18) and ETA slipped to 14:00.
- **QC-R3-SLECTL**: declared the 3 sle_ctl GATE legs checker artefacts and moved to an stm flt_o row (+2 cycles, 10 lanes). sle_ctl's own probe reads -138.85 [CTS], worst path u_r8b_strap_r8pad_u_rp_chd_q_1/r[0][524] -> hard core u_u_ctl input pin. No row targets that path (advisory until its GRT read).
- **TOOL-MULTIVT glue**: place-stage -153.26 -> -14.66 comes from two separate placements; under the 06:22 A/B noise ruling it does not count. Routed arms rvt4/slvt4 were re-specced at 06:03.
- **TOOL-TAPASSIGN on QC**: wrong type for the class (see C-TAP-LOAD above).
- **su_c under the 400k cap**: r4 is credited with about 40k buffers; 470,743 at CTS and the +19-31% GRT growth measured on other types put it at roughly 510-570k after the credit. Needs a split; SUL1ST asked ORPATCH/STAGEBAL at 06:16, no answer.
- **D r002d/r002g3 apply after 09:00**: gate records are green except peer_abi (until KV core8n is live) and apply_guard UNKNOWN, which needs a code change in publish_gate.py:603-604 (QC-INT-R3 06:19; no sha). r002g3 = r002e + TT r4 + SEATKEY; it carries none of STREET row3/row4, CLKTAPS, STA-BTRESP, collsrc, r4b, glue r1.

## 4. Fell / closable
- C-COLLSRC-INDEX-DRIFT: slw_sc_v1 cl63e5a7a2 clears on live 77f2 ([CTS] +103.50). Only slw_sc_v3 remains (row for r002h). SCCLK gate4 NOT-READY 06:47 (ot-tree-fork rc 6).
- C-TAPSPLIT-RELAY-UNBUFFERED: 1 -> 0 as a blocker (section 3); keep as advisory.
- C-R2R-SRAM-INPUT-NEARMISS: 0 over 405 on the r4b probe (post).
- P-ROW-SILENT-OVERWRITE: closed by QC-INT-R3 (5cd2a02d8144).
- C-RELAY-SEAT-KEYMISS coll_core 1925 -> 0 UNKNOWN (e3c9a8c4f7ce); st_a 64 keys stay.
- C-LEG405 sle_ctl: 3 legs are P-PRECHECK-REACH-CENTROID artefacts (post).

## 5. Per-die class count
CLASSES.tsv QC rows 83, 78 not CLOSED (last cut 58 / 54). This review: +3 unregistered candidates (1.1, 1.2, 1.3) and 1 missing QC row for an existing class (1.4). Rose: C-OVERSIZE, C-STREET, C-TAP-LOAD, P-HOLD-OVERDUE, P-PLAN-RELAY-SOURCE-MISATTRIB, C-RELAY-SEAT. Closable: C-TAPSPLIT-RELAY-UNBUFFERED, C-COLLSRC-INDEX-DRIFT (1 type left), C-R2R-SRAM-INPUT-NEARMISS.
Measured sign-off blockers on 77f2 now: GRT TT setup on tt_ctlm, coll_core, glue; 400k cap on sle_fw_v1 clf58b4dfb, slw_su_c, coll_core; GRT overflow on slw_su_c, cbn_q00, coll_core, cbf_q00; taps over cap at CTS on sle_fw_v1 clf58b4dfb, slw_su_c, cbn_q00. Passing every measured gate so far: none (cbf_q00 passes timing and cap, fails overflow 659).

## Not verified
- cbn_q00 and slw_su_c GRT were still running at read; their timing after GRT repair is open.
- "Report entries left" in congestion_post_repair_*.rpt is a count of "violation type" lines; I did not convert it to an overflow total.
- I did not open any DB; GRT TT failing paths are unknown (1.2).
- Numbers marked "post" come from lane posts.

## Evidence paths
- epyc9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/REVIEW-NOW-QC/{cbf_q00__cl1b5a6458_1129003708, cbn_q00__cld7bf7197_1129003645, glue_1129003023, sle_fw_v1__clf58b4dfb_1129002943, slw_su_c__cl19bb38ef_1129003757}/gen/<item>/ (run/logs/.../5_1_grt*.log, 4_1_cts.log, tt_setup_keep.log, tt_setup_repair_grt.log, postcts_gate_TT.log, FAIL_POSTCTS)
- epyc7 same root, private/REVIEW-NOW-QC/{tt_ctlm_1128230728, sle_ctl__cla4f6f12f_1129003219}
- epyc10 /srv/opentallas-scratch2/claude/TOOL-RESET/{qc_armA, qc_armB}/gen/coll_core
- intel1 same root, private/QC-R3-SCCLK/slw_sc_v1__cl63e5a7a2_1129035421
- intel2 /srv/opentallas-scratch2/claude/hub-coord/autopilot/kit_wave_stages.tsv, log.txt; ~/coord/lanes/CLASSES.tsv, FABLE-FLOW-0447.md, posts/QC-*.md, TOOL-*.md
