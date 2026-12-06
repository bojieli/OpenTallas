# Signed KV even tile ec

ec3-eco-retap-readback is SIGNED under the race minimal profile at 833 ps. The exact routed readback measured EXTRACTED TT setup -22.40 ps and FF hold +0.43 ps across all paths. Its native router DRC is 0, fresh full-die detailed DRC is 260 non-gating markers, and the all-layer short scan measured 0 shorts and 0 shorted pairs across 33669601 shapes. The real-GDS merged windows filled every logic core, allowed no empty macros, and found zero new hard-core, parent, or unchecked defects.

The original routed measurement record in signoff-native precedes the merged verdict. The separate final record was produced by signoff.py verdict --rejudge --write and attaches that verdict from the same hash-verified physical design. The sanctioned export returned complete=true and no problems. All listed view digests and the copied final signoff receipt were independently checked.

Host epyc8, directory /srv/opentallas-scratch2/claude/CODEX3-KVEC/ec3-eco-retap-readback. The sanctioned export is routed-view/kv3_hgcol_ec. The final ODB, SPEF, DEF, GDS and Verilog are under run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base, with source and transfer digests retained. Native routed producer epyc13 oth-ubuntu-180111-1796553187. Merged unit epyc8 oth-ubuntu-1607860-1796557051. Formal signoff and export epyc8 oth-ubuntu-2905486-1796558996.

Routed equivalence remains pending.
