"""ONE-TIME migration helper: an existing die_plan.json -> two-level diecomp input (die file + type files) + a counted
seed grouped by cause, such that compile 0 reproduces the plan.  After migration the input is hand-owned and this file
is not part of the build.

    python3 tools/diecomp/extract.py PLAN.json --tools <matching tools/die_plan> --out DIR [--views DIR ...] [--root REPO]

Writes DIR/die_input.json, DIR/types/<type>.json, DIR/diecomp/seed.json[.gz], DIR/diecomp/extract_report.json.
Nothing outside DIR is written; the live die_plan.json is only read."""
import argparse
import collections
import copy
import gzip
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

GROUPS = [
    ("G01_reserved_sites", r"\.clock\.reserved_sites_um", "derive after the die clock build, replace (never accumulate)"),
    ("G02_landing_network", r"^clock\.landing_network", "count-align solve from measured die-clock arrivals (lock)"),
    ("G03_relay_sites", r"\.relay_sites", "type-compile register seating; rest stays seed"),
    ("G04_landing_contract", r"\.clock\.landing_contract", "landing compose inside the type compile"),
    ("G05_landing_local_resets", r"\.clock\.landing_local_resets", "reset leaf construction by reach"),
    ("G06_landing_stage_seats", r"\.clock\.(landing_|reset_tree_anchor|edge_clocks)", "station seating by reach"),
    ("G07_reset_count_straps", r"(reset_start_raw_exports|count_straps|reset_entry_phase|id_straps|ft_spare_outputs|"
                               r"\.reset\.|^reset\.|private_reset_start_exports)", "reset + count-align schedule solve"),
    ("G08_clock_taps", r"\.clock\.(taps|tap_|sink_|die_islands|core_taps|reach_fix|control_sinks)",
     "signed types from view clk pins; unsigned: tap assignment"),
    ("G09_tap_offset", r"^clock\.tap_offset", "LOCK: measured on the routed die clock"),
    ("G10_tap_window", r"^clock\.tap_window", "LOCK: measured kit-contract damage"),
    ("G11_placement", r"(^die\.(channels|pg|io|outline)|^partitions\.|hard_cores|\.contents\.|internal_stations|"
                      r"place_regions|\.pads|outline_um)", "relative floorplan + intra-type core placement"),
    ("G12_pin_windows", r"(window_um|\.layers|\.order|\.face$|^ports\.)", "anchors + propagation / signed view pins"),
    ("G13_other", r"", "no pass named yet"),
]
LABEL_GROUP = "G00_labels"
DIE_IO = "@die"


def names_of(path):
    return [s["v"] if isinstance(s, dict) else s for s in path]


def group_of(path):
    text = ".".join(str(x) for x in names_of(path))
    return next(g for g, rx, _ in GROUPS if re.search(rx, text))


def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return abs(a - b) < 1e-6
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return type(a) == type(b) and a == b


def structural_diff(have, want, keyed, path=(), ops=None):
    """ops that turn `have` into `want` (keyed list order is not compared)"""
    ops = [] if ops is None else ops
    if isinstance(have, dict) and isinstance(want, dict) and want:
        for k, v in want.items():
            if k not in have:
                ops.append(["set", list(path) + [k], v])
            else:
                structural_diff(have[k], v, keyed, path + (k,), ops)
        for k in have:
            if k not in want:
                ops.append(["del", list(path) + [k]])
        return ops
    if isinstance(have, list) and isinstance(want, list):
        key = keyed(want)
        if key and (not have or keyed(have) == key):
            old = {x[key]: x for x in have}
            for x in want:
                step = dict(k=key, v=x[key])
                if x[key] not in old:
                    ops.append(["set", list(path) + [step], x])
                else:
                    structural_diff(old[x[key]], x, keyed, path + (step,), ops)
            new = {x[key] for x in want}
            ops += [["del", list(path) + [dict(k=key, v=k)]] for k in old if k not in new]
            return ops
    if not same(have, want):
        ops.append(["set", list(path), want])
    return ops


