DIE-PORT-HOLD 12-12: QC su parent FF-hold harness (RE-MEASURED on the original archived 6_final.v/.spef.zst + the record's own 6_final.sdc + the counted lane-core _ff.lib).
qcrun.sh UNIT MODULE LANES : decompress SPEF, build run.tcl (OpenSTA 3.1.0, die_sta.corner_libs FF), report hold ends into the lane-core input pins. Paths are the epyc13 DIE-PORT-HOLD tree.
mkrows.py OUT_ROWS OUT_PERBIT : turn qcout/*/lane_hold_ends.rpt into PARENT-HOLD-CONTRACTS.tsv rows + the per-bit c_i table.
run_tcl/<unit>.run.tcl : the exact tcl each of the six runs used.

12-12 additions (DIE-PORT-HOLD): clock-arrival re-time of the QC su parents.
qcsweep3.py ... qcsweep7.py: STA sessions that re-issue the per-port set_clock_latency lines of the record SDC with an offset
 (3: uniform X on clk_c0..3, 4: per-lane combos, 5/6: same for SDCs without -early/-late, 7: per die instance from DIE-QC arr_TT.txt, every clk* port).
 qcsweep.sh/qcsweep2 (port latency without -clock, regex failure) were INVALID and are not kept.
mapx.py / mkffx.py: X = tree arrival rel. to the clk_t median minus the record SDC value (TT from arr_TT.txt, FF from DIE-QC's SUFF table).
plan7.py: per-end HB4 stage plan from the sweep7 negative-end reports; final6.py: the per-parent summary table; sw2.py: report parser.
extractdrv.sh: re-extract 6_final.v + SPEF from a counted 6_final.odb (die_sta.py extract); headfetch.sh: sha-checked pulls from AGIdock/rtx-pro.
All paths are the epyc13 DIE-PORT-HOLD tree and the session scratchpad of that day: adapt before reuse.
