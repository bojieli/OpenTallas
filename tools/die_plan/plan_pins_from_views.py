#!/usr/bin/env python3
"""plan_pins_from_views.py PLAN OUT --views VIEWDIR [--types a,b] [--exclude a,b] [--tol UM] [--receipt R.json] [--multi-shape refuse|bbox]

Writes the COUNTED block's pin positions back into a NEW die-plan copy: clock.edge_clocks[].tap_um and
clock.landing_contract.pins[].xy_um whose pin centre in the counted view (VIEWDIR/<type>/*.lef or VIEWDIR/<type>.lef; exactly one
macro, SIZE = the plan outline) differs by more than --tol (0.1 um).

FRAME.  tap_um / xy_um are in the TYPE'S OWN frame (orientation R0 of the macro), exactly like the LEF pin rectangles of the view.
No instance orientation is applied when comparing or writing.  The instance orientations (MX, MY, R180, R90 ...) are used only by the
seam check, which maps a pin to die coordinates.

EFFECTIVE PLAN.  The kit never sees the raw JSON: schema.Plan runs landing_contract.separate_pins on load.  Comparison therefore
uses the plan loaded through schema.Plan (effective pins); the raw text is what gets edited; after the edit the OUT file is loaded
again and must be STABLE: every written pin lands on its view position and no other pin moves (load -> write -> load again).

SEAM CHECK (part of the tool).  An abutting pair of landing_network edge that meets in the plan (along-seam offset <= 0.8 um) and does
not meet after the writes is LOST.  The pins at both ends of a lost pair are taken out of the write set, repeating until no pair is
lost; they are listed in the receipt ("left_out") and NOT written.

PROBLEMS (listed, nothing is written, exit 1): a plan pin missing in the view; a pin with more than one shape or layer (unless
--multi-shape bbox declares the bbox centre); a view pin centre outside the type outline; a type in --types without a view; a view whose
SIZE differs from the plan outline; an unstable write.  A type without any view is only counted in the receipt ("no_view").
Exit codes: 0 written (or nothing to do), 1 problems listed and nothing written, 2 refused (usage, OUT exists, non-unique text match).
OUT is a NEW file (never the input).
"""
import argparse
import collections
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

SEAM_MEET_UM = 0.8


def fmt(v):
    s = repr(round(float(v), 6))
    return s[:-2] if s.endswith(".0") else s


def view_file(viewdir, t):
    cands = [os.path.join(viewdir, t + ".lef")]
    d = os.path.join(viewdir, t)
    if os.path.isdir(d):
        cands += sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".lef"))
    cands = [c for c in cands if os.path.exists(c)]
    return cands


def view_pins(path):
    """-> (size, {pin: [(layer, rect)]}) over every PORT rectangle of every PIN (OBS excluded); rejects a file with several macros."""
    d, cur, inobs, size, layer, macros = {}, None, False, None, None, 0
    for ln in open(path):
        s = ln.strip()
        if s.startswith("MACRO "):
            macros += 1
        elif s.startswith("SIZE"):
            a = s.split()
            size = (float(a[1]), float(a[3]))
        elif s.startswith("PIN "):
            cur, inobs = s.split(None, 1)[1].strip(), False
            d.setdefault(cur, [])
        elif s == "OBS":
            inobs, cur = True, None
        elif s.startswith("LAYER") and cur:
            layer = s.split()[1]
        elif s.startswith("RECT") and cur and not inobs:
            d[cur].append((layer, tuple(map(float, s.split()[1:5]))))
    if macros != 1:
        raise ValueError("%s: %d macros" % (path, macros))
    return size, d


def pin_centre(shapes, multi):
    """(x, y) or (None, reason)."""
    if not shapes:
        return None, "no shape"
    if len(shapes) > 1:
        if multi != "bbox":
            return None, "%d shapes on layers %s" % (len(shapes), sorted({s[0] for s in shapes}))
        if len({s[0] for s in shapes}) > 1:
            return None, "shapes on several layers %s" % sorted({s[0] for s in shapes})
        x0 = min(s[1][0] for s in shapes); y0 = min(s[1][1] for s in shapes)
        x1 = max(s[1][2] for s in shapes); y1 = max(s[1][3] for s in shapes)
        return ((x0 + x1) / 2, (y0 + y1) / 2), None
    r = shapes[0][1]
    return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), None


# ------------------------------------------------------------------------------------------------ plan (effective) and raw text
def load_effective(path):
    import schema as S
    from pathlib import Path
    p = Path(path)
    return S.Plan(S.load(p), p)


