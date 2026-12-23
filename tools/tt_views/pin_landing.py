#!/usr/bin/env python3
"""pin_landing: a pin view that offers only the LEGAL landing positions of a via on a wide macro pin (S81-COLUMNS-1222).

Why: V4.M5.AUX.2 ("V4 must be as wide as M5 perpendicular to the M5 length", merged deck on the REAL metal) flags a 24 nm V4 that lands
CENTRED on the 120 nm M5 box of ot_s81_sstn_base566 pin ck.  A V4 flush with the box edge (pin-local x 0..24 or 96..120) passes.  Measured
12-23: 176 of 209 sstn instances in 68 S81 columns land centred (x=60), 33 land flush; the markers sit exactly on the centred ones.
What: the pin keeps only the legal pieces; the cut-out strip (the part of the real box that no via may use) is NOT dropped: it becomes an
OBS rectangle on the pin layer AND on the cut layer, so no other wire can be placed over real metal and no cut can land on the strip.
Check (`check_landing`): pin pieces + OBS strip on the pin layer cover EXACTLY the original rectangle, the pieces are the legal ones only,
and the cut layer has an OBS over the strip.  The macro itself stays unchanged (view only).

Rules file: pin_landing_rules.json  {macro: [{"pin","layer","cut_layer","legal_um":[[x0,x1],...]}]}, x relative to the pin rectangle's
left edge, the rectangle must be one RECT on the layer (else the rule refuses: never guesses).
"""
import json
import re
from pathlib import Path

RULES = Path(__file__).resolve().parent / "pin_landing_rules.json"
_RECT = re.compile(r"^(\s*)RECT\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*;\s*$")


class LandingError(Exception):
    pass


def _n(v):
    return int(round(float(v) * 1000))


def _s(n):
    return f"{n / 1000:.3f}"


def load_rules(path=None):
    return json.loads(Path(path or RULES).read_text())


def _pin_block(lines, pin):
    start = next((i for i, l in enumerate(lines) if re.match(rf"^\s*PIN\s+{re.escape(pin)}\s*$", l)), None)
    if start is None:
        raise LandingError(f"pin {pin} not in the LEF")
    end = next(i for i in range(start + 1, len(lines)) if re.match(rf"^\s*END\s+{re.escape(pin)}\s*$", lines[i]))
    return start, end


def _layer_rects(lines, lo, hi, layer):
    """[(line index, (x0,y0,x1,y1) in nm)] of the RECTs of LAYER inside lines[lo:hi]"""
    cur, out = None, []
    for i in range(lo, hi):
        m = re.match(r"^\s*LAYER\s+(\S+)\s*;", lines[i])
        if m:
            cur = m.group(1)
            continue
        m = _RECT.match(lines[i])
        if m and cur == layer:
            out.append((i, tuple(_n(m.group(k)) for k in range(2, 6))))
    return out


def apply_rule(text, macro_name, rule):
    """-> (new text, receipt).  Raises LandingError when the pin does not look exactly as the rule expects."""
    lines = text.split("\n")
    pin, layer, cut = rule["pin"], rule["layer"], rule["cut_layer"]
    lo, hi = _pin_block(lines, pin)
    rects = _layer_rects(lines, lo, hi, layer)
    if len(rects) != 1:
        raise LandingError(f"pin {pin}: {len(rects)} {layer} rectangles, the rule needs exactly 1")
    idx, (x0, y0, x1, y1) = rects[0]
    legal = sorted((x0 + _n(a), x0 + _n(b)) for a, b in rule["legal_um"])
    if not legal or legal[0][0] < x0 or legal[-1][1] > x1 or any(a >= b for a, b in legal) or any(
            legal[k][1] > legal[k + 1][0] for k in range(len(legal) - 1)):
        raise LandingError(f"pin {pin}: legal ranges {rule['legal_um']} do not fit the rectangle {x0}..{x1}")
    strips, pos = [], x0
    for a, b in legal:
        if a > pos:
            strips.append((pos, a))
        pos = b
    if pos < x1:
        strips.append((pos, x1))
    ind = _RECT.match(lines[idx]).group(1)
    lines[idx:idx + 1] = [f"{ind}RECT  {_s(a)} {_s(y0)} {_s(b)} {_s(y1)} ;" for a, b in legal]
    obs = [i for i, l in enumerate(lines) if re.match(r"^\s*OBS\s*$", l)]
    add = []
    for lay in (layer, cut):
        add.append(f"    LAYER {lay} ;")
        add += [f"      RECT  {_s(a)} {_s(y0)} {_s(b)} {_s(y1)} ;" for a, b in strips]
    if obs:
        o = obs[-1]
        e = next(i for i in range(o + 1, len(lines)) if re.match(r"^\s*END\s*$", lines[i]))
        lines[e:e] = add
    else:
        e = next(i for i in range(len(lines) - 1, -1, -1) if re.match(rf"^\s*END\s+{re.escape(macro_name)}\s*$", lines[i]))
        lines[e:e] = ["  OBS"] + add + ["  END"]
    new = "\n".join(lines)
    return new, dict(pin=pin, layer=layer, cut_layer=cut, original=[x0, y0, x1, y1], pieces=legal, obs_strips=strips)


