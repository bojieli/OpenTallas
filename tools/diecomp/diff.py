"""Round trip: the plan of record against compile 0, per category and per leaf field.

  restated   copied verbatim from the die / type files (logical declarations)
  computed   equal although nothing but the input and the pin / floorplan seeds produced it
  seeded     equal because a seed states it (floorplan tree -> origins, anchors / overrides, orientation, stations, labels)
  carried    equal only because the seed carries the field (the not-derivable state)
  unreproduced  differs even with the full seed

    python3 tools/diecomp/diff.py LIVE.json die_input.json --seed seed.json.gz --plan-root LIVE.json [--views DIR]"""
import argparse
import collections
import copy
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

CLASSES = ("restated", "computed", "seeded", "carried", "unreproduced")
CATEGORIES = [
    ("id straps", r"(id_straps|count_straps)"),
    ("lane latency", r"^latency\."),
    ("station counts", r"(ft_slots\..*\.stations|internal_stations)"),
    ("core placement inside types", r"(hard_cores|\.contents\.|relay_sites|place_regions|\.pads)"),
    ("clock", r"(^clock\.|\.clock\.)"),
    ("reset", r"(^reset\.|\.reset\.|reset_entry_phase|reset_start|reset_exports)"),
    ("PG", r"(\.pg[._]|^die\.pg|core_pg|phy_pg)"),
    ("budgets", r"(^budgets|face_pins_per_um|face_budget)"),
    ("partition placement", r"(^partitions\.|outline_um|^die\.channels)"),
    ("port set", r"(^ports\.|\.buses\.|ft_slots)"),
    ("lane routes", r"^lanes\."),
    ("other", r""),
]
RESTATED = re.compile(r"(^die\.(name|label|tech|period_ps|reach_um|rep_um|grid_um)$|^die\.layer_budget\.partition_signal_max"
                      r"|^partitions\..*\.(name|type)$|^partition_types\.[^.]+\.(module|sources|nets)"
                      r"|^partition_types\.[^.]+\.buses\..*\.(name|dir|width|kind|leaf)$"
                      r"|^partition_types\.[^.]+\.contents\.[^.]+\.(?!origin_um|outline_um)"
                      r"|^partition_types\.[^.]+\.hard_cores\..*\.(inst|module|outline_um|lef|lib)$"
                      r"|^lanes\..*\.(id|param)$|^ports\..*\.(width|kind)$|^clock\.(source|insertion_ps|neighbour_skew_ps)"
                      r"|^reset\.(source|sync_stages|data_reset|epoch_bit|release))")


def keyed_flat(raw, C):
    """{dotted path: value}; list entries are addressed by their key, so order does not matter"""
    out = {}
    for path, v in C.flatten(raw):
        out[".".join(str(p[1] if isinstance(p, tuple) else p) for p in path)] = v
    return out


def category(path):
    return next(c for c, rx in CATEGORIES if re.search(rx, path))


def classify(path, live, seeded_paths):
    if RESTATED.search(path):
        return "restated"
    if any(rx.search(path) for rx in seeded_paths):
        return "seeded"
    return "computed"


def seed_patterns(seed, inst_type):
    """regexes of the leaf paths a (non-carry) seed states"""
    rx = []
    if seed.get("floorplan") is not None:
        rx += [r"^partitions\..*\.origin_um$", r"^die\.outline_um$"]
    for n in seed.get("orient", {}):
        rx.append(rf"^partitions\.{re.escape(n)}\.orient$")
    for a in seed.get("pin_anchors", []) + seed.get("pin_overrides", []):
        if "core" in a:
            t, b = a["core"], a["port"]
        elif "key" in a and a["key"][0] == "F":
            t, b = a["key"][1], a["key"][2]
        else:
            inst, lane, end = (a["inst"], a["lane"], a["end"]) if "inst" in a else a["key"][1:4]
            slot = seed.get("slot_names", {}).get(f"{inst}|{lane}")
            if slot and inst in inst_type:
                rx.append(rf"^partition_types\.{re.escape(inst_type[inst])}\.ft_slots\.{re.escape(slot)}\."
                          rf"({'in' if end == 'i' else 'out'}_)?window_um$")
            continue
        rx.append(rf"^partition_types\.{re.escape(t)}\.buses\.{re.escape(b)}\.window_um$")
    for t, v in (seed.get("stations") or {}).items():
        rx += [rf"^partition_types\.{re.escape(t)}\.ft_slots\.{re.escape(s)}\.stations$" for s in v]
    if seed.get("slot_names"):
        rx.append(r"^partition_types\.[^.]+\.ft_slots\..*\.name$")
    if seed.get("core_place"):
        rx.append(r"hard_cores\..*\.(origin_um|orient|track_offset_um|note|pins_file|obs_max|obs|halo_um)")
    if seed.get("content_place"):
        rx.append(r"\.contents\..*\.(origin_um|outline_um)$")
    for lane, ids in seed.get("port_ids", {}).items():
        rx.append(rf"^lanes\.{re.escape(lane)}\.ports$")
        rx += [rf"^ports\.{re.escape(i)}\.id$" for i in ids]
    return [re.compile(x) for x in rx]


