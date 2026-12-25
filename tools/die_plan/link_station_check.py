#!/usr/bin/env python3
"""link_station_check.py PLAN [--root TREE] [--reach 405] [--types RE] [--conns F ...] [--allow F] [--write-allow F] [--json OUT]

Independent check, run after G0: does every link longer than the one-cycle reach have the register stations it needs?  It trusts no
row report: links come from the plan, the connectivity sidecar(s) core_conns.json and the hard cores' pin files / LEFs; stations from
the plan (internal_stations, ft_slots, relay_depth, clock.core_link_pipe).  (A die-plan row once ran without finding its sidecars,
moved cores, added no link station, and static G0 passed.)

Per link class:  core-core, core-bus, core-leaf, core-face : need = ceil(Manhattan(pin-group centroid, partner) / reach) - 1
                 chain-hop (every hop of every declared station chain) and ft-hop (feed-through slot hops, face ends)
core_conns.json is not a netlist: with LEF pin directions, a pair of two inputs or two outputs and an input naming several driver
cores are dropped as non-wires; remaining core pairs can still be non-wires (KV 12-08: of 120 sampled "missing" core-core links a
netlist trace found none real), so confirm a core-core finding in the type's netlist before adding a station.
NOT COVERED (listed, never counted as passing): non-wire core pairs, reset ports, glue / leaf logic without a placed object, hard-core types without a
connectivity entry, conns ports without pins, buses without a port window, die lanes between non-adjacent partitions, reset / relay
trees, landing macros and soft wrapper logic.
Connectivity is read from --conns, else <plan dir>, <root>/physical/die_plan/<die>/plan_of_record, <root>/physical/die_plan/<die>
(first file that lists a type wins).  Exit 0 pass, 1 missing stations beyond the allow file, 2 refused (no connectivity file, or a
referenced pin file / LEF is missing).  The allow file {"missing": {"type|class": n}, "covered": [types]} is written by --write-allow
from a baseline plan; a type covered there must still be covered."""
import argparse
import collections
import gzip
import json
import math
import re
import sys
from pathlib import Path

TOL = 0.5


class Refused(Exception):
    pass


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def need(length, reach):
    return max(0, math.ceil((length - TOL) / reach) - 1)


def read_json(p):
    if str(p).endswith(".gz"):
        with gzip.open(p, "rt") as f:
            return json.load(f)
    return json.loads(Path(p).read_text())


def find_root(plan_path):
    for d in Path(plan_path).resolve().parents:
        if (d / "physical" / "die_plan").is_dir():
            return d
    return None


def search_dirs(plan_path, root, die):
    d = [Path(plan_path).resolve().parent]
    if root:
        base = Path(root) / "physical" / "die_plan" / die
        d += [base / "plan_of_record", base, Path(root)]
    return d


def load_conns(plan_path, root, die, explicit=()):
    files = [Path(f) for f in explicit]
    if explicit:
        missing = [str(f) for f in files if not f.is_file()]
        if missing:
            raise Refused("connectivity file not found: " + ", ".join(missing))
    else:
        seen = set()
        for d in search_dirs(plan_path, root, die)[:3]:
            for n in ("core_conns.json", "core_conns.json.gz"):
                f = d / n
                if f.is_file() and f.resolve() not in seen:
                    seen.add(f.resolve())
                    files.append(f)
                    break
        if not files:
            raise Refused("connectivity file not found: no core_conns.json in %s" % [str(d) for d in search_dirs(plan_path, root, die)[:3]])
    out, src = {}, {}
    for f in files:
        d = read_json(f)
        if isinstance(d, dict) and isinstance(d.get("core_conns"), dict):
            d = d["core_conns"]
        for t, v in d.items():
            # an entry that names no destination at all is no connectivity: a later file may carry the real one
            if t not in out and isinstance(v, dict) and any(dl for ports in v.values() for dl in (ports or {}).values()):
                out[t], src[t] = v, str(f)
    return out, [str(f) for f in files]