def arrays(rows):
    """[(name, type)] -> instance rows; names that fill a full index box under one template become one replica array"""
    by = collections.OrderedDict()
    for n, t in rows:
        tpl, ix = [], []
        for tok in re.split(r"(\d+)", n):
            if tok.isdigit():
                tpl.append("{%d}" % len(ix))
                ix.append(int(tok))
            else:
                tpl.append(tok)
        by.setdefault(("".join(tpl), t), []).append((tuple(ix), n))
    out = []
    for (tpl, t), got in by.items():
        if len(got) > 1 and got[0][0]:
            lo = [min(g[0][k] for g in got) for k in range(len(got[0][0]))]
            shape = [max(g[0][k] for g in got) - lo[k] + 1 for k in range(len(lo))]
            box = 1
            for s in shape:
                box *= s
            row = dict(id=tpl, type=t, array=dict(shape=shape, start=lo))
            import input as I
            if box == len(got) and sorted(I.array_names(row)) == sorted(n for _, n in got):
                out.append(row)
                continue
        out += [dict(id=n, type=t) for _, n in got]
    return out


class Extract:
    def __init__(self, plan_path, views, root, sidecar=None, clock_tree=None):
        import census as C
        import compile as K
        import floorplan as FPL
        import input as I
        import views as V
        self.C, self.K, self.FPL, self.I, self.V = C, K, FPL, I, V
        self.S = K.S
        self.plan_path, self.root = Path(plan_path), Path(root)
        self.raw = json.loads(self.plan_path.read_text())
        self.P = self.S.Plan(copy.deepcopy(self.raw), self.plan_path)
        self.view_dirs = [Path(d) for d in views]
        self.report = dict(plan=str(plan_path), plan_sha256=V.sha(self.plan_path))
        self.landing_intent = self.lock = self.clock_lock = None
        if clock_tree:
            self.clock_lock = dict(schema="diecomp.lock.die_clock.v0",
                                   tree=dict(locator=str(Path(clock_tree).resolve()), sha256=V.sha(clock_tree)))
        if sidecar:
            import landing as L
            self.landing_intent, self.lock = L.migrate(self.raw, json.loads(Path(sidecar).read_text()), V.sha(sidecar))

    # ------------------------------------------------------------------------------------------ die + type files
    def view_of(self, tn):
        """the LEF on this host that holds every bus of type tn with the plan's pins, else (None, reason)"""
        t = self.raw["partition_types"][tn]
        import gen_phys
        try:
            table = gen_phys.type_pins(self.P, tn)
        except Exception as exc:                                  # noqa: BLE001
            return None, f"pin table: {type(exc).__name__}: {exc}"[:200]
        best = (None, "no LEF of this module on this host")
        score = 0.0
        for d in self.view_dirs:
            for f in sorted(d.glob(f"**/{t['module']}.lef")):
                lef = self.V.lef(f)
                if max(abs(lef["size"][i] - t["outline_um"][i]) for i in (0, 1)) > 0.01:
                    best = best if best[0] else (None, "LEF outline differs")
                    continue
                n = hit = 0
                for row in table:
                    bus, bit, _, x, y = row[:5]
                    got = lef["pins"].get(f"{bus}[{bit}]")
                    if got is None:
                        continue
                    n += 1
                    hit += any(abs(px - x) < 0.06 and abs(py - y) < 0.6 or abs(px - x) < 0.6 and abs(py - y) < 0.06
                               for _, px, py in got["rects"])
                missing = [b["name"] for b in t.get("buses", []) if not self.V.bus_facts(lef, b["name"])]
                if missing:
                    best = best if best[0] else (None, f"LEF lacks buses {missing[:4]}")
                    continue
                if n and hit / n > score:
                    score, best = hit / n, (f, f"signal pins {hit}/{n}")
        if best[0] and score < 0.999:
            return None, f"pin table match only {score:.3f}"
        return best

    def files(self):
        raw = self.raw
        types, view_report = {}, {}
        used_slots = collections.defaultdict(list)
        for tn, t in raw["partition_types"].items():
            lef, why = self.view_of(tn)
            view_report[tn] = dict(lef=str(lef) if lef else None, why=why)
            spec = dict(schema=self.I.SCHEMA, level="type", id=tn, module=t["module"])
            if lef:
                spec["views"] = dict(lef=dict(sha256=self.V.sha(lef), locator=str(lef)))
            else:
                spec.update(provisional=True, why_provisional=why, outline_um=t["outline_um"])
            ports = []
            for b in t.get("buses", []):
                p = {k: b[k] for k in ("name", "kind", "leaf") if k in b}
                if not lef:
                    p.update(dir=b["dir"], width=b["width"])
                    if "face" in b:
                        p["face"] = b["face"]
                ports.append(p)
            spec["ports"] = ports
            slots = t.get("ft_slots", [])
            if slots:
                spec["ft"] = dict(faces=sorted({s[k] for s in slots for k in ("in_face", "out_face")}),
                                  tracks=sum(s["width"] for s in slots), stations=True)
            cores = []
            for h in t.get("hard_cores", []):
                c = {k: h[k] for k in ("inst", "module", "outline_um") if k in h}
                vw = {}
                for k in ("lef", "lib"):
                    if k in h:
                        f = next((r / h[k] for r in (self.plan_path.parent, self.root) if (r / h[k]).is_file()), None)
                        vw[k] = dict(sha256=self.V.sha(f) if f else None, locator=h[k])
                if vw:
                    c["views"] = vw
                cores.append(c)
            if cores:
                spec["cores"] = cores
            glue = {}
            for k in ("sources", "nets"):
                if k in t:
                    glue[k] = t[k]
            if t.get("contents"):
                glue["contents"] = [{k: v for k, v in x.items() if k not in ("origin_um", "outline_um")}
                                    for x in t["contents"]]
            if glue:
                spec["glue"] = glue
            paths = [x["conn"].split("->") for x in t.get("internal_stations", []) if "->" in x.get("conn", "")]
            if paths:
                spec["internal_paths"] = paths
            types[tn] = spec
        flows, consumers = [], collections.OrderedDict()
        ports = {p["id"]: p for p in raw["ports"]}
        for ln in raw["lanes"]:
            a, b = ports[ln["ports"][0]], ports[ln["ports"][-1]]
            row = dict(id=ln["id"], **{"from": f"{a['src']['part']}.{a['src']['bus']}",
                                       "to": f"{b['dst']['part']}.{b['dst']['bus']}"},
                       width=a["width"], kind=a.get("kind", "data"), timing="scheduled" if ln.get("param") else "unknown")
            if DIE_IO in (a["src"]["part"], b["dst"]["part"]):
                row["io"] = dict(face=a.get("face"))
            if ln.get("param"):
                row["consumer"] = ln["param"]
                consumers[ln["param"]] = dict(id=ln["param"], kind="param")
            flows.append(row)
        parts = {p["name"]: p for p in raw["partitions"]}
        spines = sorted((n for n, p in parts.items() if re.fullmatch(r"sp\d+", n)), key=lambda n: int(n[2:]))
        if spines and "hd_tile" in raw["partition_types"]:
            consumers["head_row_map"] = dict(
                id="head_row_map", kind="rom", regen=["python3", "tools/s81_head/head_row_map.py"],
                straps=dict(module_dir="s81_head", module="head_row_map", rank=0, core="hd_tile", out="o",
                            heads=[f"{s}.{b}" for s in spines for b in ("xw_o", "xe_o")],
                            values=dict(strap_row0="ROW0", strap_ten="TEN")))
        d = raw["die"]
        die = dict(schema=self.I.SCHEMA, level="die", die={k: d[k] for k in ("name", "label", "tech") if k in d},
                   policy=dict(seal_um=round(min(min(p["origin_um"]) for p in raw["partitions"]), 4),
                               period_ps=d["period_ps"], setup_limit_ps=-42, reach_um=d["reach_um"],
                               rep_um=d.get("rep_um", 450.0), signal_max=d["layer_budget"]["partition_signal_max"],
                               grid_um=d["grid_um"], growth="free"),
                   types=[dict(id=t, file=f"types/{t}.json", sha256=self.I.digest(types[t])) for t in types],
                   instances=arrays([(p["name"], p["type"]) for p in raw["partitions"]]),
                   dataflow=flows, consumers=list(consumers.values()),
                   clock=dict(scheme="cts_regional", root=f"@die.{raw['clock']['source']['bus']}",
                              insertion_ps=raw["clock"]["insertion_ps"], skew_ps=raw["clock"]["neighbour_skew_ps"]),
                   reset=dict(root=f"@die.{raw['reset']['source']['bus']}",
                              **{k: raw["reset"][k] for k in ("sync_stages", "data_reset", "epoch_bit", "release")
                                 if k in raw["reset"]}),
                   hints=dict(seed="diecomp/seed.json.gz"))
        if self.landing_intent:
            die["clock"]["landing"] = self.landing_intent
        if self.clock_lock:
            import reserved as R
            die["clock"]["reserved_sites"] = dict(types={
                tn: R.form_of(t["clock"]["reserved_sites_um"]) for tn, t in raw["partition_types"].items()
                if t.get("clock", {}).get("reserved_sites_um")})
        self.die, self.types = die, types
        self.report["views"] = view_report
        self.report["types_view_backed"] = sum(1 for v in view_report.values() if v["lef"])
        return die, types

    # ------------------------------------------------------------------------------------------ seed
    def live_paths(self):
        raw, P, S = self.raw, self.P, self.S
        paths, geo = {}, {}
        for ln in raw["lanes"]:
            prs = [P.ports[i] for i in ln["ports"]]
            for pr in prs:
                if "face" not in pr:
                    raise SystemExit(f"{pr['id']}: geometry-less port: extract does not cover it")
            if any(S.DIE_PART in (pr["src"]["part"], pr["dst"]["part"]) for pr in prs):
                if len(prs) != 1:
                    raise SystemExit(f"{ln['id']}: multi-hop die-IO lane: extract does not cover it")
                paths[ln["id"]] = None
                continue
            nodes = [(prs[0]["src"]["part"], prs[0]["face"])]
            for a, b in zip(prs, prs[1:]):
                nodes.append((a["dst"]["part"], S.OPP[a["face"]], b["face"]))
            nodes.append((prs[-1]["dst"]["part"], S.OPP[prs[-1]["face"]]))
            paths[ln["id"]] = nodes
            for k, pr in enumerate(prs):
                g = (list(pr["window_um"]), list(pr["layers"]), pr.get("order", "lsb_low"))
                a = (pr["src"]["part"], "F", pr["src"]["bus"]) if k == 0 else (pr["src"]["part"], "S", ln["id"], "o")
                b = (pr["dst"]["part"], "F", pr["dst"]["bus"]) if k == len(prs) - 1 else (pr["dst"]["part"], "S", ln["id"], "i")
                geo[a] = (pr["face"],) + g
                geo[b] = (S.OPP[pr["face"]],) + g
        return paths, geo

    def seed(self, inp):
        K, raw, P = self.K, self.raw, self.P
        rep = self.report
        parts = {p["name"]: p for p in raw["partitions"]}
        W, H = raw["die"]["outline_um"]
        seal = inp["policy"]["seal_um"]
        rects = {n: P.rect(n) for n in parts}
        tree = self.FPL.slice_tree(rects, (seal, seal, W - seal, H - seal))
        rep["floorplan_tree"] = dict(zip(("instance_tokens", "gaps", "free_offset_instances"), self.FPL.size_of_tree(tree)))
        base = dict(floorplan=tree)
        D = K.Die(inp, base)
        D.consumers(self.root)
        D.floorplan()
        bad = [n for n in parts if max(abs(D.origin[n][i] - parts[n]["origin_um"][i]) for i in (0, 1)) > 1e-3]
        rep["floorplan_origin_mismatch"] = len(bad)
        if bad:
            raise SystemExit(f"slicing tree does not reproduce origins: {bad[:5]}")
        live_orient = {n: parts[n].get("orient", "R0") for n in parts}
        paths, geo = self.live_paths()

        def oracle(end):
            k = (end[1], "F", end[2]) if end[0] == "F" else (end[1], "S", end[2], end[3])
            g = geo.get(k)
            return None if g is None else (g[0], list(g[1]), list(g[2]), g[3])
        # pin anchors = the minimal set the propagation needs, taken from the plan
        D.orient, D.path = dict(live_orient), paths
        D.windows(oracle)
        anchors = []
        for end in D.picked:
            g = D.geo[D.key(end)]
            a = dict(face=g[0], window_um=g[1], layers=g[2], order=g[3])
            a.update(dict(core=D.inst[end[1]]["core"], port=end[2]) if end[0] == "F"
                     else dict(inst=end[1], lane=end[2], end=end[3]))
            anchors.append(a)
        D.seed = dict(base, pin_anchors=anchors)
        D.windows()
        overrides, seen = [], set()
        hops, _ = D.lane_ends()
        for _, a, b in hops:
            for end in (a, b):
                want, have = oracle(end), D.get(end)
                key = D.key(end)
                if want and key not in seen and (have is None or not K.same_geo(have, want)):
                    orient = D.orient[end[1]] if end[0] == "F" else "R0"
                    g = K.xform(orient, D.origin[end[1]], D.size[end[1]], want, False)
                    overrides.append(dict(key=list(key), face=g[0], window_um=g[1], layers=g[2], order=g[3]))
                    seen.add(key)
        ends = {D.key(e) for _, a, b in hops for e in (a, b)}
        rep["pin_windows"] = dict(distinct_ends=len(ends), anchors=len(anchors), overrides=len(overrides),
                                  propagated=len(ends) - len(anchors) - len(overrides),
                                  propagation_conflicts=len(D.conflicts))
        # orientation from face matching (instances with ports), measured then seeded where wrong
        D.seed = dict(base, pin_anchors=anchors, pin_overrides=overrides)
        D.orientations()
        with_ports = [n for n in parts if D.cores[parts[n]["type"]].get("ports")]
        orient_seed = {n: live_orient[n] for n in with_ports if D.orient[n] != live_orient[n]}
        rep["orientation"] = dict(instances_with_ports=len(with_ports), reproduced=len(with_ports) - len(orient_seed))
        # routes from the logical dataflow, measured then seeded where wrong
        D.orient = dict(live_orient)
        route_seed = {}
        why = collections.Counter()
        anchors_by = D.anchor_core()
        for row, s, d in D.flows:
            want = paths[row["id"]]
            if want is None:
                continue
            try:
                got = D.route(row, s, d, anchors_by)
                ok = [x[0] for x in got] == [x[0] for x in want]
                faces = ok and all(tuple(a) == tuple(b) for a, b in zip(got, want))
                if not faces:
                    why["same instances, other faces" if ok else "other instances"] += 1
            except K.CompileError:
                faces = False
                why["no route found"] += 1
            if not faces:
                route_seed[row["id"]] = [list(x) for x in want]
        def count(orient, pins):
            D.orient, n = dict(orient), 0
            for row, s, d in D.flows:
                if paths[row["id"]] is None:
                    n += 1
                    continue
                try:
                    n += [tuple(x) for x in D.route(row, s, d, pins)] == [tuple(x) for x in paths[row["id"]]]
                except K.CompileError:
                    pass
            return n
        D.seed = base                                              # floorplan only: no pin information at all
        D.orientations()
        computed_nopins = dict(D.orient)
        rep["routes"] = dict(lanes=len(D.flows), reproduced=len(D.flows) - len(route_seed), why_not=dict(why),
                             seeded=sorted(route_seed),
                             live_orient_without_pin_anchors=count(live_orient, {}),
                             floorplan_only_computed_orient_no_anchors=count(
                                 {n: computed_nopins[n] if n in with_ports else live_orient[n] for n in parts}, {}),
                             orient_reproduced_floorplan_only=sum(computed_nopins[n] == live_orient[n] for n in with_ports))
        # labels
        slot_names, port_ids = {}, {}
        for ln in raw["lanes"]:
            for a, b in zip(ln["ports"], ln["ports"][1:]):
                pr = P.ports[a]
                slot_names[f"{pr['dst']['part']}|{ln['id']}"] = pr["dst"]["bus"][:-2]
            if ln["ports"] != [f"{ln['id']}__{k}" for k in range(len(ln["ports"]))]:
                port_ids[ln["id"]] = ln["ports"]
        place, seats = {}, {}
        for tn, t in raw["partition_types"].items():
            for h in t.get("hard_cores", []):
                v = {k: x for k, x in h.items() if k not in ("inst", "module", "outline_um", "lef", "lib")}
                place.setdefault(tn, dict(insts={}))["insts"][h["inst"]] = v
            for c in t.get("contents", []):
                v = {k: c[k] for k in ("origin_um", "outline_um") if k in c}
                if v:
                    seats.setdefault(tn, {})[c["inst"]] = v
            for x in t.get("internal_stations", []):
                if "leaf_um" in x and "->" in x.get("conn", ""):
                    place.setdefault(tn, dict(insts={})).setdefault("leaf_um", {})[x["conn"].split("->")[0]] = x["leaf_um"]
        io_geom = {}
        for ln in raw["lanes"]:
            if paths[ln["id"]] is None:
                pr = P.ports[ln["ports"][0]]
                io_geom[ln["id"]] = dict(face=pr["face"], window_um=pr["window_um"], layers=pr["layers"],
                                         **({"order": pr["order"]} if "order" in pr else {}))
        full = dict(base, io_geom=io_geom, pin_anchors=anchors, pin_overrides=overrides, orient=dict(orient_seed), routes=route_seed,
                    slot_names=slot_names, port_ids=port_ids, core_place=place, content_place=seats, stations={})
        # ft-only instance orientation + stations by distance
        for _ in range(2):
            plan, _, report, D2 = K.compile_die(inp, full, self.root, carry=False, plan_path=self.plan_path)
            wrong = {n: live_orient[n] for n in parts if D2.orient[n] != live_orient[n]}
            if not wrong:
                break
            full["orient"].update(wrong)
        rep["orientation"]["ft_only_seeded"] = len([n for n in full["orient"] if n not in with_ports])
        rep["slot_conflicts"] = report["slot_conflicts"][:20]
        from ft_reach import resize as ft_resize
        probe = copy.deepcopy(plan)
        for tn, t in probe["partition_types"].items():
            for s in t.get("ft_slots", []):
                s["stations"] = D2.formula_stations[(tn, s["name"])]
        full["stations"] = {}
        ft_resize(probe, reach_um=D2.reach, margin=D2.k["reach_margin"])
        solved = {(tn, s["name"]): s["stations"] for tn, t in probe["partition_types"].items() for s in t.get("ft_slots", [])}
        total = hit = 0
        for tn, t in raw["partition_types"].items():
            for s in t.get("ft_slots", []):
                total += 1
                f = solved.get((tn, s["name"]))
                if f == s["stations"]:
                    hit += 1
                else:
                    full["stations"].setdefault(tn, {})[s["name"]] = s["stations"]
        rep["stations"] = dict(ft_slots=total, reproduced_by_distance=hit, seeded=total - hit)
        plan, _, report, _ = K.compile_die(inp, full, self.root, carry=False, plan_path=self.plan_path)
        self.plan0 = plan
        want = {k: v for k, v in raw.items() if k != "latency"}
        have = {k: v for k, v in plan.items() if k != "latency"}
        ops = structural_diff(have, want, K.keyed)
        full["carry"] = ops
        if self.lock is not None:
            ln = ["clock", "landing_network"]
            rest = [op for op in ops if op[1][:2] != ln]
            got = K.compile_die(inp, dict(full, carry=rest), self.root, plan_path=self.plan_path, lock=self.lock)[0]
            left = structural_diff(got["clock"]["landing_network"], raw["clock"]["landing_network"], K.keyed, tuple(ln))
            full["carry"] = rest + left
            rep["landing_pass"] = dict(carried_before=sum(K.leaves(op[2]) for op in ops if op[1][:2] == ln and op[0] == "set"),
                                       carried_after=sum(K.leaves(op[2]) if op[0] == "set" else 1 for op in left),
                                       keys_still_carried=sorted({".".join(str(x) for x in names_of(op[1])[2:3]) for op in left}),
                                       lock_leaf_fields=K.leaves(self.lock))
        if self.clock_lock is not None:
            self.reserved_split(inp, full)
        return full

    def reserved_split(self, inp, full):
        """keep only what the generator does not emit; a type where it emits more noise than hits stays carried"""
        import reserved as R
        cfg = inp["clock"]["reserved_sites"]
        derived = R.derive(self.plan0, cfg, self.clock_lock, self.plan_path)
        keep, drop, per = {}, {}, {}
        for tn in list(cfg["types"]):
            stored = self.raw["partition_types"][tn]["clock"]["reserved_sites_um"]
            k, d, hit = R.split(stored, derived.get(tn, []))
            per[tn] = dict(stored=len(stored), derived=len(derived.get(tn, [])), exact=hit, keep=len(k), drop=len(d))
            if hit <= len(d):
                del cfg["types"][tn]
                per[tn]["stays_carried"] = True
                continue
            path = ["partition_types", tn, "clock", "reserved_sites_um"]
            full["carry"] = [op for op in full["carry"] if op[1] != path]
            keep[tn], drop[tn] = k, d
        full["reserved_keep"], full["reserved_drop"] = keep, drop
        self.report["reserved_sites_pass"] = per
        self.die["clock"]["reserved_sites"] = cfg

    def grouped(self, full):
        """the flat seed -> seed.json grouped by backlog cause; every group says how many leaf fields it carries"""
        K = self.K
        g = {gid: dict(action=action) for gid, _, action in GROUPS}
        g[LABEL_GROUP] = dict(action="labels the tools key on (slot names, port ids): replace by generated names at a re-sign",
                              slot_names=full["slot_names"], port_ids=full["port_ids"])
        for op in full["carry"]:
            g[group_of(op[1])].setdefault("carry", []).append(op)
        g["G11_placement"].update(floorplan=full["floorplan"], core_place=full["core_place"],
                                  content_place=full["content_place"], orient=full["orient"])
        g["G12_pin_windows"].update(pin_anchors=full["pin_anchors"], pin_overrides=full["pin_overrides"])
        if full.get("io_geom"):
            g["G12_pin_windows"]["io_geom"] = full["io_geom"]
        g["G14_routes"] = dict(action="router: derive these from dataflow", routes=full["routes"])
        g["G15_stations"] = dict(action="station solver (ps per hop)", stations=full["stations"])
        for k in ("reserved_keep", "reserved_drop"):
            if full.get(k):
                g["G01_reserved_sites"][k] = full[k]
        counts = {}
        for gid, body in g.items():
            n = sum(K.leaves(op[2]) if op[0] == "set" else 1 for op in body.get("carry", []))
            n += sum(K.leaves(v) for v in body.get("reserved_keep", {}).values() if v)
            n += sum(len(v) for v in body.get("reserved_drop", {}).values())
            extra = dict(slot_names=len(body.get("slot_names", {})), port_ids=len(body.get("port_ids", {})),
                         floorplan_tokens=sum(self.FPL.size_of_tree(body["floorplan"])[:2]) if "floorplan" in body else 0,
                         core_place=sum(K.leaves(v) for v in body.get("core_place", {}).values()),
                         content_place=sum(K.leaves(v) for v in body.get("content_place", {}).values()),
                         orient=len(body.get("orient", {})), pin_anchors=len(body.get("pin_anchors", [])),
                         pin_overrides=len(body.get("pin_overrides", [])), routes=len(body.get("routes", {})),
                         stations=sum(len(v) for v in body.get("stations", {}).values()))
            counts[gid] = dict(carry_leaf_fields=n, **{k: v for k, v in extra.items() if v})
            body["leaf_fields"] = n
        self.report["seed_groups"] = dict(sorted(counts.items()))
        self.report["seed_carry_leaf_fields"] = sum(c["carry_leaf_fields"] for c in counts.values())
        return dict(schema="diecomp.seed.v0", migrated_from_sha256=self.report["plan_sha256"],
                    groups=dict(sorted(g.items())))


