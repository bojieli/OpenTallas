#!/usr/bin/env python3
"""The one-clock wrapper must carry every ot_s81sl_capc5r port by the same name and width, with the five region
clocks replaced by ck, and must connect each core port to that same name."""
import re, sys

LP = "rtl/dsrom_sys/s81_dv/slice/lp/"
CLOCKS = {"ck_rt", "ck_cw", "ck_ce", "ck_rn", "ck_rs"}


def ports(path, module):
    text = re.sub(r"//.*", "", open(path).read())
    body = re.search(r"module\s+%s\b.*?\)\s*\(\s*(.*?)\);" % module, text, re.S).group(1)
    out, kind = {}, None
    for item in body.split(","):
        m = re.match(r"\s*(?:(input|output)\s+wire\s*(\[[^\]]*\])?\s*)?(\w+)\s*$", item)
        if not m:
            sys.exit("cannot parse port %r in %s" % (item, path))
        if m.group(1):
            kind = (m.group(1), m.group(2) or "")
        out[m.group(3)] = kind
    return out, text


core, _ = ports(LP + "ot_s81sl_capc5r.sv", "ot_s81sl_capc5r")
wrap, text = ports(LP + "ot_s81sl_capc5r_1ck.sv", "ot_s81sl_capc5r_1ck")
want = {k: v for k, v in core.items() if k not in CLOCKS}
want["ck"] = ("input", "")
if wrap != want:
    sys.exit("PORTS FAIL: %s" % sorted(set(wrap.items()) ^ set(want.items())))
inst = re.search(r"u_core\s*\((.*?)\);", text, re.S).group(1)
conn = dict(re.findall(r"\.(\w+)\((\w+)\)", inst))
bad = [p for p in core if conn.get(p) != ("ck" if p in CLOCKS else p)]
if bad or set(conn) != set(core):
    sys.exit("CONNECT FAIL: %s" % (bad or sorted(set(conn) ^ set(core))))
print("PORTS PASS: %d core ports, %d wrapper ports" % (len(core), len(wrap)))
