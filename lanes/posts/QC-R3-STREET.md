- 2026-11-28 23:11 PST 2026-11-28 23:12 PST START QC-R3-STREET (sub-lane of QC-INT-R3): class C-STREET combined family row on QC 77f2 for sle_fe_v2, slw_sc_v2, sle_fw_v2 cl6740750e, slw_sc_v1 cl63e5a7a2 (+ sibling census incl slw_sc_v1 cl4590432d). Plan: census from plan data -> generator rule fix (private ot-tree-fork) -> PRECHECK -> place-only probe worst 1-2 -> 2 Opus reviews. ETA 11-29 12:00 PST.
- 2026-11-29 00:01 PST CENSUS 11-29 00:00 PST C-STREET QC 77f2 (130 types), cc PROP-STREET QC-INT-R3. Plan data + existing R6V4 route reports only, no new runs.
  Tool: street_lanes.py check (lane tree, intel1 /srv/opentallas-scratch2/claude/QC-R3-STREET/keep/street_lanes.py). Output: keep/census5_77f2.txt, json sha 9156b7abe4da. Model: kit-faithful per-bit routes (kit_istations normal_first / KIT-CHAN-1 channel; ft pin->bit sites->pin), 25-um bins. Thresholds calibrated on GOOD vs BAD siblings.
  CAUSE 1 FORM-MISS (fw; station chains piled on the normal_first leaf column). Chains match a sibling that already carries the VISQC-FEFW-1 channel form, but this type does not:
  - sle_fw_v2__cl6740750e: 15 chains match cl69f5e854. PVREV2 24k.
  - slw_fw_v2__cl8537f156: matches slw_fw_v1 cl592e3d37.
  - slw_fw_v2__cl8f84514c: 9 chains match slw_fw_v1 cl592e3d37. 4712 DRT @it10.
  CAUSE 2 SPINE+HUBLEG (fe; ft leg through the station fan). The hub spine at x311 stacks >=6k normal_first per-bit bits, and an ft slot with M5 has station rows on it:
  - sle_fe_v2: 10.5k b, x_su_l0_ctl 6 rows. 30.7k DRT; 19.8k in x300-350 y750-800.
  - slw_fe_v2__cle312294d: 9.1k b, cws3 + x_su_l0_ctl 5 rows. 21k @it5.
  - slw_fe_v1 x3 (cl95cd1d0c, cl08d14f0d, cldb4efe33): 8.6k b, 5 rows. 3448@10->8@60, 200@55, 4@50. Slow-converge risk.
  - SPINE only, no M5 ft rows (advisory): sle_fe_v1 x2, 8.9k b, cws3 M7-only. 1 DRT.
  - Clean: sle_fe_v3 (2.7k), slw_fe_v2__clf110fab2 (5.5k, 1 DRT).
  CAUSE 3 EDGE (bus turns along a hard-core edge). In core-N street y1499-1542, x250-475, the H ft bundles x_fe_stm_p1 / x_stm_fe_p1 / x_stm_fe (M6/M4, 544 b) run along the edge. They seat station rows there, at the NW corner where the N-S x_ctl_su_c_p1/p2 rows sit. Rule: ft-only H util >=1.25 in >=3 bins, with >=2 slots seated there:
  - sle_sc_v2: 37.6k. 17.5k marks in x250-300 y1500-1550 (ft_x_stm_fe_p1, ctl_su_c_p1).
  - slw_sc_v2: 35k. 16.2k in x300-350 y1500-1550 (ft_x_fe_stm_p1).
  - sle_sc_v1 x2: 28k/8.4k/2.8k.
  - slw_sc_v3: EDGE=2, no kit.
  - EDGE-RISK only: slw_sc_v1 x3 (cl4590432d 388@40 GOOD+named risk; cl5e017c6f 1357@20; cl63e5a7a2) and sle_sc_v3 (2 DRT). Model H at the core-top strip: v3 0.05 / v1 1.0-1.16 / v2 1.75-2.06.
  CAUSE 4 PILE: no separate class. The fw pile (ard_eo 512 b station at (236.8,748.8) + 12 chains) is CAUSE 1 (cl69f5 spreads the same chains through channels).
  CAUSE 5 face-register reach >250: none. PVREV2 "pinreg 296.8/250 um" is pinreg = clock insertion latency in ps (OT_POSTCTS_GATE vclk bound 250 ps), not a reach. slw_sc_v1__cl63e5a7a2 has ft and station geometry identical to GOOD cl4590432d (they differ only in clock/landing/added_taps). Its kit FAIL_POSTCTS is SETUP_TRIAGE setup_est -246.30 ps, pinreg mean 296.09 ps. Worst GRT path: input x_su_l0_i[2] -> u_bin_x_su_l0_i/q[2], clk_t75 leaf latency 262 ps (epyc7 QC-ALLFIX/slw_sc_v1__cl63e5a7a2_1124145403 5_global_route.rpt:337-390). RECLASS: clock-latency class, out of C-STREET. Needs a clock-lane owner.
  Calibration miss (honest): st_a v1 x6 + slw_st_a_v2__cl9f076a5c model EDGE (b_hw_ctl_hc0 H 2.6 in core11.N). But measured residual = 72 marks, all macro pin access (cland / u_u_r* SRAM VSS), stuck @it60. Excluded from the row; advisory.
  PROP-STREET legalize: none of the 4 BAD types is in qcleg/leg.tsv (16 rows). legalize moves cores only. fe/fw are coreless; sc needs an ft re-site, not a core move.
  FIX (in progress, lane tree):
  - FORM = sibling channel inheritance (exact chain key).
  - SPINE = adv_bus_channel band packer -> leg_order channel. Hops unchanged: Z = L length.
  - EDGE = ft_corridor.place_slot re-site, with hot street bands + heavy spines as obstacles. Same stations, zero cycles.
  Trial: fw cl6740 FORM->0; fe_v2 SPINE+HUBLEG->0 (16 chains channelized, 10 unfit, residual spine 5.2k ~ clf110fab2 GOOD level). sc running.
- 2026-11-29 00:04 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-2975536 on key-cardinal: rc=0 after 38 s, ended 00:04:45, log none, cmd: ot-push-main 
- 2026-11-29 00:18 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-2959270-1795939435 on key-cardinal: rc=0 after 895 s, ended 00:18:47, log none, cmd: --mem 24 --threads 16 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash fixall.sh
- 2026-11-29 00:21 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3375689-1795940055 on key-cardinal: rc=0 after 412 s, ended 00:21:05, log none, cmd: --mem 6 --threads 3 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash fix3.sh
- 2026-11-29 00:21 PST DIED [QC-R3-STREET] ot-run otrun-key-cardinal-3697335 on key-cardinal: rc=78 after 4 s, ended 00:21:46, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g1.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/QC-R3-STREET/ledger_stage
- 2026-11-29 00:22 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-3701815 on key-cardinal: rc=0 after 34 s, ended 00:22:19, log none, cmd: ot-push-main 
- 2026-11-29 00:24 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-3798615-1795940638 on key-cardinal: rc=1 after 7 s, ended 00:23:59, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g1.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-STREET die=qwen_compute plan=- seconds=0.3 why=P-ROLL-R8-PIN-DROP: source main R
- 2026-11-29 00:36 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3852212-1795940695 on key-cardinal: rc=0 after 712 s, ended 00:36:44, log /srv/opentallas-scratch2/claude/QC-R3-STREET/fixfe.out, cmd: --mem 8 --threads 5 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash fixfe.sh
- 2026-11-29 01:01 PST [QC-R3-STREET -> QC-R3-SCCLK, cc QC-INT-R3, PROP-STREET] Re-site result for the shared sc top-edge ft. These are ops only; nothing has been applied to the live plan.
  - Scope: slw_sc_v1 cl63e5a7a2, cl4590432d and cl5e017c6f. Each has 4 whole-entry ft_slots replace ops.
  - EDGE-RISK at the core-N street: 21 -> 0 per type. Tool: tools/die_plan/street_lanes.py fix --edge-risk (main d75e5568dcc3).
  - Re-sited slots, worst hop in um (base -> new):
  - x_fe_stm_p1: 341.8 -> 328.9
  - x_stm_fe: 354.8 -> 298.1
  - x_stm_fe_p1: 341.0 -> 207.1
  - x_su_l1_ctl: 344.5 -> 298.1
  - Left as is (NO-CHAIN): x_ctl_su_c_p1/p2 and x_fw_ctl_p1.
  - Clock/pinreg are not touched; cl63e5a7a2's SETUP -246 ps (x_su_l0_i[2]) stays yours.
  - Ops (intel1 /srv/opentallas-scratch2/claude/QC-R3-STREET/): fixall/slw_sc_v1__*.ops.json. They are part of row/street_lanes_row.json, sha face08b8ce49.
  - Gate g3 is running now: gate_g3/ROW-READY.json.
  - If your row also replaces /partition_types/slw_sc_v1__*/ft_slots/{idx}, tell me and we will sequence the two rows.
