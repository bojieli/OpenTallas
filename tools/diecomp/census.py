"""Field census of a die_plan.json: every leaf field is classed
    derived      computable from cores + dataflow (+ policy) with an existing / diecomp function; "chk" = recomputed here and equal
    view         readable from a hashed view (LEF / lib / netlist); "chk" = compared with a view file that is on this host
    hand_intent  a legitimate declaration of the one hand file (policy, names, logical parameters)
    hand_state   hidden information: physical / tool-produced state that neither cores + dataflow nor a view gives today
A leaf = a path down to the first value that is neither a dict nor a list of dicts (a list of numbers is ONE field).

    python3 census.py PLAN.json --tools <tools/die_plan matching the plan> [--views DIR[,DIR]] [--root REPO] --out census.json
"""
import argparse
import collections
import contextlib
import importlib
import io
import json
import math
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLASSES = ("derived", "view", "hand_intent", "hand_state")
SEAL = 8.64


def flatten(o, path=()):
    if isinstance(o, dict) and o:
        for k, v in o.items():
            yield from flatten(v, path + (k,))
    elif isinstance(o, list) and o and all(isinstance(x, dict) for x in o):
        for i, x in enumerate(o):
            key = next((x[k] for k in ("id", "name", "inst", "conn", "port") if isinstance(x.get(k), str)), i)
            yield from flatten(x, path + ((i, key),))
    else:
        yield path, o


def lef_read(path):
    """-> (size, {pin: [(layer, x, y)]})"""
    size, pins, pin, layer = None, {}, None, None
    for line in Path(path).read_text().splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == "SIZE":
            size = (float(t[1]), float(t[3]))
        elif t[0] == "PIN":
            pin = t[1]
            pins[pin] = []
        elif t[0] == "LAYER" and pin:
            layer = t[1]
        elif t[0] == "RECT" and pin:
            v = [float(x) for x in t[-5:-1]] if t[-1] == ";" else [float(x) for x in t[-4:]]
            pins[pin].append((layer, (v[0] + v[2]) / 2, (v[1] + v[3]) / 2))
        elif t[0] == "END" and pin and len(t) > 1 and t[1] == pin:
            pin = None
        elif t[0] == "OBS":
            pin = None
    return size, pins


def find_views(dirs, module):
    out = []
    for d in dirs:
        out += sorted(Path(d).glob(f"**/{module}.lef"))
    return out


def points(v):
    """every [x, y] pair (or rect centre) inside a field value"""
    if isinstance(v, list):
        if len(v) == 2 and all(isinstance(x, (int, float)) for x in v):
            yield (v[0], v[1])
        elif len(v) == 4 and all(isinstance(x, (int, float)) for x in v):
            yield ((v[0] + v[2]) / 2, (v[1] + v[3]) / 2)
        else:
            for x in v:
                yield from points(x)
    elif isinstance(v, dict):
        for x in v.values():
            yield from points(x)


