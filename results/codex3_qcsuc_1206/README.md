# QC east SU station strip

The `sle_su_l1__cl5ea486db` r5 station strip finished detailed routing on epyc9 in QC-RESIDUE unit `oth-ubuntu-2651088-1796507509`. The final route metrics report zero DRC errors and zero antenna-violating nets. The all-layer scan on the final ODB counted zero shorts and zero shorted net pairs across 57,052,815 shapes. The scan capped the list of abstract macro contacts at its default sample limit and counted 4,040 total macro contacts. Fresh final-ODB DRC reported 753 advisory markers and zero Short markers. Filled merged DRC checks actual macro metal separately.

The original kit's sign-off session reads final SPEF and propagates local clocks at 833 ps. The **EXTRACTED diagnostic** gives TT setup +29.43 ps and zero internal FF hold violations, with a 0.00 ps census floor. Standardized FF hold including port starts is −131.79 ps. Die tap source rows have to be qualified before this can be a sign-off record. The r002p analytical model matches all 77 clock tap names and centers in the routed partition DEF. That model uses modeled die RC and has electrical failures. Its arrival rows are evidence of geometry correspondence only.

The original merged check excluded all four SU lane logic macros. The rerun uses their archived 11-03 routed DEFs. The archive's recorded build names are `wd7e00f`, `wc62a94`, `w3b7dc5`, and `we89441`. The four archives match all 4,040 bound signal-pin names, directions, layers and rectangles. Only the generated SRAM `ot_sram_1r1w2c_128x64_m1` may be empty. The platform already supplies its LEF, which avoids adding a duplicate macro definition.

- Durable candidate payload on epyc9 under `/srv/opentallas-scratch2/claude/CODEX3-QCSUC/station/candidate`.
- Checks and merged GDS run on epyc13 under `/srv/opentallas-scratch2/claude/CODEX3-QCSUC/station`.
- Clock kit uses the private QC-RESIDUE geometry under `/srv/opentallas-scratch2/claude/CODEX3-QCSUC/clock` on epyc13.
- Qualification remains open for clock rows, merged DRC, and release export.