def table(live, plan0, plan, seed, C, inst_type):
    """live plan; plan0 = compile without carry; plan = compile 0"""
    a, b0, b = keyed_flat(live, C), keyed_flat(plan0, C), keyed_flat(plan, C)
    pats = seed_patterns(seed, inst_type)
    out = collections.OrderedDict((c, collections.Counter()) for c, _ in CATEGORIES)
    bad = collections.defaultdict(list)
    close = lambda x, y: x == y or json.dumps(x, sort_keys=True) == json.dumps(y, sort_keys=True) or _near(x, y)  # noqa
    for path, v in a.items():
        if path in ("note", "schema") or path.startswith("census"):
            continue
        cat = category(path)
        if path in b0 and close(v, b0[path]):
            k = classify(path, v, pats)
        elif path in b and close(v, b[path]):
            k = "carried"
        else:
            k = "unreproduced"
            bad[cat].append(path)
        out[cat][k] += 1
    extra = [p for p in b if p not in a]
    return out, bad, extra


def _near(x, y):
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        return abs(x - y) < 1e-6
    if isinstance(x, list) and isinstance(y, list):
        return len(x) == len(y) and all(_near(i, j) or i == j for i, j in zip(x, y))
    return False


def by_lane(live, plans, S, plan_path):
    """per lane against the plan of record, for each compile variant"""
    import copy
    A = S.Plan(copy.deepcopy(live), plan_path)

    def route(P, lid):
        return [(P.ports[i]["src"]["part"], P.ports[i]["dst"]["part"]) for i in P.lanes[lid]["ports"]]

    def stations(P, lid):
        return [(part, P.slot(part, slot).get("stations", 1)) for part, slot, _, _ in P.lane_crossings(lid) if slot]
    lat = live["latency"]["lanes"]
    res = dict(lanes=len(A.lanes))
    for name, raw in plans.items():
        Q = S.Plan(copy.deepcopy(raw), plan_path)
        common = [x for x in A.lanes if x in Q.lanes]
        got = {x: Q.lane_latency(x) for x in common}
        res[name] = dict(route=sum(route(A, x) == route(Q, x) for x in common),
                         stations=sum(stations(A, x) == stations(Q, x) for x in common),
                         latency=sum(got[x]["cycles"] == lat[x]["cycles"] for x in common),
                         boundary_plus_stations=sum(all(got[x][k] == lat[x][k] for k in ("boundary", "stations", "faces"))
                                                    for x in common))
    return res


def lane_variants(inp, seed, root, plan_root, live, K):
    """what lane latency needs: no carry / distance stations only / + station seeds / + fixed_cycles (compile0 adds the
    landing pass and everything else)"""
    flat = K.flat_seed(seed)
    ops = flat.get("carry", [])

    def sub(pred, stations=True):
        s = dict(flat, carry=[o for o in ops if pred([x["v"] if isinstance(x, dict) else x for x in o[1]])])
        if not stations:
            s["stations"] = {}
        return K.compile_die(inp, s, root, carry=True, plan_path=plan_root)[0]
    fixed = lambda p: p[0] == "lanes" and p[-1] == "fixed_cycles"  # noqa: E731
    land = lambda p: p[:2] == ["clock", "landing_network"]  # noqa: E731
    return {"distance_stations_no_carry": sub(lambda p: False, stations=False),
            "plus_station_seeds": sub(lambda p: False),
            "plus_fixed_cycles": sub(fixed)}


def canonical_sites(plan):
    """reserved site rows: order is not semantic"""
    for t in plan["partition_types"].values():
        rows = t.get("clock", {}).get("reserved_sites_um")
        if rows:
            rows.sort(key=lambda r: json.dumps(r, sort_keys=True))
    return plan


