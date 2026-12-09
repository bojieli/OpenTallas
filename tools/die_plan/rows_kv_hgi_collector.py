#!/usr/bin/env python3
"""rows_kv_hgi_collector.py PLAN_IN PLAN_OUT REPORT [--types RE] [--sidecar IN OUT]   (KV-AREA 12-08)

Reverse-collector source legs over 405 um (KV hgi v3 / v4 / v6 / v7: 94): take the type's native reset tree as its collector tree
and re-attach every collector source / child to a relay within reach, at the depth nearest to its old one (the re-pick of the C6
collector pass).  A type changes only if all its legs close; boot_delta (cycles) per source is reported.  The strict bind reads the
sources from the clock_landing_table sidecar: --sidecar copies node / tap there.  Block netlists of the changed types change.
cwd = launch tree root (OT_REPO_ROOT)."""
import argparse
import collections
import copy
import json
import re
import sys
from pathlib import Path

DEFAULT_TYPES = r"^kv3_hgi_v(3|4|6|7)$"


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def depths(tree, root, xy=None, reach=None):
    """{node: hops from root} over the tree edges (only edges within reach when given)"""
    edges = collections.defaultdict(list)
    for r in tree["relays"]:
        if reach is None or man(xy[r["q"]], xy[r["d"]]) <= reach + 1e-6:
            edges[r["q"]].append(r["d"])
            edges[r["d"]].append(r["q"])
    out, todo = {root: 0}, [root]
    while todo:
        n = todo.pop()
        for o in edges[n]:
            if o not in out:
                out[o] = out[n] + 1
                todo.append(o)
    return out


def repick(type_plan, native, reach, reroot=None):
    """new collector_tree / source nodes for one type -> (new landing_contract, moves, blockers)"""
    old = type_plan["clock"]["landing_contract"]
    lc = copy.deepcopy(old)
    tree = old["collector_tree"]
    if tuple(tree["root"]) != tuple(native["root"]):
        return old, [], [dict(reason="new physical root site needs a seam row")]
    lc["collector_tree"] = native
    root0 = old.get("collector_root_node") or "rst_root_n"
    moved_root = reroot(old, lc, reach) if reroot else None
    root = moved_root["node"] if moved_root else root0
    if moved_root:
        lc["collector_root_node"] = root
    was = depths(tree, root0)
    xy = {"rst_root_n": native["root"], **{r["q"]: r["xy"] for r in native["relays"]}}
    now = depths(native, root, xy, reach)
    shift = native["depth"] - tree["depth"]
    moves, blockers = [], []
    for item in lc.get("collector_local_sources", []) + lc.get("collector_children", []):
        node0 = item.get("node") or f"rst_n_t{item.get('tap', 0)}"
        pins = item.get("status_pins_xy_um") or ([item["xy_um"]] if item.get("xy_um") else [])
        if node0 not in was or not pins:
            blockers.append(dict(source=item.get("name"), reason="missing previous node or pin geometry"))
            continue
        options = [(abs(h - was[node0] - shift), max(man(xy[n], p) for p in pins), n, h) for n, h in now.items()]
        ok = [o for o in options if o[1] <= reach + 1e-6]
        if not ok:
            blockers.append(dict(source=item.get("name"), reason="no relay within reach", nearest_um=round(min(o[1] for o in options), 1)))
            continue
        _, dist, node, hop = min(ok)
        item["node"] = node
        tap = re.fullmatch(r"rst_n_t(\d+)", node)
        if tap:
            item["tap"] = int(tap[1])
        else:
            item.pop("tap", None)
        moves.append(dict(source=item.get("name"), was=node0, to=node, boot_delta=hop - was[node0], reach_um=round(dist, 1)))
    return lc, moves, blockers


def apply(raw, select, native_of, findings_of, reroot=None, reach=405.0):
    report, changed = {}, []
    names = [t for t in raw["partition_types"] if re.search(select, t)]
    if not names:
        raise SystemExit("KV_HGI_COLLECTOR: no type matches %r" % select)
    for tn in names:
        t = raw["partition_types"][tn]
        before = len(findings_of(tn, t))
        r = report[tn] = dict(before=before)
        if not before:
            r["status"] = "nothing to do"
            continue
        lc, moves, blockers = repick(t, native_of(tn), reach, reroot)
        trial = dict(t, clock=dict(t["clock"], landing_contract=lc))
        after = len(findings_of(tn, trial))
        r.update(moves=moves, blocked=blockers, after=after)
        if blockers or after:
            r["status"] = "blocked"
            continue
        t["clock"]["landing_contract"] = lc
        r.update(status="repicked", boot_delta=[min(m["boot_delta"] for m in moves), max(m["boot_delta"] for m in moves)])
        changed.append(tn)
    return raw, report, changed


def sync_sidecar(side, raw, changed):
    n = 0
    for tn in changed:
        lc = raw["partition_types"][tn]["clock"]["landing_contract"]
        entry = side["collector"]["types"].get(tn)
        if entry is None:
            raise SystemExit("KV_HGI_COLLECTOR: sidecar has no collector entry for %s" % tn)
        for key, mine in (("local_sources", "collector_local_sources"), ("children", "collector_children")):
            new = {m.get("name"): m for m in lc.get(mine, [])}
            for row in entry.get(key) or []:
                m = new.get(row.get("name"))
                if not m:
                    raise SystemExit("KV_HGI_COLLECTOR: sidecar %s source %r not in the plan" % (tn, row.get("name")))
                row["node"] = m["node"]
                if "tap" in m:
                    row["tap"] = m["tap"]
                else:
                    row.pop("tap", None)
                n += 1
    return n


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types", default=DEFAULT_TYPES), ap.add_argument("--sidecar", nargs=2)
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import collector_reach
    import collector_reattach
    import reset_tree
    import schema
    raw = json.loads(Path(a.plan_in).read_text())
    plan = schema.Plan(copy.deepcopy(raw), Path(a.plan_in))
    raw, rep, changed = apply(raw, a.types, lambda t: reset_tree.for_type(plan, t), collector_reach.type_findings, collector_reattach._reroot)
    synced = None
    if a.sidecar:
        side = json.loads(Path(a.sidecar[0]).read_text())
        synced = sync_sidecar(side, raw, changed)
        Path(a.sidecar[1]).write_text(json.dumps(side) + "\n")
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(dict(row="KV-HGI-COLLECTOR", types=rep, sidecar_rows=synced), indent=1) + "\n")
    print("KV_HGI_COLLECTOR", {t: (r["status"], r["before"], r.get("after"), r.get("boot_delta")) for t, r in rep.items()}, "sidecar rows", synced)
    if any(r["status"] == "blocked" for r in rep.values()):
        raise SystemExit("KV_HGI_COLLECTOR: a type is blocked")


if __name__ == "__main__":
    main()
