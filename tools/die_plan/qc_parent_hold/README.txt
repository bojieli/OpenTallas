DIE-PORT-HOLD 12-12: QC su parent FF-hold harness (RE-MEASURED on the original archived 6_final.v/.spef.zst + the record's own 6_final.sdc + the counted lane-core _ff.lib).
qcrun.sh UNIT MODULE LANES : decompress SPEF, build run.tcl (OpenSTA 3.1.0, die_sta.corner_libs FF), report hold ends into the lane-core input pins. Paths are the epyc13 DIE-PORT-HOLD tree.
mkrows.py OUT_ROWS OUT_PERBIT : turn qcout/*/lane_hold_ends.rpt into PARENT-HOLD-CONTRACTS.tsv rows + the per-bit c_i table.
run_tcl/<unit>.run.tcl : the exact tcl each of the six runs used.
