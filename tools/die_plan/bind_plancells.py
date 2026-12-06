"""bind_plancells: plan-only cells in a bound die (tools/die_plan/bind.py, asbuilt.plan_cells).

A plan may add hardware that has no as-built counterpart -- counted ID lanes that replace per-replica constants
(ot_dp_id_src / _add / _rot), landing checks (ot_dp_efault), fault chains, new OR roots -- so the binder cannot take
their nets from the as-built die.  asbuilt.plan_cells names a JSON file (schema opentallas.kv_p4.cell_conns.v1, e.g.
physical/die_plan/qwen_kvsys/bind/plan_cell_conns_v34.json) with, PER PLAN PARTITION TYPE:
  cells[inst]   = {module, params, conns{port: [entry...]}}
                  INPUT port : entries are the drivers, concatenated LSB-first;
                  OUTPUT port: entries are the sinks; each sink takes port bits 'from' [lo, hi] (whole port if absent)
  leaf_binds[]  = {inst, port, drivers[]}: a leaf input port driven straight from plan signals (LSB-first)
  bus_drivers[] = {bus, drivers[]}: an out bus assembled from plan signals (LSB-first)
  rewired[]     = {sink: {inst, port, bits?}, driver: entry}: an as-built leaf input whose driver the plan changes
  intercepts[]  = {inst, port, cell, in, out}: plan cell CELL sits ON the whole pin PORT of leaf INST (PV-ELASTIC 12-06,
                  e.g. the elastic front of a hardened P.V bank).  Leaf INPUT port: the cell input IN takes the
                  expression the binder would have put on the pin (lane landing, pads, relay_depth / pipe stages and
                  all) and the pin takes the cell output OUT.  Leaf OUTPUT port: the leaf drives IN and every consumer
                  of the leaf output reads OUT.  Emission only: the bound graph, lanes and depths are unchanged (the
                  cell's own latency is NOT in bind_latency).  Widths must be equal; IN must have no conns entry; an
                  intercept whose leaf / port / cell is not found is an error (PLAN_CELL_INTERCEPT), never a constant.
  riders[]      = packed data riders. See bind_riders.py for the row format and path resolution.
  entry kinds   : {"bus": B, "bits": [lo, hi]}  (in bus: its registered q; out bus: its data d)
                  {"epoch": B}  (the in-boundary epoch of in bus B)   {"net": "clk" | "rst_n"}
                  {"inst": LEAF, "port": P, "bits": [lo, hi]}  {"cell": INST, "port": P, "bits": [lo, hi]}
Effects: the leaf input bits a plan cell drives stop being as-built constants (TIED / straps) -- they are counted as
plan_driven; out buses driven by plan cells get their plan lanes (reserved: no as-built bit is packed onto them); the
cells are emitted in the partition module.  A reference the partition cannot resolve (an in bus that carries nothing,
an unknown leaf / cell / port) is an error and stays an undriven wire -- never a constant.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import bind_efault_stage as ES
import bind_elab as E


# plan-type keys naming the type a clone was copied from (most specific first).  Both clone forms are exact copies of
# their base type plus landing pins (clock_landing_plan.compose, landing_base_type, <base>__cl<hash>) or with other
# bound LOGIC parameter values (param_class_split / R8 split, param_base_type, <base>__pv|__r8<hash>): the plan cells
# are plan-added hardware the parameters do not touch, so a clone carries its base type's plan cells unchanged.
CLONE_BASE_KEYS = ("param_base_type", "landing_base_type")


def plan_cell_types(doc_types, pts):
    """plan_cells.json types -> {plan type: its plan-cell row} for the bound plan's partition_types pts.

    A plan type keeps its own row; a clone without one inherits the row of the nearest ancestor that has one,
    following CLONE_BASE_KEYS through the plan (an R8 clone of a landing cohort: __r8 -> __cl -> base; the base may no
    longer be a plan type once every instance moved to clones).  KV-R8-LANELOSS 11-23: the R8 split clones
    (param_base_type only) were not aliased, so their partitions silently lost every plan cell (efault, fault chain OR,
    ID counters) and the plan lanes those cells drive stayed empty (A2g pc_EN_7 L495 o_efault_pc_Q_N_fault)."""
    out = {}
    for tn in pts:
        if tn in doc_types:
            continue
        seen, cur = {tn}, tn
        while cur is not None:
            row = pts.get(cur) or {}
            bases = [row[k] for k in CLONE_BASE_KEYS if row.get(k) and row[k] not in seen]
            hit = next((b for b in bases if b in doc_types), None)
            if hit is not None:
                out[tn] = doc_types[hit]
                break
            cur = next((b for b in bases if b in pts), None)     # walk on through a base that is still a plan type
            seen.update(bases)
    if not out:
        return doc_types        # no clone: the file as written (byte-identical to before)
    return {**{tn: t for tn, t in doc_types.items() if tn in pts}, **out}


class PlanCells:
    def __init__(self, B, path, base):
        self.B = B
        self.doc = json.loads(Path(path).read_text())
        self.T = plan_cell_types(self.doc["types"], B.plan["partition_types"])
        self.ptype0 = {p["name"]: p["type"] for p in B.plan["partitions"]}       # plan type before any split
        self.bus_dir = {tn: {b["name"]: b["dir"] for b in t.get("buses", [])} for tn, t in B.plan["partition_types"].items()}
        self.bus_w = {tn: {b["name"]: int(b["width"]) for b in t.get("buses", [])} for tn, t in B.plan["partition_types"].items()}
        self.stats = defaultdict(int)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        import die_port_bind as D
        ab = B.ab
        idx = E.module_index(ab.get("rtl_roots", ["rtl"]), ab.get("files", []), base)
        prefer = [str(Path(base) / f) if not Path(f).is_absolute() else f for f in ab.get("prefer", [])]
        self.iface = {}
        for t in self.T.values():
            for c in t["cells"].values():
                m = c["module"]
                if m in self.iface:
                    continue
                f, _ = E.pick(idx, m, prefer)
                if f is None:
                    B.errors.append(f"PLAN_CELL_MODULE {m}: no RTL defines it")
                    self.iface[m] = None
                    continue
                mods = {x.name: x for x in D.parse_modules(Path(f).read_text(errors="replace"), f)}
                self.iface[m] = mods[m]
                if f not in B.extra_lib:
                    B.extra_lib.append(f)
        # per plan type: leaf-bit drivers, plan out-bus bit drivers
        self.leafdrv, self.busdrv, self.celldrv, self.explicit = {}, {}, {}, {}
        self.icpt, self.icpt_used = self._intercept_tables(), defaultdict(set)
        for tn, t in self.T.items():
            self.leafdrv[tn], self.busdrv[tn] = self._resolve(tn, t)
        # EFAULT-STAGE (opt-in asbuilt.efault_stage, bind_efault_stage.py; absent = nothing below runs)
        self.efs_cfg, self.efs_rec = None, {}
        if ab.get(ES.KEY) is not None:
            err = sys.modules[type(B).__module__].BindError
            try:
                self.efs_cfg = ES.config(ab, base)
                hit = [tn for tn, t in self.T.items() if ES.selected(self.efs_cfg, tn) and ES.staged_cells(self.efs_cfg, t["cells"])]
            except ValueError as exc:
                raise err(str(exc)) from exc
            if not hit:
                raise err(f"{ES.KEY}: types {[x.pattern for x in self.efs_cfg['types']]} match no plan-cell type with "
                          f"an {ES.MODULE} cell")

        self.riders = None
        if any("riders" in t for t in self.T.values()):
            from bind_riders import Riders, TAGJOIN
            self.riders = Riders(self)
            self.tagjoin_source, _ = E.pick(idx, TAGJOIN, prefer)

    def cell_port(self, tn, inst, port, direction):
        from bind_riders import RiderError, RiderWidth
        c = self.T.get(tn, {}).get("cells", {}).get(inst)
        mod = self.iface.get(c["module"]) if c else None
        if mod is None or mod.ports.get(port, ("",))[0] != direction:
            raise RiderError(f"{tn}.{inst}.{port}: no plan cell {direction}")
        w = self.width(c["module"], port, c.get("params", {}))
        if not w:
            raise RiderWidth(f"{tn}.{inst}.{port}: unresolved width")
        return w

    def intercept_row(self, p, inst, port):
        from bind import sv_id
        tab = self.icpt.get(self.ptype(p), {})
        return tab.get((inst, port)) or tab.get((sv_id(inst), port))

    def check_rider_cell_input(self, p, inst, port):
        from bind_riders import RiderError
        tn = self.ptype(p)
        self.cell_port(tn, inst, port, "input")
        c = self.T[tn]["cells"][inst]
        if (port in c.get("conns", {}) or (inst, port) in self._icpt_in_ports(tn)
                or any(i == inst and pin == port for i, pin, _ in self.celldrv[tn])):
            raise RiderError(f"{inst}.{port} already has a driver")

    def leaf_port(self, p, ci, port, direction):
        from bind_riders import RiderError, RiderWidth
        B = self.B
        c = B.F.cells[ci]
        if c.dirs.get(port) == direction and c.ports.get(port):
            return len(c.ports[port])
        # New variant pins have an RTL declaration but no as-built graph net.
        import die_port_bind as D
        if not hasattr(self, "_rider_leaf_ifaces"):
            self._rider_leaf_ifaces = {}
            self._rider_idx = E.module_index(B.ab.get("rtl_roots", ["rtl"]), B.ab.get("files", []), B.base)
            self._rider_prefer = [str(Path(B.base) / f) for f in B.ab.get("prefer", [])]
        tn = self.ptype(p)
        defs = tuple(B.ab.get("defines", ())) + tuple(B.plan["partition_types"][tn].get("verilog_defines", ()))
        key = c.module, defs
        if key not in self._rider_leaf_ifaces:
            f, _ = E.pick(self._rider_idx, c.module, self._rider_prefer)
            if f:
                names = dict((d.partition("=")[0], d.partition("=")[2] or "1") for d in defs)
                rtl = D.preprocess(D.strip_comments(Path(f).read_text(errors="replace")), names)
                mods = D.parse_modules(rtl, f)
            else:
                mods = ()
            self._rider_leaf_ifaces[key] = next((m for m in mods if m.name == c.module), None)
        mod = self._rider_leaf_ifaces[key]
        if mod is None or mod.ports.get(port, ("",))[0] != direction:
            raise RiderError(f"{c.path}.{port}: no leaf {direction}")
        try:
            w = mod.width(port, mod.env({k: str(v) for k, v in c.params.items()}))
        except (ValueError, KeyError, TypeError) as exc:
            raise RiderWidth(f"{c.path}.{port}: unresolved width") from exc
        if not w:
            raise RiderWidth(f"{c.path}.{port}: unresolved width")
        return w

    # ---------------------------------------------------------------- conns -> per-bit atoms
    def _atoms(self, tn, e):
        if "bus" in e:
            lo, hi = e.get("bits", [0, self.bus_w[tn].get(e["bus"], 1) - 1])
            k = "busq" if self.bus_dir[tn].get(e["bus"]) == "in" else "busd"
            return [(k, e["bus"], j) for j in range(lo, hi + 1)]
        if "epoch" in e:
            return [("eq", e["epoch"])]
        if "net" in e:
            return [("net", e["net"])]
        if "inst" in e:
            lo, hi = e["bits"]
            return [("leaf", e["inst"], e["port"], j) for j in range(lo, hi + 1)]
        if "cell" in e:
            lo, hi = e["bits"]
            return [("cell", e["cell"], e["port"], j) for j in range(lo, hi + 1)]
        raise ValueError(f"plan_cells {tn}: bad entry {e}")

    def width(self, m, port, params):
        mod = self.iface.get(m)
        if mod is None or port not in mod.ports:
            return None
        try:
            return mod.width(port, mod.env({k: str(v) for k, v in params.items()}))
        except Exception:
            return None

    def _resolve(self, tn, t):
        leafdrv, busdrv, celldrv = {}, defaultdict(dict), {}
        self.celldrv[tn] = celldrv
        self.explicit[tn] = set()
        for inst, c in t["cells"].items():
            mod = self.iface.get(c["module"])
            for port, ents in c.get("conns", {}).items():
                d = mod.ports[port][0] if mod is not None and port in mod.ports else None
                if d is None:
                    self.B.errors.append(f"PLAN_CELL_PORT {tn}.{inst}.{port}: not a port of {c['module']}")
                    continue
                if d != "output":
                    continue
                for e in ents:
                    flo, fhi = e.get("from", [0, (self.width(c["module"], port, c.get("params", {})) or 1) - 1])
                    src = [("cell", inst, port, j) for j in range(flo, fhi + 1)]
                    dst = self._atoms(tn, e)
                    if len(dst) != len(src):
                        self.B.errors.append(f"PLAN_CELL_WIDTH {tn}.{inst}.{port} -> {e}: {len(src)} != {len(dst)} bits")
                        continue
                    for a, s in zip(dst, src):
                        if a[0] == "busd":
                            busdrv[a[1]][a[2]] = s
                        elif a[0] == "leaf":
                            leafdrv[(a[1], a[2], a[3])] = s
                            self.explicit[tn].add((a[1], a[2]))     # a plan cell output named this leaf input
                        elif a[0] == "cell":
                            celldrv[(a[1], a[2], a[3])] = s
        for lb in t.get("leaf_binds", []):
            atoms = [a for e in lb["drivers"] for a in self._atoms(tn, e)]
            for j, a in enumerate(atoms):
                leafdrv[(lb["inst"], lb["port"], j)] = a
        for bd in t.get("bus_drivers", []):
            atoms = [a for e in bd["drivers"] for a in self._atoms(tn, e)]
            for j, a in enumerate(atoms):
                busdrv[bd["bus"]][j] = a
        for rw in t.get("rewired", []):
            s = rw["sink"]
            atoms = self._atoms(tn, rw["driver"])
            lo = s.get("bits", [0, len(atoms) - 1])[0]
            for j, a in enumerate(atoms):
                leafdrv[(s["inst"], s["port"], lo + j)] = a
        return leafdrv, dict(busdrv)

    def ptype(self, p):
        return self.ptype0.get(p)

    # ---------------------------------------------------------------- intercepts (PV-ELASTIC 12-06)
    def _intercept_tables(self):
        """{plan type: {(leaf inst, leaf port): row}} of the intercepts[] rows; a duplicate key or a cell input that is
        also wired through conns is an error"""
        out = {}
        for tn, t in self.T.items():
            tab = {}
            for row in t.get("intercepts", []):
                k = (row["inst"], row["port"])
                c = t.get("cells", {}).get(row["cell"])
                if k in tab:
                    self.B.errors.append(f"PLAN_CELL_INTERCEPT {tn}: {k[0]}.{k[1]} intercepted twice")
                elif c is None:
                    self.B.errors.append(f"PLAN_CELL_INTERCEPT {tn}: {k[0]}.{k[1]} names unknown plan cell {row['cell']}")
                elif c.get("conns", {}).get(row["in"]):
                    self.B.errors.append(f"PLAN_CELL_INTERCEPT {tn}: {row['cell']}.{row['in']} has conns and an intercept")
                else:
                    tab[k] = row
            if tab:
                out[tn] = tab
        return out

    def _icpt_in_ports(self, pt):
        return {(r["cell"], r["in"]): r for r in getattr(self, "icpt", {}).get(pt, {}).values()}

    def intercept(self, p, names, port, direction, expr, nbits, body):
        """bind emission hook for one leaf pin: names = the leaf's spellings (relative path, its SV id), direction
        "input" | "output", expr = the pin's bound expression (input) or the leaf's driver wire (output), nbits its
        width.  Returns what the leaf pin connects to (expr itself when the pin is not intercepted or the row is bad)."""
        pt = self.ptype(p)
        tab = getattr(self, "icpt", {}).get(pt)
        if not tab:
            return expr
        row = next((tab[(n, port)] for n in names if (n, port) in tab), None)
        if row is None:
            return expr
        self.icpt_used[p].add((row["inst"], row["port"]))
        c = self.T[pt]["cells"][row["cell"]]
        mod = self.iface.get(c["module"])
        bad = None
        if mod is None:
            bad = f"module {c['module']} unknown"
        elif mod.ports.get(row["in"], ("",))[0] != "input" or mod.ports.get(row["out"], ("",))[0] != "output":
            bad = f"{c['module']}: {row['in']} must be an input and {row['out']} an output"
        else:
            wi, wo = (self.width(c["module"], row[k], c.get("params", {})) for k in ("in", "out"))
            if wi != nbits or wo != nbits:
                bad = f"widths pin {nbits} / {row['in']} {wi} / {row['out']} {wo} differ"
        if bad:
            self.B.errors.append(f"PLAN_CELL_INTERCEPT {p} ({pt}): {row['inst']}.{port} <-> {row['cell']}: {bad}")
            return expr
        iw, ow = f"ic_{row['cell']}__{row['in']}", f"pc_{row['cell']}__{row['out']}"
        self.stats["intercepts"] += 1
        if direction == "input":
            body.append(f"    assign {iw} = {expr};  // plan intercept: bound driver of {row['inst']}.{port} -> {row['cell']}.{row['in']}")
            return ow
        body.append(f"    assign {expr} = {ow};  // plan intercept: consumers of {row['inst']}.{port} read {row['cell']}.{row['out']}")
        return iw

    def intercept_check(self, p):
        """after the leaf instances of partition p were emitted: every intercepts[] row must have met its leaf pin"""
        pt = self.ptype(p)
        for k in sorted(set(getattr(self, "icpt", {}).get(pt, {})) - self.icpt_used[p]):
            self.B.errors.append(f"PLAN_CELL_INTERCEPT {p} ({pt}): leaf pin {k[0]}.{k[1]} not found in the partition "
                                 f"(the cell input stays an undriven wire)")

    # ---------------------------------------------------------------- analysis hooks
    def reserved_buses(self):
        """{(partition, out bus)} driven by plan cells: their lanes carry no as-built bit"""
        r = set()
        for p in self.B.parts:
            tn = self.ptype(p)
            if tn in self.busdrv:
                for b in self.busdrv[tn]:
                    r.add((p, b))
        return r

    def empty_lane_errors(self, unused):
        """KV-R8-LANELOSS guard (FABLE-RC-KV 11-23): a plan lane whose source bus a plan_cells.json row drives must
        carry the plan cell payload.  unused = the lanes that got no bit and no plan reservation (bind lanes_unused,
        as dicts with src/oname/id).  The source partition's plan type and every type it was cloned from
        (param_base_type / landing_base_type chain, and the <base>__<suffix> name base) are looked up in the FILE as
        written; a driven bus whose lane is still empty means the clone lost its plan cells -> one error per lane."""
        doc = self.doc["types"]
        pts = self.B.plan["partition_types"]
        driven = {}

        def drives(tn):
            if tn not in driven:
                row, out = doc.get(tn) or {}, set()
                for c in row.get("cells", {}).values():
                    mod = self.iface.get(c.get("module"))
                    for port, ents in c.get("conns", {}).items():
                        if mod is not None and port in mod.ports and mod.ports[port][0] != "output":
                            continue
                        out.update(e["bus"] for e in ents if isinstance(e, dict) and "bus" in e)
                out.update(bd["bus"] for bd in row.get("bus_drivers", []))
                driven[tn] = out
            return driven[tn]

        def lineage(tn):
            seen, todo = [], [tn]
            while todo:
                t = todo.pop()
                if t in seen:
                    continue
                seen.append(t)
                row = pts.get(t) or {}
                todo += [row[k] for k in CLONE_BASE_KEYS if row.get(k)] + [t.split("__")[0]]
            return seen

        errs = []
        for L in unused:
            tn = self.ptype(L["src"])
            if tn is None or self.bus_dir.get(tn, {}).get(L["oname"]) != "out":
                continue
            src = next((t for t in lineage(tn) if L["oname"] in drives(t)), None)
            if src is not None:
                errs.append(f"PLAN_CELL_LANE_EMPTY {L['id']}: {L['src']}.{L['oname']} is driven by plan cells of {src} "
                            f"but the lane carries 0 bits (type {tn} has "
                            f"{'no' if tn not in self.T else 'a different'} plan_cells row: clone lost its plan cells?)")
        return errs

    def rewired_keys(self):
        """(ci, port, bit) of the leaf inputs a plan rewired[] entry re-points: their as-built source is not a crossing
        of the bound die (the binder must not route it), the plan bus drives them"""
        B = self.B
        keys = set()
        for p, members in B.members.items():
            tn = self.ptype(p)
            if tn not in self.leafdrv:
                continue
            rel = {B.rel_of(ci): ci for ci in members}
            rw = {(s["sink"]["inst"], s["sink"]["port"]) for s in self.T[tn].get("rewired", [])}
            for (inst, port, j) in self.leafdrv[tn]:
                ci = rel.get(inst)
                if ci is not None and (inst, port) in rw:
                    keys.add((ci, port, j))
        return keys

    def apply_sinks(self):
        """re-point the leaf input bits that plan cells drive: as-built constants become plan_driven"""
        B = self.B
        drop = set()
        self.reducers = defaultdict(set)
        for ci, c in enumerate(B.F.cells):
            if B.G.kind[ci] == "reducer":
                p = B.R.part_of(c.path)
                if p is not None:
                    self.reducers[p].add(B.R.local_of(c.path) or c.path.rsplit(".", 1)[-1])
        for p, members in B.members.items():
            tn = self.ptype(p)
            if tn not in self.leafdrv:
                continue
            rel = {B.rel_of(ci): ci for ci in members}
            rw = {(s["sink"]["inst"], s["sink"]["port"]) for s in self.T[tn].get("rewired", [])} | self.explicit[tn]
            seen = set()
            for (inst, port, j), a in self.leafdrv[tn].items():
                ci = rel.get(inst)
                if ci is None and (inst, port) in rw and inst in self.reducers.get(p, ()):
                    # a re-pointed input of an as-built fault-OR cell: the binder re-emits every fault tree from its
                    # leaf sources (ot_dp_or per sink), so the plan's bypass is already in the bound OR -- recorded
                    if (inst, port) not in seen:
                        seen.add((inst, port))
                        self.stats["rewired_reducer_inputs"] += 1
                        B.findings.append(f"PLAN_REWIRED_REDUCER {p}: {inst}.{port} (as-built fault-OR cell; tree "
                                          f"re-emitted from its leaf sources)")
                    continue
                if ci is None or (ci, port, j) not in B.sinks:
                    if (inst, port) not in seen:
                        seen.add((inst, port))
                        B.errors.append(f"PLAN_CELL_SINK {p}: {inst}.{port} is not a leaf input of the partition")
                    continue
                old = B.sinks[(ci, port, j)]
                if old[0] == "tied":
                    B.counts["tied"] = B.counts.get("tied", 0) - 1
                    B.tied_by_port[f"{B.F.cells[ci].module}.{port} <- literal"] -= 1
                    tied_key = (B.F.cells[ci].path, port, B.F.cells[ci].module)
                    if tied_key in B.tied_pins:
                        B.tied_pins[tied_key] = [bit for bit in B.tied_pins[tied_key] if bit[0] != j]
                        if not B.tied_pins[tied_key]:
                            del B.tied_pins[tied_key]
                    drop.add(f"TIED {B.F.cells[ci].path}.{port}[{j}] ")
                elif old[0] == "strap":
                    B.counts["strap"] = B.counts.get("strap", 0) - 1
                elif (inst, port) not in rw:
                    self.stats["live_overridden"] += 1
                    B.errors.append(f"PLAN_CELL_LIVE {p}: {inst}.{port}[{j}] has a live as-built driver {old[:2]} "
                                    f"but the plan drives it (not declared in rewired[])")
                else:
                    self.stats["rewired"] += 1
                B.sinks[(ci, port, j)] = ("plan", a)
                B.counts["plan_driven"] = B.counts.get("plan_driven", 0) + 1
        if drop:
            B.errors[:] = [e for e in B.errors if not any(e.startswith(d) for d in drop)]
        for k in [k for k, v in B.tied_by_port.items() if v <= 0]:
            del B.tied_by_port[k]

    # ---------------------------------------------------------------- emission
    def emit(self, p, tn, ins, outs, drv_w, rel_ci, decl, body, ub):
        """the plan cells of partition p (its module's type tn): returns {atom: SV expression} rendering"""
        B = self.B
        pt = self.ptype(p)
        if pt not in self.T:
            return None
        t = self.T[pt]
        cw = {}
        for inst, c in sorted(t["cells"].items()):
            mod = self.iface.get(c["module"])
            if mod is None:
                continue
            for port, (d, _r) in mod.ports.items():
                if d == "output":
                    w = self.width(c["module"], port, c.get("params", {})) or 1
                    nm = f"pc_{inst}__{port}"
                    cw[(inst, port)] = nm
                    decl.append(f"    wire [{w - 1}:0] {nm};")

        def undriven(why):
            nm = f"ub_{len(ub)}"
            ub.append(nm)
            decl.append(f"    wire {nm};  // UNBOUND plan: {why} (see bind_report errors)")
            B.errors.append(f"PLAN_CELL_REF {p} ({pt}): {why}")
            return nm

        def render(a):
            k = a[0]
            if k == "busq":
                return f"{a[1]}_q[{a[2]}]" if a[1] in ins else undriven(f"in bus {a[1]} carries no lane in this partition")
            if k == "eq":
                return f"{a[1]}_eq" if a[1] in ins else undriven(f"epoch of in bus {a[1]}: no lane in this partition")
            if k == "busd":
                return f"pb_{a[1]}[{a[2]}]" if a[1] in self.busdrv.get(pt, {}) else \
                    undriven(f"out bus {a[1]} is not plan-driven")
            if k == "net":
                return "clk" if a[1] == "clk" else "rst_n"
            if k == "leaf":
                ci = rel_ci.get(a[1])
                if ci is None or (ci, a[2]) not in drv_w:
                    return undriven(f"leaf output {a[1]}.{a[2]} not in the partition")
                return f"{drv_w[(ci, a[2])]}[{a[3]}]"
            if k == "cell":
                if (a[1], a[2]) not in cw:
                    return undriven(f"plan cell output {a[1]}.{a[2]} unknown")
                return f"{cw[(a[1], a[2])]}[{a[3]}]"
            return undriven(f"atom {a}")
        from bind import _concat
        for b, bits in sorted(self.busdrv.get(pt, {}).items()):
            if b not in outs:
                continue
            W = outs[b]
            decl.append(f"    wire [{W - 1}:0] pb_{b};")
            e = [render(bits[j]) if j in bits else undriven(f"out bus {b}[{j}] has no plan driver") for j in range(W)]
            body.append(f"    assign pb_{b} = {_concat(e)};  // plan-driven out bus")
        efs = self._efs_emit(p, pt, tn, t, render, decl, body) if self.efs_cfg is not None else {}
        # LEAF-CLUSTERS (reset.leaf_clusters[].insts): a plan cell named there takes rst_n_t<k> of the consumer tap nearest the cluster's leaf_um
        inst_rst = {}
        _P = B.wavefront_plan()
        if _P is not None:
            import reset_tree as _RT
            _ptn = B.types[tn].get("split_of", tn)
            if not _P.types[_ptn].get("hard"):
                inst_rst = {n: f"rst_n_t{k}" for n, k in _RT.leaf_cluster_inst_taps(_P, _ptn).items()}
        def connect(port, expr, faults):
            if port == "bank_fault" and faults:
                expr = " | ".join([expr, *faults])
            return f"        .{port}({expr})"

        icin = self._icpt_in_ports(pt)
        riders = getattr(self, "riders", None)
        for inst, c in sorted(t["cells"].items()):
            mod = self.iface.get(c["module"])
            if mod is None:
                continue
            if inst in efs:
                c = dict(c, params=dict(c.get("params", {}), AGE=efs[inst]["age_new"]))
            cs = []
            joined, faults = riders.emit_tagjoins(p, inst, decl, body) if riders else ({}, [])
            for port, (d, _r) in mod.ports.items():
                if d == "output":
                    cs.append(f"        .{port}({cw[(inst, port)]})")
                    continue
                rider = joined.get(port)
                if rider is None and riders:
                    rider = riders.input_wires(p, "cell", inst, port)
                if rider is not None:
                    cs.append(connect(port, _concat(rider), faults))
                    continue
                ents = c.get("conns", {}).get(port)
                w = self.width(c["module"], port, c.get("params", {}))
                if (inst, port) in icin:
                    decl.append(f"    wire [{(w or 1) - 1}:0] ic_{inst}__{port};  // plan intercept: {icin[(inst, port)]['inst']}.{icin[(inst, port)]['port']}")
                    cs.append(connect(port, f"ic_{inst}__{port}", faults))
                    continue
                cd = self.celldrv[pt]
                if not ents and w and all((inst, port, j) in cd for j in range(w)):
                    atoms = [cd[(inst, port, j)] for j in range(w)]       # named as a sink of another cell's output
                elif not ents:
                    cs.append(connect(port, undriven(f"{inst}.{port}: no driver in conns"), faults))
                    continue
                else:
                    atoms = [a for e in ents for a in self._atoms(pt, e)]
                if w is not None and len(atoms) != w:
                    B.errors.append(f"PLAN_CELL_WIDTH {pt}.{inst}.{port}: {len(atoms)} driver bits != port width {w}")
                if inst in efs and port == "eq":
                    cs.append(f"        .{port}({_concat([efs[inst]['q'][j] for j in range(len(atoms))])})")
                    continue
                expr = _concat([inst_rst[inst] if (inst in inst_rst and a[0] == "net" and a[1] != "clk")
                                else render(a) for a in atoms])
                cs.append(connect(port, expr, faults))
            ps = ", ".join(f".{k}({v})" for k, v in sorted(c.get("params", {}).items()))
            body.append(f"    // plan cell ({pt})\n    {c['module']}" + (f" #({ps})" if ps else "") +
                        f" u_{inst} (\n" + ",\n".join(cs) + "\n    );")
            self.stats["cells_emitted"] += 1
        return render

    def _efs_emit(self, p, pt, tn, t, render, decl, body):
        """EFAULT-STAGE: the eq station chains of the staged ot_dp_efault cells of partition p (plan-cell type pt, bound
        type tn); returns {inst: dict(age_new, q=[per eq bit expression])}, records the receipt row per bound type"""
        B, cfg = self.B, self.efs_cfg
        if not ES.selected(cfg, pt, tn):
            return {}
        import bind_pad_tail_split as TS
        bm = sys.modules[type(B).__module__]
        err, short_id = bm.BindError, bm.short_id
        typ = (getattr(B, "types", {}) or {}).get(tn) or B.plan["partition_types"].get(tn) or \
            B.plan["partition_types"].get(pt) or {}
        sites = cfg["sites"].get(tn, cfg["sites"].get(pt)) or {}
        if not isinstance(sites, dict):
            raise err(f"{ES.KEY} {tn}: sites entry must be {{cell: {{at_um, src_um}}}}")
        out, rec = {}, {}
        try:
            boxes = None
            if cfg.get("avoid_macros"):          # station sites off the type's placed macros / probe blockages
                import ft_seam_fix as SF
                boxes = [tuple(float(v) for v in b) for b in SF.macro_boxes(typ)]
            for inst in ES.staged_cells(cfg, t["cells"]):
                plan = ES.plan_cell(cfg, pt, inst, t["cells"][inst], lambda b: TS.src_xy(typ, b), sites, boxes)
                row = dict({k: v for k, v in plan.items() if k != "chains"}, cells=0, flops=0, chains=[], sites={})
                rec[inst] = row
                D = plan["depth"]
                if D == 0:
                    continue
                q = {}
                eq = t["cells"][inst]["conns"]["eq"]
                for ch in plan["chains"]:
                    i0 = ch["bits"][0]
                    nm = short_id(f"u_efs{D}_{inst[2:] if inst.startswith('u_') else inst}_{i0}", 90)
                    decl.append(f"    wire {nm}_q;")
                    body.append(f"    ot_dp_dly_keep #(.W(1), .D({D})) {nm} (.clk(clk), .d({render(('eq', eq[i0]['epoch']))}), "
                                f".q({nm}_q));  // efault eq station: {ch['dist_um']:.0f} um in {D + 1} hops")
                    for j in ch["bits"]:
                        q[j] = f"{nm}_q"
                    row["chains"].append(dict(inst=nm, bus=ch["bus"], bits=ch["bits"], src_um=ch["src_um"],
                                              dist_um=ch["dist_um"]))
                    row["sites"].update(ES.site_rows(nm, ch["regs_um"]))
                    row["cells"] += 1
                    row["flops"] += D
                out[inst] = dict(age_new=plan["age_new"], q=[q[j] for j in range(len(eq))])
                self.stats["efault_stage_cells"] += row["cells"]
        except ValueError as exc:
            raise err(str(exc)) from exc
        self.efs_rec[tn] = rec
        return out
