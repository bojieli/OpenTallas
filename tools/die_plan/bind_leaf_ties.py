"""bind_leaf_ties.py: constants for a NEW static select input of an as-built leaf, driven at the parent as a declared strap (TXDP-SEL 2026-12-25).

Opt-in: asbuilt.leaf_ties = [{"path": "d2d_rom", "port": "txdp_sel", "width": 32, "value": "32'h15011213",
                              "equals_param": "TXDP", "byte_max_param": "TXDP_MAX",
                              "image": {"file": "<pair image .svh>", "symbol": "D2D_TXDP_C"}}]
Absent = no effect.  The as-built netlist is older than the select port, so the instance has no such pin.  apply() adds it with literal bits before the
drivers are built; the port must also be a declared strap (asbuilt.straps) and an approved ID input of the leaf (parent_id_straps), otherwise the bind
reports TIED / a parent ID gap as for any other constant.  errors() runs after the parameter hooks: the tie, the delay the bind derived (equals_param) and
the pair image must be the same number, and no byte may be 0 or above byte_max_param (above it the port would never capture)."""
import param_expect as PE

KEYS = {"path", "port", "width", "value", "equals_param", "byte_max_param", "image", "note"}
NEED = ("path", "port", "width", "value", "equals_param", "byte_max_param", "image")


def rows(B):
    out = []
    for r in B.ab.get("leaf_ties") or []:
        who = f"LEAF_TIE {r.get('path')}.{r.get('port')}"
        if set(r) - KEYS or not all(r.get(k) for k in NEED):
            raise ValueError(f"{who}: malformed row {sorted(r)}")
        w, v = r["width"], PE.as_int(r["value"])
        if type(w) is not int or w < 8 or w % 8 or v >= 1 << w:
            raise ValueError(f"{who}: the value does not fit {w} bits (whole bytes)")
        out.append((who, r, w, v))
    return out


def apply(B):
    """before the drivers/loads are built"""
    cells = {}
    for c in B.F.cells:
        cells.setdefault(c.path, []).append(c)
    for who, r, w, v in rows(B):
        hit = cells.get(r["path"], [])
        if len(hit) != 1 or hit[0].kind != "leaf":
            raise ValueError(f"{who}: {len(hit)} leaves with this path, expected one")
        c = hit[0]
        if r["port"] in c.ports:
            raise ValueError(f"{who}: the as-built instance already connects this port")
        if not B.R.is_strap(f"{r['path']}.{r['port']}"):
            raise ValueError(f"{who}: not a declared strap (asbuilt.straps)")
        c.ports[r["port"]] = [str((v >> i) & 1) for i in range(w)]
        c.dirs[r["port"]] = "input"


def errors(B):
    """after the parameter hooks; B.leaf_ties gets the receipt"""
    out, B.leaf_ties = [], []
    for who, r, w, v in rows(B):
        rec = dict(path=r["path"], port=r["port"], tie=v)
        try:
            c = B.F.cells[B.cell_index()[r["path"]]]
            rec["bound"] = PE.as_int(c.params[r["equals_param"]])
            rec["max"] = PE.as_int(c.params[r["byte_max_param"]])
            rec["image"], rec["image_sha256"] = PE.image_value(B.base, r["image"])
        except (OSError, KeyError, TypeError, ValueError) as e:
            out.append(f"{who}: {type(e).__name__} {e}")
            continue
        b = [(v >> (8 * i)) & 255 for i in range(w // 8)]
        bad = [f"byte {i} = {x} is outside 1..{rec['max']}" for i, x in enumerate(b) if not 1 <= x <= rec["max"]]
        if len({rec["tie"], rec["bound"], rec["image"]}) != 1:
            bad.append("values differ: " + ", ".join(f"{k} 0x{rec[k]:x}" for k in ("tie", "bound", "image")))
        rec["ok"] = not bad
        out += [f"{who}: {x}" for x in bad]
        B.leaf_ties.append(rec)
    if B.leaf_ties or out:
        print(f"bind: LIST LEAF-TIES {len(B.leaf_ties)} tie(s), {len(out)} error(s): {B.leaf_ties}", flush=True)
    return out
