#!/usr/bin/env python3
"""QC-PIPE-RTL 12-23: owner R8 pad table (asbuilt.land_r8_extra schema) that adds sink-landing pad cycles to named members, for the
cbf_q00_s2 / cbf_q01_s2 collective-tree balance of slice W5 side S (+1 lane bc01 alone leaves coll_regen: no column pad balances).
Each row adds N to member.pad of the base member (the id is found by sink leaf + port in the base table(s)); landed/bound stay (the
pad is realised as ot_dp_dly #(.D(pad)) landing flops at the sink, see check_pad_realised.py).  Authoritative per id.
usage: qc_pipe_pad_table.py OUT.json BASE_TABLE.json [EXTRA.json ...] --row SINK:PORT:N [--row ...]"""
import hashlib
import json
import sys

TOOL = "qc_pipe_pad_table v2"


def build(tables, rows, shas=None):
    mem = {}
    for t in tables:
        if t.get("tool", "").startswith("qc_pipe_pad_table"):
            raise ValueError("REFUSED_OWN_OUTPUT: an input table was written by qc_pipe_pad_table (adding rows again would stack them: 14 would become 16); use the base tables")
        for m in t["members"]:
            mem[m["id"]] = m
    out = []
    for sink, port, n in rows:
        if not isinstance(n, int) or n <= 0:
            raise ValueError(f"{sink}.{port}: row add must be a positive integer, got {n!r}")
        hit = [m for m in mem.values() if m["sink"] == sink and m["sink_port"] == port and not m["id"].startswith("INNER:")]
        if len(hit) != 1:
            raise ValueError(f"{sink}.{port}: {len(hit)} members in the base tables (need 1)")
        m = dict(hit[0])
        m["pad"] = int(m["pad"]) + int(n)
        m["why_pipe"] = f"QC-PIPE-RTL: +{n} landing pad cycles (tree balance with +2 on lane c_W5_bf_00__bc01)"
        out.append(m)
    return {"tool": TOOL, "inputs": shas or [], "rows": [dict(sink=s_, port=p_, add=n_) for s_, p_, n_ in rows], "members": out}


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
    out = files[0]
    if out in files[1:]:
        raise SystemExit("REFUSED_OWN_OUTPUT: the output file is also an input")
    tabs = [json.load(open(f)) for f in files[1:]]
    shas = [dict(file=f, sha=hashlib.sha256(open(f, "rb").read()).hexdigest()[:16]) for f in files[1:]]
    try:
        json.dump(build(tabs, rows, shas), open(out, "w"), indent=1)
    except ValueError as e:
        raise SystemExit(str(e))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
