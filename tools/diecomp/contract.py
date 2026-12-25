"""E0 migration invariance: one PLAN-contract hash per type over what the plan says a signed record depends on.  It is a
plan-level statement only; view_backed() adds record id + LEF bytes + exact pin table for types whose newest bytes
are at hand.

    contract(type) = module, outline, pin table (bus, bit, layer, type-frame coordinate: gen_phys.type_pins), clock pins
    + insertion, hard-core placement + view hashes, view hash (LEF), ft slot stations, port latency (lanes per bus)

NOT covered (not in a die plan): the type's SDC, netlist, GDS; they stay bound by the signed record.

    python3 tools/diecomp/contract.py LIVE.json COMPILED.json --plan-root LIVE.json [--types a,b] [--tools DIR]"""
import argparse
import collections
import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def contracts(raw, S, plan_path=None, views=None):
    """-> {type: {section: value}}"""
    import input as I
    P = S.Plan(copy.deepcopy(raw), plan_path)
    try:
        import gen_phys
    except ImportError:
        gen_phys = None
    lat = collections.defaultdict(list)
    for ln in raw["lanes"]:
        cycles = P.lane_latency(ln["id"])["cycles"]
        for pid in ln["ports"]:
            for side in ("src", "dst"):
                e = P.ports[pid][side]
                if e["part"] != S.DIE_PART:
                    lat[(P.parts[e["part"]]["type"], e["part"], e["bus"])].append(cycles)
    per = collections.defaultdict(lambda: collections.defaultdict(set))
    for (tn, _, bus), v in lat.items():
        per[tn][bus].add(tuple(sorted(v)))
    placed = {p["type"] for p in raw["partitions"]}
    out = {}
    for tn, t in raw["partition_types"].items():
        pins, err = None, None
        if tn in placed and gen_phys is not None:
            try:
                pins = sorted([list(r[:3]) + [round(r[3], 4), round(r[4], 4)] for r in gen_phys.type_pins(P, tn)], key=str)
            except Exception as exc:                              # noqa: BLE001
                err = f"{type(exc).__name__}: {exc}"[:160]
        if pins is None:                                          # fixture / unresolvable: the declared geometry
            pins = dict(declared=sorted(([b["name"], b.get("width"), b.get("face"), b.get("window_um"),
                                          b.get("layers"), b.get("order")] for b in t.get("buses", [])), key=str),
                        error=err)
        ck = t.get("clock", {})
        out[tn] = dict(
            module=t.get("module"), outline=t.get("outline_um"), pins=pins,
            clock=dict(tap_um=ck.get("tap_um"), layer=ck.get("layer"), insertion_ps=ck.get("insertion_ps"),
                       insertion_ff_ps=ck.get("insertion_ff_ps"),
                       taps=sorted(([x.get("name"), x.get("xy"), x.get("insertion_ps")] for x in ck.get("taps", [])), key=str)),
            hard_cores=sorted(([h.get("inst"), h.get("module"), h.get("origin_um"), h.get("orient"), h.get("lef")]
                               for h in t.get("hard_cores", [])), key=str),
            view=(views or {}).get(tn),
            ft_stations=sorted([s["name"], s["width"], s.get("stations")] for s in t.get("ft_slots", [])),
            port_latency={bus: sorted(map(list, v)) for bus, v in sorted(per[tn].items())})
    for tn, c in out.items():
        c["hash"] = I.digest(c)
    return out


def view_backed(plan_contract, label, view_pins, plan_table):
    """contract including the view: only for a type whose LEF bytes are the newest signed record's.
    label = {view_sha256, newest_record, matches_newest}; view_pins = views.pin_table(lef); plan_table = type pin rows.
    -> dict(basis, record, view_sha256, hash, pin_mismatches) or dict(basis="plan-contract", why)"""
    import input as I
    import views as V
    if not label or not label.get("matches_newest"):
        return dict(basis="plan-contract", why="no view" if not label else "view bytes are not the newest record's")
    bad = V.plan_pin_diff(plan_table, view_pins)
    body = dict(plan=plan_contract["hash"], record=label["newest_record"], view_sha256=label["view_sha256"],
                pins=I.digest(view_pins))
    return dict(basis="view-contract" if not bad else "view-contract FAILED", record=label["newest_record"],
                view_sha256=label["view_sha256"], hash=I.digest(body), pin_mismatches=len(bad),
                mismatch_sample=dict(list(bad.items())[:4]))


