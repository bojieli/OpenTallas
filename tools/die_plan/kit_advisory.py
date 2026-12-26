#!/usr/bin/env python3
"""kit_advisory: pre-launch G0 ADVISORY (report-only; COORD 12-13: blocking only after the tool release gate passes and COORD approves).
Runs kit_m9_cap_check and tap_group_sinks_check on a kit; prints one 'KIT-ADVISORY ...' line per finding; ALWAYS exits 0, never edits the kit.
run_kit.sh calls it after the synthesized netlist is written (1_synth_odb.v) and tees the lines into K/KIT_ADVISORY.log.
    python3 -I kit_advisory.py KIT [--netlist NETLIST.v]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def advisories(kit, netlist=None):
    out = []
    try:
        import kit_m9_cap_check as M
        out += M.kit_findings(kit)
    except Exception as e:                                   # noqa: BLE001  (an advisory fault never stops a kit)
        out.append(f"kit_advisory: m9 check error {e!r}")
    try:
        import tap_group_sinks_check as T
        if netlist and os.path.exists(netlist):
            cfg = open(os.path.join(kit, "config.mk"), errors="replace").read()
            out += T.findings(cfg, T.names_of(open(netlist, errors="replace").read()))
    except Exception as e:                                   # noqa: BLE001
        out.append(f"kit_advisory: tap group check error {e!r}")
    try:
        import bound_reg_keep as B
        if netlist and os.path.exists(netlist):
            out += B.findings(kit, netlist)
    except Exception as e:                                   # noqa: BLE001
        out.append(f"kit_advisory: bound register check error {e!r}")
    return out
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    nl = sys.argv[sys.argv.index("--netlist") + 1] if "--netlist" in sys.argv else None
    if nl in a: a.remove(nl)
    for f in advisories(a[0], nl):
        print("KIT-ADVISORY (report-only) " + f)
    sys.exit(0)