def check_landing(old_text, new_text, macro_name, rule):
    """-> list of problems ([] = ok): the new view still covers the original box with pin pieces + OBS, offers only the legal
    landings, and blocks the cut layer over the strip."""
    bad = []
    pin, layer, cut = rule["pin"], rule["layer"], rule["cut_layer"]
    ol, nl = old_text.split("\n"), new_text.split("\n")
    olo, ohi = _pin_block(ol, pin)
    (_, (x0, y0, x1, y1)), = _layer_rects(ol, olo, ohi, layer)
    lo, hi = _pin_block(nl, pin)
    pieces = sorted(r for _, r in _layer_rects(nl, lo, hi, layer))
    want = sorted((x0 + _n(a), y0, x0 + _n(b), y1) for a, b in rule["legal_um"])
    if pieces != [tuple(w) for w in want]:
        bad.append(f"pin pieces {pieces} != legal {want}")
    obs_i = [i for i, l in enumerate(nl) if re.match(r"^\s*OBS\s*$", l)]
    if not obs_i:
        return bad + ["no OBS block"]
    end = next(i for i in range(obs_i[-1] + 1, len(nl)) if re.match(r"^\s*END\s*$", nl[i]))
    def over(lay, a, b):
        return [r for _, r in _layer_rects(nl, obs_i[-1], end, lay) if r[1] <= y0 and r[3] >= y1 and r[0] <= a and r[2] >= b]
    cov, pos = [], []
    for _, r in _layer_rects(nl, obs_i[-1], end, layer):
        if r[1] <= y0 and r[3] >= y1 and r[0] < x1 and r[2] > x0:
            cov.append((max(r[0], x0), min(r[2], x1)))
    cov += [(p[0], p[2]) for p in pieces]
    cov.sort()
    pos = x0
    for a, b in cov:
        if a > pos:
            bad.append(f"{layer} hole {pos}..{a} in the original box {x0}..{x1}: metal hidden")
            break
        pos = max(pos, b)
    if pos < x1:
        bad.append(f"{layer} not covered {pos}..{x1}")
    for a, b in ((p, q) for p, q in _gaps([(p[0], p[2]) for p in pieces], x0, x1)):
        if not over(cut, a, b):
            bad.append(f"no {cut} OBS over the strip {a}..{b}")
    return bad


def _gaps(spans, x0, x1):
    out, pos = [], x0
    for a, b in sorted(spans):
        if a > pos:
            out.append((pos, a))
        pos = max(pos, b)
    if pos < x1:
        out.append((pos, x1))
    return out


def apply_file(lef_path, macro_name, rules=None):
    """rewrite the LEF in place when the macro has rules -> receipt list ([] = none); a rule that does not fit raises."""
    rules = load_rules() if rules is None else rules
    rl = rules.get(macro_name)
    if not rl:
        return []
    p = Path(lef_path)
    old = p.read_text(errors="replace")
    text, rec = old, []
    for rule in rl:
        text, r = apply_rule(text, macro_name, rule)
        bad = check_landing(old, text, macro_name, rule)
        if bad:
            raise LandingError("; ".join(bad))
        r["check"] = "ok"
        rec.append(r)
    tmp = p.with_name("." + p.name + ".landing")
    tmp.write_text(text)
    tmp.replace(p)
    return rec
