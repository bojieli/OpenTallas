# Routed h10_r2 BFTILE seam repair

The repaired candidate reached official router DRC zero at iteration five
and reports zero antenna-violating nets. The native guard preserved the
170 corrected data wires and all 122 fixed clock wires. The route ran on
epyc13 under oth-ubuntu-2269164-1796561125.

The fresh check reported 209 advisory markers, including three Short
signatures against an abstract macro instance. The independent all-layer
short scan found zero short net pairs over 24,616,040 extracted physical
shapes. Those checks ran in epyc13 oth-ubuntu-2503804-1796562246 and epyc9
oth-ubuntu-15451-1796562468, respectively.

The repaired ODB, DEF, Verilog, SDC and RCX SPEF are retained in
epyc13 CODEX3-COLREP/bft10_repair_export. Final extracted timing with the
new tap arrivals and the populated merged DRC are still pending.

The completed sign-off is in ../signed_repair/.
