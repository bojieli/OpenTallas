"""ETILE variant of a cut tile (COL-TILES 12-06): which of qbank_S.i_x0 / i_x1 / cfg7_seq.lc is fed by a relay inside the tile."""
import re

VARIANT = {("relay", "relay", "direct"): "ET00", ("relay", "relay", "relay"): "ET01", ("direct", "direct", "direct"): "ET02",
           ("direct", "direct", "relay"): "ET03", ("direct", "relay", "direct"): "ET04"}   # (qbank_S.i_x0, qbank_S.i_x1, cfg7_seq.lc), REDESIGN-COL-H10 etile_diffs.txt


def signature(text):
    """tile bound text -> {i_x0, i_x1, lc: direct (a tile input port feeds the pin) | relay (a member relay does)} and the census variant"""
    out = {}
    for pin, mod in (("i_x0", "dsfd_qbank_S"), ("i_x1", "dsfd_qbank_S"), ("lc", "ot_s81_cfg7_seq")):
        m = re.search(r"%s\s+(?:#\(.*?\)\s*)?\w+\s*\((.*?)\n    \);" % mod, text, re.S)
        c = re.search(r"\.%s\(\{?\s*(\w+)" % pin, m[1]) if m else None
        out[pin] = None if not c else ("direct" if c[1].startswith("i_") else "relay")
    out["variant"] = VARIANT.get((out["i_x0"], out["i_x1"], out["lc"]))
    return out