def type_span(raw, t):
    m = re.compile(r'"%s"\s*:\s*\{' % re.escape(t)).search(raw, raw.index('"partition_types"'))
    if not m:
        raise SystemExit("REFUSED: type %s not found in the plan text" % t)
    i = m.end() - 1
    d, j, ins, esc = 0, i, False, False
    while True:
        c = raw[j]
        if ins:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                ins = False
        elif c == '"':
            ins = True
        elif c == "{":
            d += 1
        elif c == "}":
            d -= 1
            if d == 0:
                return i, j + 1
        j += 1


def num(v):
    return re.escape(fmt(v)) + r"(?:\.0+)?"


def pin_items(ty):
    clk = ty.get("clock") or {}
    items = [("edge_clocks", e["port"], e["tap_um"]) for e in clk.get("edge_clocks") or []]
    return items + [("landing_contract", p["name"], p["xy_um"]) for p in (clk.get("landing_contract") or {}).get("pins") or [] if "xy_um" in p]


def dump_pins(path):
    """counted pin dump {"pins": {name: [layer, x, y]}} (centres only) -> same shape as view_pins; the SIZE is not in a dump (None)."""
    d = json.load(open(path))["pins"]
    return None, {n: [(v[0], (v[1], v[2], v[1], v[2]))] for n, v in d.items()}


def plan_changes(P, viewdir, types, exclude, tol, multi, dumps=None, viewpos=None):
    """-> (changes, problems, no_view).  P is the schema.Plan (EFFECTIVE pins)."""
    out, prob, no_view = [], [], []
    for t, ty in sorted(P.types.items()):
        if t in exclude or (types and t not in types) or "outline_um" not in ty:
            continue
        files = view_file(viewdir, t)
        if dumps and t in dumps:
            files = [dumps[t]]
        if not files:
            (prob if types else no_view).append(dict(type=t, why="no view") if types else t)
            continue
        if len(files) > 1:
            prob.append(dict(type=t, why="several view files %s" % files))
            continue
        size, pins = dump_pins(files[0]) if dumps and t in dumps else view_pins(files[0])
        W, H = ty["outline_um"]
        if size is None and dumps and t in dumps:
            size = (W, H)           # a pin dump carries no SIZE: the plan outline is taken, and the receipt says so (pin_dump_types)
        if not size or abs(size[0] - W) > 0.01 or abs(size[1] - H) > 0.01:
            prob.append(dict(type=t, why="view SIZE %s != plan outline %s" % (size, [W, H])))
            continue
        # compare with the RAW text value (what a write replaces): a pin whose raw value differs from the counted block is written
        # even when the loader's slide happens to land it on the view position, otherwise writing a neighbour re-slides it.
        clk = P.raw["partition_types"][t].get("clock") or {}
        eff = {(tb, n): xy for tb, n, xy in pin_items(ty)}
        items = pin_items(P.raw["partition_types"][t])
        for table, name, cur in items:
            key = name if name in pins else (name + "[0]" if name + "[0]" in pins else None)
            if key is None:
                prob.append(dict(type=t, table=table, name=name, why="pin missing in the view"))
                continue
            q, why = pin_centre(pins[key], multi)
            if q is None:
                prob.append(dict(type=t, table=table, name=name, why=why))
                continue
            if not (-0.01 <= q[0] <= W + 0.01 and -0.01 <= q[1] <= H + 0.01):
                prob.append(dict(type=t, table=table, name=name, why="view pin centre %s outside the outline %s" % (list(q), [W, H])))
                continue
            if viewpos is not None:
                viewpos[(t, name)] = q
            if max(abs(q[0] - cur[0]), abs(q[1] - cur[1])) > tol:
                out.append(dict(type=t, table=table, name=name, old=list(cur), effective_old=list(eff.get((table, name), cur)),
                                new=[round(q[0], 6), round(q[1], 6)]))
    return out, prob, no_view


def apply(raw, changes, raw_old=None):
    """raw text edit; OLD is the number in the TEXT (raw JSON), which differs from the effective old when the loader slid the pin."""
    by = collections.defaultdict(list)
    for c in changes:
        by[c["type"]].append(c)
    for t, cs in by.items():
        i, j = type_span(raw, t)
        seg = raw[i:j]
        for c in cs:
            n = r"\s*(-?[0-9.eE+-]+)\s*,\s*(-?[0-9.eE+-]+)\s*"
            if c["table"] == "edge_clocks":
                pat = r'("port"\s*:\s*"%s"\s*,\s*"tap_um"\s*:\s*\[)%s(\])' % (re.escape(c["name"]), n)
            else:
                pat = r'("name"\s*:\s*"%s"[^{}]*?"xy_um"\s*:\s*\[)%s(\])' % (re.escape(c["name"]), n)
            rx = re.compile(pat)
            found = rx.findall(seg)
            if len(found) != 1:
                raise SystemExit("REFUSED %s %s %s matches %d" % (t, c["table"], c["name"], len(found)))
            seg = rx.sub(lambda m: m.group(1) + fmt(c["new"][0]) + "," + fmt(c["new"][1]) + m.group(4), seg)
        raw = raw[:i] + seg + raw[j:]
    return raw