def conns_of(conns, tn):
    for k in (tn, re.sub(r"__cl[0-9a-f]{8}.*$", "", tn), re.sub(r"__.*$", "", tn)):
        if conns.get(k):
            return conns[k]
    return None


def lef_pins(path):
    txt = Path(path).read_text()
    m = re.search(r"\bORIGIN\s+(-?[\d.]+)\s+(-?[\d.]+)", txt)
    ox, oy = (float(m[1]), float(m[2])) if m else (0.0, 0.0)
    out = []
    for m in re.finditer(r"^\s*PIN\s+(\S+)(.*?)^\s*END\s+\1\s*$", txt, re.S | re.M):
        r = re.search(r"\bRECT\s+(?:MASK\s+\d+\s+)?(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)", m[2])
        if r:
            out.append((m[1].replace("\\", ""), (float(r[1]) + float(r[3])) / 2 + ox, (float(r[2]) + float(r[4])) / 2 + oy))
    return out


def table_pins(d):
    pins = d.get("pins", d) if isinstance(d, dict) else d
    if isinstance(pins, dict):
        for k, v in pins.items():
            if isinstance(v, dict):
                v = v.get("xy_um") or v.get("xy") or ([v["x"], v["y"]] if "x" in v else None)
            if isinstance(v, (list, tuple)) and len(v) >= 2:
                yield k, v[0], v[1]
        return
    for q in pins:
        name = q.get("name") or "%s[%s]" % (q.get("bus"), q.get("bit", 0))
        xy = q.get("xy_um") or q.get("xy") or [q["x"], q["y"]]
        yield name, xy[0], xy[1]


def lef_dirs(path):
    """{port: "INPUT" | "OUTPUT"} of a LEF macro"""
    out = {}
    for m in re.finditer(r"^\s*PIN\s+(\S+)\s*\n\s*DIRECTION\s+(INPUT|OUTPUT)\b", Path(path).read_text(), re.M):
        out[re.sub(r"\[\d+\]$", "", m[1].replace("\\", ""))] = m[2]
    return out


class Pins:
    """pin-group centroids {port: (x, y, n)} of a hard core, macro frame"""

    def __init__(self, dirs):
        self.dirs, self.cache, self.missing, self._d = dirs, {}, set(), {}

    def directions(self, hc):
        """port directions from the core LEF; {} (unknown) when the core has none that can be found"""
        rel = hc.get("lef")
        if rel not in self._d:
            f = rel and self.find(rel)
            self._d[rel] = lef_dirs(f) if f else {}
        return self._d[rel]

    def find(self, rel):
        p = Path(rel)
        if p.is_absolute():
            return p if p.is_file() else None
        return next((d / rel for d in self.dirs if (d / rel).is_file()), None)

    def of(self, hc):
        rel = hc.get("pins_file") or hc.get("lef")
        if not rel:
            self.missing.add("%s: no pins_file and no lef declared" % hc.get("inst"))
            return {}
        if rel not in self.cache:
            f = self.find(rel)
            if not f:
                self.missing.add(rel)
                self.cache[rel] = {}
            else:
                rows = table_pins(read_json(f)) if hc.get("pins_file") else lef_pins(f)
                acc = collections.defaultdict(lambda: [0.0, 0.0, 0])
                for name, x, y in rows:
                    a = acc[re.sub(r"\[\d+\]$", "", name)]
                    a[0] += float(x)
                    a[1] += float(y)
                    a[2] += 1
                self.cache[rel] = {k: (a[0] / a[2], a[1] / a[2], a[2]) for k, a in acc.items()}
        return self.cache[rel]


def place(hc, x, y):
    w, h = hc["outline_um"]
    o = hc.get("orient", "R0")
    if o in ("MY", "R180"):
        x = w - x
    if o in ("MX", "R180"):
        y = h - y
    dx, dy = hc.get("track_offset_um", [0, 0])
    return (hc["origin_um"][0] + dx + x, hc["origin_um"][1] + dy + y)


