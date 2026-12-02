# S81 exact 866fe parent clock and abutment handoff

The adopted S81 FormG2e+crs4 plan is `866fe34574fb4f11e6ecfa3997f710edacf7a73c2e4ddc35cbe6b6d3203fba11`. Its sealed bound top is `9be9827035c0acc3c093a529388ee2efbfd27085e2184ffb393e5a03f183a855`, and its bind provenance is `3f7e6909d516621339a560d52bd0bb8ba50f9461d93140ed631f910d089219b5`. All three files verified against the launch receipt.

The exact a7 kit process `oth-ubuntu-3081164-1796170538` finished at 00:59:36 UTC with exit 1. The clock-stage calibration check passed. The ordered physical DME pool collected 192 of 392 regions, then the next job raised `ValueError: no reachable physical DME merge candidate` in `merge_point_delay` after `join_down`. The first failed job is zero-based index 192 in the preserved pool order. The kit retains 403 exact-plan abstracts. The failure occurred before clock tree and signal abutment report publication, so there is no route.v or clock/tree.json to restage into TT GRT.

The failure trace and exact stock argv are at `epyc13:/srv/opentallas-scratch2/claude/DIE-INTEG-1201/S81CLK/v866fe_1201/kitrun/tree/{kit.log,ot_clk_argv.json}`. The terminal code is in the same run's `CHAIN.log`. The guarded downstream stopped when the runtime changed. The diff from a7 to 084 changes die-owned late taps, which this launch does not request. It preserves the failed physical DME search functions. The current tile allocator adds depth-aware seam selection, which is a separate downstream change.

Two bounded diagnostics were started before dispatch was parked. They share the exact adopted inputs and promoted runtime `0843249f85ed`. Neither launches route or auto-continues into a build.

- `oth-ubuntu-2059038-1796176207` replays the exact clock setup to locate the failed region in the ordered stock job list, then checks the original region and stock two-way and 2×2 partition splits at unchanged 405 µm physical reach. See `v866fe_rt084_1201/probe-launch.log` and `probe/region.json` under the same epyc13 S81CLK directory.
- `oth-ubuntu-2126419-1796176290` checks the exact signal abutment and bound top with stock 084 netlist geometry logic against the 403 retained abstracts. See `v866fe_rt084_1201/signal-abut.log` and `signal_abut/grt/netlist_report.json`. This is a signal geometry diagnostic with no parent clock continuation.

Use the first passing region split as a scoped stock `--region-dme-split REG:K` candidate if it maps the complete original tap set and passes the unchanged physical reach gate. If neither split is reachable, inspect the specific child merge and test the stock local H-tree path for that named region while retaining DME for the others. Measure new tap arrival windows before adopting either structure. If the exact abutment check fails, resolve or review those signal mismatches before spending another full clock build.

TT global route and the check-only seam assessment depend on a successful current-runtime stock kit with exact adopted source and bound top. Detailed route additionally needs the matching pre-route figure and review. No new dispatch, full kit retry, TT GRT, or detailed-route continuation was launched after the park.