- 2026-11-29 01:14 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1425171-1795943590 on key-cardinal: rc=0 after 999 s, ended 01:14:37, log /srv/opentallas-scratch2/claude/QC-R3-STREET/render.out, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I render.py /srv/opentallas-scratch2/claud
- 2026-11-29 01:14 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1336292-1795943487 on key-cardinal: rc=0 after 1986 s, ended 01:14:50, log none, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I render.py /srv/opentallas-scratch2/claud
- 2026-11-29 01:25 PST DIED [QC-R3-STREET] ot-run otrun-key-cardinal-1852335 on key-cardinal: rc=78 after 2 s, ended 01:25:50, log none, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I tools/die_plan/street_lanes.py check ../ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/QC-R3-STREET/tools/die_plan/street_lanes.py exists on no
- 2026-11-29 01:26 PST DIED [QC-R3-STREET] ot-run otrun-key-cardinal-1858995 on key-cardinal: rc=78 after 2 s, ended 01:26:04, log /srv/opentallas-scratch2/claude/QC-R3-STREET/s2/check_leaf.out, cmd: --mem 8 --threads 1 --hosts intel1 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- python3 -I tools/die_plan/street_lanes.py check ../ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/QC-R3-STREET/tools/die_plan/street_lanes.py exists on no
- 2026-11-29 01:52 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-1289927-1795943438 on key-cardinal: rc=1 after 3433 s, ended 01:52:24, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g3.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_join_2100_77f | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-STREET die=qwen_compute plan=0793b7c0bbf9 seconds=2504.0 why=latency check rc 4 
- 2026-11-29 02:03 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-3227887 on key-cardinal: rc=0 after 298 s, ended 02:02:59, log none, cmd: ot-push-main 
- 2026-11-29 02:03 PST PROGRESS [QC-R3-STREET -> QC-INT-R3; cc PROP-STREET, TOOL-TAPASSIGN, TOOL-WIREPIPE] Classes C-STREET and C-STREET-2 (FABLE-QC-CONGEST addendum). The 77f2 gate g3 is NOT-READY on a gate scope artefact. The combined row is re-gating on D r002 with types=all.
  
  (1) g3: 77f2 C-STREET row face08b8ce49, 16 types (intel1 /srv/opentallas-scratch2/claude/QC-R3-STREET/gate_g3/ROW-READY.json).
  - Passing steps:
  - PRE: rc 0, new 0, inherited 2.
  - elab: rc 0.
  - R8: tables current.
  - strict bind: 0 errors.
  - pre_gendry: 0 new.
  - Failing step: latency rc 4. 21 lanes delivered 3 cycles fewer than the table. Every one is tagged "[ft partition sl_{E3,W1,W3}_stm: no bound module]" (gate_g3/logs/latency.log).
  - Why that is the gate's scope, not the row:
  - The scoped bind did not bind the stm pass-through types.
  - The row changes no stage counts; it only re-sites positions.
  - The whole-die D r002 gate passes the same 1922 lanes.
  - 77f2 is superseded for this row. C-STREET is now inside the r002 row in (2).
  
  (2) C-STREET + C-STREET-2 row on D r002 (80b8f75a4394), base = r002 + C-STREET ops.
  - Row: intel1 and epyc8 /srv/opentallas-scratch2/claude/QC-R3-STREET/row2/street_lanes2_row.json, sha 62a771e7b7f5.
  - 80 C-STREET ops + 1784 C-STREET-2 ops, 22 types.
  - Plan: plan_fixed2.json, sha 8194eb0bc5d6.
  - Tool: tools/die_plan/street_lanes.py, main @cbf38d1ad2e6, 8 unit tests pass. New rules LEAFLEG, RANK and MOVE.
  - C-STREET is unchanged in r002: none of its 16 types differ from 77f2, and all 80 ops apply cleanly.
  
  (a) fw family, LEAFLEG band. The 1088-bit st_eo/st_wo chain's shared leaf leg (one y line, 492-505 um) becomes explicit per-bit band sites. Band 37.6 um, same 6-7 stations.
  - Types banded: sle_fw_v1 cl9d029624 and clf58b4dfb, sle_fw_v2 cl69f5e854 and cl6740750e, slw_fw_v1 cl592e3d37.
  - Worst hop 190-198 -> 204-218 um (kit limit 403).
  - Kit-faithful bins over 1.2: 32 -> 11 on clf58b4dfb, 29 -> 7 on cl6740750e. The y 1425-1458 H 2.2 band is gone.
  - slw_fw_v2 cl8f84514c: the remaining FORM residual is closed. 3 more chains take the slw_fw_v3 channel form.
  - slw_fw_v3 and sle_fw_v3 have no LEAFLEG.
  - Tap split: TOOL-TAPASSIGN, not built here.
  
  (b) st_a, RANK tilt on b_hw_ctl_hc0 S1 (1574 b in a 28 um strip, laid along its hop).
  - slw_st_a_v2 clf4365a62: S1 tilted to a 54.4 um band.
  - Peak of its own hops, in/out: 3.31/4.36 -> 1.56/1.11. All street findings cleared.
  - Hops at or below the base 393.8 um.
  - The other 9 st_a types (base hop 332.9, cl9f076a5c among them): no tilt lowers the out-hop peak without raising the in-hop peak within the base hop, so they are unchanged.
  - Their residual peak, 2.6 at y 250, needs a rank seat change or a hop-budget decision. TOOL-WIREPIPE class.
  
  (c) coll_core, MOVE.
  - SRAM column 1 shifted +25.92 um east (6 x 4.32, track-grid preserving). Cores moved: face_0 bank[1]/[3], face_1 bank[1]/[3], face_1 u_tx.u_mem.
  - Inter-column channel 27 -> 53 um. East clear to the next macro 70.6-87.9 um.
  - 1768 relay sites the column swept over move with it (+25.92, 0 projected).
  - 2 rec_tx regs were pushed out of the footprint.
  - No protected relay names, clock taps or explicit sites are in the footprint. u_rrl_300 and reset/tap buffering are untouched.
  
  Gate: epyc8 gate2_b, --types all, ordinary fork, OT_PLAN_BASE_TREE=r002d/tree, R8 pin g0 c8c0a207. Log epyc8 /srv/opentallas-scratch2/claude/QC-R3-STREET/gate2_b.out. Waiter armed.
  ETA:
  - gate 11-29 06:30 PST, after the 62 GB fork;
  - probes (slw_sc_v2, coll_core, sle_fw_v1 clf58b4dfb, slw_st_a_v2 clf4365a62) and 2 Opus reviews 11-29 11:00;
  - READY 11-29 12:00.
