"""leaf_output_via (QC-REBUILD-A 12-26, opt-in): one output bit of a leaf goes through another leaf of the same partition before anyone reads it.

partition_types.<t>.leaf_output_via: [{"leaf": "io_ucie", "pin": "tx_up", "via": "io_collective.u_io.g_six_five.u_gearbox", "in": "phy_up", "out": "phy_up_core"}]
For a status bit that must cross clocks inside a block that owns both of them.  Names are the leaf names of the contents rows; `in` and `out` are added
RTL ports, unknown to the as-built netlist (behind an `ifdef: the plan sets the define in asbuilt.defines and in the type's verilog_defines).  Every reader keeps its wire, only the driver changes; bind_verify then demands exactly `via`.`out` at every
reader and the pin at `via`.`in`.  A row that meets no leaf, two leaves or a pin that is not one plain wire is an error; other types are untouched."""
import re

KEY = "leaf_output_via"
FIELDS = ("leaf", "pin", "via", "in", "out")


class Links:
    def __init__(self, t, tn, error):
        self.tn, self.error, self.rows = tn, error, []
        for i, r in enumerate(t.get(KEY) or []):
            if not isinstance(r, dict) or set(r) != set(FIELDS) or not all(isinstance(v, str) and v for v in r.values()):
                error(f"LEAF_OUTPUT_VIA {tn}[{i}]: needs exactly {', '.join(FIELDS)}")
                continue
            self.rows.append(dict(r, raw=f"w_lov{i}_raw", cooked=f"w_lov{i}_out", net=None, seen=[]))
        if len({(r["leaf"], r["pin"]) for r in self.rows}) != len(self.rows):
            error(f"LEAF_OUTPUT_VIA {tn}: one pin named twice")

    def apply(self, leaf, conns):
        """conns [(port, expression)] of one leaf -> the same with the detour"""
        for r in self.rows:
            if leaf == r["leaf"]:
                hit = [e for pn, e in conns if pn == r["pin"]]
                if len(hit) != 1 or not re.fullmatch(r"[A-Za-z_]\w*", hit[0]):
                    self.error(f"LEAF_OUTPUT_VIA {self.tn}: {leaf}.{r['pin']} is bound to {hit or 'nothing'}, not to one wire")
                else:
                    r["net"] = hit[0]
                conns = [(pn, r["raw"] if pn == r["pin"] else e) for pn, e in conns]
                r["seen"].append("leaf")
            if leaf == r["via"]:
                for k in ("in", "out"):
                    if any(pn == r[k] for pn, _ in conns):
                        self.error(f"LEAF_OUTPUT_VIA {self.tn}: {leaf}.{r[k]} is already a port of the as-built netlist")
                conns = conns + [(r["in"], r["raw"]), (r["out"], r["cooked"])]
                r["seen"].append("via")
        return conns

    def finish(self):
        """-> declarations and the new driver of each net; every row must have met exactly one leaf and one via"""
        out = []
        for r in self.rows:
            if sorted(r["seen"]) != ["leaf", "via"]:
                self.error(f"LEAF_OUTPUT_VIA {self.tn}: {r['leaf']}.{r['pin']} via {r['via']} met {r['seen'] or 'no leaf'}")
            elif r["net"]:
                out += [f"    wire {r['raw']}, {r['cooked']};",
                        f"    assign {r['net']} = {r['cooked']};  // leaf_output_via {r['leaf']}.{r['pin']} -> {r['via']}.{r['in']} / {r['out']}"]
        return out


def drives(t, path, pin):
    """is input `pin` of as-built leaf `path` (type row t) the `in` port of a row?  Then the open-input check of bind.py leaves it alone; Links stops
    the bind if the row does not really connect it, and bind_verify checks what arrives there"""
    return any(pin == r.get("in") and (path == r.get("via") or path.endswith(f".{r.get('via')}")) for r in t.get(KEY) or [] if isinstance(r, dict))


def verify_maps(plan, leaves):
    """leaves [(partition name, as-built leaf path)] -> ({as-built source pin: new source pin}, {added input pin: source pin}) for bind_verify"""
    types = plan.get("partition_types") or {}
    rows = {p["name"]: types[p["type"]][KEY] for p in plan.get("partitions") or [] if types.get(p.get("type"), {}).get(KEY)}
    new, added = {}, {}
    for part, ap in leaves:
        for r in rows.get(part) or ():
            pre = ap[:-len(r["leaf"])]
            if ap.endswith(r["leaf"]) and (not pre or pre.endswith(".")):
                src = f"{ap}.{r['pin']}[0]"
                new[src] = f"{pre}{r['via']}.{r['out']}[0]"
                added[f"{pre}{r['via']}.{r['in']}[0]"] = src
    return new, added


def wanted(maps, key, want):
    """what bind_verify must find at as-built sink `key`; the stage count of a reader is unchanged"""
    new, added = maps
    if key in added and want is None:
        return ["pin", added[key], 0, False]
    if want and want[0] == "pin" and want[1] in new:
        return ["pin", new[want[1]]] + list(want[2:])
    return want
