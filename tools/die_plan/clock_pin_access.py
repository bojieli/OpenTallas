#!/usr/bin/env python3
"""clock_pin_access.py: clock-pin access rules of a hard-core view (BFTILE: clk_c5 / clk_c6 ECO, generic form).

Rule A  RECONCILE  (cfg7_seq_bfp: the bound LEF advertised an extra 11.496 x 1.534 um M5 port the signed child does not have; the
        parent clock net landed on it, i.e. on a contact the child's routed net988 occupies).  A PORT rectangle of a clock pin on a
        layer for which the signed child ODB has pin shapes is kept only as the real BTerm shape: a rectangle equal to / inside a
        real shape stays, one that covers a real shape is cut back to it, one that touches none is removed; the cut-off / removed
        rectangle is emitted as OBS on the same layer (the signed child's own net runs there: cfg7_seq_bfp net1454 M5, as the counted
        view 020d5e14 carries).  Layers without real shapes (upper metals of an advertised stack) are never touched.
            clock_pin_access.py reconcile --lef in.lef --pins pins.json --out out.lef [--pin NAME ...]
        pins.json = {"pin": {"pin": [[layer, x0, y0, x1, y1] nm, ...]}} (the signed child BTerm shapes; build5 cfg_clock_pin.json shape).
Rule B  ENTRY  (clk_c6 -> sstn_base566 ck: M5 pin 0.120 x 0.480 um, wider than the 0.048 M5 track width): ONE entry, centred on the
        pin's width: the V5 stands at the pin's centre x, on the M6 track nearest the pin centre that is not blocked; an M5 patch of
        the pin width bridges the V5 to the pin when the track lies outside the pin's span.  plan_entry() is the pure planner; the
        caller supplies blocked(track_y) (PG stripe / other metal on the M6 track), the planner never invents free space.
"""
import json
import re
import sys
from pathlib import Path

WIDE_NM = 96          # a pin of this width or more (M5 track width 48) gets the single centred entry
M6_PITCH, M6_OFF = 64, 32
V5_HALF_NM = 28       # M5 patch reach beyond the via centre away from the pin (ECO: -28 / +80 around the via centre)
PATCH_INTO_PIN_NM = 56  # the patch overlaps the pin edge by this much (ECO: via 24 nm below the pin, patch to +80)


def _port_blocks(text, pin):
    m = re.search(r"^(\s*)PIN\s+%s\s*$(.*?)^\s*END\s+%s\s*$" % (re.escape(pin), re.escape(pin)), text, re.M | re.S)
    if not m:
        raise ValueError("no PIN %s" % pin)
    return m


def reconcile_pin(text, pin, shapes):
    """-> (new text, report).  shapes = [[layer, x0, y0, x1, y1] nm]"""
    m = _port_blocks(text, pin)
    body = m.group(2)
    real = {}
    for layer, x0, y0, x1, y1 in shapes:
        real.setdefault(layer, []).append((x0, y0, x1, y1))
    layer = None
    out, rep, obs = [], dict(kept=0, cut=0, removed=0), []
    for ln in body.splitlines(keepends=True):
        s = ln.split()
        if s[:1] == ["LAYER"]:
            layer = s[1]
        if s[:1] == ["RECT"] and layer in real:
            v = [round(float(x) * 1000) for x in s[-5:-1]]
            ov = [r for r in real[layer] if v[0] < r[2] and r[0] < v[2] and v[1] < r[3] and r[1] < v[3]]
            inside = any(v[0] >= r[0] and v[1] >= r[1] and v[2] <= r[2] and v[3] <= r[3] for r in real[layer])
            if inside:
                rep["kept"] += 1
                out.append(ln)
            elif ov:
                rep["cut"] += 1
                obs.append((layer, ln))
                pre = ln[:ln.index("RECT")]
                mask = " ".join(s[1:-5]) + " " if s[1:-5] else ""
                for r in ov:
                    out.append("%sRECT %s%.3f %.3f %.3f %.3f ;\n" % (pre, mask, r[0] / 1000, r[1] / 1000, r[2] / 1000, r[3] / 1000))
            else:
                rep["removed"] += 1
                obs.append((layer, ln))
            continue
        out.append(ln)
    if not any(re.match(r"\s*RECT", l) for l in out):
        raise ValueError("pin %s would have no geometry left" % pin)
    return _add_obs(text[:m.start(2)] + "".join(out) + text[m.end(2):], obs, m.start(2)), rep


