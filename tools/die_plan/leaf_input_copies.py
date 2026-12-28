"""leaf_input_copies (QC-REBUILD-A 12-26, opt-in): a leaf input bit with a wide fan-out gets N kept copies of its in-boundary register.

partition_types.<t>.leaf_input_copies: [{"leaf": "io_collective.u_io.u_shared", "pin": "tx_slot[1]", "in": "tx_sel_r", "copies": 19}]
`pin` must read one bit of an in-boundary register (u_bin_<bus>) directly.  Each copy is one kept register on the same d bit and the same clock, so no
cycle is added; copy k drives bit k of `in`.  `in` is an RTL port unknown to the as-built netlist (behind an `ifdef, as for leaf_output_via).  The
original register stays and keeps feeding `pin`.  Copies are instances u_lic<row>_<k>, register r[0][0]: relay_sites can seat them one by one.
bind_verify demands at every bit of `in` the source and the stage count of `pin`.  Anything else than one direct register bit is an error."""
import re

KEY = "leaf_input_copies"
FIELDS = {"leaf": str, "pin": str, "in": str, "copies": int}
KEEP_MODULE = "ot_dp_dly_keep"


def _pin(s):
    m = re.fullmatch(r"([A-Za-z_]\w*)\[(\d+)\]", s)
    return (m[1], int(m[2])) if m else None


class Copies:
    def __init__(self, t, tn, error):
        self.tn, self.error, self.rows = tn, error, []
        for i, r in enumerate(t.get(KEY) or []):
            if not isinstance(r, dict) or set(r) != set(FIELDS) or not all(type(r[k]) is c and r[k] for k, c in FIELDS.items()) or not _pin(r["pin"]) \
                    or not 2 <= r["copies"] <= 1024:
                error(f"LEAF_INPUT_COPIES {tn}[{i}]: needs exactly leaf, pin (name[bit]), in, copies (2..1024)")
                continue
            self.rows.append(dict(r, n=i, seen=0))
        for k in ("in", "pin"):
            if len({(r["leaf"], r[k]) for r in self.rows}) != len(self.rows):
                error(f"LEAF_INPUT_COPIES {tn}: one {k} named twice")

    def apply(self, leaf, bits, conns, body, decl):
        """bits(port) -> the per-bit expressions of one input port of `leaf`; body = the module text so far, holding the in-boundary registers"""
        for r in self.rows:
            if leaf != r["leaf"]:
                continue
            r["seen"] += 1
            pn, b = _pin(r["pin"])
            e = bits(pn)
            m = re.fullmatch(r"(\w+)_q\[(\d+)\]", e[b]) if e and b < len(e) else None
            reg = m and [x for x in body if re.match(rf"\s*ot_dp_ste?\s*#\([^;]*\)\s*u_bin_{re.escape(m[1])}\s*\(\.clk\(clk\),[^;]*"
                                                     rf"\.d\({re.escape(m[1])}(?:\[\d+:0\])?\)[^;]*\.q\({re.escape(m[1])}_q\)", x)]
            if not m or len(reg) != 1:
                self.error(f"LEAF_INPUT_COPIES {self.tn}: {leaf}.{r['pin']} reads {e[b] if e and b < len(e) else 'nothing'}, not one bit of an in-boundary register")
                continue
            if any(p == r["in"] for p, _ in conns):
                self.error(f"LEAF_INPUT_COPIES {self.tn}: {leaf}.{r['in']} is already a port of the as-built netlist")
                continue
            w = f"w_lic{r['n']}"
            decl.append(f"    wire [{r['copies'] - 1}:0] {w};")
            body += [f"    (* keep = \"true\" *) {KEEP_MODULE} #(.W(1), .D(1)) u_lic{r['n']}_{k} (.clk(clk), .d({m[1]}[{m[2]}]), .q({w}[{k}]));"
                     f"  // leaf_input_copies {leaf}.{r['pin']}: copy of u_bin_{m[1]} q[{m[2]}], 0 added cycles" for k in range(r["copies"])]
            conns = conns + [(r["in"], w)]
        return conns

    def finish(self):
        for r in self.rows:
            if r["seen"] != 1:
                self.error(f"LEAF_INPUT_COPIES {self.tn}: leaf {r['leaf']} met {r['seen']} times")


def drives(t, path, pin):
    """is input `pin` of as-built leaf `path` the added port of a row?  Then the open-input check leaves it alone; Copies or bind_verify stop a wrong one"""
    return any(pin == r.get("in") and (path == r.get("leaf") or path.endswith(f".{r.get('leaf')}")) for r in t.get(KEY) or [] if isinstance(r, dict))


def verify_map(plan, leaves):
    """leaves [(partition name, as-built leaf path)] -> {added input pin: the as-built sink it copies}"""
    types = plan.get("partition_types") or {}
    rows = {p["name"]: types[p["type"]][KEY] for p in plan.get("partitions") or [] if types.get(p.get("type"), {}).get(KEY)}
    return {f"{ap}.{r['in']}[{k}]": f"{ap}.{r['pin']}" for part, ap in leaves for r in rows.get(part) or ()
            if ap == r["leaf"] or ap.endswith(f".{r['leaf']}") for k in range(r["copies"])}
