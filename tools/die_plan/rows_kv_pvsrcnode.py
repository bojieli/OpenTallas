#!/usr/bin/env python3
"""rows_kv_pvsrcnode.py PLAN_IN PLAN_OUT REPORT --sidecar bind_clock_landings.json [--types T,..]   (KV-AREA-PVTILE 12-08)

A landing local source whose reset node is no relay of its type's contract collector_tree cannot be modelled (tap reach reverts the
type: LandingSourceUnmodeled, kv3_pv_v12e ft39_i / ft43_i / ft49_i / ft53_i name rst_n_t250 since before the PV rows).  Each such
source takes the node the BIND gives the same source (sidecar collector.types.<type>.local_sources), which must itself be a relay
of the plan tree; otherwise the row fails.  Sources whose node the tree holds are untouched."""
import argparse
import json
import re
import sys
from pathlib import Path


def node_of(s):
    return s.get("node") or "rst_n_t%s" % s.get("tap")


def apply(plan, sidecar, types=None):
    side = (sidecar.get("collector") or {}).get("types") or {}
    moved = []
    for tn, t in plan["partition_types"].items():
        if types and tn not in types:
            continue
        c = (t.get("clock") or {}).get("landing_contract") or {}
        relays = {r.get("q") for r in (c.get("collector_tree") or {}).get("relays") or []}
        bad = [s for s in c.get("collector_local_sources") or [] if relays and node_of(s) not in relays]
        if not bad:
            continue
        theirs = {s["name"]: node_of(s) for s in (side.get(tn) or {}).get("local_sources") or []}
        for s in bad:
            new = theirs.get(s["name"])
            if new not in relays:
                raise ValueError(f"{tn}: source {s['name']} node {node_of(s)} is not in the plan tree and the bind's node {new} is not either")
            was = node_of(s)
            s["node"] = new
            m = re.fullmatch(r"rst_n_t(\d+)", new)
            if m and s.get("tap") is not None:
                s["tap"] = int(m.group(1))
            moved.append(dict(type=tn, source=s["name"], was=was, to=new))
    return plan, moved


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--sidecar", required=True)
    ap.add_argument("--types")
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    plan, moved = apply(json.loads(Path(a.plan_in).read_text()), json.loads(Path(a.sidecar).read_text()),
                        set(a.types.split(",")) if a.types else None)
    Path(a.plan_out).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(dict(row="KV-PV-SRCNODE", moved=moved), indent=1) + "\n")
    print("KV_PV_SRCNODE moved", len(moved), "sources", [(m["type"], m["source"], m["was"], m["to"]) for m in moved][:8])
    return 0


if __name__ == "__main__":
    sys.exit(main())
