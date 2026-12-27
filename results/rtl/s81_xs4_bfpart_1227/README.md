# XS4-POR (2026-12-27): ot_s81sl_xs4 table lookups split by arrival-table group

Change: the BF (g_bk) and q (g_qk) lookups AND-OR inside one kept module per table group (bfpart x 10, qpart x 12) and OR the
partials.  Combinational regrouping only; no register, port, parameter or stage changed.
xs4 sha256 6a168490d663... (old, = origin/main 6d542d85428) -> 0fb74e72b39d... (new).

Simulation (verilator 5.050, epyc9):
- eq_default.out, eq_narrow.out, f_*.out: tools/s81_slice/xs4_equiv.sh against main ot_s81sl_xs, forms default, narrow, wreg, rdq,
  hops, narrowh, narrowx, xout1, xout4, pipe, pipen: all PASS.
- ls_def.out, ls_nar.out: tools/s81_slice/xs4_lockstep.sh OUT old.sv default|narrow: old vs new, every edge, 39/39 PASS.
- Negative controls: eq_bfpart.out / eq_qpart.out (mutant detected), ls_BFPART.out (15 of 39 cases FAIL), ls_QPART.out (22 FAIL),
  ls_srcmut.out (group 3 dropped from the SOURCE-bit OR by a temporary sed edit, not committed: 39 of 39 FAIL).
  The valid-bit mutants change only the fault output, so the dense cases (fault already set) do not see them.

LEC (yosys 0.68):
- cl_*.equiv_status.txt: tools/s81_slice/xs4_comb_lec.sh (flops and macros cut into ports).  default: 200789 of 200790 proven;
  NARROW + XOUT2: 543126 of 543127.  The one unproven bit, u_ctl.p1_gobf, is also the only unproven bit of old against old
  (cl_base).  Mutants: BFPART 17 unproven (bvl / bvh), QPART 5 (qv).
- lec_*.equiv_status.txt: the older induction flow xs4_lec.sh leaves 948 cells unproven (table registers, q and BF valid lines,
  loop variables) and was not used as evidence; it was not run old against old.

Synthesis (yosys generic synth -flatten, NARROW + XOUT2): synth_stat_old.txt / synth_stat_new.txt.  Cells 199,239 -> 201,280
(+2,041, +1.0 %), flip-flops identical by type, 10 bfpart + 12 qpart instances kept.

Not measured: place and route, routed DRC of the knot, timing.