def inv(types, part, pt):
    w, h = types[part["type"]]["outline_um"]
    x, y = pt[0] - part["origin_um"][0], pt[1] - part["origin_um"][1]
    return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[part.get("orient", "R0")]


def bus_windows(plan):
    """{type: {bus: (face, lo, hi)}} in the type frame: the type's own declaration, else the plan port windows of its first instance"""
    types = plan["partition_types"]
    parts = {p["name"]: p for p in plan.get("partitions", [])}
    first = {}
    for p in plan.get("partitions", []):
        first.setdefault(p["type"], p["name"])
    out = collections.defaultdict(dict)
    opp = {"N": "S", "S": "N", "E": "W", "W": "E"}
    for q in plan.get("ports", []):
        if "window_um" not in q or q.get("face") not in opp:
            continue
        for end in ("src", "dst"):
            name = q[end].get("part")
            p = parts.get(name)
            if not p or first.get(p["type"]) != name:
                continue
            face = q["face"] if end == "src" else opp[q["face"]]
            lo, hi = q["window_um"][:2]
            ox, oy = p["origin_um"]
            if face in "NS":
                r = sorted((inv(types, p, (lo, oy))[0], inv(types, p, (hi, oy))[0]))
            else:
                r = sorted((inv(types, p, (ox, lo))[1], inv(types, p, (ox, hi))[1]))
            o = p.get("orient", "R0")
            if o in ("MY", "R180") and face in "EW":
                face = opp[face]
            if o in ("MX", "R180") and face in "NS":
                face = opp[face]
            out[p["type"]].setdefault(q[end]["bus"], (face, r[0], r[1]))
    for tn, t in types.items():
        for b in t.get("buses") or []:
            if b.get("face") and b.get("window_um"):
                out[tn][b["name"]] = (b["face"], b["window_um"][0], b["window_um"][1])
    return out


def face_nearest(t, face, p, lo=None, hi=None):
    W, H = t["outline_um"]
    if face in "NS":
        x = min(max(p[0], lo), hi) if lo is not None else p[0]
        return (x, H if face == "N" else 0.0)
    y = min(max(p[1], lo), hi) if lo is not None else p[1]
    return (W if face == "E" else 0.0, y)


def tokens(e):
    out = []
    for v in (e.get("conn"), e.get("launch"), e.get("capture")):
        for s in str(v or "").split("|"):
            out.append(re.sub(r"^core[: ]", "", s.strip()))
    return out


def names(tok, inst, port=None):
    if tok.startswith("u_") and not inst.startswith("u_"):     # station rows name instances as the RTL does (u_<plan inst>)
        tok = tok[2:]
    if port is None:
        return tok == inst or tok.startswith(inst + ".")
    if tok == inst + "." + port:
        return True
    head, _, ports = tok.partition(".")           # "core:inst.p1,p2,p3" lists several ports of one core
    return head == inst and port in ports.split(",")


def declared_depth(plan, tn, t, hc, port):
    """registers the bind adds on this core pin group without a plan site: relay_depth rows and clock.core_link_pipe"""
    if hc is None:
        return 0
    d = 0
    for r in t.get("relay_depth") or []:
        if r.get("inst") == hc["inst"] and r.get("port") == port:
            d = max(d, int(r.get("D", 0)))
    c = (plan.get("clock") or {}).get("core_link_pipe") or {}
    on = (tn not in (c.get("except") or [])) if c.get("all") else tn in (c.get("types") or [])
    if on:
        for key in ("modules", "sources"):
            v = ((c.get(key) or {}).get(hc.get("module")) or {}).get(port)
            if isinstance(v, int):
                d = max(d, v)
            elif isinstance(v, list) and v:
                d = max(d, min(int(r.get("D", 0)) for r in v))
    return d


def chain_over(a, regs, b, reach):
    """largest hop of the chain a -> regs -> b, in the better of the two stage orders"""
    best = None
    for seq in (regs, regs[::-1]):
        pts = [a] + list(seq) + [b]
        m = max(man(p, q) for p, q in zip(pts, pts[1:]))
        best = m if best is None else min(best, m)
    return best


