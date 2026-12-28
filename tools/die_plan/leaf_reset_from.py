"""leaf_reset_from (QC-REBUILD-A 12-26, opt-in): a hard core's reset pin driven by a reset output of another leaf of the same partition.

partition_types.<t>.leaf_reset_from: [{"load": "io_ucie", "pin": "rst_n", "source": "io_collective.u_io.g_six_five.u_gearbox", "port": "phy_rst_n"}]
Names are the leaf names of the contents rows.  The load pin must be bound to the partition's own reset (rst_n or a reset tap) today, the source must
not have the port in the as-built netlist (it is an added RTL output, usually behind a define).  A row that meets no leaf, two leaves, or a pin that is
not a reset is an error; a type without the key is untouched."""
import re

KEY = "leaf_reset_from"
RESET = re.compile(r"rst_n(_t\d+)?\Z")


class Links:
    def __init__(self, t, tn, error):
        self.tn, self.error, self.rows, self.wires = tn, error, [], []
        for i, r in enumerate(t.get(KEY) or []):
            if not isinstance(r, dict) or set(r) != {"load", "pin", "source", "port"} or not all(isinstance(v, str) and v for v in r.values()):
                error(f"LEAF_RESET_FROM {tn}[{i}]: needs exactly load, pin, source, port")
                continue
            self.rows.append(dict(r, wire=f"w_lrf{i}_{re.sub(r'[^A-Za-z0-9_]', '_', r['port'])}", seen=[]))
        dup = {(r["load"], r["pin"]) for r in self.rows}
        if len(dup) != len(self.rows):
            error(f"LEAF_RESET_FROM {tn}: one pin named twice")

    def apply(self, leaf, conns):
        """conns [(port, expression)] of one leaf -> the same with the linked reset"""
        for r in self.rows:
            if leaf == r["load"]:
                hit = [e for pn, e in conns if pn == r["pin"]]
                if len(hit) != 1 or not RESET.match(hit[0]):
                    self.error(f"LEAF_RESET_FROM {self.tn}: {leaf}.{r['pin']} is bound to {hit or 'nothing'}, not to the partition reset")
                conns = [(pn, r["wire"] if pn == r["pin"] else e) for pn, e in conns]
                r["seen"].append("load")
            if leaf == r["source"]:
                if any(pn == r["port"] for pn, _ in conns):
                    self.error(f"LEAF_RESET_FROM {self.tn}: {leaf}.{r['port']} is already a port of the as-built netlist")
                conns = conns + [(r["port"], r["wire"])]
                r["seen"].append("source")
        return conns

    def finish(self):
        """-> wire declarations; every row must have met exactly one load and one source"""
        for r in self.rows:
            if sorted(r["seen"]) != ["load", "source"]:
                self.error(f"LEAF_RESET_FROM {self.tn}: {r['source']}.{r['port']} -> {r['load']}.{r['pin']} met {r['seen'] or 'no leaf'}")
        return [f"    wire {r['wire']};  // leaf_reset_from {r['source']}.{r['port']} -> {r['load']}.{r['pin']}" for r in self.rows]


def verify_map(plan):
    """{partition name: rows} for bind_verify"""
    types = plan.get("partition_types") or {}
    return {p["name"]: types[p["type"]][KEY] for p in plan.get("partitions") or [] if types.get(p.get("type"), {}).get(KEY)}


def wanted(rows, path, pin, want):
    """what bind_verify must find at as-built leaf `path`.pin: the named source output (0 stages) instead of the partition reset; other pins: want"""
    for r in rows or ():
        pre = path[:-len(r["load"])]
        if pin == r["pin"] and path.endswith(r["load"]) and (not pre or pre.endswith(".")) and want == ["rst", "low"]:
            return ["pin", f"{pre}{r['source']}.{r['port']}[0]", 0, False]
    return want
