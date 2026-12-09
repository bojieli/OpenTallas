#!/usr/bin/env python3
"""nom11.py SCRIPT : rewrite the M11 retry of a (possibly running) ex13*_run.sh IN PLACE (same inode, identical bytes before it)."""
import sys
p = sys.argv[1]; s = open(p, "rb").read()
a = s.index(b'if [ -z "$o" ] || [ "$o" -ge 1000 ]; then\n')
b = s.index(b'res $K route final')
new = (b'if [ -z "$o" ] || [ "$o" -ge 1000 ]; then\n'
       b'  mkdir -p $D/m9_grt_record; cp $K/run/logs/asap7/*/base/5_1_grt*.log $K/run/reports/asap7/*/base/congestion*.rpt $D/m9_grt_record/ 2>/dev/null\n'
       b'  say "HOLD: M9 global route not under 1000 (OWNER/COORD: no automatic M11; physical fix next)"; sleep 21600; exit 3\n'
       b'fi\n')
out = s[:a] + new + s[b:]
with open(p, "r+b") as f:
    f.seek(a); f.write(out[a:]); f.truncate()
print(p, "M11 retry removed;", b"MAX_ROUTING_LAYER = M11" in out)
