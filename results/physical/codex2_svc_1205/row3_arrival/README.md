# Corrected ROM and service arrival

The original row3 service-arrival gate reports 13 misaligned nodes, three torn words and an unproven root GO offset. Adding two cycles to three service-lane groups eliminates the torn words in the static projection. With the previous ROM, ten nodes still disagree. Regenerating the ROM against those lane depths produces zero misaligned nodes and zero torn words in the projection and requires an east-minus-west GO offset of zero. The original revision instead requires nine cycles.

A fresh Yosys elaboration of the corrected private design used 804 sources. strict_rom.py read the actual registered role and ALLQ P.V slot cones for 16 slices in the ABI-normalized 3.6 GiB netlist. With the exact active defines all 16 matched. Reversing the slot mutant changed the expected SID 10/12 slots from 28/52 to 52/28 and was caught. Unknown output bits and inconsistent widths fail the checker. SID 9, which supplies the measured t4 type, changes from role depth 21 to 43 and P.V slot 135 to 153. Consequently the original t4 placed ODB represents a different netlist.

The JSON projection and registered-constant readback are separate evidence. The complete bound transport gate and a production root GO proof are required to assess readiness. The generated service header here is a test fixture. The private die plan was not checked in.
