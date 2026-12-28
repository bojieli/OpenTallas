"""param_expect.py: named leaf parameters that must have exactly the expected value after the die's param_regen hook (QC-REBUILD-A 12-25, COORD: TXDP of the QC glue).

Opt-in: asbuilt.param_regen.expect = [{"path": "d2d_rom", "param": "TXDP", "value": "32'h15011213",
                                       "image": {"file": "<calendar image .svh>", "symbol": "D2D_TXDP_C"}}, ...]
Absent = no effect.  Three values have to agree: the one the bind derived from the landed stages, the one the die owner names (value) and the
localparam of the calendar image (image, optional; file absolute or relative to the source tree).  Runs after regen_params in every case, also when the
hook failed and its parameters stayed at the module defaults (that alone can be advisory).  A missing leaf, parameter, file or symbol is an error too."""
import hashlib
import re
from pathlib import Path

KEYS = {"path", "param", "value", "image", "note"}
_LIT = re.compile(r"^(?:(\d+)?\s*'\s*[sS]?([hHdDbB])\s*)?([0-9a-fA-F_]+)$")


def as_int(v):
    """a Verilog constant (32'h1501_1213, 'd5, 7, yosys bit string) as an int; ValueError when it is none"""
    s = str(v).strip().strip('"').strip()
    m = _LIT.match(s)
    if not m:
        raise ValueError(f"not a constant: {v!r}")
    base = {"h": 16, "d": 10, "b": 2, None: 10}[m[2].lower() if m[2] else None]
    digits = m[3].replace("_", "")
    if m[2] is None and len(digits) >= 32 and set(digits) <= {"0", "1"}:
        base = 2                                     # yosys writes sized parameters as a bit string
    return int(digits, base)


def image_value(base, image):
    """(value, sha256) of localparam image["symbol"] in image["file"]"""
    f = Path(image["file"])
    f = f if f.is_absolute() else Path(base) / f
    raw = f.read_bytes()
    text = re.sub(r"//[^\n]*|/\*.*?\*/", " ", raw.decode(), flags=re.S)
    hits = re.findall(r"\b(?:localparam|parameter)\b[^;=]*\b" + re.escape(image["symbol"]) + r"\s*=\s*([^;,]+)", text)
    if len(hits) != 1:
        raise ValueError(f"{image['symbol']} is defined {len(hits)} times in {f}")
    return as_int(hits[0]), hashlib.sha256(raw).hexdigest()


def errors(B):
    """the PARAM_EXPECT errors of a binder; B.param_expect gets the receipt, one row per expected parameter"""
    rows = (B.ab.get("param_regen") or {}).get("expect") or []
    out, B.param_expect = [], []
    for r in rows:
        who = f"PARAM_EXPECT {r.get('path')}.{r.get('param')}"
        if set(r) - KEYS or not all(r.get(k) for k in ("path", "param", "value")):
            out.append(f"{who}: malformed row {sorted(r)}")
            continue
        rec = dict(path=r["path"], param=r["param"])
        try:
            rec["named"] = as_int(r["value"])
            if r.get("image"):
                rec["image"], rec["image_sha256"] = image_value(B.base, r["image"])
            ci = B.cell_index().get(r["path"])
            if ci is None:
                raise ValueError("no such leaf")
            c = B.F.cells[ci]
            if r["param"] not in c.params:
                raise ValueError("the bind set no value (the parameter hook failed or does not know it)")
            rec["bound"] = as_int(c.params[r["param"]])
        except (OSError, KeyError, TypeError, ValueError) as e:
            out.append(f"{who}: {e}")
            continue
        vals = {k: rec[k] for k in ("bound", "named", "image") if k in rec}
        rec["ok"] = len(set(vals.values())) == 1
        if not rec["ok"]:
            out.append(f"{who}: values differ: " + ", ".join(f"{k} 0x{v:x}" for k, v in vals.items()))
        B.param_expect.append(rec)
    if rows:
        print(f"bind: LIST PARAM-EXPECT {len(rows)} expected parameter(s), {len(out)} error(s): {B.param_expect}", flush=True)
    return out
