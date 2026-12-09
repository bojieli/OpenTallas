#!/usr/bin/env python3
"""pinface.py KIT : PD-LINT 12-08 CLUMP-AT-PINFACE: 35 % partial placement blockage, 20 um off the upper pair rows' S faces and the
joins' N faces (from the kit's macro_place.tcl); sourced at the start of the pre-global-place hook (face_flops.tcl)."""
import os, re, sys
K = sys.argv[1]; R = []
for l in open(K + "/macro_place.tcl"):
    m = re.match(r"place_macro -macro_name \{(.+?)\} -location \{([\d.]+) ([\d.]+)\}", l)
    if not m: continue
    n, x, y = m[1], float(m[2]), float(m[3])
    if re.search(r"u_pvg\d_p\d$", n) and 780 <= y < 1000: R.append((x, y - 20.0, x + 380.16, y))
    elif re.search(r"u_pv_u_g\d_j$", n): R.append((x, y + 172.8, x + 172.8, y + 192.8))
tcl = ["# KV-PV 12-08 PD-LINT CLUMP-AT-PINFACE", "set ot_b [ord::get_db_block]; set ot_u [$ot_b getDbUnitsPerMicron]"]
for r in R:
    tcl.append("set ot_k [odb::dbBlockage_create $ot_b %s]; $ot_k setMaxDensity 35" % " ".join("[expr {int(%.3f*$ot_u)}]" % v for v in r))
tcl.append('puts "OT_PINFACE %d partial blockages 35 pct"' % len(R))
open(K + "/pinface_blk.tcl", "w").write("\n".join(tcl) + "\n")
p = K + "/face_flops.tcl"; s = open(p).read()
if "pinface_blk" not in s:
    st = os.stat(p); os.unlink(p); open(p, "w").write("uplevel #0 {source /work/pinface_blk.tcl}\n" + s); os.utime(p, (st.st_atime, st.st_mtime))
print("PINFACE", len(R), "blockages")
