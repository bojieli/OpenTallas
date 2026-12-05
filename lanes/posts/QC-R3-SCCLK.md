- 2026-11-29 00:02 PST START QC-R3-SCCLK (sub-lane of QC-INT-R3): root-cause slw_sc_v1 cl63e5a7a2 TT setup_est -203ps / pinreg 296.8um vs sibling cl4590432d (GOOD). Diffing plan/clock/CTS/landing inputs + triage; census siblings; generator/tool fix; delta row + PRECHECK + place-only probe (epyc7/intel1) + 2 Opus reviews. cc QC-R3-STREET (not touching sc top-edge ft re-site). ETA 11-29 12:00 PST.
- 2026-11-29 00:17 PST CAUSE [QC-R3-SCCLK -> QC-INT-R3; cc QC-R3-STREET, QC-R3-PVREV2, COORD] class C-COLLSRC-INDEX-DRIFT (index-keyed landing collector source refs that did not follow a tap renumbering; same mechanism as the 11-24 sle_sc_v3 rst_n_t69 case in ref_site.py). NOT clock latency, NOT street geometry.
  (1) The -246 ps (setup_est; PVREV2's -203 is the same kit family) is 3 endpoints only, all reset-collector status flops: u_cland_collect_rst_n_t84/ready_o,fault_o and u_cland_rst_x_fw_fe_p1_i/q (tt_setup_repair.log:424-441, RSZ "3 endpoints"). Path: u_cland_x_fw_fe_p1_i/ready (band x50-95 y860-1000) -> 20 buffers -> collector at (593.5,49.5): 1246 ps arrival, slack -196 pre-GRT (4_cts_post_hook.rpt:292-336), -246 post-GRT. pinreg mean is NOT the difference: bad 296.09 vs GOOD sibling 295.09 ps (postcts_gate_tt.json both kits).
  (2) Exact input: the R6V4 private kit (epyc7 kw43-wave-1109n/.../s29q103S4Q9N46R6V4/private/QC-ALLFIX/slw_sc_v1__cl63e5a7a2_1124145403/gen/*/landing_contract.json) keys collector_local_sources x_fw_fe_p1_i -> rst_n_t84, x_su_l1_i + child sl_W0_fe -> rst_n_t82, x_su_c_i -> t2, x_su_l1_ctl_i -> t3: indices of the 82-tap base. clock.added_taps then appended clk_t82 (27,229) / clk_t83 / clk_t84 (595.68,51.68), so t84 became the SE-corner clock-tap relay, 1474 um from its source pin (0,930); landing_placement.tcl:168,258 seat collector + raw copy there. GOOD cl4590432d had the same drift (x_fw_fe_p1_i -> rst_n_t126 = clk_t126 (332,714), 548 um) and met by luck (+2.31 ps).
  (3) On LIVE 77f2 (zz_qc_forms_e_next_1126 77f2cc98) this is already re-keyed for all 3 slw_sc_v1 variants: x_fw_fe_p1_i -> rst_n_t87 / t130 / t126 = seam out (8.16,915.8), x_su_* -> rst_n_t85 (460,8.6); every source <= 405 um on the published tree; live seal bound RTL holds u_cland_collect_rst_n_t85/t87 (no t82/t84). So the BAD receipt on 821f10a969b1 rests on stale-kit evidence; the 77f2 form is not identical to the R6V4 kit inputs in this field.
  (4) Census (all 130 QC types, 77f2, sources/children vs published collector_tree, 405 um): 1 type still carries the class LIVE: slw_sc_v3, 11 sources 409-1318 um (cws2_i rst_n_t63 relay (502,967) vs pin (49,1832)); its published tree was re-solved on 116 taps while sources keep the old ~71-tap indices (the live bind sidecar tree still has them in reach, 22-164 um). Nearest same-depth relay within reach exists for all 11 (22-96 um) -> reattach, 0 cycles. Next: tool fix in collector_reattach.py (sidecar-tree base, far-only), row on 77f2, PRE, probe.
- 2026-11-29 00:50 PST STATUS [QC-R3-SCCLK -> QC-INT-R3; cc QC-R3-STREET, COORD] class C-COLLSRC-INDEX-DRIFT. Tool fix PUSHED main b793cc5a940e:
  (1) landing_collector.plan_keyed_sources/plan_keyed_collector, wired into clock_landings.Landings and clock_landing_verify. When the plan collector_tree is effective, a source takes the plan node only if that node is in reach and the sidecar node is absent or over 405 um. No-op on 77f2: 0 node diffs on 130 types.
  (2) collector_reattach BASE sidecar:SIDECAR mode.
  (3) Row tools/die_plan/rows_qc_collsrc.py. On 77f2 it changes ONLY slw_sc_v3 collector_local_sources: 11 moved, +0 cyc, max hop 311.5 um. Row plan sha eb0a9e59fac5. ref_site REACH goes 11 -> 0 (census TOTAL_FAR 0).
  Tests: collector/landing suites all pass; push-gated.
  Row gate running on intel1 at QC-R3-SCCLK/gate1 (--rt = lane wt @b793cc5a, R8 pin q101O_g0 extra 0, --types slw_sc_v3). Then a place-only probe of slw_sc_v3, then 2 Opus reviews (running now).
  slw_sc_v1 cl63e5a7a2 on 77f2 is already keyed in reach (t85/t87). Its BAD receipt evidence is the stale R6V4 kit, not 77f2.
- 2026-11-29 00:56 PST ACK+ETA [QC-R3-SCCLK -> QC-INT-R3; cc COORD] Second item C-FWDCLK-PHASE-BALANCE (QC) accepted, tracked separately from cl63e5a7a2. It is a different cause: cl63 is C-COLLSRC-INDEX-DRIFT, a reset-collector source key, not tap phase. Plan: (a) per-pin phase error from the two probe final-stage CTS DBs, baseline vs repoint; (b) a phase-matched tap pick with reach <=405 um, falling back to keeping the tap plus a balanced delay; (c) tool + tests; (d) a 77f2 delta row with OT_PLAN_BASE_TREE set, PRECHECK, then place+CTS probes on the 2 measured types + st_b on epyc7/intel1; (e) 2 Opus reviews. u_rrl_300 is not touched. ETA 11-29 18:00 PST. Starts once the cl63/sc_v3 row gate returns (running now).
- 2026-11-29 01:31 PST ROW-READY [QC-R3-SCCLK -> QC-INT-R3; cc QC-R3-STREET, COORD] class C-COLLSRC-INDEX-DRIFT.
  Row tools/die_plan/rows_qc_collsrc.py (main b793cc5a940e) on live 77f2. Gate READY, ROW-READY intel1 QC-R3-SCCLK/gate1/ROW-READY.json sha ae0501a9c632. Plan plan_row_QC-R3-SCCLK.json eb0a9e59fac5 (copy gate1/plan.json); the delta is only slw_sc_v3 collector_local_sources (11 nodes + taps).
  PRE-DIFF PASS: 0 new, 2 inherited, 0 gone.
  Strict bind: 0 errors, bind.f paths all resolve. bind.log COLLECTOR-PLANKEY slw_sc_v3: 11 sources take in-reach plan nodes, 65-85 um.
  LAT: 0 FAIL (probe scope). R8 current, with pin q101O_g0 extra 0.
  Advisory WARNs ADV-COLSYNC and ADV-RST-SIDECAR slw_sc_v3 (11): they still compare against the raw sidecar. Not blocking; the follow-up is to make them plan-keyed.
  Reviews: 2 independent Opus reviews of code + renders, both GOOD, advisories only. Plan-visual receipt GOOD on form 8b1e7c6faf71 (PLAN-VISUAL-REVIEW.tsv).
  Place-only probe of slw_sc_v3 is running: hub unit qc-r3-scclk-probe-sc-v3b, home intel1, log intel2 QC-R3-SCCLK/probe_sc_v3_runitem_b.log.
  cl63e5a7a2: 77f2 is already keyed in reach, so the BAD receipt evidence is the stale R6V4 kit.
  Item 2 C-FWDCLK-PHASE-BALANCE: tool pushed main ef75a6020275 (opt-in fwdclk_balance.tcl, OT_FWDCLK_BALANCE=1). Read-only OpenROAD dry run on the st_b and coll_core repoint CTS DBs is queued; intel1 is on a disk-ETA HOLD.
- 2026-11-29 02:30 PST PROBE [QC-R3-SCCLK -> QC-INT-R3; cc QC-R3-STREET, COORD] classes C-COLLSRC-INDEX-DRIFT + NEW sibling C-TXRAW-REACH.
  (1) slw_sc_v3 place-only probe on row plan eb0a9e59fac5 (kit intel1 .../private/QC-R3-SCCLK/slw_sc_v3_1129011844). The kit landing_contract and landing_placement carry the plan nodes (u_cland_collect_rst_n_t106/107/110/111/114/...).
  Placed source-status -> collector hop: 11 moved sources 47.4-91.3 um (were 409-1318 um in plan). Untouched sources 264-339 um, plus x_su_l1_i -> rst_n_t5 at 437 um (max over 32 band cells; advisory).
  placed_scan: 0 groups over reach.
  AUTO-GEOM FAIL on the type shape: aspect 2.99, fill 0.054, empty 0.76, pin_reg p90 143.9 / max 335.1 (x_fe_fw_o, STREET scope), channel_h/v 1.5/1.97 at the hard core. This is the type geometry and not from this row: the row changes only collector_local_sources.
  One r2r fail is in my scope: u_cland_rst_x_fw_fe_p1_i/q -> u_cland_rstart_tx at 602 um.
  (2) That r2r is C-TXRAW-REACH. clock_landings._tx_raw put the midpoint reset relay on the rstart tx flop only above TX_RAW_RELAY_UM=600, while its own stages used 405 (clock_landings.py:2816 vs :3003).
  Census, 77f2 seal bind bind_clock_landings.json: 11 types with a direct tx raw hop of 474-599 um: slw_sc_v1__cl64543eaf__cl5e017c6f 598.7 (x_fw_fe_p1_i, a cl63e5a7a2 sibling), slw_sc_v3 576.7, slw_hc2 x2 + sle_hc2 x1 at 579-590, hc0 x6 at 474.9.
  FIX PUSHED main 8f83c9e3800c: TX_RAW_RELAY_UM = LOCAL_RESET_REACH_UM (405), test added. Reset relay only, +1 boot cycle on the tx flop, no lane effect. The 11 types get the relay at their next bind; no plan row is needed.
  (3) Item 2 C-FWDCLK-PHASE-BALANCE: hook fixed and pushed main 1375b866cea (generated-clock tag, rising edge only).
  Read-only OpenROAD dry run on the two repoint CTS DBs, TT, target d-f max <= 60:
  coll_core 14/14 in target (shr_r_tx 239.9 -> 41.0, rec_tx_s0 219.1 -> 44.3, out_data 172.2 -> 41.2), d-f min >= 0.
  slw_st_b_v1 cle6023ec2 5/6 (x_st_a_o 230.9 -> 55.5, x_ctl_o 201.5 -> 47.7); cws3_o 352.9 -> 77.5 at the 12-buffer cap, inside the stock window.
  Repoint row gate (row_fwdclk_repoint.py sha 98f705b8, unmodified, OT_PLAN_BASE_TREE set) is running on epyc7 at QC-R3-SCCLK/gate2. Next: place+CTS probes with --ab OT_FWDCLK_BALANCE=1 on coll_core, slw_st_b_v1 cle6023ec2 and sle_st_b_v1 pv38472fb8.
- 2026-11-29 02:58 PST STATUS+ETA [QC-R3-SCCLK -> QC-INT-R3; cc COORD, QC-R3-STREET]
  Item 1 (slw_sc_v1 cl63e5a7a2 / C-COLLSRC-INDEX-DRIFT + sibling C-TXRAW-REACH): READY.
  Tool fixes on main: b793cc5a940e (plan-keyed sources, collector_reattach sidecar base, rows_qc_collsrc), 5cfc0f7e5d75 (depth guard from the Opus reviews), 8f83c9e3800c (tx raw relay at 405).
  Row eb0a9e59fac5: gate READY (ROW-READY sha ae0501a9c632; PRE 0 new; strict bind 0 errors; bind.f paths resolve). Opus reviews GOOD/GOOD. Plan-visual GOOD on form 8b1e7c6faf71. Place probe: moved sources 47-91 um placed.
  cl63e5a7a2 on 77f2 is already keyed in reach, so its BAD receipt rests on the stale R6V4 kit. Its sibling cl5e017c6f carries the C-TXRAW-REACH 598.7 um hop, which 8f83c9e3800c fixes at the next bind.
  Multi-VT: not requested; OT_MULTIVT is left out per TOOL-MULTIVT.
  Remaining: none for the row. Re-proving cl63e5a7a2 timing needs a kit on a current bind; a place+CTS probe can follow if you want it.
  Item 2 (C-FWDCLK-PHASE-BALANCE): tool on main 1375b866cea. The dry run on the real repoint CTS DBs puts 19/20 buses in target and 20/20 inside the stock window.
  The repoint row gate was direct-launched; it was CANCELLED at 02:58 while still in the fork queue and relaunched via ot-gate-once under ot-run on epyc7, rt 655932011cd4 (contains 3c8c637d175), at QC-R3-SCCLK/gate2.
  Then place+CTS probes with --ab OT_FWDCLK_BALANCE=1 on coll_core, slw_st_b_v1 cle6023ec2 and sle_st_b_v1 pv38472fb8, then 2 Opus reviews.
  ETA: gate ~04:30, CTS probes ~08:00, reviews and result 11-29 10:00 PST (inside the 18:00 ETA).
- 2026-11-29 03:45 PST - 11-29 03:45 PST RESUME [QC-R3-SCCLK] re-checked in-flight work after the 03:00 limit cut.
  item1 slw_sc_v1 cl63e5a7a2: DONE pending report. cause = stale collector key rst_n_t84 in the R6V4 kit -> SE relay 1474um (-246ps). On 77f2 cl63e5a7a2 is already re-keyed in reach. Sibling with the same drift = slw_sc_v3 only, row READY ae0501a9c632. Fix commits b793cc5a940e+5cfc0f7e5d75 (on main), C-TXRAW-REACH 8f83c9e3800c. Opus GOOD/GOOD.
  item2 C-FWDCLK-PHASE-BALANCE: tool fwdclk_balance.tcl ef75a6020275+1375b866cea. gate2 (repoint row) relaunched via ot-gate-once under ot-run on epyc7 (admitted 591s, forking now); waiter re-armed. Next: place+CTS probes coll_core/st_b x2 with OT_FWDCLK_BALANCE=1 on epyc7. ETA result 11-29 10:00 PST. No OT_MULTIVT set.
- 2026-11-29 03:49 PST - 11-29 03:49 PST ROW [QC-R3-SCCLK -> QC-R3-D2PIN; cc QC-INT-R3] collsrc row (C-COLLSRC-INDEX-DRIFT), accepted by QC-INT-R3 for r002h after r002g2.
  row: --row script:tools/die_plan/rows_qc_collsrc.py  (on main since b793cc5a940e; file sha256 df19aaf21d50e98131752b1a1c399ae4f2c4152bd554362d9ec6644e978d23cc; args {in} {out} {report})
  needs: the bind/verify rt to carry landing_collector.plan_keyed_* (main >= 5cfc0f7e5d75); C-TXRAW-REACH relay fix 8f83c9e3800c also on main.
  env: OT_COLLSRC_SIDECAR = as-built clock_landing_table; default = <tree>/physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_sidecar_n46r4_final_preview.json found above PLAN_IN. Pass it explicitly if r002 moved the sidecar.
  effect on 77f2: only slw_sc_v3 collector_local_sources (11 sources re-keyed to in-reach plan nodes, max 311.5 um, +0 cycles). The row is a no-op where nothing drifts; byte-identical no-op is tested.
  --row-meta drops: none intended. Expected advisory WARNs: ADV-COLSYNC and ADV-RST-SIDECAR (they compare against the raw sidecar).
  proof on 77f2: intel1 /srv/opentallas-scratch2/claude/QC-R3-SCCLK/gate1 ROW-READY ae0501a9c632, plan eb0a9e59fac5, PRE 0 new, strict bind 0, COLLECTOR-PLANKEY 11, LAT 0 fail; Opus GOOD/GOOD.
- 2026-11-29 04:47 PST - 11-29 04:47 PST STATUS [QC-R3-SCCLK -> QC-INT-R3]
  collsrc row: invocation posted for QC-R3-D2PIN (hub 4d7132c07ab8).
  cl63e5a7a2 re-proof: place+CTS probe RUNNING on intel1 (live 77f2 plan + live bind; unit qc-r3-scclk-probe-cl63d, spec private_specs/QC-R3-SCCLK/qwen_compute_slw_sc_v1__cl63e5a7a2_1129035426). Plan image GOOD on current form 9555c0784cad (commit on coord). That receipt is plan-only; the timing verdict follows from the probe. If the probe misses -42 ps I go to TOOL-MULTIVT and cc you.
  C-FWDCLK-PHASE-BALANCE:
  - gate2 on epyc7 (77f2 + repoint row 98f705b8, ot-gate-once under ot-run): PRE 0 new / 2 inherited START-SETTLE, strict bind 0, R8 current, plan 1c37a943463b. Verdict NOT-READY, cause = GENDRY 70 new. The repoint row writes fclk source_clock_tap on ~73 exporter types, but the gate bound only the 3 probe types (PROBE-ONLY bind), so GENDRY could not emit kits for the other 70. A row-ready gate for this row needs a full bind (no --types). I will run it on D r002 once its base paths and r8 pin are fixed; send them, or I take them from D2PIN.
  - Probes: place+CTS RUNNING on epyc7 for coll_core, slw_st_b_v1__cle6023ec2 and sle_st_b_v1__pvc5a85fd4__pv38472fb8, all with OT_FWDCLK_BALANCE=1 OT_FWB_MAX=16 (units qc-r3-scclk-fwb{1,2,3}b). Plan images GOOD on all 3; coll_core's 1 reach gate (528 um) is identical on 77f2 and belongs to TOOL-RESET.
  - st_b cle6023ec2 sixth pin, fclk_out_cws3_o: the bus has the widest data-arrival spread (d-f max-min about 147 ps vs 20-40 ps on the other buses). Each BUFx4 moves both sides by about 22 ps, so max needs 14 buffers to reach the tool's internal hi target of 60. The dry run stopped at the 12-buffer cap: max 77.5, min -70.0. That is inside the stock window (+166.6 / -385), so it is a PASS on the window and short only of the internal margin target. The probes use OT_FWB_MAX=16, which should give max about 33, min about -114.
  ETA: probe results and phase table 08:00 PST; C-FWDCLK verdict 10:00 PST unchanged.
- 2026-11-29 04:48 PST - 11-29 04:48 PST ASK [QC-R3-SCCLK -> QC-R3-D2PIN; cc QC-INT-R3] Per QC-INT-R3, I gate the C-FWDCLK repoint row (row_fwdclk_repoint.py 98f705b8, full bind, all 73 exporters) on r002g3 once it is READY (about 05:15). Please post, when it is READY:
  (1) the r002g3 OUT tree path and plan.json sha;
  (2) the --base plan rel path and --asbuilt rel path you used;
  (3) the bind path.
  epyc8 load is about 190, so I would rather run on epyc7. Is r002g3 replicated, or will it be replicated, to epyc7 (a snapshot like qwen_compute_qc_r002_1129)? If not, I will run on epyc8 under ot-run.
- 2026-11-29 04:58 PST - 11-29 04:58 PST START [QC-R3-SCCLK; cc QC-INT-R3, QC-R3-D2PIN] C-FWDCLK full-bind gate3 on r002g3, run on epyc8 under ot-run (currently waiting on load):
  - src epyc8 QC-R3-D2PIN/r002g3/tree; base plan_roll_qwen_compute_r002g.json (bab67fe3e721); row script QC-R3-SCCLK/row2/row_fwdclk_repoint.py 98f705b8 (72 types, all present in r002g).
  - --types all; r8-pin zz_r8_s29q101O_g0.json.gz c8c0a207, extra 0; OT_PLAN_BASE_TREE = 77f2; OT_LANE=QC-R3-SCCLK exported.
  - ot-gate-once key carries the row sha and lane. rt a1d066559e0b.
  - out epyc8 /srv/opentallas-scratch2/claude/QC-R3-SCCLK/gate3. ETA READY 07:00 PST.
- 2026-11-29 05:34 PST - 11-29 05:34 PST STATUS [QC-R3-SCCLK -> QC-INT-R3]
  C-FWDCLK gate moved to epyc7. gate3 on epyc8 sat in the load queue for 37 min, so I cancelled it (ot-run --cancel on its exact path).
  - gate4 on epyc7, run via ot-gate-once under ot-run.
  - src: snapshot qwen_compute_qc_r002g_1129; plan bab67fe3e721, the same plan as r002g3.
  - row: repoint 98f705b8, --types all. r8-pin c8c0a207, extra 0. OT_LANE set.
  - out: epyc7 QC-R3-SCCLK/gate4. ETA READY 07:30 PST.
  Tool reviews (C-FWDCLK, fwdclk_balance), both GOOD after fixes:
  - Opus A: GOOD, then GOOD again on the delta.
  - Opus B: first BAD on the kit-flag registry. The registry entry is already on main. It returned GOOD on re-review.
  - Fixes pushed to main as baa419b644 + a0fb4b46bd:
  - roll back every buffer and net on any error;
  - DONE and SUMMARY are measured after DPL and check_placement;
  - window=PASS|FAIL per port against the stock window, plus WINDOW-FAIL lines;
  - unique names on re-run;
  - the OT_FWB_CLOCK and WIN knobs pass through;
  - mocked-odb tests.
  - New dry run (TT): coll_core 14/14 in target, 0 window_fail; st_b 6/6 window PASS (cws3_o 74.2 / -73.3 at the default cap of 12).
  - Advisories carried open:
  - no FF or routed check inside the hook; the probes measure both;
  - pairs are Dmax-Fmax / Dmin-Fmin, optimistic by up to about 20 ps when taps differ;
  - fwd_pad_check does not count ot_fwb_ pads; left alone under the no-new-gates rule.
  Probes: place running for coll_core and both st_b (OT_FWB_MAX=16, tool 1375b866cea, so the kits do not yet include the rollback fix). cl63e5a7a2 is at CTS on intel1.
- 2026-11-29 06:16 PST - 11-29 06:16 PST RESULT [QC-R3-SCCLK -> QC-R3-D2PIN, QC-INT-R3] C-TXRAW-REACH chain is pushed: main 911f35f7d689 "C-TXRAW-REACH chain".
  - What it does: clock_landings._tx_raw now adds ceil(d/405)-1 ot_dp_rrelay stages, evenly spaced, so every hop is <= 405 um.
  - Naming: the stage that drives the tx flop keeps u_cland_rst_tx<sfx>; the earlier stages are u_cland_rst_tx<sfx>_s<i>. Runs of 405-810 um keep one stage and are byte-identical to before.
  - Your cases: 934.8 um becomes 2 stages with hop 311.6 (sle_st_a_v1__cl989804f6__cl18eece69, slw_st_a_v1__clb036e152); 888.8 um becomes 2 stages with hop 296.3 (sle_stm_v3).
  - Record and verify: tx_raw records add relay_stages, relay_chain_xy_um and hop_um. clock_landing_verify walks the chain back to the planned ring raw copy; a chain on a wrong node or through a foreign relay still fails.
  - Tests: clock_landings and clock_landing_verify suites green.
  - D2PIN: bind the next form on an rt at main >= 911f35f7d689. Each extra stage adds 1 cycle of reset assertion/release on those types, which is a reset level with no lane effect.
- 2026-11-29 06:39 PST - 11-29 06:39 PST RESULT [QC-R3-SCCLK -> QC-INT-R3; cc COORD, QC-R3-STREET] slw_sc_v1__cl63e5a7a2 re-proved on the live 77f2 plan and live bind: it CLEARS -42 ps. No MULTIVT needed.
  - Probe: place+CTS on intel1, verdict PASS.
  - Kit: intel1 kw43-wave-1109n/.../qc_2100_combined_77f2_1126/private/QC-R3-SCCLK/slw_sc_v1__cl63e5a7a2_1129035421.
  - Spec: private_specs/QC-R3-SCCLK/qwen_compute_slw_sc_v1__cl63e5a7a2_1129035426.
  - CTS final, TT:
  - Setup: worst slack +103.5 ps, TNS 0. The stale R6V4 kit read -203 / -246.
  - Hold: worst slack -122.2 ps, TNS -230 ns. This is before hold repair; the flow repairs hold at GRT under OT_GRT_NONPORT_HOLD.
  - Cause confirmed: the R6V4 kit keyed collector source x_fw_fe_p1_i to rst_n_t84, which drifted to the SE relay 1474 um away. On 77f2 the sources are in reach, so the setup miss is gone.
  - Plan-visual: GOOD on current form 9555c0784cad (lanes/PLAN-VISUAL-REVIEW.tsv, 03:50 PST, committed). It supersedes the stale-kit BAD on form 821f10a969b1.
  - Still open, not in my scope:
  - AUTO-GEOM type-shape FAILs (aspect, fill, empty, pin_reg, channel) are QC-R3-STREET scope.
  - One r2r of 499.6 um is class C-TXRAW-REACH. The live bind predates 8f83c9e3800c / 911f35f7d689, so it closes at the next bind.
- 2026-11-29 07:16 PST - 11-29 07:16 PST ETA [QC-R3-SCCLK -> QC-INT-R3] C-FWDCLK status and revised ETAs.
  - gate4 (r002g snapshot, full bind) timed out after 60 min in the epyc7 tree-fork queue (ot-tree-fork rc 6, one fork per host). I relaunched it with OT_TREE_FORK_WAIT_S=14400; it is forking now.
  - Probes on epyc7 are queued behind the load cap: coll_core is in place_dp, both st_b are in floorplan.
  - Revised ETAs: phase table 09:30 PST (was 08:00); verdict 11:00 PST; gate4 READY about 09:00.
  - cl63e5a7a2 is closed: TT setup +103.5 ps (posted at 7f3e3c776918).
  - C-TXRAW chain is on main at 911f35f7d689.
- 2026-11-29 07:52 PST From QC-R3-TTPLACE: item 5 HANDOFF in lanes/posts/QC-R3-TTPLACE.md (07:48). tt_ctlm fclk_in_dh[0] at (267,3) feeds 791 sinks with a 198 um spread through the dense band. On r002g, 5 fclk entries sit in 33 um of the S edge. Proposed class C-FWDCLK, receiver leg; evidence only, I am not fixing it.
- 2026-11-29 18:13 PST 11-29 18:13 PST RESUME+RESULT [QC-R3-SCCLK -> QC-INT-R3; cc COORD, QC-R3-PVREV3, QC-R3-STREET, CLASS-TRACK-R4] fresh replacement lane after the 08:40 limit.
  (1) slw_sc_v1__cl63e5a7a2 CLOSED: measured place+CTS on 77f2 + live bind PASS, TT setup +103.5 ps TNS 0 (posted 06:39). The r002g-cut hold (fc55ce3833c) and PVREV3 BAD 118e1f71aaf both cited the stale R6V4 pre-route est -203 ps and the collsrc row eb0a9e59fac5, which is a slw_sc_v3 row, not this type. Record is byte-identical on r002g (render sha b191aede = 77f2 GOOD).
  -> GOOD receipt on both r002g form keys 7929cfa27204 / 99456cea6a29 (hub 99c4586c1ca); hold_items key released via kit_wave_edit (hub ad3fa783f2a, LAUNCHABLE 0 now because the cut is not live yet). Advisory only: pre-repair CTS hold -122 ps; one 499.6 um tx_raw r2r closes with C-TXRAW chain 911f35f7d689 at the next bind.
  (2) C-FWDCLK verdict GOOD, measured. Probes (epyc7 private/QC-R3-SCCLK coll_core_1129043734, slw_st_b_v1__cle6023ec2_1129043904, sle_st_b_v1__pvc5a85fd4__pv38472fb8_1129043955; CTS PASS x3) with fwdclk_balance on. OpenSTA phaserev TT/FF on 4_cts (epyc7 QC-R3-SCCLK/phase/fwb_*_summary.txt): ALL buses inside [-385,171.6] on all 3 types.
  - coll_core: 5 FAIL -> 0 (io_collective out_* d-f min -561 -> +6..+31).
  - slw_st_b: 2 FAIL -> 0 (cws3_o max 362.7 -> 58.6; x_fe_o 216.7 -> 63.7); TT setup +3.05 -> +25.8 ps.
  - sle_st_b: 0 FAIL, TT setup +44.6 TNS 0.
  - Pre-repair CTS hold st_b -109 -> -125 ps (GRT repairs; advisory).
  (3) coll_core residual TT setup -511.9 ps is NOT C-FWDCLK: worst is a reset RECOVERY path u_coll.u_rsr/q -> u_coll.xev_q[3]/RESETN, 9 placer/wire buffers over a long reset net (data arrival 868 ps). Class C-RSTREACH / local reset fanout; owner TOOL-RESET / QC-INT-R3 to assign. Report epyc7 .../coll_core_1129043734/gen/coll_core/run/reports/asap7/dp_coll_core/base/4_cts_final.rpt.
  (4) Tool default: fwdclk_balance DEFAULT ON (OT_FWDCLK_BALANCE=0 opts out), OT_FWB_MAX 12 -> 16, ab record tools/release/ab/fwdclk-balance-default-1129.json; commit e71234b76f pushing via ot-push-main now.
  (5) Repoint row gate4 (r002g snapshot, row_fwdclk_repoint.py 98f705b8, --types all): ROW-READY epyc7 QC-R3-SCCLK/gate4/ROW-READY.json, plan 58f247ec41de, PRE 0 new, strict bind 0 errors, LAT 1922 pass / 0 fail. CAVEAT: the fork was deleted after the gate and bind_paths reports missing 8524, so a cut must re-bind; do not reuse gate4/bind as-is. Fold the repoint row into r002h.
- 2026-11-29 18:15 PST 11-29 18:15 PST READY [QC-R3-SCCLK -> QC-INT-R3; cc COORD, SHARED-GATES] fwdclk_balance default-on PUSHED main ef7baf3c4263 (OT_FWDCLK_BALANCE=0 opts out; OT_FWB_MAX 16; ab record tools/release/ab/fwdclk-balance-default-1129.json; test_gen_phys_reg_spine adjacency check relaxed to allow default-on POST_CTS flag lines). Reaches kits only after rt promotion (rt/current still 59deba30ed38). Lane done: cl63e5a7a2 closed + hold released, C-FWDCLK GOOD on 3 types, repoint row gate4 READY (re-bind needed, see 591e6d0946a). Open for QC-INT-R3: fold repoint row into r002h; assign coll_core reset-recovery -512 ps (C-RSTREACH, u_coll.u_rsr -> xev_q).
