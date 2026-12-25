#!/usr/bin/env python3
"""Digest of everything physical in a DEF (PG-AUDIT/GATE2 proof helper, with pg_geom_digest.tcl).

geometry_sha256  sha256 over the sorted statement hashes of the whole DEF: die area, rows, tracks, via definitions,
                 every component (name, master, location, orientation, status), pins, blockages, fills, and every net's
                 and special net's wires and vias.  The ( instance pin ) connection lists of NETS / SPECIALNETS are cut
                 out, so instance-terminal connectivity does not enter.
signal_connectivity_sha256 / supply_connectivity_sha256  the cut-out lists, digested separately.
Usage: pg_geom_digest.py a.def [b.def ...]   (exit 1 when the geometry digests differ)
"""
import hashlib
import json
import sys

_SECTIONS = ("PROPERTYDEFINITIONS", "VIAS", "STYLES", "NONDEFAULTRULES", "REGIONS", "COMPONENTS", "PINS",
             "PINPROPERTIES", "BLOCKAGES", "SLOTS", "FILLS", "SPECIALNETS", "NETS", "SCANCHAINS", "GROUPS")


def statements(lines):
    """-> (section or '', statement text) for every ';'-terminated DEF statement"""
    section, buf = "", []
    for line in lines:
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if not buf:
            w = s.split()
            if not section and w[0] in _SECTIONS and w[-1] == ";" and len(w) == 3 and w[1].isdigit():
                section = w[0]
                continue
            if section and w[:2] == ["END", section]:
                section = ""
                continue
        buf.append(s)
        if s == ";" or s.endswith(" ;"):
            yield section, " ".join(buf)
            buf = []
    if buf:
        yield section, " ".join(buf)


def split_connections(stmt):
    """'- name ( i p ) ... + ...' -> ('- name + ...', ['( i p )', ...])"""
    t = stmt.split()
    head, i, conns = t[:2], 2, []
    while i < len(t) and t[i] == "(":
        j = t.index(")", i)
        conns.append(" ".join(t[i:j + 1]))
        i = j + 1
    return " ".join(head + t[i:]), conns


def digest(path):
    parts = dict(geometry=[], signal_connectivity=[], supply_connectivity=[])
    counts = {}
    h = lambda s: hashlib.sha256(s.encode()).digest()
    with open(path, errors="surrogateescape") as fh:
        for section, stmt in statements(fh):
            counts[section or "header"] = counts.get(section or "header", 0) + 1
            if section in ("NETS", "SPECIALNETS") and stmt.startswith("- "):
                stmt, conns = split_connections(stmt)
                kind = "signal_connectivity" if section == "NETS" else "supply_connectivity"
                parts[kind].append(h(" ".join(stmt.split()[:2]) + " " + " ".join(sorted(conns))))
            parts["geometry"].append(h(section + " " + stmt))
    out = {k + "_sha256": hashlib.sha256(b"".join(sorted(v))).hexdigest() for k, v in parts.items()}
    out["statements"] = counts
    return out


def main(argv):
    res = {p: digest(p) for p in argv}
    same = len({r["geometry_sha256"] for r in res.values()}) == 1
    print(json.dumps(dict(files=res, geometry_identical=same,
                          signal_connectivity_identical=len({r["signal_connectivity_sha256"] for r in res.values()}) == 1,
                          supply_connectivity_identical=len({r["supply_connectivity_sha256"] for r in res.values()}) == 1),
                     indent=1))
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
