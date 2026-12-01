#!/usr/bin/env python3
"""ca_relay_extra.py SIDECAR PLAN OUT_SIDECAR [--report REPORT.json]

Re-apply the RELAY-TX-STAGES / RELAY-RX-STAGES identity of count_align_bind to the LIVE count-aligned table of a sidecar,
without a from-scratch regeneration (a regeneration drops later K-shift events, e.g. the SD-PAD2 K edits).

Rule (count_align_bind.bind_parts, not re-invented here): relay partition q of region x has
    stages(q) = RELAY_STAGES + relay_extra[origin(x)] + relay_extra["rx:" + q]          relay_extra = relay_extra_from_plan(plan)
and its count frame is N(q) = N(origin(x)) + stages(q).  A non-tree crossing port keeps its sched_lat, so
    K = sched_lat - 1 - (N(dst part) - N(src part))                 =>   dK = -(dN(dst part) - dN(src part)).
Tree ports (K = plan K) never change.  A relay change shifts N(q) by d(stages); a child region whose start-tree sender is a
changed relay partition shifts its origin and all its relays by the sender's shift (the same frame arithmetic, cascaded in
tree order).

Input   sidecar (count_aligned.parts / ports / start_ports, ports[] = crossing rows with src/dst partitions) + plan.
Output  a NEW sidecar file (the input is never written): count_aligned.parts[q].stages and count_aligned.ports[p].K updated.
Report  per-part stage change and per-port K change (JSON), a summary line on stdout.
Exit    0 = written (or identical when the plan declares no tx/rx stages), 2 = unusable input."""
import argparse
import copy
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_align_bind as CAB  # noqa: E402


def rederive(sidecar, plan):
    """-> (new sidecar, report).  Pure function of the two inputs."""
    sc = copy.deepcopy(sidecar)
    ca = sc["count_aligned"]
    parts = ca.get("parts")
    if not parts:
        raise ValueError("sidecar count_aligned has no parts table (no intra-region relays)")
    extra = CAB.relay_extra_from_plan(plan)
    d_stage = {}
    for q, pi in parts.items():
        if pi["role"] != "relay":
            continue
        new = CAB.RELAY_STAGES + int(extra.get(pi["src"], 0)) + int(extra.get("rx:" + q, 0))
        if new != int(pi["stages"]):
            d_stage[q] = new - int(pi["stages"])
    # count-frame shifts dN: origin of a region = shift of its start-tree sender partition; relay = origin shift + d_stage
    reg = ca["regions"]
    sp_ = ca.get("start_ports", {})
    origin = {x: parts_origin for x, parts_origin in
              ((pi["region"], q) for q, pi in parts.items() if pi["role"] == "origin")}
    dN = defaultdict(int)
    order, seen = [], set()

    def visit(x):
        if x in seen:
            return
        seen.add(x)
        p = reg[x].get("parent")
        if p is not None:
            visit(p)
        order.append(x)
    for x in reg:
        visit(x)
    for x in order:
        o = origin.get(x)
        r = reg[x]
        shift = 0
        if r.get("tree_port") and o is not None:
            c = sp_.get(r["tree_port"]) or {}
            snd = c.get("launch_part") or reg[r["parent"]].get("origin_part")
            shift = dN[snd] if snd is not None else 0
        if o is not None:
            dN[o] = shift
        for q, pi in parts.items():
            if pi["role"] == "relay" and pi["region"] == x:
                dN[q] = shift + d_stage.get(q, 0)
    pmap = {row["port"]: (row["src"], row["dst"]) for row in sc["ports"]}
    port_changes = {}
    for pid, c in ca["ports"].items():
        if c.get("tree"):
            continue
        sp, dp = pmap[pid]
        d = dN[dp] - dN[sp]
        if d:
            port_changes[pid] = dict(K_old=c["K"], K_new=c["K"] - d, dN_src=dN[sp], dN_dst=dN[dp], src_part=sp, dst_part=dp)
            c["K"] = c["K"] - d
    part_changes = {}
    for q, ds in d_stage.items():
        part_changes[q] = dict(stages_old=parts[q]["stages"], stages_new=parts[q]["stages"] + ds)
        parts[q]["stages"] += ds
    rep = dict(parts_changed=part_changes, ports_changed=len(port_changes), port_changes=port_changes,
               cascaded_origins={x: dN[o] for x, o in origin.items() if dN[o]})
    return sc, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sidecar")
    ap.add_argument("plan")
    ap.add_argument("out_sidecar")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    if Path(a.out_sidecar).resolve() == Path(a.sidecar).resolve():
        print("ca_relay_extra: OUT_SIDECAR must be a new file", file=sys.stderr)
        return 2
    raw = Path(a.sidecar).read_bytes()
    sidecar, plan = json.loads(raw), json.loads(Path(a.plan).read_text())
    try:
        sc, rep = rederive(sidecar, plan)
    except (ValueError, KeyError) as ex:
        print(f"ca_relay_extra: {ex}", file=sys.stderr)
        return 2
    # keep the input's JSON style so an unchanged table is byte-identical
    for f in (lambda p: json.dumps(p, separators=(",", ":")) + "\n", lambda p: json.dumps(p) + "\n",
              lambda p: json.dumps(p, indent=1) + "\n", lambda p: json.dumps(p, indent=2) + "\n", lambda p: json.dumps(p, indent=0) + "\n"):
        if f(sidecar).encode() == raw:
            dump = f
            break
    else:
        dump = lambda p: json.dumps(p, indent=1) + "\n"  # noqa: E731
    tmp = a.out_sidecar + ".tmp"
    Path(tmp).write_text(dump(sc))
    Path(tmp).replace(a.out_sidecar)
    if a.report:
        Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(f"ca_relay_extra: {len(rep['parts_changed'])} relay part(s) restaged, {rep['ports_changed']} non-tree port K changed")
    for q, c in sorted(rep["parts_changed"].items())[:20]:
        print(f"  {q}: stages {c['stages_old']} -> {c['stages_new']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