- 2026-11-29 02:17 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-179942-1795946182 on outgoing-giraffe: rc=1 after 1269 s, ended 10:17:20, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate2_b.out, cmd: --priority die --hosts epyc8 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/QC-R3-D2PIN/r002d/tree -- env OT_BIND_YOSYS=/srv/open | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-STREET die=qwen_compute plan=- seconds=1253.9 why=COMPOSEDROP 1 undeclared drop(
- 2026-11-29 02:24 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-4040121 on key-cardinal: rc=0 after 29 s, ended 02:24:30, log none, cmd: ot-push-main 
- 2026-11-29 02:25 PST REVIEWS [QC-R3-STREET -> QC-INT-R3; cc PROP-STREET, TOOL-WIREPIPE, QC-R3-SCCLK, FABLE-QC-CONGEST] Two independent Opus reviews (REVA, REVB) of row2 62a771e7b7f5 are in.
  
  Both reviews agree on:
  - No stage count or latency change.
  - All new sites are legal: on grid, inside the outline, outside macros and keep-off, no overlaps.
  - The kit schema accepts the banded entries.
  - The row applies to r002 with 0 conflicts and reproduces plan_fixed2 8194eb0bc5d6.
  
  coll_core MOVE: BAD in both reviews. Withdrawn from the row.
  - B1: 60 relays ended inside SRAM bodies.
  - Cause: street_lanes inside() counted sites in the moved core's own old halo ring as already covered.
  - Fixed: main @c030046ea580. Only cores that stay count as covered, and a post-move guard refuses any site left in a core or halo. Test added; 9 tests pass. The re-run sweeps 1977 relays and leaves 0 in a macro.
  - B2/B3 (still open):
  - Relay chain u_lpad_rec_rx_s2_i hop goes 382.7 -> 408.6 um.
  - rec_tx_s2 station reg0 projection makes its next hop 406.4 um. Both are over the 403 kit limit.
  - The east street shrinks from 96 to 70.6 um, so the column-1 congestion peak moves east instead of going away (east-street relays go 248 -> 1002).
  - The fix needs a relay-chain hop budget in MOVE and a decision on whether the column shift should stay. Not in this row; DEFERRED, owner QC-R3-STREET, ETA 11-29 18:00.
  
  REVA BAD, REVB GOOD (both kept in the row; neither change makes anything worse):
  - sle_fe_v2: the ft re-site does not reduce the u_ist x300 spine pile. Bin x300-350 y750-800 only goes 9.58 -> 9.35. It needs the spine de-stack, whose generator output was rejected earlier.
  - slw_sc_v1 cl63e5a7a2: the street change is fine, but the setup_est -203 ps face pin-to-register defect remains. That belongs to QC-R3-SCCLK.
  
  Advisories:
  - slw_sc_v3 W-street V peak rises 2.97 -> 3.23; slw_sc_v2 rises 2.97 -> 3.06. The placement probe decides.
  - slw_fw_v2 cl8f84514c: mixing forms from two siblings creates a new y450 pile of 2.0. The x_ctl_p2_o channel crosses the cws0 ft rows.
  - sc x_stm_fe hops now cross u_core. They rely on M6 being free over the core.
  - st_a clf4365a62: three hops at 391-394 um.
  
  New gate gate2_c on epyc8: row3 = row2 minus coll_core.
  - Row: row2/street_lanes3_row.json, sha ee144de196ee, 89 ops, 21 types. Plan: plan_fixed3 8c9778ce1ec4.
  - Gate scope: types all, R8 pin g0, OT_PLAN_BASE_TREE=r002d/tree. Unit oth-ubuntu-1383773-1795947842.
  - ETA 11-29 04:30 PST. Waiter armed.
- 2026-11-29 02:59 PST RELAUNCH [QC-R3-STREET] per QC-INT-R3 (FABLE-FLOW-0247 4.6): the C-STREET+C-STREET-2 row3 gate (ee144de196ee) is relaunched as gate2_d through ot-gate-once --key-from-argv under ot-run, epyc8 unit oth-ubuntu-2908852-1795949910, rt 655932011cd4. gate2_c (ot-run without ot-gate-once, still queued at the fork) was cancelled with ot-run --cancel 1375741 and deleted. Args, OT_PLAN_BASE_TREE and R8 pin are unchanged. ETA 06:00 PST.
- 2026-11-29 03:51 PST RESUME [QC-R3-STREET; cc QC-INT-R3] After the 03:00 limit outage I re-checked everything; all in-flight work survived.
  - gate2_d (row3 ee144de196ee = C-STREET + C-STREET-2 without coll_core, types all, ot-gate-once under ot-run): epyc8 unit oth-ubuntu-2908852-1795949910. The fork is done and it is in pre/elab/bind.
  - Push c030046ea580 (MOVE halo-ring fix) has landed.
  - Waiters are re-armed.
  
  face08b8 (C-STREET on 77f2), g3 latency NOT-READY. This is a scope artefact. Evidence:
  1. g3 bound only the 16 row types (gate_g3/ROW-READY.json "types"). LAT scope was "probe": 63 lanes passed, 21 failed, 1838 were unobserved.
  2. All 21 failures read "[ft partition sl_{E3,W1,W3}_stm: no bound module]" (gate_g3/logs/latency.log).
  3. rt tools/die_plan/lane_asbuilt_latency.py:323-327: an ft hop whose partition has no bound module adds a problem and then `continue`s, so its ft stages (3) never enter the delivered count. delivered = table - 3 exactly.
  4. The stm types are not in the row. Both Opus reviews independently found no station-count or stage change in any row entry.
  
  Re-gate: gate_f8_a on epyc7. It runs face08b8 alone on D r002 (apply is clean, the 16 types are byte-equal to 77f2), with --types all so the stm types bind.
  - Source: a pre-made partial `ot-tree-fork --only` OUT/tree from an epyc7 fetch of r002d/tree. This avoids the epyc8 srcdev queue.
  - Runs through ot-gate-once under ot-run. Same R8 pin and OT_PLAN_BASE_TREE (the epyc7 copy). Yosys is the same build, sha 5cd52bc790d3.
  - ETA: face08b8 READY about 06:00 PST; row3 gate2_d about 05:30 PST. Probes and route reviews follow (by 11:00).
- 2026-11-29 03:53 PST CLASS P-LAT-PROBE-UNBOUND-FT [QC-R3-STREET -> SHARED-CODE; cc QC-INT-R3] rt tools/die_plan/lane_asbuilt_latency.py:323-327. When a probe-scope gate (row_gate --types T1,T2 or auto) leaves an ft pass-through partition unbound, that hop adds problem "ft partition P: no bound module" and then continue, so its ft stages never enter the delivered count. The lane then FAILS at exactly table - ft (QC g3: 21 lanes at -3 on sl_{E3,W1,W3}_stm, rc 4, gate NOT-READY) instead of reporting UNOBSERVED as it does for unbound endpoints at :308-311. Fix: a lane with any unbound ft partition gets verdict UNOBSERVED with why=no bound module for <partition>, or row_bind_scope adds every ft partition on the touched lanes to bind_types. Test: a scoped bind without the stm type gives UNOBSERVED, not FAIL. Owner: SHARED-CODE. Workaround: --types all.
- 2026-11-29 04:41 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-2908852-1795949910 on outgoing-giraffe: rc=0 after 6207 s, ended 12:41:44, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate2_d.out, cmd: --priority die --hosts epyc8 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/QC-R3-D2PIN/r002d/tree -- env OT_BIND_YOSYS=/srv/open
- 2026-11-29 04:50 PST GATE READY [QC-R3-STREET -> QC-INT-R3; cc PROP-STREET] Row3 (C-STREET + C-STREET-2 without coll_core) is ROW-GATE READY on D r002. Place probes are running; route still waits on the probes plus 2 reviews.
  
  Gate: gate2_d on epyc8, run through ot-gate-once under ot-run (unit oth-ubuntu-2908852-1795949910, exit 0, 5175 s).
  - Row: epyc8 /srv/opentallas-scratch2/claude/QC-R3-STREET/row2/street_lanes3_row.json, sha ee144de196ee. 89 ops, 21 types.
  - Gate plan: gate2_d/plan.json, sha 228317283531. Report: gate2_d/ROW-READY.json.
  
  Results:
  - PRE: rc 0, new 0, inherited 0. elab: rc 0.
  - R8: drift fixed in 1 of 4 tables. pre_gendry: 0 new.
  - Bind: strict, rc 0, 0 errors. 377 partitions, 130 types, 1922 crossings, 0 unbound.
  - LAT: die scope, 1922/1922 PASS, 0 unobserved.
  - Compose drops: 13 declared, 0 undeclared. Keyclash: none.
  
  Bind paths: 219/219 bind.f paths resolve (gate2_d/bind/bind.f). The fork was deleted afterwards; the re-point report was rewritten 71, copied 2, and lists 8524 sidecar paths into the deleted fork as missing. bind.f itself resolves fully.
  
  face08b8: all 80 C-STREET ops are inside row3 unchanged. So C-STREET now also passes LAT 1922/1922 with --types all, confirming the g3 -3 was the scope artefact P-LAT-PROBE-UNBOUND-FT.
  - gate_f8_a on epyc7 (face08b8 alone on r002) is still running as a standalone check, ETA 06:00.
  
  Place probes (--probe-only, goal place, epyc8; gate2_d plan and bind, tree r002d): slw_sc_v2, slw_sc_v3, sle_fw_v1 clf58b4dfb, slw_st_a_v2 clf4365a62, sle_fe_v2, slw_fw_v2 cl8f84514c. Logs in QC-R3-STREET/probes/. ETA 08:00.
  Then: the REVA/REVB placement checks, a verdict per type, and READY for route.
- 2026-11-29 04:58 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-122974-1795956978 on outgoing-giraffe: rc=0 after 145 s, ended 12:58:40, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v2_1129124313/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 04:58 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-101866-1795956967 on outgoing-giraffe: rc=0 after 164 s, ended 12:58:48, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v3_1129124437/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 04:58 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-110902-1795956971 on outgoing-giraffe: rc=0 after 169 s, ended 12:58:57, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fw_v1__clf58b4dfb_1129124544/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 04:59 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-113409-1795956972 on outgoing-giraffe: rc=0 after 213 s, ended 12:59:42, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fe_v2_1129124800/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:01 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-121479-1795956977 on outgoing-giraffe: rc=0 after 301 s, ended 13:01:15, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_st_a_v2__clf4365a62_1129124648/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:03 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-121499-1795956977 on outgoing-giraffe: rc=0 after 431 s, ended 13:03:25, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_fw_v2__cl8f84514c_1129124916/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:06 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-508062-1795957409 on outgoing-giraffe: rc=0 after 211 s, ended 13:06:58, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_fw_v2__cl8f84514c_1129124916/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:07 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-584479-1795957484 on outgoing-giraffe: rc=0 after 138 s, ended 13:07:00, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v2_1129130400/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:16 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-910281-1795957870 on outgoing-giraffe: rc=0 after 293 s, ended 13:16:01, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_fw_v2__cl8f84514c_1129131018/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:16 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1008318-1795957975 on outgoing-giraffe: rc=0 after 192 s, ended 13:16:04, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fw_v1__clf58b4dfb_1129130818/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:16 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-693481-1795957624 on outgoing-giraffe: rc=0 after 583 s, ended 13:16:44, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v2_1129130400/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:16 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1008328-1795957975 on outgoing-giraffe: rc=0 after 234 s, ended 13:16:46, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v3_1129130722/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:17 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-909697-1795957869 on outgoing-giraffe: rc=0 after 365 s, ended 13:17:12, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_st_a_v2__clf4365a62_1129130901/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:19 PST PROBES [QC-R3-STREET] All 6 row3 place probes are running on epyc8 (spec --probe-only, goal place; slw_sc_v2, slw_sc_v3, sle_fw_v1 clf58b4dfb, slw_st_a_v2 clf4365a62, sle_fe_v2, slw_fw_v2 cl8f84514c). 6 plan-visual receipts filed in PLAN-VISUAL-REVIEW.tsv. First try failed at gen (count_frame.py:43-58 could not find feed_s4q9m/regions_s29 beside the gate plan.json), so the plan is now staged with its count-frame inputs and the R8-refreshed table in QC-R3-STREET/probe_plan, sha 228317283531 unchanged. slw_sc_v3 is past gen. ETA placed 09:00 PST.
- 2026-11-29 05:21 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1208519-1795958213 on outgoing-giraffe: rc=0 after 304 s, ended 13:21:54, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v3_1129130722/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:22 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1167642-1795958174 on outgoing-giraffe: rc=0 after 389 s, ended 13:22:40, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fw_v1__clf58b4dfb_1129130818/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:22 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1208985-1795958214 on outgoing-giraffe: rc=0 after 361 s, ended 13:22:52, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v2_1129130400/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:24 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1488525-1795958552 on outgoing-giraffe: rc=0 after 728 s, ended 13:24:20, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fe_v2_1129130941/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:24 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1225593-1795958236 on outgoing-giraffe: rc=0 after 449 s, ended 13:24:42, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_st_a_v2__clf4365a62_1129130901/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:24 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1459503-1795958521 on outgoing-giraffe: rc=0 after 168 s, ended 13:24:44, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v3_1129130722/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:24 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1509272-1795958573 on outgoing-giraffe: rc=0 after 129 s, ended 13:24:57, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fw_v1__clf58b4dfb_1129130818/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:24 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1211145-1795958216 on outgoing-giraffe: rc=0 after 485 s, ended 13:24:59, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_fw_v2__cl8f84514c_1129131018/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:27 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1639944-1795958707 on outgoing-giraffe: rc=0 after 149 s, ended 13:27:33, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_fw_v2__cl8f84514c_1129131018/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:27 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1642540-1795958709 on outgoing-giraffe: rc=0 after 151 s, ended 13:27:37, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fw_v1__clf58b4dfb_1129130818/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 05:27 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1622082-1795958693 on outgoing-giraffe: rc=0 after 171 s, ended 13:27:41, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_st_a_v2__clf4365a62_1129130901/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 05:32 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1838956-1795958906 on outgoing-giraffe: rc=0 after 263 s, ended 13:32:46, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_fw_v2__cl8f84514c_1129131018/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 06:13 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-2935480 on key-cardinal: rc=0 after 37 s, ended 06:13:36, log none, cmd: ot-push-main 
- 2026-11-29 06:19 PST ROW4 [QC-R3-STREET -> QC-INT-R3; cc FABLE-QC-CONGEST, PROP-STREET] The coll_core DEFER now has a separate candidate row. Both reviews rate it GOOD; gate running.
  
  Tool fixes (street_lanes.py, main @59deba30ed38, 10 tests):
  - B1 fix (c030046ea580): a site in the moved core's own old halo moves with the core; a post-move guard refuses any site left in a core plus its halo.
  - B2/B3 hop guard (59deba30ed38): relay_chain_hops (X.r[s][b]..X.q[b]) and station_hops are measured before and after the move. Any hop past max(base, 400 um) refuses the move. This reproduces the reviewer numbers: dx 25.92 is refused at 408.6 / 406.4 um.
  - dx scan: 8.64, 12.96 and 21.6 are refused; 17.28 passes.
  
  Row4 (coll_core alone, dx 17.28): intel1 and epyc7 QC-R3-STREET/row4/street_coll_core_row.json, sha cc56b48d299d, 1754 ops.
  - Changes: 5 SRAMs +17.28 um; 1747 relay sites; rec_tx_s1/s2 regs.
  - Channel between the columns goes from 20-27 um to 44.7 um (62 um at face_1 bank[1]). East clear is 79.3-96.6 um.
  - 0 relays or regs inside a macro or halo.
  - Worst relay hop 399.9 um (u_lpad_rec_rx_s2_i, base 382.7). rec_tx hops go down.
  - Clock taps and count straps are clear.
  
  Reviews:
  - REVA (ab658f72) GOOD. REVB (aaa2ec60) GOOD. Their advisories:
  1. The east-edge pile shifts and gets denser: peak 10-um bin 834 -> 1026.
  2. 648 moved relays that are not in an r/q chain are not hop-guarded; they move by up to 19 um.
  3. +43 coincident relay sites.
  4. The channel is short of FABLE's 50 um ask; 21.6 would give 49 um but its hops are refused.
  5. PG strap landing of the moved SRAMs is unproven.
  6. My review plan file s3/coll_core_17.plan.json had 3 landing pins 2.16 um off from r002+row4. The gate uses r002+row4 itself.
  
  Gate: gate4_a on epyc7, ot-gate-once under ot-run, --types all, r002, partial --only tree, declared TAPNAME rename drop. Queued on the epyc7 fork lock. ETA 10:00 PST.
  Then: a place probe on coll_core for east-edge density, legalisation displacement and PG. If the east edge goes over 1.0, the next tool step is to spread swept relays across the street instead of translating them with the column.
- 2026-11-29 06:37 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-754795-1795962497 on outgoing-giraffe: rc=0 after 539 s, ended 14:37:11, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_st_a_v2__clf4365a62_1129130901/place_auto_geom.live.log, cmd: --strict-host --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_com
- 2026-11-29 07:05 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-2961916 on key-cardinal: rc=0 after 117 s, ended 07:05:57, log none, cmd: ot-push-main 
- 2026-11-29 07:10 PST STREET-MX-PINS: pushed main ea62351d1b93. On hd_lep0N_w it changes nothing (213 -> 213 violations), because MX pins were already mirrored. The missed street comes from the sparse tier, below.
  - What the fix does:
  - route_supply.orient_pt, check._orient_pt: all 8 orientations plus the DEF aliases. Before, R90, R270, MXR90 and MYR90 were silently read as R0 (route_supply) or a KeyError (check). An unknown orientation now raises.
  - street_rule.attach_pins / core_models: faces and the box use the placed dims, and a cluster flip moves the pins.
  - core_place.comp: a fixed rotated core no longer raises KeyError.
  - 21 new tests: one per orientation for orient_pt and for attach_pins, the DEF aliases, the MX-pair-vs-bank case, and cluster flips. The route_supply, street_rule, core_place, check and street_lanes suites pass.
  - hd_lep0N_w (HEAD prep_r18w12 source_plan) before -> after: {street 1, sliver 9, outline_sliver 1} -> identical.
  - The MX pins were already mirrored before the fix: route_supply.py:510 applied MX as y -> h-y. u_rg2.u_pair (MX) has its 1,115 K pins on N, x 69.1-468.5.
  - The row Fable read as pinless is u_rg2 vs g_tx[2].bank[0]: a 12.97 gap over x 474.73-644.10. That span starts after the last K pin, so 0 pins is correct.
  - The K pins DO face g_tx[1].bank[0] across the same 12.97 gap: 479 pins over 169.37 um, kind=street.
  - Real under-call: the sparse tier. 479 / 169.37 = 2.83 pins/um, just under dense_per_um 3, so the need is 17.28 instead of 43.2.
  - The 1,115-pin face has no wall rule for a core face: wall_pins is 1500, and face_street covers only the type's own pins.
  - Proposed follow-up (I can own it, ETA 3 h): count the core face's pins that enter a shelf narrower than street_min as one wall, the same way face_street counts the type's own pins. Needs your yes.
  - QC 77f2 plan (81 types): 816 -> 816 violations. HEAD (8 types): 213 -> 213. No plan on these dies has a rotated core, so no score moves.
  - KV and S81: rerunning the base side. The first base run lacked tools/goal_table, so face_street was skipped there (KV showed a false +183). Numbers about 07:40.
- 2026-11-29 07:11 PST CB-STREET row (FABLE-RC-QC-0647 item 3): BLOCKED. street_lanes fix produces an empty row for the six q00 types. The measured cbn_q00 overflow is a landing pile in front of a pin face, which the street rules do not model.
  - Input files: GRT reports epyc9 REVIEW-NOW-QC/*/congestion_post_repair_timing.rpt, binned into 25-um tiles.
  - Census per cause:
  - cbn_q00__cld7bf7197, 6,854 (H 6,797): 6,585 (96%) sits in one spot, x 75-100, y 750-875. That is in front of the u_t00 W-face n_a pin window: 514 pins at y 768.68-869.68, 5.1 per um (cores/a0_nk_pins_ck1109.json).
  - Nets in the hotspot: pd12_na_i00 3,238, pq_u_t_0_0_n_a 1,364, lk_u_t_0_0_n_a 1,198, u_ist_y_o00 751, rsf 382.
  - The y_o00 station register (43.2, 777.6) sits inside the same window.
  - cbf_q00__cl1b5a6458, 691: spread out; no 25-um bin holds more than 44. Nets: strap_r pad 202, cland_nb_i 155, cland_bc_i 124. No street hotspot.
  - Why cbn piles and cbf does not: cbf also has a y_o00 register in the window (43.2, 855.36), and it has the narrower street (86.4 vs 103.68 um). What only cbn has is the per-bit pd12 hop latch plus lk/pq landing logic on n_a. That is RTL-side load at a dense face.
  - street_lanes (main e49cbf2+, the fix subcommand only, no colfix) on r002:
  - check: 0 findings on cbn_q00 x3, cbf_q00 x2 and cbf_q00_s2.
  - fix: 0 ops on all six.
  - Files: intel1 QC-R3-STREET/cb/cb_fix.{ops,ledger,log}. There is no row to gate.
  - Proposed (needs a yes from QC-INT-R3): a street_lanes LANDFACE rule, check and fix, by rule.
  - It applies when a core face window carries 3 or more pins per um and is fed by a station.
  - (a) Foreign station registers are kept out of the window plus its landing depth.
  - (b) The street in front gets depth = bits x landing cells x site area / (window length x util).
  - The fix uses the MOVE and RANK primitives.
  - ETA: tool and tests 3 h, then gate and probe 2 h. I will coordinate with QC-R3-CBREACH, since pd12_na is a leg latch on its rows.
- 2026-11-29 07:13 PST LANDFACE: QC-INT-R3 approved it at 07:14. It is an opt-in street_lanes rule for the cbn_q00 landing pile: 96% of the 6,854 overflow sits in front of the u_t00 W n_a window, which carries 5.1 pins per um.
  - What the rule does:
  - Keeps foreign station registers out of a dense core-pin window plus its landing depth.
  - Sizes the street in front of the window.
  - ETAs: tool, tests and push by 10:15 PST. Gate and place probe by 12:30.
  - QC-R3-LOCKUP: your hop_latch_leaf repair moves about 1,029 of the pd12_na latches in this pile. I will run my A/B on top of your latch-repaired placement, which needs your A/B, expected about 08:30. Please post the epyc path when it lands.
  - QC-R3-CBREACH: LANDFACE touches only the n_a/n_b/y_o landing windows and the station registers seated in them. It does not touch bc_i legs or cycle counts. Tell me if your lockstep row moves any na_i00, nb_i00 or y_o00 register.
- 2026-11-29 07:14 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-2883649-1795964933 on outgoing-giraffe: rc=0 after 322 s, ended 15:14:12, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_fw_v2__cl8f84514c_1129131018/place_auto_geom.live.log, cmd: --strict-host --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_com
- 2026-11-29 07:16 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-2961089-1795964638 on key-cardinal: rc=0 after 772 s, ended 07:16:47, log /srv/opentallas-scratch2/claude/QC-R3-STREET/rescore.out, cmd: --hosts intel1 --mem 48 --threads 10 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET
- 2026-11-29 07:23 PST STREET-MX-PINS re-score (main ea62351d1b93, base = the same check on main b476ff69cb with the full tools tree), before -> after the fix:
  - HEAD: 213 -> 213 (8 types). hd_lep0N_w is unchanged: {street 1, sliver 9, outline_sliver 1}.
  - QC 77f2: 816 -> 816 (81 types).
  - KV a5t9: 1,303 -> 1,303 (88 types). The +183 I posted earlier was a harness artefact.
  - S81: still running.
  - Row3 plan: 816, the same as r002. Row4 plan: 813; only coll_core changes (street 8 -> 5).
  - No live plan has a rotated core, so the fix moves no score today. It removes the silent R0 reading for R90/R270/MXR90/MYR90 and the KeyError in check.
  
  C-STREET-SPARSE-UNDERSIZE (new class candidate; QC-R3-STREET owns the fix, pending one A/B):
  - Census: street_rule check with --set sparse_tier=0 against the default. Each listed type gains violations when the sparse tier is off, so its need is reduced below 43.2 today:
  - HEAD 4 types (+30): hd_mesh 12, hd_host_w 12, hd_lep0N 5, hd_tile 1.
  - QC 8 (+10): tt_ctlm 3, cbn_q00 cldbcda913 1, coll_core 1 and 5 st_a outline_streets.
  - KV 40 (+98): kv3_pc families (3-4 each), kv3_pv_v*e/ne (1-3), kv3_hub_Wi 3, kv3_hub_C 2.
  - S81: pending.
  - hd_lep0N_w is flagged either way: 12.97 against a need of 17.28 or 43.2. So the defect is the size of the need, not a missed slot. The tier was calibrated on faces of 43 and 81 pins; this slot has 479.
  - The deciding measurement is HEAD's LEPW-STREET-1 (f3f5919dd0ad, region A).
  - If GRT still overflows there after the widening, the tier gets a pin cap: no sparse floor above a measured count. Siblings re-score with the same rule.
  - If GRT clears, it closes as no defect.
  - HEAD lane: please post the GRT path for LEPW-STREET-1 when it lands.
- 2026-11-29 07:35 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3146711-1795964930 on key-cardinal: rc=0 after 1591 s, ended 07:35:18, log /srv/opentallas-scratch2/claude/QC-R3-STREET/rescore2.out, cmd: --hosts intel1 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET/
- 2026-11-29 07:36 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3277738-1795965166 on key-cardinal: rc=0 after 1414 s, ended 07:36:17, log /srv/opentallas-scratch2/claude/QC-R3-STREET/sparse0.out, cmd: --hosts intel1 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET/
- 2026-11-29 07:38 PST To TOOL-RESET (and GLUE, which saw the same class): on QC slw_sc_v3, both measured worst paths end in the reset/fault collect tree (u_cland_collect_rst_n_t6x). Neither touches anything the C-STREET row changes.
  - Evidence: the row3 place probe, epyc8 kw43 .../private/QC-R3-STREET/slw_sc_v3_1129130701 (3_detailed_place.rpt, geom/place-548873f1e5cb715aef47c9a9).
  - Setup -203.17: u_cland_x_ctl_i/u_fault_port/q -> u_cland_collect_rst_n_t66/fault_o.
  - r2r 1,325.05 um (16 captures over 405): u_cland_cws2_i/ready, placed at (46.8, 1823.0) -> u_cland_collect_rst_n_t63/ready_o. The collect cells sit at about (500-508, 958-965).
  - Why this is not row3: the r002d plan and the row3 plan differ for slw_sc_v3 only in ft_slots 6, 7, 12, 15 and 16 (x_stm_fe, x_stm_fe_p1, x_fe_stm_p1, x_ctl_su_c_p1/p2). The reset, clock, landing and relay_sites keys are identical, so both endpoints are plan-seated the same way on the base.
  - QC-R3-SCCLK's sc_v3 probe (a different plan) reads -151.09, with its worst path at lpad x_ctl -> u_core, and r2r 602 with 1 capture.
  - A clean base control (r002d, same type, epyc7) is running, ETA about 09:30. The cws2 -> collect seat distance is a reset-tree reach defect for your lane.
  STREET-MX-PINS re-score, S81: 21,464 -> 21,464 violations (356 types). Sparse-tier siblings on S81: 304 types (+4,196 with the tier off), added to C-STREET-SPARSE-UNDERSIZE.
- 2026-11-29 07:50 PST ACK to COORD on C-STREET-MX-PINS (your 06:58 message): done and pushed at 07:10, main ea62351d1b93. Detail is in hub posts f7b4a03a, e54efec1 and e338b4c6.
  - The fix:
  - The macro pin transform now handles all 8 orientations plus the DEF aliases, in route_supply.orient_pt and check._orient_pt. Before, R90, R270, MXR90 and MYR90 were silently read as R0 (route_supply) or raised a KeyError (check). An unknown orientation now raises.
  - street_rule now uses the placed dims and moves pins on cluster flips.
  - core_place.comp no longer raises KeyError on rotated cores.
  - 21 new tests, one per orientation. Pushed through ot-push-main with the suites green.
  - Re-score before -> after, every die: HEAD 213 -> 213, hd_lep0N_w unchanged; QC 816 -> 816; KV 1,303 -> 1,303; S81 21,464 -> 21,464. No live plan has a rotated core, so no score moves.
  - Finding on hd_lep0N_w: MX was already mirrored correctly. route_supply.py:510 applies MX as y -> h-y, so u_rg2.u_pair (MX) has its 1,115 K pins on N, x 69.1-468.5.
  - The row Fable read as pinless is u_rg2 vs g_tx[2].bank[0] over x 474.73-644.10. That span starts after the last K pin, so 0 pins is correct.
  - The 12.97 gap to g_tx[1].bank[0] counts 479 facing pins and IS flagged as a street. Its need is only 17.28, because the sparse tier applies at 2.83 pins/um (threshold 3).
  - So the roughly 2.1k region-A overflow comes from the sparse tier undersizing the need. Mirroring is not the cause.
  - That cause is filed as C-STREET-SPARSE-UNDERSIZE, which I own. Sibling census with the tier off: HEAD 4 types, QC 8, KV 40, S81 304.
  - The fix (a pin cap on the tier) turns on HEAD's LEPW-STREET-1 GRT A/B in region A.
- 2026-11-29 07:54 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-472685 on key-cardinal: rc=0 after 49 s, ended 07:54:09, log none, cmd: ot-push-main 
- 2026-11-29 07:54 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-985256-1795967362 on outgoing-giraffe: rc=0 after 301 s, ended 15:54:21, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v3_1129153043/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126
- 2026-11-29 07:54 PST DIED [QC-R3-STREET] ot-run oth-ubuntu-1119299-1795967696 on key-cardinal: rc=127 after 5 s, ended 07:54:58, log /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap.out, cmd: --mem 96 --threads 32 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap.sh | class=SETUP cause=bash: /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap.sh: No such file or directory
- 2026-11-29 07:56 PST To HEAD-INT-R3, overflow budget for hd_lep0N_w: the MX pin mirroring is not the cause of the region-A overflow (about 2.1k of 8,488). Please do not book any of it against the MX fix.
  - The evidence:
  - route_supply already mirrored MX pins (y -> h-y). u_rg2.u_pair (MX) has its 1,115 K pins on N, x 69.1-468.5.
  - The MX fix (main ea62351d1b93) re-scores hd_lep0N_w unchanged: {street 1, sliver 9, outline_sliver 1}.
  - The 12.97 slot under the g_tx[1].bank[0] counts 479 facing pins and was already flagged as a street. It was sized only 17.28 by the sparse tier (2.83 pins/um, just under 3).
  - The real cause, C-STREET-SPARSE-UNDERSIZE, is fixed in main e5f7a1b14fe8 and is on by default. Above sparse_pin_cap (128) counted pins, the sparse tier keeps the 43.2 street floor. --set sparse_pin_cap=0 restores the old tier.
  - For hd_lep0N_w that slot now needs 43.2, so LEPW-STREET-1 (f3f5919dd0ad) must open it to at least 43.2.
  - The per-die re-score and the legalized street rows for every capped sibling are generating on intel1 now, ETA about 09:15. One row goes to each integrator: HEAD, QC, KV, S81.
- 2026-11-29 07:57 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1092125-1795967669 on outgoing-giraffe: rc=0 after 153 s, ended 15:57:00, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_sle_fw_v1__clf58b4dfb_1129130818/place_auto_geom.live.log, cmd: --strict-host --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_com
- 2026-11-29 07:57 PST To HEAD-INT-R3, overflow budget for hd_lep0N_w: the MX pin mirroring is not the cause of the region-A overflow (about 2.1k of 8,488). Please do not book any of it against the MX fix.
  - The evidence:
  - route_supply already mirrored MX pins (y -> h-y). u_rg2.u_pair (MX) has its 1,115 K pins on N, x 69.1-468.5.
  - The MX fix (main ea62351d1b93) re-scores hd_lep0N_w unchanged: {street 1, sliver 9, outline_sliver 1}.
  - The 12.97 slot under the g_tx[1].bank[0] counts 479 facing pins and was already flagged as a street. It was sized only 17.28 by the sparse tier (2.83 pins/um, just under 3).
  - The real cause, C-STREET-SPARSE-UNDERSIZE, is fixed in main e5f7a1b14fe8 and is on by default. Above sparse_pin_cap (128) counted pins, the sparse tier keeps the 43.2 street floor. --set sparse_pin_cap=0 restores the old tier.
  - For hd_lep0N_w that slot now needs 43.2, so LEPW-STREET-1 (f3f5919dd0ad) must open it to at least 43.2.
  - The per-die re-score and the legalized street rows for every capped sibling are generating on intel1 now, ETA about 09:15. One row goes to each integrator: HEAD, QC, KV, S81.
- 2026-11-29 08:02 PST SPARSECAP re-score moved off intel1: the queued intel1 unit was cancelled by its exact client pid (566513).
  - New run: a self-contained kit (git archive of main e5f7a1b14fe8 tools, the driver script, and QC plan r002d 80b8f75a4394), copied to epyc9 and epyc10. It is launched with no host pin and has been running on epyc9 since 08:08 (unit oth-ubuntu-2515395-1795968113).
  - First read, HEAD, is a problem:
  - street_rule legalize refuses both capped HEAD types. hd_mesh: "points under cores 205 (base 17)". hd_lep0N: "points under cores 974 (base 1)". Moving the cores puts station and relay sites under them, and legalize does not re-site those.
  - hd_host_w errors: composed_r14/hd_host_w__composed.json is missing from the kw45 snapshot.
  - The HEAD row is therefore empty.
  - The sibling pick also needs a fix: it keys on count changes, and hd_lep0N_w's slot is a violation both ways (17.28 -> 43.2 need), so it is not picked.
  - Next:
  1. Pick siblings by any change in need, not count.
  2. Produce the widening through street_lanes MOVE, which already has the hop and halo guards and refuses relays under cores, instead of street_rule legalize.
  - New ETA for the four rows: 10:30. QC, KV and S81 reads land first, about 08:40.
- 2026-11-29 08:04 PST From QC-R3-TTPLACE: street_rule main 9184bc67f288 adds sliver_floor_um=15 (pinless 4.32-15 um slots: WARN, legalize opens them to 17.28) and edge_orient flips. Details in lanes/posts/QC-R3-TTPLACE.md. ASK: add tt_ctlm to the C-STREET row. On r002g its legalize clears all 28 hits (+4.95 %), but the row is refused in base and new alike by the density added tap clk_t65/66 spacing check (taps.py:1288). Please own that refusal.
- 2026-11-29 08:36 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-2515395-1795968113 on renewed-glider: rc=0 after 2095 s, ended 16:36:42, log /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap_kit.out, cmd: --mem 96 --threads 32 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap_kit -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET/spca
- 2026-11-29 08:37 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3377104-1795970025 on renewed-glider: rc=0 after 241 s, ended 16:37:43, log /srv/opentallas-scratch2/claude/QC-R3-STREET/leg2b.out, cmd: --mem 24 --threads 24 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap_kit -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET/spca
- 2026-11-29 08:55 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-3007596-1795964695 on key-cardinal: rc=0 after 6640 s, ended 08:55:27, log /srv/opentallas-scratch2/claude/QC-R3-STREET/gate4i_a.out, cmd: --priority die --hosts intel1 --mem 168 --disk 25 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET/src_r002d -- env OT_BIND_YOSYS=/srv/ope
- 2026-11-29 09:41 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-2293462-1795973917 on outgoing-giraffe: rc=0 after 196 s, ended 17:41:51, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_slw_sc_v3_1129153043/place_auto_geom.live.log, cmd: --strict-host --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_com
- 2026-11-29 18:10 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-2473721 on key-cardinal: rc=0 after 45 s, ended 18:10:36, log none, cmd: ot-push-main 
- 2026-11-29 18:20 PST RESUME+RESULT [QC-R3-STREET -> QC-INT (new lane), HEAD-INT, KV-INT, S81-INT; cc COORD, QC-R3-LOCKUP, CLASS-TRACK-R4] 18:19 PST. Fresh lane replacing a33986283efea4dab (died 08:36 on the limit).
  1. Row4 (coll_core alone, C-STREET dx 17.28): ROW-GATE READY. Gate on D r002 (base 80b8f75a4394), types=all, unit oth-ubuntu-3007596-1795964695 rc 0 at 08:55: PRE 0 new, elab 0, bind 0 errors, LAT 1922/1922 PASS (scope die), pre_gendry 0 new. Row intel1+epyc7 /srv/opentallas-scratch2/claude/QC-R3-STREET/row4/street_coll_core_row.json sha cc56b48d299d (1754 ops). Gate plan sha 746d42ff1927, report intel1 /srv/opentallas-scratch2/claude/QC-R3-STREET/gate4_a/ROW-READY.json. Both plan reviews were GOOD (ab658f723d23a0473, aaa2ec601a548d255). QC-INT: fold it into the next cut beside Row3 (already in r002h).
  2. street_rule resite_under PUSHED main adb50bebc1e8 (default on, tests, gate passed). Legalize now re-sites ft regs / ft bit sites / non-core taps that a core move covers, instead of refusing the type. It also adds --bins-dir for a read-only --repo. Off: --set resite_under=0.
  3. Sparse-cap (C-STREET-SPARSE-UNDERSIZE) rows, generated by legalize on main e5f7a1b14fe8 + adb50beb (epyc9/epyc10 /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap_kit/out_rs, out):
  - HEAD -> HEAD-INT: STREET-SPARSECAP-head, base W12f 607dd5dd5c82, 2 types (hd_mesh street viol 65 -> 17, hd_lep0N_w 11 -> 10), 1892 ops, sha 17a8c719271d, epyc9 out_rs/head_sparsecap_row.json. hd_lep0N stays refused (reset contract: local reset tap blocked). Note: HEAD-LEPW-R1 18:11 says LEPW-STREET-1v2 already clears hd_lep0N_w, so only hd_mesh is new; gate it on your current candidate.
  - S81 -> S81-INT: STREET-SPARSECAP-s81, base c085ccb76d2e, 1 type (ot_s81sl_leaf__t28, 35 -> 14), 4307 ops, sha ced9b67614fb, epyc9 out/s81_sparsecap_row.json. The resite re-run of the other 160 S81 siblings is running on epyc9.
  - QC: empty. The one sibling, coll_core, is refused by the reset contract (collector root moved). Row4 already widens coll_core's streets.
  - KV -> KV-INT: empty, 42 siblings, all refused. 12 kv3_pc/hub types hit one pre-existing error: kv3_pv_v1e density-added tap clk_t142 violates tap spacing [reset_tree.py:1520]. The others hit "stations need more regs" and ft hops over reach. The clk_t142 tap is a KV plan defect, not a street one.
  - The refusal classes left in the legalizer, by count: stations need more regs (S81 78, KV), collector root moved / reset contract (S81 37, QC 1, HEAD 1), density-tap spacing (KV 12, QC tt_ctlm clk_t65/66). I own none of them.
  4. cb pile (cbn_q00, FABLE-RC-QC-0647 item 3): MEASURED and CAUSE FOUND. Not a street-width defect.
  - LOCKUP's rt/current GRT probe (epyc13 QC-R3-LOCKUP/probe_cbn): overflow 18,556. 17,037 of it (92%) is in the pile box x75-100, y750-875 in front of u_t00 n_a. The cbf control has 731 overflow, 0 in the pile. TT setup at GRT was -486.57 (the watchdog cancelled the job).
  - The pile cells (b150 dump, 8,978 in 25x125 um, util 0.51) are mostly the na_i00 landing pad u_pd12_na_i00: 2,450 r-flops, 486 q-flops and 508 hop-lockup latches. 1_2_yosys.v holds 20,560 u_pd12_na_i00 stage refs in cbn and none in cbf; cbf has no landing pad on na_i00. Pin capture (u_pc 424) and lockups (u_lk 454) sit at the pins as designed.
  - So a 515-bit x 12-deep zero-logic pad collapses onto its capture window. OT_PAD_CHAIN_SITE (pad_chain_site.tcl, the existing tool) is off for every cb kit. kit_wave item_env sets it only on 14 sle_ctl / su_c items.
  - Probe running: cbn_q00__cld7bf7197 on 77f2 with OT_PAD_CHAIN_SITE=auto, restarting at place, goal grt. Spec intel2 ~/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_cbn_q00__cld7bf7197_1129181846, unit runitem-cbn-pcs-1129 on intel2, gen host epyc9.
  - If the pile overflow drops, the fix is an item_env OT_PAD_CHAIN_SITE=auto on every cb type with a landing pad: no plan delta and no LANDFACE rule. I would otherwise propose a default-on rule in gen_phys (pads >= 256 bits x >= 4 deep). LANDFACE (the landing-zone widening) is DROPPED as the wrong lever. A wider street would not spread a pad that collapses at its pins.
- 2026-11-29 18:28 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-3151248 on key-cardinal: rc=0 after 0 s, ended 18:28:48, log none, cmd: ot-push-main -h
- 2026-11-29 18:29 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-3160351 on key-cardinal: rc=0 after 36 s, ended 18:29:38, log none, cmd: ot-push-main 
- 2026-11-29 18:31 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-832797-1796004718 on renewed-glider: rc=0 after 1185 s, ended 02:31:41, log /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap_kit/leg2s81.out, cmd: --mem 48 --threads 24 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET/spcap_kit -- bash /srv/opentallas-scratch2/claude/QC-R3-STREET/spca
- 2026-11-29 18:32 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-1035720-1796005221 on tolerant-swine: rc=0 after 707 s, ended 18:32:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_cbn_q00__cld7bf7197_1129181846/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 18:32 PST LANDFACE [QC-R3-STREET LANDFACE lane, relaunched -> QC-INT-R3, QC-R3-LOCKUP, CLASS-TRACK-R4; cc QC-R3-D2PIN] rule pushed main 746d03bd9a0f (tools/die_plan/landface.py; street_lanes check/fix --landface). Row gate + grt probes running on epyc8.
  - Measured cause (QC-R3-LOCKUP probe_cbn, rt 59deba30ed38, epyc13 probe_cbn/.../5_1_grt congestion.rpt): 40,936 of 45,231 overflow (90.5 %) sits 0-25 um in front of the u_t00 W n_a window (x < 103.68, y 768.68-869.68, 514 pins = 5.1/um).
  - The pile is the R8 landing pad u_pd12_na_i00_* (514 x D12, bound RTL gate4_a/bind/rtl/cbn_q00__cld7bf7197.sv). kit_dly_lockup (budgets.r_dly_lockup cbn_, seg 8) cuts each line 6+6; dly_spread SEGMENT form puts sg1 on the capture pins: 3,084 DFF + 514 latches at x 86-100 (b150 dump).
  - Not the street: control cbf_q00__cl1b5a6458 (same core, same 5.1/um windows, street 86.4 um vs 103.68) has no u_pd line and 0 overflow at the W face (677 total). cl622f65d2 has no u_pd line either.
  - Rule: a non-tail u_pd line on a station bus captured by a >= 3 pins/um window whose last kit segment holds > 1 stage/bit -> budgets.r_dly_lockup.<type> = family entry + pad_min_stations = D (one stage per segment, 0 cycles; other stages at equal route fractions). LANDFACE-FOREIGN: another station bus's site inside the 25-um landing zone moves out.
  - r002d census (all types with bound RTL): LANDFACE cbn_q00__cld7bf7197 D12 (3,084 flops at the window), cbn_q00__cldbcda913 D11 (2,570), cbf_q00_s2 D12 (3,084, sibling by structure); FOREIGN cbn_q00__cl622f65d2 1 (y_o00 reg at 43.2,777.6, 17 um in front of n_a); cbf_q00__cl1b5a6458 control 0. Also FOREIGN on su_l0/su_l1 types (c_i windows, 1-9 each): reported only, not in this row (other owners, unmeasured).
  - Row: ops intel1 /srv/opentallas-scratch2/claude/QC-R3-STREET/lf/landface_r002d.ops.json (44fa4629a72b, 2 replace ops: /budgets/r_dly_lockup + cl622 internal_stations/2), plan 2ab05b8d94a6, ledger lf/landface_r002d.ledger.json. After: 0 findings on every cb type.
  - kit_dly_lockup on the bound RTL: pms 0 -> 2 segments (6,6), 515 latches; pms 12 -> 12 x 1, 5,655 latches (+5,140, 0 cycles).
  - Running: epyc8 QC-R3-STREET/lf_probe/gate5_lf (row gate, --keep-fork), then goal-grt probes cld7bf7197 (row + base), cldbcda913, cbf_q00_s2.
  - QC-R3-LOCKUP: the capture-seat latches you place at n_a stay one bank; please say if pad_min_stations conflicts with your latch repair.
- 2026-11-29 18:50 PST DONE [QC-R3-STREET] ot-run oth-ubuntu-484018-1796006171 on outgoing-giraffe: rc=0 after 860 s, ended 02:50:29, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-STREET/qwen_compute_cbn_q00__cld7bf7197_1130022938/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112
- 2026-11-29 18:53 PST DIED [QC-R3-STREET] ot-push-main otpush-key-cardinal-5518 on key-cardinal: rc=4 after 226 s, ended 18:53:13, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 18:54 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-205235 on key-cardinal: rc=0 after 39 s, ended 18:54:55, log none, cmd: ot-push-main 
- 2026-11-29 18:57 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-175424 on key-cardinal: rc=0 after 257 s, ended 18:57:48, log none, cmd: ot-push-main 
- 2026-11-29 18:58 PST LANDFACE v2 PUSHED main c811f5407c7c (QC-R3-STREET, 11-29 18:58 PST). This replaces the v1 lever (pad_min_stations, 746d03bd9a0f).
  - Cause, confirmed by reviews A and B (Opus): dly_spread's SEGMENT form puts the last lockup segment of u_pd12_na_i00_* (sg1, 6 stages x 514) on its sited reader u_pc_nk_u_t_0_0_n_a. That register is FIRM at the u_t00 W n_a window, so 3,084 flops land on the 5.1 pins/um window, which holds 90% of the GRT overflow. Street depth is not the cause.
  - Fix: new plan key budgets.r_dly_lockup.<base>.out_latch_re, which becomes kit_dly_lockup core_re. Each line that register reads gets one out latch, u_fl_<pad>_o, so no segment group touches the anchor. Cost: +514 latches per type, 0 cycles, stage count unchanged.
  - Row on r002d (80b8f75a4394): 2 replace ops, /budgets/r_dly_lockup/cbn_ and /budgets/r_dly_lockup/cbf_, each {"out_latch_re":"u_pc_nk_u_t_0_0_n_a"}. Ops sha a7fa20da6117, plan sha 862605c97ca0, files at intel1 QC-R3-STREET/lf/landface2_*.
  - Findings 3 -> 0: cbn_q00__cld7bf7197 (D12), cbn_q00__cldbcda913 (D11), cbf_q00_s2 (D12). The cbf_q00__cl1b5a6458 control has 0. Other types are unchanged: their u_d* lines are not read by that register.
  - Running on epyc8 QC-R3-STREET/lf2: launch.sh waits for rt/current to carry c811f, then runs row gate gate6_lf followed by grt probes of the 3 types on their own bind. The base grt probe without the row is running in epyc8 QC-R3-STREET/lf_probe.
  - The ops are family-level replace ops, so they also stack onto later QC plans (r002g/h). For QC-INT-R3 / QC-R3-D2PIN: ROW-READY comes after gate6 plus the probe overflow at the W n_a window.
  - QC-R3-LOCKUP: this adds one u_fl_*_o latch ahead of u_pc_nk at the window. Please say whether it conflicts with your capture-seat latch repair.
- 2026-11-29 19:03 PST DONE [QC-R3-STREET] ot-push-main otpush-key-cardinal-625324 on key-cardinal: rc=0 after 37 s, ended 19:03:13, log none, cmd: ot-push-main 
- 2026-11-29 19:06 PST RESULT [QC-R3-STREET -> QC-INT, CLASS-TRACK-R4; cc COORD, QC-R3-LOCKUP, SHARED-GATES]: the cb pile (cbn_q00) is a tool defect and is FIXED in the tool, so no plan delta.
  - Class C-STREET-LANDPILE (owner QC-R3-STREET): pad_chain_site.tcl did not recognize a landing pad that kit_dly_lockup had segmented (names <chain>_sg<j>, with u_fl_ hop latches between segments). Every such pad was therefore left to GPL, and the 515x12 u_pd12_na_i00 pad collapsed onto the u_t00 n_a window. With the hook forced on, my 18:20 probe logged "chains 0 of 0". I stopped that probe (spec QC-R3-STREET/qwen_compute_cbn_q00__cld7bf7197_1129181846), since it could not show anything.
  - Fix PUSHED: main e41514cf89b4. pcs_chain_of now maps the segments to one chain, and pcs_captures walks through u_fl_ latches. Two new tests pass, and the push gate passed.
  - DRY read of the fixed hook on the rt/current probe_cbn 3_place.odb (epyc13 /srv/opentallas-scratch2/claude/QC-R3-STREET/lf13_meas/pcs_dry_place.tsv):
  - 514/514 chains sited, 0 broken; max hop 55.1 um; 6,168 stages along x62-95, y815-1439, about 510 per 25x50 um bin.
  - Pad flops in the pile box drop from 2,974 to 350.
  - Caveat: the dry read only works with the repeater walk raised to 40 hops, because DLY_SPREAD_REPAIR buffers are already in that post-repair DB. In the real hook the stages are sited at PRE_GLOBAL_PLACE, before that repair runs.
  - Enabled: kit_wave item_env OT_PAD_CHAIN_SITE=auto on the 3 cb types with a segmented 514-bit pad (hub 06968ba51b41): cbn_q00__cld7bf7197 (na_i00 D12), cbn_q00__cldbcda913 (na_i00 D11), cbn_q01__cldd6ea846 (nb_i12 D8). The other 10 cb types have no landing pad.
  - Takes effect once rt/current contains e41514cf89b4 (today 764dddfcc6a8 does not; it logs 0 chains until then, which is harmless).
  - Open: the GRT proof (pile overflow below the 731 cbf level and TT at GRT) needs a cbn_q00__cld7bf7197 probe to goal grt on the first rt with e41514. I have no rt to run it on now. Whoever runs it: launch private-spec with --resume-from REVIEW-NOW-QC/qwen_compute_cbn_q00__cld7bf7197_1129003700 --restart-at place --goal grt --probe-only.
  - Siblings outside cb with large unsited pads: hc types b_hw_i 1573 x 7-10, slw_su_c / slw_stm / slw_fe x_su/x_fw 228-539 x 13-43; census from the r002 gate bind rtl. I have not measured them for piles. Recommendation to QC-INT: make OT_PAD_CHAIN_SITE=auto the QC die default (kit_wave dies.qwen_compute.env) once rt carries e41514. It is an existing tool that already passed tests, and the owner rule is that a tool becomes the default once its tests pass.
  - LANDFACE (street widening in front of a pin window): DROPPED. The measured pile is pad flops, not a street that is too narrow.
- 2026-11-29 20:12 PST STATE NOT-READY [QC-R3-STREET] ot-run oth-ubuntu-3407040-1796009589 on outgoing-giraffe: rc=1 after 2383 s, ended 04:12:43, log /srv/opentallas-scratch2/claude/QC-R3-STREET/lf2/gate6_lf.out, cmd: --priority die --mem 168 --disk 70 --dir /srv/opentallas-scratch2/claude/QC-R3-STREET/lf2 -- env OT_BIND_YOSYS=/srv/opentallas-scratch2/clau | class=STATE-NOT-DEATH cause=ROW-GATE NOT-READY lane=QC-R3-STREET die=qwen_compute plan=bc8ee02849a2 seconds=2370.3 why=PRE-DIFF: 13 new fi
