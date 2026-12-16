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
Rule C  NET1454 OBS  (S81-NOMOVER 12-16; pv291547b4 shorted M5 on net1454, three col_h9_r2 routes ran on the same view): Rule A emits
        the OBS only for a port it removes or cuts back, and only where the plan carries clock_pin_reconcile.  A cfg7_seq_bfp kit view
        can reach the router with no false port left to strip -- view_lef.repair_cfg7_clock_port deletes it when the macro LEF is
        staged, and some published views never had it -- and then nothing obstructs M5 over the child's own net1454 segment.
        ensure_net1454_obs() / stage_kit_cfg7_obs() add the counted view's OBS rectangle whenever the window is not already covered,
        whatever else happened to the view; idempotent, and recorded in the kit's clock_pin_access.json with both LEF shas.
"""
import json
import re
import sys
from pathlib import Path

WIDE_NM = 96          # a pin of this width or more (M5 track width 48) gets the single centred entry
M6_PITCH, M6_OFF = 64, 32
V5_HALF_NM = 28       # M5 patch reach beyond the via centre away from the pin (ECO: -28 / +80 around the via centre)
PATCH_INTO_PIN_NM = 56  # the patch overlaps the pin edge by this much (ECO: via 24 nm below the pin, patch to +80)

RECEIPT = "clock_pin_access.json"
SCHEMA = "opentallas.clock_pin_access.v1"

# Rule C: the signed cfg7_seq_bfp child routes its own net1454 on M5 at x 4.476 um, y 30.204 .. 30.876 um (core frame).  The counted
# view 020d5e14 keeps that metal out of the parent's reach with one M5 OBS rectangle; `rect_um` is its text, byte for byte.
NET1454 = dict(master="ot_s81_cfg7_seq_bfp", layer="M5", rect_um="4.464 29.365 15.96 30.899",
               x_nm=4476, y0_nm=30204, y1_nm=30876)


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


def _macro_span(text, macro):
    """(MACRO header match, END match) of one MACRO, or None."""
    m = re.compile(r"^[ \t]*MACRO[ \t]+%s[ \t]*$" % re.escape(macro), re.M).search(text)
    if not m:
        return None
    e = re.compile(r"^[ \t]*END[ \t]+%s[ \t]*$" % re.escape(macro), re.M).search(text, m.end())
    return (m, e) if e else None


def obs_rects(text, macro, layer):
    """[(x0, y0, x1, y1) nm] of every OBS RECT of `macro` on `layer`.  POLYGON and other shapes are not read: an uncovered
    verdict from them is a false alarm this module answers with one more rectangle, never with silence."""
    span = _macro_span(text, macro)
    if span is None:
        return None
    lo, hi = span[0].end(), span[1].start()
    out, at = [], lo
    while True:
        m = re.compile(r"^[ \t]*OBS[ \t]*$", re.M).search(text, at, hi)
        if not m:
            return out
        e = re.compile(r"^[ \t]*END[ \t]*$", re.M).search(text, m.end(), hi)
        if not e:
            raise ValueError("OBS without END in MACRO %s" % macro)
        cur = None                                  # LAYER state is per OBS block, never carried into the next one
        for ln in text[m.end():e.start()].splitlines():
            t = ln.replace(";", " ").split()
            if t[:1] == ["LAYER"] and len(t) >= 2:
                cur = t[1]
            elif t[:1] == ["RECT"] and len(t) >= 5 and cur == layer:
                out.append(tuple(round(float(x) * 1000) for x in t[-4:]))
        at = e.end()


def _covers(rects, x, y0, y1):
    """True when the union of `rects` covers the vertical segment x, y0 .. y1 (nm) with no gap."""
    at = y0
    for a, b in sorted((r[1], r[3]) for r in rects if r[0] <= x <= r[2]):
        if a > at:
            break
        at = max(at, b)
        if at >= y1:
            return True
    return at >= y1


def net1454_covered(text, spec=NET1454):
    """True / False for a LEF text that holds the master's MACRO, None when it does not (another macro's file)."""
    rects = obs_rects(text, spec["master"], spec["layer"])
    if rects is None:
        return None
    return _covers(rects, spec["x_nm"], spec["y0_nm"], spec["y1_nm"])


def false_clk_port(text, spec=NET1454, pin="clk[0]"):
    """True when the master still advertises the blanket M5 rectangle spec["rect_um"] as a PORT of `pin`, None when the file holds
    no such MACRO / no such PIN.

    That rectangle is the CFG7-CLOCK-OPEN defect (105 held S81 databases, COUNT-DO-NOT-COUNT.tsv, marked 12-08/12-10): a router
    may contact the blanket port anywhere -- on the macro's VDD M5 strap, for instance -- and never reach the real clk stub at
    15.108 30.0 15.156 30.48, so the clock reads as connected in the abstract and is open in the die.  view_lef.repair_cfg7_clock_port
    deletes it when staging, but only on the staged copy and only when exactly one real and one false port are present.  Rule C's
    OBS does NOT cure this: an OBS does not stop the router targeting a PIN it is told is clk, and net1454_covered reads only OBS
    rects, so without this check the lint would pass a view that is still open."""
    span = _macro_span(text, spec["master"])
    if span is None:
        return None
    try:                                              # the macro's own body, so another MACRO's clk[0] is never read
        body = _port_blocks(text[span[0].end():span[1].start()], pin).group(2)
    except ValueError:
        return None
    want = tuple(float(v) for v in spec["rect_um"].split())
    for port in re.finditer(r"^[ \t]*PORT[ \t]*\n(.*?)^[ \t]*END[ \t]*(?:\n|$)", body, re.M | re.S):
        m = re.fullmatch(r"\s*LAYER\s+%s\s*;\s*RECT\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*;\s*" % spec["layer"], port[1])
        if m and tuple(float(v) for v in m.groups()) == want:
            return True
    return False


def ensure_net1454_obs(text, spec=NET1454):
    """Rule C: -> (text, dict(covered_before, added, covered_after)).  Adds the counted view's OBS rectangle only when the
    window is not already covered, so a second call changes nothing."""
    before = net1454_covered(text, spec)
    if before is None:
        raise ValueError("no MACRO %s" % spec["master"])
    if before:
        return text, dict(covered_before=True, added=False, covered_after=True)
    new = _add_obs(text, [(spec["layer"], "RECT %s ;" % spec["rect_um"])], _macro_span(text, spec["master"])[0].end())
    if not net1454_covered(new, spec):
        raise ValueError("%s: OBS %s %s does not cover the net1454 window" % (spec["master"], spec["layer"], spec["rect_um"]))
    return new, dict(covered_before=False, added=True, covered_after=True)


def stage_kit_cfg7_obs(kd, lefs, sources=None, spec=NET1454, receipt=RECEIPT):
    """kit step (gen_phys, unconditional): Rule C on every staged view of the master, in place.  Idempotent.

    lefs = {master: staged kd/macros/<file>.lef}, as gen_phys staged them; entries for another master are ignored.
    sources = {master: the resolved source the staged copy came from}: its path AND its sha256 are recorded (source_lef,
    source_sha256), so a kit says which bytes it took.  The same repo-relative view path holds different bytes in different
    design trees (pin_eol_fix_views_1129/..._4af60998 is 4af60998 in one tree and 6e0fd4d7 in another), and nothing else in the
    kit names the LEF it staged.  lef_sha256_before is NOT a substitute: the staged copy is already past
    view_lef.repair_cfg7_clock_port, so both trees record the same post-repair sha under the same path.
    -> receipt rows (also merged into kd/<receipt> under "net1454_obs", keeping any Rule A rows already there)."""
    import hashlib
    rows = []
    for master, lef in sorted(lefs.items()):
        if master != spec["master"]:
            continue
        lef = Path(lef)
        if not lef.is_file():
            raise ValueError("cfg7 net1454 OBS: no staged view %s" % lef)
        text = lef.read_text()
        before = hashlib.sha256(text.encode()).hexdigest()
        new, rep = ensure_net1454_obs(text, spec)
        after = hashlib.sha256(new.encode()).hexdigest()
        if after != before:
            lef.write_text(new)
        # The staged copy is already past view_lef.repair_cfg7_clock_port, so lef_sha256_before is a POST-REPAIR sha and is the
        # same in every tree -- it cannot say which bytes the kit took.  Hash the RESOLVED SOURCE instead: that is the only value
        # that distinguishes 4af60998 from 6e0fd4d7 under the one repo-relative path (CFG7-NET1454 review 12-16, blocker 2).
        src = (sources or {}).get(master)
        src_sha = None
        if src and Path(src).is_file():
            src_sha = hashlib.sha256(Path(src).read_bytes()).hexdigest()
        rows.append(dict(master=master, lef=lef.name, source_lef=str(src or ""), source_sha256=src_sha,
                         layer=spec["layer"], rect_um=spec["rect_um"],
                         window_nm=[spec["x_nm"], spec["y0_nm"], spec["y1_nm"]],
                         lef_sha256_before=before, lef_sha256_after=after, **rep))
    if rows:
        f = Path(kd) / receipt
        rec = json.loads(f.read_text()) if f.is_file() else dict(schema=SCHEMA)
        rec["net1454_obs"] = rows
        f.write_text(json.dumps(rec, indent=1) + "\n")
    return rows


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


def stage_kit(kd, masters, receipt=RECEIPT):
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
    f = Path(kd) / receipt
    rec = json.loads(f.read_text()) if f.is_file() else dict(schema=SCHEMA)
    rec["rows"] = rows                              # keeps a Rule C "net1454_obs" block already in the receipt
    f.write_text(json.dumps(rec, indent=1) + "\n")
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
    n = sub.add_parser("net1454-obs", help="Rule C: report (default) or write a view with the M5 OBS over the cfg7 net1454 window")
    n.add_argument("--lef", required=True)
    n.add_argument("--out", help="write the ensured view here (omit: report only, exit 1 when uncovered)")
    a = ap.parse_args(argv)
    if a.cmd == "net1454-obs":
        text = Path(a.lef).read_text()
        covered = net1454_covered(text)
        if covered is None:
            raise SystemExit("%s does not hold MACRO %s" % (a.lef, NET1454["master"]))
        if not a.out:
            print("CLOCK-PIN-ACCESS net1454 %s covered=%s" % (a.lef, covered))
            return 0 if covered else 1
        if Path(a.out).resolve() == Path(a.lef).resolve():
            raise SystemExit("output must be a separate derived view")
        new, rep = ensure_net1454_obs(text)
        Path(a.out).write_text(new)
        print("CLOCK-PIN-ACCESS net1454", json.dumps(rep))
        return 0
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
