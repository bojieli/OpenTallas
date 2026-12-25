#!/usr/bin/env python3
"""Spine cut class (SPINE-H10): decide which column type names can share ONE spine tile layout.

A spine cut (mkkind / spinecut work dir: spine_rtl/<kind>_bound.sv + bus_map.json) of two type names of one region kind differs, on the
measured col_h10_r2 netlists, only in the reset relay tree (ot_dp_rrelay instances and their w_rst_* nets), which follows the flat type's
floorplan and is rebuilt by the spine tile's own floorplan.  The class key is therefore
    sha256(canonical JSON {buses: {dir_name: width}, data_netlist: sha256 of the bound netlist with the reset relay tree removed})
Removed: every ot_dp_rrelay* instance, every `wire w_rst_*` declaration; every remaining use of a w_rst_* net is replaced by one token, and
the type-name hashes (pv/cl) are blanked.  This is a TEXT normalisation, not a proof: it shows that everything except reset distribution is
statement-for-statement identical; reset depth per sink is NOT compared (report it next to the class).
usage: spine_cut_class.py KIND WORK [WORK ...]   -> one JSON line per work dir {work, class, data_netlist, buses, rrelay, statements}
"""
import hashlib, json, os, re, sys

RRELAY = re.compile(r"^ot_dp_rrelay\w*\s")
RWIRE = re.compile(r"^wire\s*(\[[\d:]+\])?\s*w_rst_\w+$")
RNET = re.compile(r"\bw_rst_\w+(\[\d+(:\d+)?\])?")
NAMEHASH = re.compile(r"(pv|cl)[0-9a-f]{8}")


def normalise(text):
    """-> (sorted statements without the reset relay tree, number of reset relays removed)"""
    out, n = [], 0
    for s in NAMEHASH.sub("", text).split(";"):
        s = s.strip()
        if not s or RWIRE.match(s):
            continue
        if RRELAY.match(s):
            n += 1
            continue
        out.append(re.sub(r"\s+", " ", RNET.sub("RSTNET", s)))
    return sorted(out), n


def cut_class(kind, work):
    sr = os.path.join(work, "spine_rtl")
    st, n = normalise(open(os.path.join(sr, kind + "_bound.sv"), errors="replace").read())
    data = hashlib.sha256("\n".join(st).encode()).hexdigest()
    buses = {k: int(v["width"]) for k, v in json.load(open(os.path.join(sr, "bus_map.json"))).items()}
    return dict(work=work, data_netlist=data, buses=buses, rrelay=n, statements=len(st), **{"class": class_of(buses, data)})


def class_of(buses, data_netlist):
    return hashlib.sha256(json.dumps({"buses": {k: buses[k] for k in sorted(buses)}, "data_netlist": data_netlist},
                                     sort_keys=True, separators=(",", ":")).encode()).hexdigest()


if __name__ == "__main__":
    for w in sys.argv[2:]:
        print(json.dumps(cut_class(sys.argv[1], w), sort_keys=True))
