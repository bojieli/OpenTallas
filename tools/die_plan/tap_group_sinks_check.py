#!/usr/bin/env python3
"""tap_group_sinks_check: preflight for clock_taps.tcl 'OT_TAP_GROUP_FIXED group has no sinks: G' (kv3_pv_v6, found only at cts after the whole place stage).
Reads the kit config.mk (OT_TAP_GROUP_RE, OT_TAP_GROUP_FIXED) and the synthesized netlist names (1_2_yosys.v wire / hdlname strings: a PROXY for the
flop instance names the Tcl regexp sees at cts); every fixed group key must have at least one matching name.  On zero matches it prints the regex and the
nearest names that share the group key's first characters, so a plan regex that expects register 'q' where the netlist has 'r[..]' is visible at once.
    python3 -I tap_group_sinks_check.py KIT NETLIST.v           exit 1 on a fixed group with no sinks"""
import re, sys
def cfg_var(text, key):
    v = re.findall(r"(?m)^export\s+%s\s*=\s*(.*?)\s*$" % key, text)
    return v[-1] if v else ""
def names_of(netlist_text):
    return {m.lstrip("\\").replace(" ", ".") for m in re.findall(r'hdlname = "([^"]+)"|\\(\S+\.\S+) ', netlist_text) for m in m if m} or set()
def findings(cfg, names):
    rx, fixed = cfg_var(cfg, "OT_TAP_GROUP_RE"), cfg_var(cfg, "OT_TAP_GROUP_FIXED")
    if not fixed or not rx:
        return []
    try:
        pat = re.compile(rx)
    except re.error as e:
        return [f"tap_group: OT_TAP_GROUP_RE does not compile in Python ({e}); not checked"]
    keys = {}
    for n in names:
        m = pat.search(n)
        if m and m.groups():
            keys[m.group(1)] = keys.get(m.group(1), 0) + 1
    out = []
    for spec in fixed.split(","):
        g = spec.split(":")[0]
        if g and not keys.get(g):
            near = sorted(n for n in names if n.startswith("u_bound." + g[:40]) or g[:40] in n)[:3]
            out.append(f"tap_group: fixed group {g} has no sink matching OT_TAP_GROUP_RE {rx!r}; nearest netlist names: {near}; cts would stop with 'OT_TAP_GROUP_FIXED group has no sinks'")
    return out
if __name__ == "__main__":
    cfg = open(sys.argv[1].rstrip("/") + "/config.mk").read()
    bad = findings(cfg, names_of(open(sys.argv[2], errors="replace").read()))
    print("\n".join(bad) or "tap_group: ok"); sys.exit(1 if bad else 0)