def view_contracts(raw, S, plan_path, labels, gen_phys, V):
    """{type: view_backed(...)} for every labelled type.  labels[type].newest_locator = a file that must hold exactly
    the newest record's LEF bytes (sha checked); without one the type stays plan-contract only."""
    pc = contracts(raw, S, plan_path)
    model = S.Plan(copy.deepcopy(raw), plan_path)
    out = {}
    for t, lab in labels.items():
        if t not in pc:
            continue
        path = lab.get("newest_locator")
        ok = bool(path) and Path(path).is_file() and V.sha(path) == lab["newest_record_lef_sha256"][0]
        row = view_backed(pc[t], dict(newest_record=lab["newest_record"], view_sha256=lab["newest_record_lef_sha256"][0],
                                      matches_newest=True) if ok else None,
                          V.pin_table(path) if ok else None, gen_phys.type_pins(model, t) if ok else None)
        if not ok:
            row.update(record=lab["newest_record"], why="newest record's bytes not at hand")
        out[t] = row
    return out


def view_labels(inp, records=None):
    """{type: {view_sha256, record, record_match}}.  records = {view sha: record id} from tools/diecomp/manifest.py
    (the one record index / hasher); a view no record holds is labelled UNKNOWN-RECORD, never silently trusted."""
    out = {}
    for c in inp["cores"]:
        ref = (c.get("views") or {}).get("lef")
        if not ref:
            out[c["id"]] = dict(view_sha256=None, record=None, basis="plan-only")
            continue
        rid = (records or {}).get(ref["sha256"])
        out[c["id"]] = dict(view_sha256=ref["sha256"], record=rid, basis="record" if rid else "view-not-in-newest-record")
    return out


def compare(a, b, types=None):
    """-> {type: [sections that differ]} ([] = contract unchanged)"""
    res = {}
    for tn in sorted(types or a):
        if tn not in a or tn not in b:
            res[tn] = ["missing"]
            continue
        res[tn] = [k for k in a[tn] if k != "hash" and a[tn][k] != b[tn].get(k)]
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("live")
    ap.add_argument("compiled")
    ap.add_argument("--plan-root")
    ap.add_argument("--types", help="the signed types (default: all)")
    ap.add_argument("--tools")
    ap.add_argument("--out")
    ap.add_argument("--view-records", help="diecomp/view_records.json: also report the view-backed contract of each type")
    a = ap.parse_args(argv)
    if a.tools and Path(a.tools).resolve() != Path(os.environ.get("DIECOMP_DIE_PLAN_TOOLS", "")).resolve():
        os.environ["DIECOMP_DIE_PLAN_TOOLS"] = a.tools
        os.execv(sys.executable, [sys.executable, "-B", __file__] + sys.argv[1:])
    import compile as K
    root = a.plan_root or a.live
    x = contracts(json.loads(Path(a.live).read_text()), K.S, root)
    y = contracts(json.loads(Path(a.compiled).read_text()), K.S, root)
    res = compare(x, y, a.types.split(",") if a.types else None)
    changed = {k: v for k, v in res.items() if v}
    declared = [t for t in res if isinstance(x.get(t, {}).get("pins"), dict)]
    if a.view_records:
        import gen_phys
        import views as V
        vc = view_contracts(json.loads(Path(a.compiled).read_text()), K.S, root,
                            json.loads(Path(a.view_records).read_text())["types"], gen_phys, V)
        print("view-backed contracts:", json.dumps({t: [r["basis"], r["record"][:12]] for t, r in vc.items()}))
    if a.out:
        Path(a.out).write_text(json.dumps(dict(types={t: dict(changed=res[t], live=x[t]["hash"] if t in x else None,
                                                              compiled=y[t]["hash"] if t in y else None) for t in res},
                                               pin_table_declared_only=declared), indent=1) + "\n")
    print(f"E0 PLAN-contract (the view bytes are not part of it): {len(res) - len(changed)}/{len(res)} types unchanged; "
          f"pin table from declared geometry only: {declared}")
    for k, v in changed.items():
        print("  CHANGED", k, v)
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
