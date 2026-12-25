"""die_reset_solve.py : solve the die reset of a plan with a new frame in one command; site numbers always come from coordinates.

  find  PLAN BASE EDITS.json --tools DIR --pins PINS.json [--root PART]    solve, write the edits and a report on stdout
  apply PLAN OUT EDITS.json                                                write reset.root_part, parent_pins, die_relays and keep_outs; refuses if
                                                                           anything else would change or PLAN has another geometry than the solved one
PLAN   new frame.  Its parent_pins / die_relays / keep_outs may still hold the numbers of BASE.
BASE   the plan those numbers belong to (T28).
PINS   {type: {"size": [w, h], "pins": {"arst_n": [x, y], "rst_o_0": [x, y], ...}}} read from the built views.

Site of every [parent, site], in this order:
  parent built (view of the plan's outline with reset outputs)  the real output pin: the one at the BASE coordinate, else the nearest to the child
  parent outline as in BASE                                     the BASE coordinate
  parent outline changed, or new                                the site nearest to the child's reset input (not the parent's own input)
A part whose BASE parent is gone gets no pin; the solver attaches it and the result is written as its pin.  Relays are all new.
keep_outs: outputs a child uses, every real output of a built type, and those in the type's stored solved rows (collector_tree.outs).  Another
BASE entry is dropped (and named) only on evidence: a built view, stored rows of this outline, or a new outline.  Without any it stays."""
import argparse, copy, hashlib, json, os, sys

KEYS = ("root_part", "parent_pins", "die_relays", "keep_outs")
TOL = 1.0


def geo(d):
    PT, r = d["partition_types"], {k: v for k, v in d["reset"].items() if k not in KEYS}
    return hashlib.sha256(json.dumps([[(p, PT[p["type"]].get("outline_um"), PT[p["type"]].get("hard_cores"), PT[p["type"]].get("reset"))
                                       for p in d["partitions"]], r], sort_keys=True).encode()).hexdigest()


def sha(f):
    return hashlib.sha256(open(f, "rb").read()).hexdigest()


def at(sites, xy):
    return next((j for j, s in enumerate(sites) if abs(s["xy"][0] - xy[0]) <= TOL and abs(s["xy"][1] - xy[1]) <= TOL), None)


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def built_outs(pins, tn, outline):
    """[(x, y)] real reset outputs of a built view that fits the plan's outline, else None"""
    v = pins.get(tn)
    if not v or not v.get("size") or max(abs(a - b) for a, b in zip(v["size"], outline)) > 0.01:
        return None
    o = [tuple(xy) for k, xy in sorted(v["pins"].items(), key=lambda x: (len(x[0]), x[0])) if k.startswith("rst_o_")]
    return o or None


def pick(sites, built, base_xy, same_outline, child, own_in):
    """-> (site number, why).  child(xy) -> distance of a site to the child's input; own_in: the parent's own reset input"""
    ok = [j for j, s in enumerate(sites) if own_in is None or dist(s["xy"], own_in) > TOL]
    if built:
        jj = [at(sites, xy) for xy in built]
        if None in jj:
            raise SystemExit(f"built output {built[jj.index(None)]} has no site: name it in partition_types[T].reset.face_sites_um")
        if base_xy is not None and at(sites, base_xy) in jj:
            return at(sites, base_xy), "built pin"
        return min(jj, key=lambda j: child(sites[j]["xy"])), "built pin, BASE named a place without a pin"
    if same_outline and base_xy is not None and at(sites, base_xy) in ok:
        return at(sites, base_xy), "BASE coordinate"
    return min(ok, key=lambda j: (round(child(sites[j]["xy"]), 1), j)), "nearest to the child"


def keep_outs(old_xy, sites, used, built, stored, same_outline=True):
    """-> (kept site numbers, [dropped coordinate])"""
    keep, gone = set(used), []
    unknown = same_outline and built is None and stored is None
    for xy in list(built or ()) + list(stored or ()) + (list(old_xy) if unknown else []):
        j = at(sites, xy)
        if j is not None:
            keep.add(j)
    for xy in old_xy:
        if at(sites, xy) not in keep:
            gone.append(xy)
    return sorted(keep), gone


def write(d, e):
    r = d["reset"]
    for k in KEYS:
        r.pop(k, None)
        if e["set"].get(k) is not None:
            r[k] = e["set"][k]
    return d


def apply(i, o, ef):
    e, raw = json.load(open(ef)), open(i, "rb").read()
    d = json.loads(raw)
    if os.path.exists(o):
        sys.exit("REFUSE: OUT exists")
    if geo(d) != e["geo"]:
        sys.exit("REFUSE: parts, places, outlines, cores or other reset values differ from the solved plan: run find again")
    w = o + ".part"
    with open(w, "w") as f:
        f.write(json.dumps(write(copy.deepcopy(d), e), indent=1 if raw[:3] == b"{\n " else None) + ("\n" if raw.endswith(b"\n") else ""))
    a, b = json.loads(raw), json.load(open(w))
    for x in (a, b):
        for k in KEYS:
            x["reset"].pop(k, None)
    if a != b:
        os.unlink(w)
        sys.exit("REFUSE: something else changed")
    os.rename(w, o)
    print("everything but", ", ".join(KEYS), "is equal")
    print(sha(i), i)
    print(sha(o), o)


