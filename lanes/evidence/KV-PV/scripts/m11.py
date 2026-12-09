#!/usr/bin/env python3
"""m11.py KIT... : OWNER 12-08 no block signal on M12+: MAX_ROUTING_LAYER M12 -> M11 in config.mk, mtime kept."""
import os, re, sys
for K in sys.argv[1:]:
    c = K + "/config.mk"; st = os.stat(c); s = open(c).read()
    s2, n = re.subn(r"(?m)^(export MAX_ROUTING_LAYER\s*=\s*)M1[2-4]\s*$", r"\g<1>M11", s)
    if n:
        os.unlink(c); open(c, "w").write(s2); os.utime(c, (st.st_atime, st.st_mtime))
    print(os.path.basename(K), re.findall(r"(?m)^export MAX_ROUTING_LAYER\s*=\s*(\S+)", s2), "changed" if n else "same")