# ------------------------------------------------------------------------------------------------ seam check
def to_die(o, W, H, x, y):
    return {"R0": (x, y), "MY": (W - x, y), "MX": (x, H - y), "R180": (W - x, H - y), "R90": (H - y, x), "R270": (y, W - x),
            "MXR90": (y, x), "MYR90": (H - y, W - x)}[o]


def pin_table(P):
    """{(type, name): [x, y]} of the EFFECTIVE pins: landing_contract xy, else the edge_clocks tap."""
    d = {}
    for t, ty in P.types.items():
        clk = ty.get("clock") or {}
        for e in clk.get("edge_clocks") or []:
            d[(t, e["port"])] = tuple(e["tap_um"])
        for p in (clk.get("landing_contract") or {}).get("pins") or []:
            if "xy_um" in p:
                d[(t, p["name"])] = tuple(p["xy_um"])
    return d


class Seam:
    def __init__(self, P):
        self.P = P
        self.inst = {x["name"]: x for x in P.raw["partitions"]}
        self.edges = (P.clock.get("landing_network") or {}).get("edges", [])

    def box(self, n):
        x = self.inst[n]
        W, H = self.P.types[x["type"]]["outline_um"]
        if x["orient"] in ("R90", "R270", "MXR90", "MYR90"):
            W, H = H, W
        ox, oy = x["origin_um"]
        return (ox, oy, ox + W, oy + H)

    def abuts(self, a, b):
        A, B, tol = self.box(a), self.box(b), 0.01
        if abs(A[2] - B[0]) < tol or abs(B[2] - A[0]) < tol:
            return min(A[3], B[3]) - max(A[1], B[1]) > 0
        if abs(A[3] - B[1]) < tol or abs(B[3] - A[1]) < tol:
            return min(A[2], B[2]) - max(A[0], B[0]) > 0
        return False

    def die_xy(self, part, bus, tab):
        x = self.inst[part]
        xy = tab.get((x["type"], bus))
        if xy is None:
            return None
        W, H = self.P.types[x["type"]]["outline_um"]
        a, b = to_die(x["orient"], W, H, *xy)       # the type's own frame -> die frame through the INSTANCE orientation
        return (x["origin_um"][0] + a, x["origin_um"][1] + b)

    def offsets(self, tab):
        """{edge id: along-seam offset} of the ABUTTING edges whose pins both exist."""
        out = {}
        for e in self.edges:
            s, d = e["src"], e["dst"]
            if s["part"] not in self.inst or d["part"] not in self.inst or not self.abuts(s["part"], d["part"]):
                continue
            pa, pb = self.die_xy(s["part"], s["bus"], tab), self.die_xy(d["part"], d["bus"], tab)
            if pa is None or pb is None:
                continue
            a, b = self.box(s["part"]), self.box(d["part"])
            vert = abs(a[2] - b[0]) < 0.01 or abs(b[2] - a[0]) < 0.01
            out[e["id"]] = abs(pa[1] - pb[1]) if vert else abs(pa[0] - pb[0])
        return out

    def ends(self, e):
        return ((self.inst[e["src"]["part"]]["type"], e["src"]["bus"]), (self.inst[e["dst"]["part"]]["type"], e["dst"]["bus"]))


def seam_filter(P, changes, mode="leave-out"):
    """-> (kept changes, left_out [dict], stats).  Drops, until no abutting pair that meets before stops meeting, every change at either end."""
    sm = Seam(P)
    base = pin_table(P)
    before = sm.offsets(base)
    eid = {e["id"]: e for e in sm.edges}
    kept = {(c["type"], c["table"], c["name"]): c for c in changes}
    left = []
    for _ in range(50):
        tab = dict(base)
        for (t, table, n), c in kept.items():
            if table == "landing_contract" or (t, n) not in tab or not any(k[0] == t and k[2] == n and k[1] == "landing_contract" for k in kept):
                tab[(t, n)] = tuple(c["new"])
        after = sm.offsets(tab)
        lost = [i for i, o in before.items() if o <= SEAM_MEET_UM and after.get(i, 1e9) > SEAM_MEET_UM]
        if not lost or mode == "write-and-list":
            break
        for i in lost:
            for end in sm.ends(eid[i]):
                for k in [k for k in kept if (k[0], k[2]) == end]:
                    c = kept.pop(k)
                    c = dict(c, lost_edge=i, lost_offset_um=round(after[i], 3))
                    left.append(c)
    stats = dict(abutting_edges=len(before), meet_before=sum(1 for o in before.values() if o <= SEAM_MEET_UM),
                 meet_after=sum(1 for o in after.values() if o <= SEAM_MEET_UM), lost_after=len(lost),
                 lost_edges=[dict(edge=i, offset_before_um=round(before[i], 3), offset_after_um=round(after[i], 3)) for i in lost], mode=mode)
    return list(kept.values()), left, stats


