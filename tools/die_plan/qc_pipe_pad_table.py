#!/usr/bin/env python3
"""QC-PIPE-RTL 12-23: owner R8 pad table (asbuilt.land_r8_extra schema) that adds sink-landing pad cycles to named members, for the
cbf_q00_s2 / cbf_q01_s2 collective-tree balance of slice W5 side S (+1 lane bc01 alone leaves coll_regen: no column pad balances).
Each row adds N to member.pad of the base member (the id is found by sink leaf + port in the base table(s)); landed/bound stay (the
pad is realised as ot_dp_dly #(.D(pad)) landing flops at the sink, see check_pad_realised.py).  Authoritative per id.
usage: qc_pipe_pad_table.py OUT.json BASE_TABLE.json [EXTRA.json ...] --row SINK:PORT:N [--row ...]"""
import json
import sys


def build(tables, rows):
    mem = {}
    for t in tables:
        for m in t["members"]:
            mem[m["id"]] = m
    out = []
    for sink, port, n in rows:
        hit = [m for m in mem.values() if m["sink"] == sink and m["sink_port"] == port and not m["id"].startswith("INNER:")]
        if len(hit) != 1:
            raise ValueError(f"{sink}.{port}: {len(hit)} members in the base tables (need 1)")
        m = dict(hit[0])
        m["pad"] = int(m["pad"]) + int(n)
        m["why_pipe"] = f"QC-PIPE-RTL: +{n} landing pad cycles (tree balance with +2 on lane c_W5_bf_00__bc01)"
        out.append(m)
    return {"members": out}


def main(a):
    rows, files, i = [], [], 1
    while i < len(a):
        if a[i] == "--row":
            s, p, n = a[i + 1].split(":")
            rows.append((s, p, int(n)))
            i += 2
        else:
            files.append(a[i])
            i += 1
    if len(files) < 2 or not rows:
        print(__doc__)
        return 2
    out, tabs = files[0], [json.load(open(f)) for f in files[1:]]
    json.dump(build(tabs, rows), open(out, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
