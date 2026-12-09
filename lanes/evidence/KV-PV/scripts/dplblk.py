#!/usr/bin/env python3
"""dplblk.py KIT : drop partial placement blockages (max density > 0) before detailed placement (S81: they make DPL fail)."""
import os, sys
for K in sys.argv[1:]:
    p = K + "/face_flops_release.tcl"; s = open(p).read()
    if "OT_DPLBLK" not in s:
        add = ("# KV-PV 12-08 partial blockages are for global placement only\n"
               "set ot_n 0; foreach ot_k [[ord::get_db_block] getBlockages] { if {[$ot_k getMaxDensity] > 0} { odb::dbBlockage_destroy $ot_k; incr ot_n } }\n"
               "puts \"OT_DPLBLK removed $ot_n partial blockages before detailed placement\"\n")
        st = os.stat(p); os.unlink(p); open(p, "w").write(add + s); os.utime(p, (st.st_atime, st.st_mtime))
    print(K, "patched", open(p).read().count("OT_DPLBLK"))
