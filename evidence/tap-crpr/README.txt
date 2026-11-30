TAP-CRPR: is the per-tap source early/late window charged on same-tap pairs? Measured 2026-11-29.
Kit sle_ctl__cla4f6f12f_1129003219 (epyc7, kw43 private REVIEW-NOW-QC): 4_cts.odb sha 7a3c1a2ae2b1, 4_cts.sdc sha 5d69d3a58d8d; image opentallas/orfs:asap7lock-grtoff; TT, placement parasitics.
repro.v + repro.tcl: 8-cell reproducer (run.sh <tcl> <log> on epyc7 TAP-CRPR). sametap_path.txt: real r[0][527]->r[1][527] t350 path. census.txt: CRPR credit over QC-R3-SLECTL geo/failfull.txt.
