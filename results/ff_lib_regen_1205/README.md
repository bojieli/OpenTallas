# LIB-INTEG 12-05: old-header / non-FF-data FF libraries in the signed export

Class: an exported `*_ff.lib` whose header says 25 C / 0.70 V (the TT form).  39 of 673 export FF libs (PARENT-HOLD static scan).  Measured here
on the libraries themselves (c2q.py: median over all clk->out arcs of FF minus TT, and the FF/TT ratio):
- 35 of 39 are defective data, not just a wrong header: FF-TT median -3..-7 ps, ratio 0.97-0.99 (a real regen reads -88..-142 ps, ratio 0.75-0.78);
- 4 (hd_tile_htr_eco1124 ot_s81hd_elemA/B_cv, 85ac08aad5a8 / 934037f496b3, evidence copies) have the header but FF-like data (ratio 0.66-0.69).
old_header_census.tsv lists all 39.

Regen: regen2.tcl = results/ff_lib_regen_1124/regen.tcl unchanged except it sources the create_clock commands of the record's own 6_final.sdc
(the 1124 form named every clock port ck_<port> at 833 ps; the TT view made that way differs from the exported TT view on partition types with
several clocks, 1064 of 133010 arcs matched).  Each regen: signed ODB + SPEF (sha-checked against the INDEX), TT and FF write_timing_model in the
asap7lock image through ot-run; the TT regen is compared with the exported TT lib, arc by arc (compare.py): tt_max_abs_diff_ps 0.0 and >= 99.99 % of the
arcs matched on all, so the FF regen is the same model at the other corner.  manifest.tsv: old/new sha, ODB sha, record, counts.  The libs
(0.9-14 MB gz each) are in rtx-pro:/home/ubuntu/signed-export-1114/_ff-exact-1205/<module>/<old sha12>/ ; the seven small ones are also in tools/die_plan/ff_exact
(SUPERSEDED.tsv rows: ff_lib_exact.py swaps them by content in kits).  The old exported views were NOT overwritten.

consumers.tsv: every record in the export whose corners.ff.macro_libs binds one of the 39 modules, with the lib sha the record consumed (from
clock_endpoint_coverage / children, else the kit file where it still exists) and state STALE / not-in-stale-set / UNKNOWN.
consumer_hold_status.tsv: count_hourly.dnc_held_units / INDEX status of those records and of the 59 stale-pair parent records.