def find(a):
    sys.path.insert(0, a.tools)
    import reset_tree as RT
    import schema
    d, bd, PINS = schema.load(a.plan), schema.load(a.base), json.load(open(a.pins))
    e = dict(plan=sha(a.plan), base=sha(a.base), pins=sha(a.pins), geo=geo(json.load(open(a.plan))))
    r = d["reset"]
    root = a.root or r.get("root_part") or bd["reset"].get("root_part")
    if not root or root not in {p["name"] for p in d["partitions"]}:
        sys.exit(f"REFUSE: reset root {root} is no partition of the plan")
    B = schema.Plan(copy.deepcopy(bd), a.base)
    sb = RT.wf_solve(B)
    for k in KEYS:
        r.pop(k, None)
    r["root_part"] = root
    if not r.get("far_parent_pins"):
        sys.exit("REFUSE: set reset.far_parent_pins in PLAN: without it a parent beyond one hop is silently replaced")
    r["parent_pins"] = {}
    P = schema.Plan(copy.deepcopy(d), a.plan)
    T = lambda Q, p: Q.parts[p]["type"]
    way = {p: v[0] for p, v in sb["parent"].items() if v and p in P.parts and p != root and v[0] in P.parts}
    print("base parents", sum(1 for v in sb["parent"].values() if v), "taken over", len(way), "without one now", sorted(set(P.parts) - set(way) - {root}))
    out_xy = {p: RT.face_sites(B, T(B, v[0]))[v[1]]["xy"] for p, v in sb["parent"].items() if v}
    built = {t: built_outs(PINS, t, P.types[t]["outline_um"]) for t in P.types if not P.types[t].get("hard")}

    def inp(S, p):
        return RT.part_reset_pin(P, p) if p in S["hard"] else P.to_die(p, S["choice"][T(P, p)])

    choose = {}

    def pins(S):
        for p, q in way.items():
            t = T(P, q)
            same = q in B.parts and B.types[T(B, q)]["outline_um"] == P.types[t]["outline_um"]
            own = S["choice"].get(t) if S else None
            to = inp(S, p) if S else tuple((x + y) / 2 for x, y in zip(P.rect(p)[:2], P.rect(p)[2:]))
            choose[p] = pick(RT.face_sites(P, t), built.get(t), out_xy.get(p), same, lambda xy, q=q, to=to: dist(P.to_die(q, xy), to), own)
        return {p: [way[p], choose[p][0]] for p in way}
    S, last = None, None
    for it in range(6):
        r["parent_pins"] = pins(S)
        if r["parent_pins"] == last:
            break
        last = copy.deepcopy(r["parent_pins"])
        P = schema.Plan(copy.deepcopy(d), a.plan)
        S = RT.wf_solve(P)
        print("round", it, "root", S["root"], flush=True)
    else:
        sys.exit("REFUSE: the places do not settle in 6 rounds")
    lost = [p for p in P.parts if p != root and not S["parent"].get(p)]
    if lost or S["root"] != root:
        sys.exit(f"REFUSE: root {S['root']}, blocks without a parent {lost}")
    why = {}
    for p, (j, w) in choose.items():
        why.setdefault(w, []).append(p)
    print("places:", {w: len(v) for w, v in why.items()})
    for p in why.get("built pin, BASE named a place without a pin", []):
        print("  built pin instead of", out_xy[p], ":", way[p], "->", p, "now", RT.face_sites(P, T(P, way[p]))[choose[p][0]]["xy"])
    r["parent_pins"] = {p: list(v[:2]) for p, v in S["parent"].items() if v}
    ko, old = {}, bd["reset"].get("keep_outs") or {}
    used = {}
    for p, v in r["parent_pins"].items():
        used.setdefault(T(P, v[0]), set()).add(v[1])
    for t in sorted(set(used) | {t for t in old if t in P.types and not P.types[t].get("hard")}):
        ct = ((P.types[t].get("clock") or {}).get("landing_contract") or {}).get("collector_tree") or {}
        same = t in B.types and B.types[t]["outline_um"] == P.types[t]["outline_um"]
        oxy = [RT.face_sites(B, t)[j]["xy"] for j in old.get(t, [])] if t in B.types else []
        ko[t], gone = keep_outs(oxy, RT.face_sites(P, t), used.get(t, ()), built.get(t), ct.get("outs") if same else None, same)
        if gone:
            print("  output dropped:", t, gone, "" if same else "(new outline)")
        if not ko[t]:
            del ko[t]
    r["keep_outs"] = ko
    P = schema.Plan(copy.deepcopy(d), a.plan)
    S2 = RT.wf_solve(P)
    if {p: v and list(v[:2]) for p, v in S2["parent"].items()} != {p: v and list(v[:2]) for p, v in S["parent"].items()} or S2["choice"] != S["choice"]:
        sys.exit("REFUSE: the solve with the written pins is another one")
    decl, rows = RT.plan_die_relays(P)
    print("relays over hard cores:", [(x["part"], x["relays"]) for x in rows if x["over_hard"]])
    bad = [(t, tuple(PINS[t]["pins"]["arst_n"]), S["choice"][t]) for t in S["choice"] if built.get(t) and "arst_n" in PINS[t]["pins"]
           and dist(PINS[t]["pins"]["arst_n"], S["choice"][t]) > 2 * TOL]
    print("built blocks whose reset input is not the plan's:", bad)
    print("die relays: parts", len(decl), "relays", sum(len(v["sites_um"]) for v in decl.values()), "longest segment", max((x["max_segment_um"] for x in rows), default=0))
    e["set"] = dict(root_part=root, parent_pins=r["parent_pins"], die_relays=decl, keep_outs=ko)
    with open(a.edits, "w") as f:
        json.dump(e, f, indent=1)
    print("EDITS written")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="m", required=True)
    f = s.add_parser("find")
    [f.add_argument(x) for x in ("plan", "base", "edits")]
    f.add_argument("--tools", required=True)
    f.add_argument("--pins", required=True)
    f.add_argument("--root")
    g = s.add_parser("apply")
    [g.add_argument(x) for x in ("plan", "out", "edits")]
    a = ap.parse_args()
    find(a) if a.m == "find" else apply(a.plan, a.out, a.edits)
