#!/usr/bin/env python3
"""QC-PIPE-RTL: every member of an R8 extra pad table must be REALISED in the bound RTL as ot_dp_dly #(.D(pad)) landing flops
(u_pd<pad>_<bus_in>_<bit>): per MODULE that has the bus, exactly the bits 0..width-1 once each, all with depth == the table pad.
Named failures: EMPTY_TABLE, MISSING_LANDING (no module carries the bus), BIT_SET (missing/duplicate/extra bits), DEPTH.
usage: check_pad_realised.py TABLE LATENCY.json RTLDIR   exit 0 only if every member passes in every module."""
import glob
import json
import re
import sys

PAT = r"ot_dp_dly #\(\.W\(1\), \.D\((\d+)\)\) u_pd\d+_%s_(\d+) "


def lanes(lat):
    out = {}

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("lane"), str) and "bus_in" in o:
                out[o["lane"]] = o
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(lat)
    return out


def modules(rtl):
    """{module name: text} over every .sv in the dir (a module is judged alone, never as a union over files)"""
    out = {}
    for f in sorted(glob.glob(rtl + "/*.sv")):
        parts = re.split(r"(?m)^module\s+", open(f).read())
        for p in parts[1:]:
            out[re.match(r"[A-Za-z_]\w*", p).group(0)] = p
    return out


def check(table, lat, rtl):
    """-> list of failure strings (empty = all realised)"""
    mem = json.load(open(table))["members"]
    if not mem:
        return ["EMPTY_TABLE: the pad table lists no member (nothing is proved)"]
    L = lanes(json.load(open(lat)))
    M = modules(rtl)
    bad = []
    for m in mem:
        b = L.get(m["lane"])
        if b is None:
            bad.append(f"NO_LANE {m['id']}: lane {m['lane']} not in the latency file")
            continue
        bus, want, n = b["bus_in"], int(m["pad"]), int(b["width"])
        seen = 0
        for name, txt in M.items():
            if not re.search(r"\b%s\b" % re.escape(bus), txt):
                continue
            hits = re.findall(PAT % re.escape(bus), txt)
            if not hits:
                continue
            seen += 1
            bits = sorted(int(x[1]) for x in hits)
            if bits != list(range(n)):
                bad.append(f"BIT_SET {m['sink']}.{m['sink_port']} bus {bus} module {name}: {len(bits)} landing flops, need bits 0..{n - 1} once each")
            depths = sorted({int(x[0]) for x in hits})
            if depths != [want]:
                bad.append(f"DEPTH {m['sink']}.{m['sink_port']} bus {bus} module {name}: table pad {want}, RTL depths {depths}")
        if not seen:
            bad.append(f"MISSING_LANDING {m['sink']}.{m['sink_port']} bus {bus}: no module carries landing flops for it (table pad {want})")
    return bad


def main(a):
    bad = check(*a[1:4])
    for x in bad:
        print("FAIL", x)
    if not bad:
        print("OK all members realised")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