def check_type(plan, tn, conns, pins, windows, reach, nc):
    t = plan["partition_types"][tn]
    hcs = {h["inst"]: h for h in t.get("hard_cores") or []}
    links = []                                    # (class, name, bits, length, need, present, over_hop)
    chains = t.get("internal_stations") or []
    cc = conns_of(conns, tn)
    if hcs and not cc:
        nc["hard-core type without a connectivity entry"].append(tn)
    pg = {i: pins.of(h) for i, h in hcs.items()} if cc else {}
    centre = {i: (h["origin_um"][0] + h["outline_um"][0] / 2, h["origin_um"][1] + h["outline_um"][1] / 2) for i, h in hcs.items()}
    contents = {c["inst"]: c for c in t.get("contents") or [] if c.get("origin_um") and c.get("outline_um")}
    done = set()
    placed = {}                                  # soft-wrapper hard objects (contents / physical_parts) by every name they carry
    for c in t.get("contents") or []:
        for cc_ in [c] + list(c.get("physical_parts") or []):
            if cc_.get("origin_um") and cc_.get("outline_um"):
                mid = (cc_["origin_um"][0] + cc_["outline_um"][0] / 2, cc_["origin_um"][1] + cc_["outline_um"][1] / 2)
                for nm in (cc_.get("inst"), str(cc_.get("physical_inst", "")).replace("u_bound.u_", "").replace("u_bound.", "")):
                    if nm:
                        placed.setdefault(nm, mid)

    def box_of(i):
        h = hcs[i]
        x, y = h["origin_um"]
        return (x, y, x + h["outline_um"][0], y + h["outline_um"][1])

    def inside(q, box, slack=20.0):
        return box[0] - slack <= q[0] <= box[2] + slack and box[1] - slack <= q[1] <= box[3] + slack

    def resolve(val):
        if val in hcs:
            return val, None
        a, _, port = val.rpartition(".")
        if a in hcs:
            return a, port
        kids = [i for i in hcs if i.startswith(val + ".")]
        return (kids[0], None) if kids else (None, None)

    for inst, ports in (cc or {}).items():
        if inst not in hcs:
            if ports:
                nc["conns instance that is not a hard core of the type"].append("%s.%s" % (tn, inst))
            continue
        for port, dests in (ports or {}).items():
            if re.fullmatch(r"(.*_)?(ck|clk)(\[\d+\])?", port) or not dests:
                continue
            g = pg[inst].get(port)
            if not g:
                nc["conns port without pins"].append("%s.%s.%s" % (tn, inst, port))
                continue
            a = place(hcs[inst], g[0], g[1])
            mydir = pins.directions(hcs[inst]).get(port)
            if mydir == "INPUT":
                # one input has one driver: of the core destinations only an output can be it, and more than one such core means
                # the entry is not a wire list (KV PV: every data input names all 19 other cores)
                drivers, keep = set(), []
                for dest in dests:
                    kind, _, val = str(dest).partition(":")
                    other, mport = resolve(val) if kind == "core" else (None, None)
                    if other is None:
                        keep.append(dest)
                        continue
                    od = pins.directions(hcs[other])
                    cands = [mport] if mport else [p for p, dd in (cc.get(other) or {}).items()
                                                   if any(str(x) == "core:" + inst or str(x).startswith("core:%s." % inst) for x in dd or [])]
                    if cands and all(od.get(p) == "INPUT" for p in cands):
                        nc["core pair of two inputs (not a wire)"].append("%s.%s.%s -> %s" % (tn, inst, port, other))
                        continue
                    drivers.add(other)
                    keep.append(dest)
                if len(drivers) > 1:
                    nc["input naming several driver cores (not a wire list)"].append("%s.%s.%s: %d cores" % (tn, inst, port, len(drivers)))
                    keep = [d for d in keep if not (str(d).startswith("core:") and resolve(str(d)[5:])[0] is not None)]
                dests = keep
            for dest in dests:
                kind, _, val = str(dest).partition(":")
                mate = None
                if kind == "core":
                    other, mport = resolve(val)
                    if other is None:
                        obj = val if val in placed else val.rpartition(".")[0]
                        if obj not in placed:
                            nc["conns destination core not in the type"].append("%s.%s" % (tn, val))
                            continue
                        b, kind = placed[obj], "leaf"
                        key, cls, name = (inst, port, dest), "core-leaf", "%s.%s <-> placed %s" % (inst, port, obj)
                if kind == "core":
                    if mport is None:
                        cands = [p for p, dd in ((cc.get(other) or {}).items()) if p in pg[other]
                                 and not (mydir and pins.directions(hcs[other]).get(p) == mydir)
                                 and any(str(x) == "core:" + inst or str(x).startswith("core:%s." % inst) for x in dd or [])]
                        if cands:
                            mport = min(cands, key=lambda p: man(a, place(hcs[other], *pg[other][p][:2])))
                    if mydir and mport and pins.directions(hcs[other]).get(mport) == mydir:
                        nc["core pair of two %ss (not a wire)" % mydir.lower()].append("%s.%s.%s -> %s.%s" % (tn, inst, port, other, mport))
                        continue
                    mg = pg[other].get(mport) if mport else None
                    b = place(hcs[other], mg[0], mg[1]) if mg else centre[other]
                    key = frozenset([(inst, port), (other, mport if mg else None)])
                    cls, name, mate = "core-core", "%s.%s -> %s%s" % (inst, port, other, "." + mport if mg else ""), (other, mport if mg else None)
                elif str(dest).startswith("core:"):
                    pass                                    # a core: destination resolved to a placed object above
                elif kind == "bus":
                    w = windows.get(tn, {}).get(val)
                    if not w:
                        nc["bus without a port window"].append("%s.%s" % (tn, val))
                        continue
                    b = face_nearest(t, w[0], a, w[1], w[2])
                    key, cls, name = (inst, port, dest), "core-bus", "%s.%s <-> bus %s" % (inst, port, val)
                elif kind == "face" and val in ("N", "S", "E", "W"):
                    b = face_nearest(t, val, a)
                    key, cls, name = (inst, port, dest), "core-face", "%s.%s <-> face %s" % (inst, port, val)
                elif kind == "leaf" and val in contents:
                    c = contents[val]
                    b = (c["origin_um"][0] + c["outline_um"][0] / 2, c["origin_um"][1] + c["outline_um"][1] / 2)
                    key, cls, name = (inst, port, dest), "core-leaf", "%s.%s <-> leaf %s" % (inst, port, val)
                else:
                    nc["%s destination without a placed object" % kind].append("%s.%s.%s" % (tn, inst, port))
                    continue
                if key in done:
                    continue
                done.add(key)
                length = man(a, b)
                if re.search(r"rst", port):
                    if length > reach:
                        nc["reset link over reach (release contract not checked here)"].append("%s %s %d um" % (tn, name, length))
                    continue
                n = need(length, reach)
                if not n:
                    continue
                if cls == "core-bus":
                    cand = [e for e in chains if str(e.get("conn", "")) == dest]
                    mine = [e for e in cand if any(names(x, inst) for x in tokens(e))]
                    if mine:
                        cand = mine
                    else:
                        cand = [e for e in cand if not any(names(x, i) for x in tokens(e) for i in hcs)]
                elif cls == "core-core":
                    o, mp = mate
                    cand = [e for e in chains if any(names(x, inst, port) for x in tokens(e)) and any(names(x, o) for x in tokens(e))]
                    if mp:
                        cand += [e for e in chains if any(names(x, o, mp) for x in tokens(e)) and any(names(x, inst) for x in tokens(e))
                                 and e not in cand]
                else:
                    cand = [e for e in chains if any(names(x, inst, port) for x in tokens(e))]
                regs = max((e.get("regs_um") or [] for e in cand), key=len, default=[])
                decl = declared_depth(plan, tn, t, hcs[inst], port)
                if mate and mate[1]:
                    decl += declared_depth(plan, tn, t, hcs[mate[0]], mate[1])
                present = len(regs) + decl
                over = None
                if regs and not decl:
                    # the chain's own end points are used where they still lie on the object (another pin group of the same core is a
                    # legal end); an end the object has moved away from is replaced by the real pin point: that is a stale chain
                    e = next(x for x in cand if x.get("regs_um") is regs)
                    ends = [q for q in (e.get("from_um"), e.get("to_um")) if q]
                    ea = next((q for q in ends if inside(q, box_of(inst))), a)
                    other_box = box_of(mate[0]) if mate else None
                    eb = next((q for q in ends if other_box and q is not ea and inside(q, other_box)), b)
                    m = chain_over(ea, regs, eb, reach)
                    over = round(m) if m > reach + TOL else None
                links.append((cls, name, g[2], round(length), n, present, over))

    for k, e in enumerate(chains):
        pts = [p for p in [e.get("from_um"), *(e.get("regs_um") or []), e.get("to_um")] if p]
        miss = sum(need(man(p, q), reach) for p, q in zip(pts, pts[1:]))
        if miss:
            worst = max(man(p, q) for p, q in zip(pts, pts[1:]))
            links.append(("chain-hop", "%d %s" % (k, str(e.get("conn"))[:80]), e.get("bits") or 1, round(worst),
                          len(e.get("regs_um") or []) + miss, len(e.get("regs_um") or []), round(worst)))
    for s in t.get("ft_slots") or []:
        regs = [r[:2] for r in s.get("regs_um") or [] if isinstance(r, (list, tuple))]
        if not regs:
            if s.get("stations"):
                nc["ft slot without register sites"].append("%s.%s" % (tn, s.get("name")))
            continue
        hops = [man(p, q) for p, q in zip(regs, regs[1:])]
        for face, win, p in ((s.get("in_face"), s.get("in_window_um"), regs[0]), (s.get("out_face"), s.get("out_window_um"), regs[-1])):
            if face in ("N", "S", "E", "W"):
                hops.append(man(p, face_nearest(t, face, p, *(win[:2] if win else (None, None)))))
        miss = sum(need(h, reach) for h in hops)
        if miss:
            links.append(("ft-hop", s.get("name"), s.get("width", 1), round(max(hops)), len(regs) + miss, len(regs), round(max(hops))))
    return links