def write_die(die, out):
    text = json.dumps(die, indent=1)
    text = re.sub(r'\n    {\n     "id": (.*?)\n    }', lambda m: "\n    {" + " ".join(x.strip() for x in ('"id": ' + m.group(1)).split("\n")) + "}",
                  text, flags=re.S)
    (out / "die_input.json").write_text(text + "\n")


def run(plan_path, out, views=(), root=None, sidecar=None, clock_tree=None):
    X = Extract(plan_path, views, root or HERE.parents[1], sidecar, clock_tree)
    die, types = X.files()
    out = Path(out)
    (out / "types").mkdir(parents=True, exist_ok=True)
    (out / "diecomp").mkdir(exist_ok=True)
    for tn, t in types.items():
        (out / "types" / f"{tn}.json").write_text(json.dumps(t, indent=1) + "\n")
    write_die(die, out)
    inp, sha = X.I.load(out / "die_input.json", [str(v) for v in views])
    X.report["input_sha"] = sha
    X.report["unbound_ports"] = len(X.I.unbound(inp))
    if X.lock is not None:
        (out / "diecomp" / "count_align.lock.json").write_text(json.dumps(X.lock, indent=0, sort_keys=True) + "\n")
    full = X.seed(inp)
    if X.clock_lock is not None:                          # the types the pass covers are decided by the split
        write_die(X.die, out)
        inp, sha = X.I.load(out / "die_input.json", [str(v) for v in views])
        X.report["input_sha"] = sha
        (out / "diecomp" / "die_clock.lock.json").write_text(json.dumps(X.clock_lock, indent=1) + "\n")
    seed = X.grouped(full)
    blob = json.dumps(seed, separators=(",", ":"), sort_keys=True).encode()
    (out / "diecomp" / "seed.json.gz").write_bytes(gzip.compress(blob, mtime=0))
    (out / "diecomp" / "extract_report.json").write_text(json.dumps(X.report, indent=1) + "\n")
    return X, inp, seed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan")
    ap.add_argument("--tools")
    ap.add_argument("--out", required=True)
    ap.add_argument("--views", action="append", default=[])
    ap.add_argument("--root", default=str(HERE.parents[1]))
    ap.add_argument("--clock-tree", help="die clock tree of the plan: enables the site reservation pass + die clock lock")
    ap.add_argument("--sidecar", help="clock landing sidecar of the plan: enables the landing pass + count-align lock")
    a = ap.parse_args(argv)
    if a.tools and Path(a.tools).resolve() != Path(os.environ.get("DIECOMP_DIE_PLAN_TOOLS", "")).resolve():
        os.environ["DIECOMP_DIE_PLAN_TOOLS"] = a.tools
        os.execv(sys.executable, [sys.executable, "-B", __file__] + sys.argv[1:])
    X, _, _ = run(a.plan, a.out, a.views, a.root, a.sidecar, a.clock_tree)
    r = dict(X.report)
    r.pop("views")
    r["routes"] = {k: v for k, v in r["routes"].items() if k != "seeded"}
    print(json.dumps(r, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
