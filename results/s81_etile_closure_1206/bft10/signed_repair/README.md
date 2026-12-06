# Signed S81 h10_r2 BFTILE at 833 ps

The routed repair passes the native router, independent all-layer short
scan, populated merged DRC and extracted timing gates. EXTRACTED TT setup
is +183.71 ps. The worst internal FF hold path is +23.488281 ps with zero
negative internal endpoints. Each corner uses 21 remeasured physical tap
rows. The FF global minimum is -25.96 ps from an input port. The 288
violating input-start endpoints remain with the parent.

The official router and antenna counts are zero. Fresh router DRC reports
209 advisory markers. The all-layer short scan found zero shorts across
24,616,040 shapes. The full merged check found zero new markers and
verified all 314 landings. Six logic layouts are populated. The generated
4096x72 ROM is the only empty macro. The wrapper exited after it wrote
the complete PASS. Independent digest validation and the canonical
sign-off rejudge both completed successfully.

The routed export and sign-off are in epyc13
CODEX3-COLREP/bft10_repair_export. The complete ODB, DEF, Verilog, SDC,
RCX SPEF, LEF and two Liberty views are bound in race_signoff.json.
Formal equivalence is pending.