def _add_obs(text, obs, at_pin):
    """the false port area is still metal the router must not land on (the signed child's own net runs under it: cfg7_seq_bfp
    net1454 M5): every removed / cut-back port rectangle is emitted as OBS on the same layer, as the counted view 020d5e14 has
    (OBS M5 4.464 29.365 15.96 30.899).  Appended to the OBS block of the MACRO that holds the pin (created before that macro's
    END when it has none); a rectangle already in that OBS block on the same layer is not added twice."""
    if not obs:
        return text
    ms = list(re.finditer(r"^[ \t]*MACRO[ \t]+(\S+)[ \t]*$", text[:at_pin], re.M))
    if not ms:
        raise ValueError("no MACRO header before the pin")
    name = ms[-1].group(1)
    me = re.compile(r"^[ \t]*END[ \t]+%s[ \t]*$" % re.escape(name), re.M).search(text, at_pin)
    if not me:
        raise ValueError("no END %s" % name)
    lo, hi = ms[-1].end(), me.start()
    m = re.compile(r"^[ \t]*OBS[ \t]*$", re.M).search(text, lo, hi)
    if m:
        e = re.compile(r"^[ \t]*END[ \t]*$", re.M).search(text, m.end(), hi)
        if not e:
            raise ValueError("OBS without END")
        at, head, tail, have = e.start(), "", "", text[m.end():e.start()]
    else:
        at, have, head, tail = hi, "", "  OBS\n", "  END\n"
    have_rects, layer = set(), None
    for ln in have.splitlines():
        t = ln.replace(";", " ").split()
        if t[:1] == ["LAYER"]:
            layer = t[1]
        elif t[:1] == ["RECT"] and len(t) >= 5:
            have_rects.add((layer, tuple(round(float(x) * 1000) for x in t[-4:])))
    add = ""
    for layer, ln in obs:
        t = ln.replace(";", " ").split()
        key = (layer, tuple(round(float(x) * 1000) for x in t[-4:]))
        if key in have_rects:
            continue
        have_rects.add(key)
        add += "    LAYER %s ;\n      RECT %s ;\n" % (layer, " ".join(t[1:]))
    return text[:at] + head + add + tail + text[at:] if add else text


def plan_entry(pin_rect, blocked, wide_nm=WIDE_NM, pitch=M6_PITCH, off=M6_OFF, search=8):
    """pin_rect (x0, y0, x1, y1) nm of a vertical-layer (M5) clock pin -> None when the pin is not wide, else
    dict(via=(x, y), patch=(x0, y0, x1, y1) or None, track_y).  blocked(y) says the M6 track at y cannot take the entry."""
    x0, y0, x1, y1 = pin_rect
    if x1 - x0 < wide_nm:
        return None
    cx, cy = (x0 + x1) // 2, (y0 + y1) / 2
    k0 = round((cy - off) / pitch)
    for d in sorted(range(-search, search + 1), key=lambda d: (abs(k0 + d) * pitch + off - cy) ** 2):
        y = off + (k0 + d) * pitch
        if blocked(y):
            continue
        patch = None
        if not (y0 <= y <= y1):                                         # track beside the pin: M5 patch bridges to the pin edge
            lo, hi = (y - V5_HALF_NM, y0 + PATCH_INTO_PIN_NM) if y < y0 else (y1 - PATCH_INTO_PIN_NM, y + V5_HALF_NM)
            patch = (x0, lo, x1, hi)
        return dict(via=(cx, int(y)), patch=patch, track_y=int(y))
    raise ValueError("no unblocked M6 track within %d steps of the pin" % search)


def stage_kit(kd, masters, receipt="clock_pin_access.json"):
    """kit step (gen_phys, opt-in plan type key clock_pin_reconcile {master: pins.json}): Rule A on the staged kd/macros/<master>.lef,
    in place.  Idempotent.  -> receipt rows"""
    import hashlib
    rows = []
    for master, pins_path in sorted(masters.items()):
        lef = Path(kd) / "macros" / (master + ".lef")
        if not lef.is_file():
            raise ValueError("clock_pin_reconcile: no staged view macros/%s.lef" % master)
        pins = json.loads(Path(pins_path).read_text())
        text = lef.read_text()
        before = hashlib.sha256(text.encode()).hexdigest()
        reps = {}
        for name in sorted(pins):
            text, reps[name] = reconcile_pin(text, name, pins[name]["pin"])
        after = hashlib.sha256(text.encode()).hexdigest()
        if after != before:
            lef.write_text(text)
        rows.append(dict(master=master, pins_file=str(pins_path), pins_sha256=hashlib.sha256(Path(pins_path).read_bytes()).hexdigest(),
                         lef_sha256_before=before, lef_sha256_after=after, pins=reps))
    (Path(kd) / receipt).write_text(json.dumps(dict(schema="opentallas.clock_pin_access.v1", rows=rows), indent=1) + "\n")
    return rows


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("reconcile")
    r.add_argument("--lef", required=True)
    r.add_argument("--pins", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--pin", action="append")
    a = ap.parse_args(argv)
    if Path(a.out).resolve() == Path(a.lef).resolve():
        raise SystemExit("output must be a separate derived view")
    text = Path(a.lef).read_text()
    pins = json.load(open(a.pins))
    for name in a.pin or sorted(pins):
        text, rep = reconcile_pin(text, name, pins[name]["pin"])
        print("CLOCK-PIN-ACCESS", name, rep)
    Path(a.out).write_text(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