class Census:
    def __init__(self, raw, S, tools, views, root):
        self.raw, self.S, self.tools, self.root = raw, S, Path(tools), Path(root)
        self.model = S.Plan(raw)
        self.types = raw["partition_types"]
        self.views = {}
        self.view_match = {}
        self.checks = {}
        import gen_phys
        for tn, t in self.types.items():
            cands = []
            for f in find_views(views, t["module"]):
                size, pins = lef_read(f)
                if not size or max(abs(size[0] - t["outline_um"][0]), abs(size[1] - t["outline_um"][1])) > 0.01:
                    cands.append((0.0, 0, str(f), size, pins))
                    continue
                try:
                    table = gen_phys.type_pins(self.model, tn)
                except Exception as exc:                         # noqa: BLE001  (a measurement: report, go on)
                    self.checks.setdefault("type_pins_failed", {})[tn] = str(exc)[:200]
                    table = []
                hit = n = 0
                for row in table:
                    bus, bit, _, x, y = row[:5]
                    got = pins.get(f"{bus}[{bit}]")
                    if got is None:
                        continue
                    n += 1
                    hit += any(abs(px - x) < 0.06 and abs(py - y) < 0.6 or abs(px - x) < 0.6 and abs(py - y) < 0.06
                               for _, px, py in got)
                cands.append((hit / n if n else 0.0, n, str(f), size, pins))
            if cands:
                best = max(cands, key=lambda c: (c[0], c[1]))
                size_ok = max(abs(best[3][0] - t["outline_um"][0]), abs(best[3][1] - t["outline_um"][1])) <= 0.01
                self.view_match[tn] = dict(lef=best[2], outline_equal=size_ok, signal_pins_compared=best[1],
                                           signal_pin_match=round(best[0], 4))
                if size_ok:
                    self.views[tn] = best[4]
        self.run_checks()

    # ------------------------------------------------------------------------------------------ recomputations
    def run_checks(self):
        S, P, raw = self.S, self.model, self.raw
        c = self.checks
        c["latency"] = {}
        for lid in P.lanes:
            c["latency"][lid] = P.lane_latency(lid)
        rects = [P.rect(n) for n in P.parts]
        c["outline"] = [round(max(r[2] for r in rects) + SEAL, 4), round(max(r[3] for r in rects) + SEAL, 4)]
        # pin windows: one hand anchor per connected component of (type, bus) geometry, the rest follows by abutment
        parent = {}

        def find(x):
            while parent.setdefault(x, x) != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for pr in raw["ports"]:
            ends = []
            for side in ("src", "dst"):
                e = pr[side]
                if e["part"] != S.DIE_PART:
                    ends.append((P.parts[e["part"]]["type"], e["bus"]))
            for e in ends:
                find(e)
            if len(ends) == 2:
                parent[find(ends[0])] = find(ends[1])
        for tn, t in self.types.items():
            for s in t.get("ft_slots", []):
                if s["out_face"] == S.OPP[s["in_face"]]:
                    parent[find((tn, s["name"] + "_o"))] = find((tn, s["name"] + "_i"))
        comps = collections.defaultdict(list)
        for k in list(parent):
            comps[find(k)].append(k)
        self.anchor_of, anchors = {}, []
        for members in comps.values():
            fixed = [m for m in members if m[0] in self.views]
            a = sorted(fixed or members)[0]
            if not fixed:
                anchors.append(a)
            for m in members:
                self.anchor_of[m] = (a, bool(fixed))
        c["window_components"] = dict(total=len(comps), anchored_by_view=len(comps) - len(anchors),
                                      hand_anchors=len(anchors))
        self.hand_anchor = set(anchors)
        # ft station counts: distance formula of gen_plan.py, raised by ft_reach where a bit route needs it
        import gen_phys
        c["stations"] = {}
        for tn, t in self.types.items():
            if not t.get("ft_slots"):
                continue
            try:
                pins = {(r[0], r[1]): (r[3], r[4]) for r in gen_phys.type_pins(P, tn)}
            except Exception:                                    # noqa: BLE001
                pins = {}
            for s in t["ft_slots"]:
                lens = [abs(pins[(s["name"] + "_i", b)][0] - pins[(s["name"] + "_o", b)][0])
                        + abs(pins[(s["name"] + "_i", b)][1] - pins[(s["name"] + "_o", b)][1])
                        for b in range(s["width"] + 1)
                        if (s["name"] + "_i", b) in pins and (s["name"] + "_o", b) in pins]
                if not lens:
                    continue
                w, h = t["outline_um"]
                cen = []
                for suffix, fk, wk in (("_i", "in_face", "in_window_um"), ("_o", "out_face", "out_window_um")):
                    win = s.get(wk)
                    if win is None:
                        xs = [pins[(s["name"] + suffix, b)] for b in range(s["width"] + 1)
                              if (s["name"] + suffix, b) in pins]
                        axis = 1 if s[fk] in "EW" else 0
                        win = [min(p[axis] for p in xs), max(p[axis] for p in xs)]
                    m = (win[0] + win[1]) / 2
                    cen.append({"W": (0, m), "E": (w, m), "S": (m, 0), "N": (m, h)}[s[fk]])
                d = abs(cen[1][0] - cen[0][0]) + abs(cen[1][1] - cen[0][1])
                base = max(1, math.ceil(d / (405.0 * 0.9 - 20)) - 1)
                c["stations"][(tn, s["name"])] = max(base, math.ceil(max(lens) / (405.0 * 0.9)))
        # id straps: the row map is a pure function of the tile chain + vocabulary constants
        c["straps"] = {}
        try:
            sys.path.insert(0, str(self.tools.parent / "s81_head"))
            rm = importlib.import_module("head_row_map")
            with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
                json.dump(raw, f)
                f.flush()
                res = rm.build(Path(f.name))
            for s in res["ranks"][0]["slots"]:
                c["straps"][s["part"]] = dict(strap_row0=s["mask_params"]["ROW0"], strap_ten=s["mask_params"]["TEN"])
        except Exception as exc:                                 # noqa: BLE001
            c["straps_error"] = f"{type(exc).__name__}: {exc}"[:300]
        # die io: die_io.plan on the plan's own contents
        c["io"] = {}
        try:
            import die_io
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                for w in die_io.plan(P, phy_zone_guard=63.64):
                    c["io"][w["name"]] = w
        except Exception as exc:                                 # noqa: BLE001
            c["io_error"] = f"{type(exc).__name__}: {exc}"[:300]

    # ------------------------------------------------------------------------------------------ classification
    def view_points(self, tn, value):
        pins = self.views.get(tn)
        pts = list(points(value))
        if not pins or not pts:
            return False
        grid = collections.defaultdict(list)
        for lst in pins.values():
            for _, x, y in lst:
                grid[(int(x // 1), int(y // 1))].append((x, y))

        def near(x, y):
            return any(abs(px - x) < 0.3 and abs(py - y) < 0.3
                       for dx in (-1, 0, 1) for dy in (-1, 0, 1) for px, py in grid.get((int(x // 1) + dx, int(y // 1) + dy), []))
        return all(near(*p) for p in pts)

    def window_class(self, tn, bus, key, value, face):
        a, by_view = self.anchor_of.get((tn, bus), ((tn, bus), tn in self.views))
        if tn in self.views:
            return "view", "pin window = view pins"
        if key == "face":
            return "derived", "face follows from adjacency"
        if key == "layers" and value == (["M4", "M6"] if face in ("E", "W") else ["M5", "M7"]):
            return "derived", "default layer pair of the face"
        if key == "order" and value == "lsb_low":
            return "derived", "default order"
        if by_view:
            return "derived", "propagated by abutment from a view-pinned type"
        if (tn, bus) == a:
            return "hand_state", "pin-window anchor"
        return "derived", "propagated by abutment from an anchor"

    def classify(self, path, value):
        names = [p[1] if isinstance(p, tuple) else p for p in path]
        top = names[0]
        if top == "schema":
            return "derived", "constant"
        if top in ("note", "census"):
            return "hand_intent", "free text"
        if top == "die":
            return self.cls_die(names, path, value)
        if top == "partition_types":
            return self.cls_type(names, path, value)
        if top == "partitions":
            part = self.raw["partitions"][path[1][0]]
            k = names[2]
            if k in ("name", "type"):
                return "derived", "instance list of the die file"
            if k == "origin_um":
                return "hand_state", "absolute placement"
            if k == "orient":
                return "derived", "face matching / slot grouping (unverified)"
            if k == "id_straps":
                got = self.checks.get("straps", {}).get(part["name"], {})
                return ("derived", "chk head_row_map(dataflow)") if got.get(names[3]) == value else \
                    ("hand_state", f"per-instance strap {names[3]}")
            return "hand_state", f"partition key {k}"
        if top == "ports":
            pr = self.raw["ports"][path[1][0]]
            k = names[2]
            if k in ("id", "src", "dst", "width", "kind"):
                return "derived", "dataflow + route"
            if k in ("face", "window_um", "layers", "order"):
                side = "src" if pr["src"]["part"] != self.S.DIE_PART else "dst"
                tn = self.model.parts[pr[side]["part"]]["type"]
                return self.window_class(tn, pr[side]["bus"], k, value, pr.get("face"))
            return "hand_state", f"port key {k}"
        if top == "lanes":
            k = names[2]
            if k in ("id", "ports"):
                return "derived", "dataflow + route"
            if k == "param":
                return "hand_intent", "consumer name"
            return "hand_state", f"lane key {k}"
        if top == "latency":
            lid = names[2]
            got = self.checks["latency"].get(lid, {})
            if names[3] == "param":
                return "hand_intent", "consumer name"
            return ("derived", "chk Plan.lane_latency") if got.get(names[3]) == value else \
                ("hand_state", "latency not reproduced")
        if top == "clock":
            if names[1] in ("source", "neighbour_skew_ps", "insertion_ps", "common_latency_ps", "insertion_tol_ps",
                            "face_xing"):
                return "hand_intent", "clock policy"
            if names[1] == "spine" and names[2] in ("layers", "topology", "root_um"):
                return "derived", "default spine (layers / htree / die centre)"
            return "hand_state", f"clock.{names[1]}"
        if top == "reset":
            if names[1] in ("source", "sync_stages", "data_reset", "epoch_bit", "release"):
                return "hand_intent", "reset policy"
            return "hand_state", f"reset.{names[1]}"
        if top == "budgets":
            d = self.S.DEFAULT_BUDGETS.get(names[1])
            return ("derived", "schema default") if d == value else ("hand_state", f"budgets.{names[1]}")
        return "hand_state", f"section {top}"

    def cls_die(self, names, path, value):
        k = names[1]
        if k in ("name", "label", "tech", "period_ps", "reach_um", "rep_um", "grid_um"):
            return "hand_intent", "die policy"
        if k == "outline_um":
            return ("derived", "chk bbox + seal") if value == self.checks["outline"] else ("hand_state", "outline")
        if k == "layer_budget":
            if names[2] in ("partition_signal_max", "die_layers", "die_use"):
                return "hand_intent", "layer policy"
            return "hand_state", "die.layer_budget grants"
        if k == "channels":
            r = self.raw["die"]["channels"][path[2][0]]
            if r.get("reason") == "seal ring":
                return "derived", "chk seal ring"
            return "hand_state", "reserved channel"
        if k == "pg":
            if names[2] == "partition_pg_max":
                return "hand_intent", "layer policy"
            return "hand_state", f"die.pg.{names[2]}"
        if k == "io":
            w = self.raw["die"]["io"][path[2][0]]
            got = self.checks.get("io", {}).get(w["name"])
            f = names[3]
            if got and got.get(f) == value:
                return "derived", "chk die_io.plan"
            return "hand_state", f"die.io {f}"
        return "hand_state", f"die.{k}"

    def cls_type(self, names, path, value):
        tn, k = names[1], names[2]
        t = self.types[tn]
        v = tn in self.views
        if k in ("buses", "ft_slots", "hard_cores", "contents", "internal_stations") and len(names) < 5:
            return "derived", "empty list"
        if k in ("module", "outline_um", "hard"):
            return ("view", "chk LEF MACRO/SIZE") if v else ("hand_state" if k == "outline_um" else "hand_intent",
                                                            f"type.{k} without a view")
        if k == "cells":
            return ("view", "netlist cell count") if v else ("hand_state", "cell estimate")
        if k == "sources":
            return "hand_intent", "glue generator sources"
        if k in ("note", "retired_clock_pins"):
            return "hand_intent" if k == "note" else "hand_state", f"type.{k}"
        if k == "buses":
            f = names[4]
            bus = names[3]
            b = t["buses"][path[3][0]]
            if f in ("name", "dir", "width", "leaf"):
                return ("view", "netlist / LEF port") if v else ("hand_intent", "port declaration")
            if f == "kind":
                return "hand_intent", "port kind"
            if f in ("face", "window_um", "layers", "order"):
                return self.window_class(tn, bus, f, value, b.get("face"))
            return "hand_state", f"type.buses.{f}"
        if k == "ft_slots":
            f = names[4]
            s = t["ft_slots"][path[3][0]]
            if f == "width":
                return "derived", "dataflow width"
            if f == "name":
                return "hand_intent", "slot label (tools key on it)"
            if f in ("in_face", "out_face"):
                return "derived", "route adjacency"
            if f == "stations":
                want = self.checks["stations"].get((tn, s["name"]))
                return ("derived", "chk distance formula") if want == value else ("hand_state", "station count")
            m = re.match(r"^(?:(in|out)_)?(window_um|layers|order)$", f)
            if m:
                sides = [m.group(1)] if m.group(1) else ["in", "out"]
                got = [self.window_class(tn, s["name"] + ("_i" if x == "in" else "_o"), m.group(2), value,
                                         s[x + "_face"]) for x in sides]
                return min(got, key=lambda g: ("hand_state", "hand_intent", "view", "derived").index(g[0]))
            return "hand_state", f"type.ft_slots.{f}"
        if k == "hard_cores":
            f = names[4]
            if f in ("inst", "module", "outline_um", "lef", "lib", "pins_file"):
                return "view", "core record"
            return "hand_state", f"type.hard_cores.{f} (intra-type placement)"
        if k == "contents":
            f = names[4]
            if f in ("inst", "module", "bind", "params"):
                return "hand_intent", "glue generator / intra-type dataflow"
            if f in ("status", "kit", "note", "geom_pass", "cells"):
                return "hand_intent", "content metadata"
            return "hand_state", f"type.contents.{f}"
        if k == "nets":
            return "hand_intent", "intra-type dataflow"
        if k == "internal_stations":
            f = names[4]
            if f in ("conn", "bits", "note"):
                return "hand_intent", "intra-type dataflow"
            if self.view_points(tn, value):
                return "view", "chk points = LEF pins"
            return "hand_state", f"type.internal_stations.{f}"
        # clock / reset / id_straps / pads / core_pg_connect / every other type key
        if v and isinstance(value, list) and self.view_points(tn, value):
            return "view", "chk points = LEF pins"
        if k == "clock" and names[3] in ("layer", "insertion_ps", "insertion_ff_ps"):
            return ("view", "lib insertion (not compared)") if v else ("hand_intent", "clock policy")
        if k == "clock" and names[3] == "tap_um":
            snap = [round(round(x / 2 / 8.64) * 8.64, 4) for x in t["outline_um"]]
            if value == snap:
                return "derived", "chk snapped type centre"
            return "hand_state", "type.clock.tap_um"
        if k == "reset" and names[3] == "sync_stages":
            return ("derived", "chk die reset default") if value == self.raw["reset"].get("sync_stages") else \
                ("hand_state", "type.reset.sync_stages")
        sub = f".{names[3]}" if len(names) > 3 and isinstance(names[3], str) else ""
        return "hand_state", f"type.{k}{sub}"


def scalars(v):
    if isinstance(v, list):
        return sum(scalars(x) for x in v) or 1
    if isinstance(v, dict):
        return sum(scalars(x) for x in v.values()) or 1
    return 1


def run(plan_path, tools, views, root):
    sys.path[:0] = [str(tools), str(Path(tools).parent)]
    S = importlib.import_module("schema")
    raw = json.loads(Path(plan_path).read_text())
    cen = Census(raw, S, tools, views, root)
    by_section = collections.defaultdict(collections.Counter)
    by_type = collections.defaultdict(collections.Counter)
    hand_keys = collections.defaultdict(lambda: [0, 0, set()])
    type_keys = collections.defaultdict(lambda: [collections.Counter(), set()])
    total, scal = collections.Counter(), collections.Counter()
    checked = collections.Counter()
    for path, value in flatten(raw):
        cls, why = cen.classify(path, value)
        names = [p[1] if isinstance(p, tuple) else p for p in path]
        sec = names[0]
        total[cls] += 1
        scal[cls] += scalars(value)
        by_section[sec][cls] += 1
        if why.startswith("chk"):
            checked[cls] += 1
        tn = None
        if sec == "partition_types":
            tn = names[1]
            key = names[2] + (f".{names[3]}" if names[2] in ("clock", "reset") and len(names) > 3 else "")
            type_keys[key][0][cls] += 1
            type_keys[key][1].add(tn)
        elif sec == "partitions":
            tn = raw["partitions"][path[1][0]]["type"]
        if tn:
            by_type[tn][cls] += 1
        if cls == "hand_state":
            e = hand_keys[why]
            e[0] += 1
            e[1] += scalars(value)
            if tn:
                e[2].add(tn)
    return dict(plan=str(plan_path), types=len(raw["partition_types"]), partitions=len(raw["partitions"]),
                ports=len(raw["ports"]), lanes=len(raw["lanes"]), leaf_fields=dict(total), scalar_values=dict(scal),
                verified_by_recomputation_or_view=dict(checked),
                by_section={k: dict(v) for k, v in by_section.items()},
                by_type={k: dict(v) for k, v in by_type.items()},
                type_keys={k: dict(classes=dict(v[0]), types=len(v[1])) for k, v in sorted(type_keys.items())},
                hand_state={k: dict(fields=v[0], scalars=v[1], types=len(v[2]))
                            for k, v in sorted(hand_keys.items(), key=lambda kv: -kv[1][0])},
                views=cen.view_match,
                window_components=cen.checks["window_components"],
                check_errors={k: v for k, v in cen.checks.items() if k.endswith(("error", "failed"))},
                hand_anchors=sorted(f"{t}.{b}" for t, b in cen.hand_anchor))


BULK = re.compile(r"^(type\.clock\.(reserved_sites_um|landing_|reset_tree_anchor|native_domains|sink_sites_um|reach_fix_sinks)"
                  r"|clock\.(landing_network|tap_offset|tap_window))")


def summary(res):
    t = res["leaf_fields"]
    bulk = sum(v["fields"] for k, v in res["hand_state"].items() if BULK.match(k))
    n = sum(t.values()) - bulk
    keys = res["type_keys"]
    only_hand = [k for k, v in keys.items() if set(v["classes"]) <= {"hand_state"}]
    return dict(fields=sum(t.values()), tool_emitted_bulk_in_hand_state=bulk, fields_without_bulk=n,
                without_bulk={c: [t.get(c, 0) - (bulk if c == "hand_state" else 0),
                                  round(100 * (t.get(c, 0) - (bulk if c == "hand_state" else 0)) / n, 1)] for c in CLASSES},
                distinct_type_keys=len(keys), type_keys_entirely_hand_state=len(only_hand),
                pin_window_components=res["window_components"], views_compared=len(res["views"]))


def table(res):
    out = [f"plan {res['plan']}: {res['types']} types, {res['partitions']} partitions, {res['ports']} ports, "
           f"{res['lanes']} lanes"]
    t = res["leaf_fields"]
    n = sum(t.values())
    out.append("TOTAL leaf fields %d: " % n + ", ".join(f"{c} {t.get(c, 0)} ({100 * t.get(c, 0) / n:.1f}%)" for c in CLASSES))
    out.append("verified (recomputed / view compared): " + str(res["verified_by_recomputation_or_view"]))
    out.append("pin-window components: " + str(res["window_components"]))
    out.append("summary: " + json.dumps(summary(res)))
    hdr = f"{'':26}" + "".join(f"{c:>13}" for c in CLASSES)
    for title, key in (("per section", "by_section"), ("per type", "by_type")):
        out += ["", title, hdr]
        for k, v in res[key].items():
            out.append(f"{k:26}" + "".join(f"{v.get(c, 0):13d}" for c in CLASSES))
    out += ["", "type-level keys (key, types carrying it, fields per class d/v/hi/hs)"]
    for k, v in res["type_keys"].items():
        out.append(f"  {k:40} {v['types']:3d}  " + "/".join(str(v['classes'].get(c, 0)) for c in CLASSES))
    out += ["", "hand_state by cause (fields, scalar values, types)"]
    for k, v in res["hand_state"].items():
        out.append(f"  {v['fields']:6d} {v['scalars']:8d} {v['types']:3d}  {k}")
    out += ["", "views compared"]
    for k, v in res["views"].items():
        out.append(f"  {k:22} outline_equal={v['outline_equal']} signal pins {v['signal_pins_compared']} "
                   f"match {v['signal_pin_match']}  {v['lef']}")
    if res["check_errors"]:
        out.append("check errors: " + json.dumps(res["check_errors"])[:1500])
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan")
    ap.add_argument("--tools", default=str(HERE.parent / "die_plan"))
    ap.add_argument("--views", default="")
    ap.add_argument("--root", default=str(HERE.parents[1]))
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    res = run(a.plan, Path(a.tools), [d for d in a.views.split(",") if d], a.root)
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(table(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