def die_notes(plan, reach, nc):
    types = plan["partition_types"]
    parts = {p["name"]: p for p in plan.get("partitions", [])}

    def box(p):
        w, h = types[p["type"]]["outline_um"]
        x, y = p["origin_um"]
        return x, y, x + w, y + h
    far = 0
    for q in plan.get("ports", []):
        a, b = parts.get(q["src"].get("part")), parts.get(q["dst"].get("part"))
        if a and b:
            A, B = box(a), box(b)
            gap = max(0, max(A[0], B[0]) - min(A[2], B[2])) + max(0, max(A[1], B[1]) - min(A[3], B[3]))
            far += gap > reach
    if far:
        nc["die lanes between partitions further apart than reach"].append("%d ports" % far)
    nc["reset / relay trees, landing macros, soft wrapper logic"].append("whole die")


def check(plan, plan_path, root=None, reach=405.0, select=None, conns_files=()):
    die = (plan.get("die") or {}).get("name") or ""
    root = root or find_root(plan_path)
    conns, sources = load_conns(plan_path, root, die, conns_files)
    pins = Pins(search_dirs(plan_path, root, die))
    windows = bus_windows(plan)
    nc = collections.defaultdict(list)
    rows, covered, detail = {}, [], {}
    for tn, t in plan["partition_types"].items():
        if select and not re.search(select, tn):
            continue
        links = check_type(plan, tn, conns, pins, windows, reach, nc)
        if t.get("hard_cores") and conns_of(conns, tn):
            covered.append(tn)
        for cls, name, bits, length, n, present, over in links:
            r = rows.setdefault("%s|%s" % (tn, cls), dict(links=0, expected=0, present=0, missing=0, short_links=0, zero_station_links=0,
                                                          stale_chains=0, missing_bit_stages=0, worst_um=0))
            miss = max(0, n - present)
            if over and not miss:
                r["stale_chains"] += 1
                miss = 1
            r["links"] += 1
            r["expected"] += n
            r["present"] += min(present, n)
            r["missing"] += miss
            r["short_links"] += miss > 0
            r["zero_station_links"] += present == 0
            r["missing_bit_stages"] += miss * int(bits or 1)
            r["worst_um"] = max(r["worst_um"], length)
            if miss:
                detail.setdefault("%s|%s" % (tn, cls), []).append(dict(link=name, um=length, bits=bits, expected=n, present=present, stale_hop_um=over))
    if pins.missing:
        raise Refused("referenced pin file / LEF missing: " + "; ".join(sorted(pins.missing)[:12]))
    die_notes(plan, reach, nc)
    return dict(reach_um=reach, plan=str(plan_path), conns=sources, covered=covered, rows=rows, detail=detail,
                not_covered={k: dict(n=len(v), first=v[:6]) for k, v in sorted(nc.items())})


