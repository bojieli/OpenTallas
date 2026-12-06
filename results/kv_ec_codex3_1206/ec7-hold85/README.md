The ec7 one-buffer retry has native router DRC 0 and EXTRACTED TT setup -38.06 ps at 833 ps. It has one internal FF hold miss, -1.62 ps, from u_hst3_t2.u_reg.ti_b[857] to head3 e6 row_in[85]. Evidence is on epyc13 in ec7-eco-clk/quick-timing, unit oth-ubuntu-205945-1796553266, with all eight measured tap keys per corner.

The hold ECO inserts one noninverting HB4 on the D branch of that receiver. Detailed placement left each original instance seated, and the ECO PG census found 0 opens across 170772 PG terminals. The branch touches two data nets. Before detail-route readback it also reopens the eight boundary clock wires required by the seeded route.

The exact router seed has SHA-256 b5f8ddfdc57d86215bae8e447af0bba42a61cc4352cb47362482b664f36f1c00. The epyc8 route unit is oth-ubuntu-427366-1796555075 and its closure watcher is oth-ubuntu-440108-1796555091, under /srv/opentallas-scratch2/claude/CODEX3-KVEC/ec7-hold85.
