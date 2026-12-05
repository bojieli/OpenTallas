# S81 BFWING input hold experiment

The vehicle is the gap40 armWP wing, `ot_s81_bfwing__t1`. Its original kit is on epyc8 at `/srv/opentallas-scratch2/claude/S81-COL-REP/armWP/ot_s81_bfwing__t1`. All CODEX runs use private output paths. The JSON record pins the original files.

## Routed control

The independent merged run returned PASS with 0 new hard-core, parent or unchecked markers. The same-pin witness matched all 302 M4 and 16 M5 short markers. The router reported 1 violation. The fresh full-die native check on the same final ODB reported 26, including 13 end-of-line keepouts, 4 end-of-line spacings and 9 metal spacings. Extracted TT setup was +49.01 ps and FF hold was −309.08 ps.

## Why the clock-only change failed

The two extracted corner sessions reproduced the original sign-off slacks at zero shift. Each trial shifted **both** early and late source arrivals at port `clk_c2` before the canonical sign-off session calculated its virtual clock reference. The FF reference uses exactly one clock sample. A 290 ps advance moved that sample from −131.359799 ps to −421.359810 ps. On the worst path both the input arrival and capture requirement moved earlier. FF WNS remained −309.08 ps and violating endpoints rose from 777 to 1,321. The same pattern held through 350 ps. The worst zero-shift path was input `i1_t[8]` to `u_bound.u_c/i1_t[8]`. The routed FF path report gives 278.539 ps of Liberty hold time. All 777 baseline violators start at input ports.

The fresh native DRC report uses the full die box on the original `6_final.odb`. The one router marker is an M4 LEF58 end-of-line keepout between `h_w_a[118]` and `h_x_a[118]` at x = 286.223 µm, y = 70.644–70.668 µm. The child LEF has a second `h_x_a[118]` access rectangle at local (0.130, 65.808)–(0.132, 65.832) µm. Its left edge is within 1 nm of the router marker's x coordinate after applying the child origin. This is a location to inspect if the pair recurs. Pin identity alone does not prove which rectangle the router used.

## Primary candidate

Apply `wing_input_rvt34.patch` at the private kit root. It edits `rtl/ot_s81_bfwing__t1.sv` and connects each of the 777 input payload and control bits to its original child port through 34 noninverting RVT BUFx2 cells. It adds 26,418 cell instances and zero pipeline cycles. Keep the armWP child LEFs, GDS and ODBs, the PRL tech file, `OT_ROUTER_TECH_RULES=prl`, and `OT_PINREG_PAD=0` in `config.mk`. Start with clean synthesis and regenerate placement, CTS and routing. Verify the delay-cell count and connectivity after synthesis and after physical optimization. Do not infer survival from a Verilog keep attribute.

The cell sweeps insert mapped buffers into an in-memory copy of the wing, reconnect existing loads, and use placement parasitics on M3 for signal and M5 for clock. Each chain starts at its original load's location. They omit legalization, detailed routing and extracted parasitics on the added nets. The 34-stage RVT estimate gives +73.02 ps TT setup and +14.69 ps FF hold. Raw RVT HB4 gave the same placement-RC slacks with nine cells per bit, but the normal kit rejected all 6,993 instances at the synthesis cell-use gate. The LVT BUFx2 version failed the normal RVT-only RTL lint. A separate fixed-clock sensitivity on original SPEF adds 320 ps to both input min and max delays and gives +49.01/+10.92 ps. This sensitivity is diagnostic only. Keep the production SDC intact.

## Two fallbacks

1. If cells crowd the east boundary, use the same data-path change in a wider wing. In the private `mini.json`, change the isolated die and `partition_types.ot_s81_bfwing__t1.outline_um` from 502.2 × 216 to 545.4 × 216 µm. Regenerate `config.mk`, `io.tcl`, rows and PDN from the plan with the same macro origins. This proposal adds 43.2 µm on the east, or 9,331.2 µm² of outline. It should reduce cell displacement and signal congestion. Timing and marker counts require a new route. If the same west-face marker persists, inspect the H_W/H_X access on the child with `tools/die_plan/abstract_exact.py` and the named kit LEF against its GDS and ODB before moving a pin in the child source and re-hardening it.
2. If added data-path delay consumes too much placement area, replace the combinational pad in `rtl/ot_s81_bfwing__t1.sv` with a phase-aligned falling-edge data/control register bank. Launch all 777 bits coherently, including issue, valid and reset data. Bind the tap in the wing plan and check parent timing and reset semantics before accepting the interface. The ideal 416.5 ps input phase shift on original SPEF gave +49.01 ps TT setup and +11.01 ps FF hold. That trial omits register setup, clock-to-Q and local skew. Check both half-cycle paths, the updated virtual reference, and the cycle/phase-aware transaction scoreboard. Preserve the child pin and GDS identities or regenerate all corresponding views together.

## Measurement and reproduction

For each candidate, use the kit entry point under ot-run, require a newly exported 6_final ODB, DEF and SPEF, and read TT setup and FF hold from the STD sign-off overlay. For the original clock sweep, splice both c2 source-latency changes immediately after the effective corner's SDC load and before `FF_VCLK` is evaluated. For a cell sweep, source `placement_estimate.tcl` in place of the SPEF read with the target stage count and the selected buffer master. Use an input port map from the pinned control's `signoff/ff/ep_ff.tsv`.

Read the exact `detailedroute__route__drc_errors` key in `5_2_route.json`. Separately run `drt::check_drc` on the full box from `6_final.odb` and count `violation type:` records. On that same export, use `merged_gds_drc.py run` with the final DEF, both child GDS and LEFs, `--allow-empty '^ot_rom'`, and a read-only core ODB map for both children. Leave the same-pin witness enabled. Require zero gating merged markers, zero router DRC, setup ≥ −42 ps and hold ≥ 0 ps on the same routed candidate. No clip was applied in these experiments.