def judge(rep, allow):
    bad = []
    allowed = (allow or {}).get("missing", {})
    for key, r in sorted(rep["rows"].items()):
        if r["missing"] > allowed.get(key, 0):
            why = "0 stations" if r["present"] == 0 else "present < expected"
            bad.append((key, r["missing"], allowed.get(key, 0), why))
    lost = sorted(set((allow or {}).get("covered", [])) - set(rep["covered"]))
    return bad, lost


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--root"), ap.add_argument("--reach", type=float, default=405.0), ap.add_argument("--types")
    ap.add_argument("--conns", action="append", default=[]), ap.add_argument("--allow"), ap.add_argument("--write-allow"), ap.add_argument("--json")
    a = ap.parse_args(argv)
    try:
        if not Path(a.plan).is_file():
            raise Refused("plan not found: " + a.plan)
        allow = None
        if a.allow:
            if not Path(a.allow).is_file():
                raise Refused("allow file not found: " + a.allow)
            allow = read_json(a.allow)
        rep = check(read_json(a.plan), a.plan, a.root, a.reach, a.types, a.conns)
    except Refused as e:
        print("LINKCHECK REFUSED", e)
        return 2
    if a.types and allow:
        allow = dict(allow, covered=[t for t in allow.get("covered", []) if re.search(a.types, t)])
    bad, lost = judge(rep, allow)
    if a.write_allow:
        Path(a.write_allow).write_text(json.dumps(dict(missing={k: r["missing"] for k, r in rep["rows"].items() if r["missing"]},
                                                       covered=rep["covered"]), indent=1) + "\n")
    rep["verdict"] = "FAIL" if bad or lost else "PASS"
    rep["beyond_allow"], rep["coverage_lost"] = bad, lost
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    print("%-48s %-9s %6s %8s %8s %8s %6s %6s" % ("type", "class", "links", "expected", "present", "missing", "stale", "worst"))
    for key, r in sorted(rep["rows"].items()):
        tn, cls = key.split("|")
        print("%-48s %-9s %6d %8d %8d %8d %6d %6d" % (tn, cls, r["links"], r["expected"], r["present"], r["missing"], r["stale_chains"], r["worst_um"]))
    for k, v in rep["not_covered"].items():
        print("NOT COVERED: %s: %d (%s)" % (k, v["n"], "; ".join(v["first"][:2])[:150]))
    for t in lost:
        print("COVERAGE LOST:", t)
    tot = collections.Counter()
    for r in rep["rows"].values():
        for k in ("links", "expected", "present", "missing", "stale_chains"):
            tot[k] += r[k]
    print("LINKCHECK %s types-with-connectivity %d over-reach links %d expected %d present %d missing %d stale %d beyond-allow %d coverage-lost %d" % (
        rep["verdict"], len(rep["covered"]), tot["links"], tot["expected"], tot["present"], tot["missing"], tot["stale_chains"], len(bad), len(lost)))
    return 1 if rep["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