def run(live_path, input_path, seed_path, plan_root=None, views=(), root=None, outdir=None, lock_path=None):
    import census as C
    import compile as K
    import contract as CT
    import input as I
    live = canonical_sites(json.loads(Path(live_path).read_text()))
    inp, sha = I.load(input_path, views)
    seed = K.read_json(seed_path)
    root = root or HERE.parents[1]
    lp = Path(lock_path) if lock_path else Path(input_path).parent / "diecomp" / "count_align.lock.json"
    lock = K.read_json(lp) if lp.is_file() else None
    cp = Path(input_path).parent / "diecomp" / "die_clock.lock.json"
    clock_lock = K.read_json(cp) if cp.is_file() else None
    plan0 = K.compile_die(inp, seed, root, carry=False, plan_path=plan_root)[0]
    plan, lag, report, D = K.compile_die(inp, seed, root, carry=True, plan_path=plan_root, lock=lock, clock_lock=clock_lock)
    plan = canonical_sites(plan)
    inst_type = {n: i["core"] for n, i in I.instances(inp).items()}
    out, bad, extra = table(live, plan0, plan, K.flat_seed(seed), C, inst_type)
    variants = lane_variants(inp, seed, root, plan_root, live, K)
    variants["compile0"] = plan
    lanes = by_lane(live, variants, K.S, plan_root)
    e0 = {}
    for name, q in (("without_carry", plan0), ("compile0", plan)):
        e0[name] = CT.compare(CT.contracts(live, K.S, plan_root), CT.contracts(q, K.S, plan_root))
    if outdir:
        o = Path(outdir)
        o.mkdir(parents=True, exist_ok=True)
        (o / "die_plan.json").write_text(json.dumps(plan, indent=1) + "\n")
        (o / "lag.json").write_text(json.dumps(lag, indent=1, sort_keys=True) + "\n")
        (o / "report.json").write_text(json.dumps(report, indent=1) + "\n")
    labels_file = Path(input_path).parent / "diecomp" / "view_records.json"
    vc = {}
    if labels_file.is_file():
        import gen_phys
        import views as V
        labels = json.loads(labels_file.read_text())["types"]
        model = K.S.Plan(copy.deepcopy(plan), plan_root)
        pc = CT.contracts(plan, K.S, plan_root)
        byid = {c["id"]: c for c in inp["cores"]}
        for t in pc:
            lab, path = labels.get(t), byid.get(t, {}).get("_view")
            ok = lab and path and lab["matches_newest"] and V.sha(path) == lab["view_sha256"]
            vc[t] = CT.view_backed(pc[t], lab if ok else None, V.pin_table(path) if ok else None,
                                   gen_phys.type_pins(model, t) if ok else None)
    return dict(view_contract=vc, landing=report.get("landing"), reserved_sites=report.get("reserved_sites"), input_sha=sha, categories={k: dict(v) for k, v in out.items() if v}, unreproduced={k: v[:12] for k, v in bad.items()},
                extra_fields=len(extra), extra_sample=extra[:12], lanes=lanes, e0=e0, seed_counts=report["seed_counts"],
                validate=K.S.validate(copy.deepcopy(plan)), validate_live=K.S.validate(copy.deepcopy(live)))


def render(res):
    tot = collections.Counter()
    lines = [f"{'category':30}" + "".join(f"{c:>14}" for c in CLASSES) + f"{'fields':>9}"]
    for cat, v in res["categories"].items():
        n = sum(v.values())
        tot.update(v)
        lines.append(f"{cat:30}" + "".join(f"{v.get(c, 0):8d} {100 * v.get(c, 0) / n:4.0f}%" for c in CLASSES) + f"{n:9d}")
    n = sum(tot.values())
    lines.append(f"{'TOTAL':30}" + "".join(f"{tot.get(c, 0):8d} {100 * tot.get(c, 0) / n:4.0f}%" for c in CLASSES) + f"{n:9d}")
    lines.append(f"by lane: {json.dumps(res['lanes'])}")
    lines.append(f"landing pass: {json.dumps(res.get('landing'))}")
    lines.append(f"reserved-sites pass: {json.dumps(res.get('reserved_sites'))}")
    lines.append(f"extra fields compile 0 emits that the plan lacks: {res['extra_fields']} e.g. {res['extra_sample'][:6]}")
    for name, v in res["e0"].items():
        ch = {k: s for k, s in v.items() if s}
        lines.append(f"E0 {name}: {len(v) - len(ch)}/{len(v)} type PLAN-contracts unchanged" +
                     ("" if not ch else "; changed: " + json.dumps(ch)[:1500]))
    if res.get("view_contract"):
        vc = res["view_contract"]
        backed = {t: r for t, r in vc.items() if r["basis"].startswith("view-contract")}
        lines.append(f"view-backed contract: {sum(r['basis'] == 'view-contract' for r in vc.values())} types pass, "
                     f"{sum(r['basis'].endswith('FAILED') for r in vc.values())} fail, {len(vc) - len(backed)} plan-contract only; "
                     + json.dumps({t: [r["record"][:12], r["pin_mismatches"]] for t, r in backed.items()}))
    if res["unreproduced"]:
        lines.append("unreproduced: " + json.dumps(res["unreproduced"])[:2000])
    lines.append(f"schema.validate: compile 0 {len(res['validate'])} errors, plan of record {len(res['validate_live'])} errors, "
                 f"same list: {sorted(res['validate']) == sorted(res['validate_live'])}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("live")
    ap.add_argument("input")
    ap.add_argument("--seed", required=True)
    ap.add_argument("--plan-root")
    ap.add_argument("--views", action="append", default=[])
    ap.add_argument("--tools")
    ap.add_argument("--root", default=str(HERE.parents[1]))
    ap.add_argument("--outdir")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if a.tools and Path(a.tools).resolve() != Path(os.environ.get("DIECOMP_DIE_PLAN_TOOLS", "")).resolve():
        os.environ["DIECOMP_DIE_PLAN_TOOLS"] = a.tools
        os.execv(sys.executable, [sys.executable, "-B", __file__] + sys.argv[1:])
    res = run(a.live, a.input, a.seed, a.plan_root or a.live, a.views, a.root, a.outdir)
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(render(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
