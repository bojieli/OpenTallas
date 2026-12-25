"""die_reset_solve.py : solve the die reset of a plan with a new frame in one command; site numbers always come from coordinates.

  find  PLAN BASE EDITS.json --tools DIR --pins PINS.json [--root PART]    solve, write the edits and a report on stdout
  check PLAN BASE --tools DIR --pins PINS.json                             stop if a number of PLAN points to another place or sink group than in BASE
  apply PLAN OUT EDITS.json                                                write reset.root_part, parent_pins, die_relays and keep_outs; refuses if
                                                                           anything else would change or PLAN has another geometry than the solved one
PLAN   new frame.  Its parent_pins / die_relays / keep_outs may still hold the numbers of BASE.
BASE   the plan those numbers belong to (T28).
PINS   {type: {"size": [w, h], "pins": {"arst_n": [x, y], "rst_o_0": [x, y], ...}}} read from the built views.

Site of every [parent, site], in this order:
  parent built (view of the plan's outline with reset outputs)  the real output pin: the one at the BASE coordinate, else the nearest to the child
  parent outline as in BASE                                     the BASE coordinate
  otherwise                                                     the BASE place moved with its face, and with the side that grew: the nearest
                                                                site on the same face, at most --near um away
  parent or place not in BASE                                   the site nearest to the child's reset input (not the parent's own input)
The side that grew follows from the row: the shift under which most outputs, clock pins and cores of the same name are in their old place, then
the one that leaves them nearest; no clear winner: stop, give --shift TYPE:DX,DY.  Table on stdout: type, old number, new number, distance, sinks.  A place farther than --near stops
unless the type is named with --moved-ok.  Clock outputs are never renamed here (the name is an RTL port): one that lost its pin, feeds other
blocks, or sits where another one of BASE sat stops.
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


def expect(s, wh0, wh1, sh):
    """place of a pin of the old outline wh0 on the new one: it stays on its face; along the face it moves by the shift sh"""
    (x, y), f = s["xy"], s.get("face")
    return (wh1[0] - wh0[0] + x if f == "E" else x if f == "W" else x + sh[0],
            wh1[1] - wh0[1] + y if f == "N" else y if f == "S" else y + sh[1])


def face_of(xy, wh):
    d = dict(W=xy[0], S=xy[1], E=wh[0] - xy[0], N=wh[1] - xy[1])
    f = min(d, key=d.get)
    return f if d[f] <= 40 else None


def match(old, new, wh0, wh1, sh):
    """{old number: (new number, distance)}: the nearest site on the same face to the expected place"""
    out = {}
    for j, s in old.items():
        e = expect(s, wh0, wh1, sh)
        c = [(dist(n["xy"], e), k) for k, n in enumerate(new) if n.get("face") == s.get("face")]
        if c:
            out[j] = (min(c)[1], round(min(c)[0], 3))
    return out


def marks(t):
    """{name: place} of what a row keeps when it grows: clock pins (on their face) and hard cores"""
    m = {("pin", p["name"]): p["xy_um"] for p in ((t.get("clock") or {}).get("landing_contract") or {}).get("pins", []) if p.get("kind") == "clock"}
    m.update({("core", c["inst"]): c["origin_um"] for c in t.get("hard_cores") or [] if c.get("inst") and c.get("origin_um")})
    return m


def shift_of(tn, old, new, t0, t1, given=None):
    """(dx, dy) the content moved by in the type frame; old {number: site}, new [site]"""
    a, b = t0["outline_um"], t1["outline_um"]
    if given:
        return tuple(given)
    if a == b:
        return (0.0, 0.0)
    m0, m1, res = marks(t0), marks(t1), []
    for sh in sorted({(x, y) for x in (0.0, b[0] - a[0]) for y in (0.0, b[1] - a[1])}):
        mt = match(old, new, a, b, sh)
        n = sum(1 for v in mt.values() if v[1] <= TOL)
        ds = [dist(expect(dict(xy=xy, face=face_of(xy, a) if k[0] == "pin" else None), a, b, sh), m1[k]) for k, xy in m0.items() if k in m1]
        n += sum(1 for x in ds if x <= TOL)
        off = sum(min(x, 300.0) for x in ds + [v[1] for v in mt.values()])                        # decides between equal numbers of hits
        res.append(((n, -round(off)), sh, {j: v[0] for j, v in mt.items()}))
    top = max(x[0] for x in res)
    win = [x for x in res if x[0] == top]
    if any(x[2] != win[0][2] for x in win):
        raise SystemExit(f"REFUSE: {tn}: which side grew is not clear {[(n, sh) for n, sh, _ in res]}: give --shift {tn}:DX,DY")
    return win[0][1]


def clock_outs(d, only=None):
    """{type: {name: (xy, {part: (sinks)})}} of the clock output pins and what they feed"""
    pt, ty, out = d["partition_types"], {p["name"]: p["type"] for p in d["partitions"]}, {}
    for t, v in pt.items():
        q = {p["name"]: (p["xy_um"], {}) for p in ((v.get("clock") or {}).get("landing_contract") or {}).get("pins", [])
             if p.get("kind") == "clock" and p.get("dir") == "out"}
        if q:
            out[t] = q
    for e in ((d.get("clock") or {}).get("landing_network") or {}).get("edges", []):
        s = e["src"]
        if e.get("kind") == "clock" and s["part"] in ty:
            q = out.setdefault(ty[s["part"]], {}).setdefault(s["bus"], (None, {}))
            q[1][s["part"]] = tuple(sorted(q[1].get(s["part"], ()) + (e["dst"]["part"],)))
    return out


def clock_check(tn, o, n, wh0, wh1, sh, parts):
    """-> (rows, [stop reason]).  o, n: clock outputs of the type in BASE and PLAN; parts: blocks of the type in both plans"""
    rows, bad = [], []
    where = {k: expect(dict(xy=v[0], face=face_of(v[0], wh0)), wh0, wh1, sh) for k, v in o.items() if v[0]}
    for k in sorted(set(o) | set(n)):
        fed = {p: ((o.get(k) or (0, {}))[1].get(p), (n.get(k) or (0, {}))[1].get(p)) for p in parts}
        if any(a != b for a, b in fed.values()):
            bad.append(f"{tn} {k}: feeds {[(p, a, b) for p, (a, b) in fed.items() if a != b][:2]} (block, BASE, PLAN)")
        if k in n and n[k][0] is None:
            bad.append(f"{tn} {k}: PLAN names this clock output, the row has no such pin")
        if k not in where or k not in n or n[k][0] is None:
            continue
        d = dist(where[k], n[k][0])
        sits = [q for q, xy in where.items() if q != k and dist(xy, n[k][0]) <= TOL]
        if d > TOL and sits:
            bad.append(f"{tn} {k}: sits where {sits[0]} was")
        rows.append((tn, k, k, round(d, 3), ",".join(sorted({x for b in fed.values() for x in b[1] or ()}))))
    return rows, bad


def verify(d, bd, sites, near, moved_ok=(), shifts=None, built=None):
    """Compares numbers PLAN names with BASE, by place and sinks.  sites(plan index, type) -> [site].  -> (table, [stop reason])"""
    rows, bad, ty, tb = [], [], *({p["name"]: p["type"] for p in x["partitions"]} for x in (d, bd))
    pp, bp = d["reset"].get("parent_pins") or {}, bd["reset"].get("parent_pins") or {}
    pair = {}
    for c, (q, j) in bp.items():
        if q in ty and q in tb and c in ty:
            pair.setdefault((tb[q], ty[q]), {}).setdefault(j, []).append((c, q))
    co, cn = clock_outs(bd), clock_outs(d)
    for a, b in {(tb[p], ty[p]) for p in ty if p in tb}:
        pair.setdefault((a, b), {})
    for (a, b), use in sorted(pair.items()):
        t0, t1 = bd["partition_types"][a], d["partition_types"][b]
        if t0.get("hard") or t1.get("hard"):
            continue
        s0, s1, w0, w1 = sites(0, a), sites(1, b), t0["outline_um"], t1["outline_um"]
        old = {j: s0[j] for j in set(use) | set((bd["reset"].get("keep_outs") or {}).get(a, []))}
        sh = shift_of(b, old, s1, t0, t1, (shifts or {}).get(b))
        mt, seen = match(old, s1, w0, w1, sh), {}
        for j in sorted(old):
            e, kids = expect(old[j], w0, w1, sh), sorted(c for c, _ in use.get(j, []))
            now = sorted({pp[c][1] for c, q in use.get(j, []) if c in pp and pp[c][0] == q})
            if not kids:
                continue
            for k in now:
                g, real = dist(s1[k]["xy"], e), [at(s1, xy) for xy in (built or {}).get(b) or ()]
                rows.append((b, j, k, round(g, 3), ",".join(kids)))
                if real and k in real and j in mt and mt[j][0] not in real:
                    continue                                           # the built block has no pin at the old place: its real one counts
                if (g > near and b not in moved_ok) or (j in mt and k != mt[j][0]):
                    bad.append(f"{b}: output {j} -> {k} is {g:.1f} um from its place {tuple(round(v, 3) for v in e)}"
                               + (f"; {mt[j][0]} is there ({mt[j][1]} um)" if j in mt and k != mt[j][0] else ""))
                if seen.setdefault(k, j) != j:
                    bad.append(f"{b}: outputs {seen[k]} and {j} both became {k}")
            if len(now) > 1:
                bad.append(f"{b}: output {j} is split over {now}")
        ko = (d["reset"].get("keep_outs") or {}).get(b, [])
        k0, new = set((bd["reset"].get("keep_outs") or {}).get(a, [])), {}
        for j, u in use.items():
            for c, q in u:
                if c in pp and pp[c][0] == q:
                    new.setdefault(pp[c][1], set()).add(j)
        miss = sorted(k for k, js in new.items() if k not in ko and js & k0)
        if miss:
            bad.append(f"{b}: outputs in use without a keep_outs entry {miss}")                  # BASE had one: it still holds an old number
        only = sorted(set(new) - set(ko) - set(miss))
        if only:
            print("NOTE", b, "outputs in use that keep_outs names in neither plan", only)
        r, x = clock_check(b, co.get(a, {}), cn.get(b, {}), w0, w1, sh, [p for p in ty if ty[p] == b and tb.get(p) == a])
        rows, bad = rows + r, bad + x
    gone = sorted(c for c, v in bp.items() if c in pp and pp[c][0] != v[0])
    if gone:
        print("blocks with another reset parent than in BASE:", [(c, bp[c], pp[c]) for c in gone])
    return rows, bad


def report(rows, bad, changed_only=True):
    print("type\told\tnew\tdistance_um\tsinks")
    for r in rows:
        if not changed_only or r[1] != r[2] or r[3] > 0.01:
            print(*r, sep="\t")
    print("outputs compared", len(rows), "with another number", sum(1 for r in rows if r[1] != r[2]), "moved over 1 um", sum(1 for r in rows if r[3] > TOL))
    for b in bad:
        print("STOP", b)


def pick(sites, built, base_xy, moved, child, own_in):
    """-> (site number, why).  moved: number the BASE output has on this outline, None if BASE has none; child(xy) -> distance of a site to
    the child's input; own_in: the parent's own reset input"""
    ok = [j for j, s in enumerate(sites) if own_in is None or dist(s["xy"], own_in) > TOL]
    if built:
        jj = [at(sites, xy) for xy in built]
        if None in jj:
            raise SystemExit(f"built output {built[jj.index(None)]} has no site: name it in partition_types[T].reset.face_sites_um")
        if base_xy is not None and at(sites, base_xy) in jj:
            return at(sites, base_xy), "built pin"
        return min(jj, key=lambda j: child(sites[j]["xy"])), "built pin, BASE named a place without a pin"
    if moved is not None:
        if moved not in ok:
            raise SystemExit(f"REFUSE: the site of output {base_xy} is the block's own reset input now")
        return moved, "BASE place"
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

    choose, moved, shifts, sb_used = {}, {}, parse_shift(a.shift), {}
    for p, v in sb["parent"].items():
        if p in way:
            sb_used.setdefault((T(B, v[0]), T(P, v[0])), set()).add(v[1])
    for (t0, t1), jj in sb_used.items():
        s0, w0, w1 = RT.face_sites(B, t0), B.types[t0]["outline_um"], P.types[t1]["outline_um"]
        old = {j: s0[j] for j in jj | set((bd["reset"].get("keep_outs") or {}).get(t0, []))}
        sh = shift_of(t1, old, RT.face_sites(P, t1), B.types[t0], P.types[t1], shifts.get(t1))
        moved[t0, t1] = match(old, RT.face_sites(P, t1), w0, w1, sh)
        if w0 != w1:
            print("grown:", t1, w0, "->", w1, "content moved by", sh)

    def pins(S):
        for p, q in way.items():
            t = T(P, q)
            own = S["choice"].get(t) if S else None
            to = inp(S, p) if S else tuple((x + y) / 2 for x, y in zip(P.rect(p)[:2], P.rect(p)[2:]))
            choose[p] = pick(RT.face_sites(P, t), built.get(t), out_xy.get(p), moved[T(B, q), t].get(sb["parent"][p][1], (None,))[0], lambda xy, q=q, to=to: dist(P.to_die(q, xy), to), own)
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
        if not same and (t, t) in moved:                             # grown: the old outputs in their new place
            oxy, same = [RT.face_sites(P, t)[v[0]]["xy"] for j, v in moved[t, t].items() if j in old.get(t, [])], True
            ct = {}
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
    bd["reset"]["parent_pins"] = {p: list(v[:2]) for p, v in sb["parent"].items() if v}
    fin = json.load(open(a.plan))
    rows, stop = verify(write(fin, e), bd, lambda i, t: RT.face_sites((B, P)[i], t), a.near, a.moved_ok, shifts, built)
    report(rows, stop)
    if stop:
        sys.exit("REFUSE: EDITS not written")
    with open(a.edits, "w") as f:
        json.dump(e, f, indent=1)
    print("EDITS written")


def parse_shift(v):
    return {x.rsplit(":", 1)[0]: tuple(float(y) for y in x.rsplit(":", 1)[1].split(",")) for x in v}


def check(a):
    sys.path.insert(0, a.tools)
    import reset_tree as RT
    import schema
    d, bd, PINS = json.load(open(a.plan)), json.load(open(a.base)), json.load(open(a.pins))
    Q = [schema.Plan(schema.load(f), f) for f in (a.base, a.plan)]
    built = {t: built_outs(PINS, t, v["outline_um"]) for t, v in Q[1].types.items() if not v.get("hard")}
    rows, stop = verify(d, bd, lambda i, t: RT.face_sites(Q[i], t), a.near, a.moved_ok, parse_shift(a.shift), built)
    report(rows, stop)
    print("CHECK", "STOP" if stop else "PASS", len(stop))
    sys.exit(1 if stop else 0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="m", required=True)
    f = s.add_parser("find")
    [f.add_argument(x) for x in ("plan", "base", "edits")]
    f.add_argument("--root")
    c = s.add_parser("check")
    [c.add_argument(x) for x in ("plan", "base")]
    for x in (f, c):
        x.add_argument("--tools", required=True)
        x.add_argument("--pins", required=True)
        x.add_argument("--near", type=float, default=25.0)
        x.add_argument("--moved-ok", nargs="*", default=[], metavar="TYPE")
        x.add_argument("--shift", nargs="*", default=[], metavar="TYPE:DX,DY")
    g = s.add_parser("apply")
    [g.add_argument(x) for x in ("plan", "out", "edits")]
    a = ap.parse_args()
    dict(find=find, check=check, apply=lambda a: apply(a.plan, a.out, a.edits))[a.m](a)