# ------------------------------------------------------------------------------------------------ main
def stable(P0, P1, viewpos, left_out, tol=0.1):
    """load -> write -> load again.  A pin of a viewed type must sit on its COUNTED position after the loader ran (written, or equal
    before), a left-out pin is not checked, every other pin must not move."""
    t0, t1 = pin_table(P0), pin_table(P1)
    skip = {(c["type"], c["name"]) for c in left_out}
    bad = []
    for k, v in t1.items():
        if k in skip:
            continue
        if k in viewpos:
            w = viewpos[k]
            if max(abs(v[0] - w[0]), abs(v[1] - w[1])) > tol:
                bad.append(dict(type=k[0], name=k[1], why="after write + load the pin is not at the counted position (the loader moved it)",
                                got=list(v), want=list(w)))
        elif k in t0 and max(abs(v[0] - t0[k][0]), abs(v[1] - t0[k][1])) > 0.01:
            bad.append(dict(type=k[0], name=k[1], why="unwritten pin moved", was=list(t0[k]), now=list(v)))
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--views", required=True)
    ap.add_argument("--types", default="")
    ap.add_argument("--exclude", default="")
    ap.add_argument("--tol", type=float, default=0.1)
    ap.add_argument("--multi-shape", choices=("refuse", "bbox"), default="refuse")
    ap.add_argument("--pin-dump", action="append", default=[], help="TYPE=FILE counted pin dump (centres only, SIZE not verified)")
    ap.add_argument("--lost-pairs", choices=("leave-out", "write-and-list"), default="leave-out",
                    help="an abutting pair that meets in the plan and not in the counted blocks: leave both pins out (default; the "
                         "write may then be refused as unstable) or write them and list the pairs (the plan then equals the blocks)")
    ap.add_argument("--receipt")
    a = ap.parse_args(argv)
    if os.path.abspath(a.out) == os.path.abspath(a.plan) or os.path.exists(a.out):
        print("REFUSED: OUT must be a new file", file=sys.stderr)
        return 2
    raw = open(a.plan, encoding="utf-8").read()
    P0 = load_effective(a.plan)
    viewpos = {}
    ch, prob, no_view = plan_changes(P0, a.views, set(filter(None, a.types.split(","))), set(filter(None, a.exclude.split(","))), a.tol, a.multi_shape,
                                        dict(x.split("=", 1) for x in a.pin_dump), viewpos)
    kept, left, seam = seam_filter(P0, ch, a.lost_pairs)
    rec = dict(plan=a.plan, plan_sha256=hashlib.sha256(raw.encode()).hexdigest(), out=a.out, views=a.views, tol_um=a.tol, pin_dump_types=sorted(x.split('=', 1)[0] for x in a.pin_dump),
               candidates=len(ch), problems=prob, no_view=no_view, left_out=left, seam=seam)
    if not prob:
        new = apply(raw, kept)
        tmp = a.out + ".tmp.json"
        open(tmp, "w", encoding="utf-8").write(new)
        bad = stable(P0, load_effective(tmp), viewpos, left, a.tol)
        if bad:
            prob.extend(bad)
            os.unlink(tmp)
        else:
            os.replace(tmp, a.out)
            rec.update(written=len(kept), types=len({c["type"] for c in kept}), out_sha256=hashlib.sha256(new.encode()).hexdigest(), detail=kept)
    json.dump(rec, open(a.receipt or a.out + ".pins.receipt.json", "w"), indent=1)
    for p in prob[:50]:
        print("PROBLEM", json.dumps(p), file=sys.stderr)
    if prob:
        print("plan_pins_from_views: %d problems, nothing written (receipt lists them)" % len(prob), file=sys.stderr)
        return 1
    print("plan_pins_from_views: %d pins in %d types written, %d left out by the seam check; out sha256 %s" %
          (rec["written"], rec["types"], len(left), rec["out_sha256"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
