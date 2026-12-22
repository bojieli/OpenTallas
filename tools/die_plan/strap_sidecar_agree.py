#!/usr/bin/env python3
"""Hard check: the sidecar a START solve reads and the straps the bound top instantiates come from ONE bind.

    strap_sidecar_agree.py --sidecar SIDECAR.json --plan DIE_PLAN.json --top gen_clock_landings.json [--out report.json]

Rebuilds the per-instance count strap values from the sidecar (count_align_bind.strap_ties) and compares them with the
top's count_straps.instances (pad, efall, every K).  Also compares the plan's clock.landing_network.count_aligned_cycles
with the sidecar sched_lat per port.  Exit 1 on any difference (the kit / solve must stop): 'solve and netlist from
different sources' (12-22: 19 ports at +1 in the solve sidecar, absent from the top) must not pass silently."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_align_bind as B  # noqa: E402


def check(sidecar, plan, top):
    """-> dict(instance_diffs, cycle_diffs, instances, ports); both diff lists empty = agree"""
    ca = sidecar["count_aligned"]
    want = B.strap_ties(ca, plan)["instances"]
    have = top["count_straps"]["instances"]
    idiff = []
    for q in sorted(set(want) | set(have)):
        a, b = (have.get(q) or {}).get("values"), (want.get(q) or {}).get("values")
        if a != b:
            keys = sorted(set(a or {}) | set(b or {}))
            idiff.append(dict(instance=q, top_only=a is not None and b is None, sidecar_only=b is not None and a is None,
                              values={k: [(a or {}).get(k), (b or {}).get(k)] for k in keys if (a or {}).get(k) != (b or {}).get(k)}))
    cyc = plan["clock"]["landing_network"].get("count_aligned_cycles", {})
    cdiff = [dict(port=p, plan=cyc[p], sidecar=c["sched_lat"]) for p, c in sorted(ca["ports"].items())
             if p in cyc and cyc[p] != c["sched_lat"]]
    cdiff += [dict(port=p, plan=cyc[p], sidecar=None) for p in sorted(set(cyc) - set(ca["ports"]))]
    return dict(instances=len(want), ports=len(ca["ports"]), instance_diffs=idiff, cycle_diffs=cdiff)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sidecar", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--top", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    r = check(json.load(open(a.sidecar)), json.load(open(a.plan)), json.load(open(a.top)))
    if a.out:
        Path(a.out).write_text(json.dumps(r, indent=1) + "\n")
    print(f"strap_sidecar_agree: {r['instances']} instances, {r['ports']} ports, "
          f"{len(r['instance_diffs'])} instance diffs, {len(r['cycle_diffs'])} cycle diffs")
    for d in r["instance_diffs"][:10]:
        print("  INSTANCE", d)
    for d in r["cycle_diffs"][:10]:
        print("  CYCLES", d)
    return 1 if r["instance_diffs"] or r["cycle_diffs"] else 0


if __name__ == "__main__":
    sys.exit(main())
