# regen_kit_context.py (CLOSURE-QC-STAGE, 2026-12-19): scratch tool, proposed for tools/die_plan/

## What it is for

A routed database whose kit was swept still needs a sign-off (stage 2). `kitless.py` rebuilds the kit but takes the SDC context
from a "donor"; on 12-11 the donors were stale and the tool had no way to see it:

- slw_su_l0__cl1e5219ea: donor constraint.sdc with 44 clock taps, database and live plan roll with 46 -> 2,709 unclocked register
  pins in sta.log, record SIGNED anyway, unit excluded for "clock coverage" on 12-17.
- `--allow-postroute-sdc` (the fallback when no donor survives) is not a sign-off recipe: `signoff.postroute_sdc_guard` blocks the
  record, the write_sdc form fails sdc_lint (`current_design`, `[list ...]`), the kit has no `insertion_ff_ps` (ff_ref_missing), and the
  post-route SDC carries the FF tap latencies in the TT corner (measured: its 47 tap latencies equal the generated FF overlay).

`regen_kit_context.py PLAN TYPE OUT [--db-sdc 6_final.sdc]` regenerates the three context files with the kit generator's own
functions and nothing else:

| file | generator call (rt a8a46c3531e0) |
| constraint.sdc | `gen_phys.sdc(P, TYPE, gen_phys.type_pins(P, TYPE))` (write_type_kit) |
| core_taps_ff.sdc | `gen_phys.core_tap_ff_sdc(P, TYPE) + gen_phys.edge_clock_latency_tcl(P, TYPE, "ff")` when the SDC marks OT_CORE_TAP_CORNER_FILE |
| sdc_lint.json | `sdc_lint.kit_context(P, TYPE)` |

then runs `sdc_lint.lint` (the kit-generation gate) and, with `--db-sdc`, compares every `set_clock_latency -source` port of the
database's own post-route SDC with the generated FF overlay (TT SDC when the type has no overlay), and every port of the database's
`create_clock -name clk` list with the context's clock_ports. Exit 0 = lint clean and no difference; 4 = the plan given is not the
plan the database was built from (the output must not be used without a ruling); 3 = bad input; 1 = lint errors.
The output directory is then passed to `kitless.py --donor OUT` (no `--allow-postroute-sdc`).

## Measured on the live QC plan roll 7180415f8a94 (epyc7 CLOSURE-QC-STAGE/regen/*/REGEN.json)

slw_su_l0__cl1e5219ea 47/47 equal (56 clock ports), sle_su_l0__cl7a55c676 69/69, sle_su_l0__cl086d85ba 36/36,
slw_su_l0__cl1a1c1f8f 73/73, slw_su_l0__cl76fb247e 51/51: PASS. slw_su_l1__cla2a78701: no database SDC; generated
core_taps_ff.sdc byte-identical to the surviving one (f80726f7a489). slw_sc_v1__cl64543eaf__cl5e017c6f: lint PASS, 124 of 127
latencies differ -> exit 4 (correct: that database was built from another plan copy).

## Known gaps of the scratch version (the code lane should close them)

1. `--db-sdc` argument parsing is naive (positional filter); use argparse.
2. The latency regexp accepts the two forms seen (generator form and write_sdc form); a third form would silently drop ports:
   the tool must compare the COUNT of `set_clock_latency -source` lines in each file with the count it parsed and fail on a mismatch.
3. When the generated side has an FF overlay, ports present only in the TT SDC are not compared (the post-route SDC holds FF values).
   State this in the report or compare them against a TT-corner post-route SDC when one exists (5_1_grt.sdc).
4. It does not check the child views. The plan tree still names pre-rebuild lane cores: `qcviews_1111/views/qfd_qc_su_lane_w_l0..l3`
   LEF 983bf5f4fca3 / a5e35584e4fe / 11adcb1a40b4 / 2402a79edcc3 with 11-11 libs, while the counted cores (12-09 rebuild) have libs
   a9143d0771ad / e6f4f6360343 / d355b675ff21 / 0fb407b9099b and l1 LEF f4a5be6b9dfe. kitless picked the 11-11 files by name.
   A sibling check (child lib/LEF sha vs the counted child record) belongs in kitless.py or signoff.py, not here.
5. Only QC types were run. No S81/HEAD/KV type was tried.

## Tests to write (each with its mutation: break the condition in the source and watch it go red)

1. Equality contract: for a fixture plan + type, the three files equal what `write_type_kit` writes into a real generated kit
   (generate one kit in the test, compare bytes). Mutation: drop edge_clock_latency_tcl from the overlay -> RED on a type with edge clocks.
2. Stale-plan detection: fixture database SDC with one extra tap port (the 44 vs 46 case) -> exit 4 and the port named.
   Mutation: remove the clock-port set comparison -> the test must go RED (not stay green on latency equality alone).
3. Latency difference: one port's early value changed by 0.1 ps -> exit 4. Mutation: compare rounded to 1 ps -> RED.
4. Denominator: a database SDC whose latency lines are in a form the regexp does not parse -> FAIL "parsed 0 of N", never PASS
   with 0 compared. Mutation: remove the count check -> RED.
5. Lint gate: a plan row that generates an SDC failing sdc_lint -> exit 1 and no REGEN PASS line.
6. Path safety: a sink_bins_file with '..' -> exit 3 (same rule as kitless KITLESS-DOTDOT-1219).
7. End to end with kitless: `kitless.py --donor OUT` on a fixture database yields a kit with no POSTROUTE_SDC.json and whose
   constraint.sdc / sdc_lint.json / core_taps_ff.sdc are byte-equal to OUT; `sdc_lint.ff_binding_errors(kit, ctx)` is empty.
8. Live path, once: run on one real unit with a row of each class (PASS unit, exit-4 unit) before merge.
