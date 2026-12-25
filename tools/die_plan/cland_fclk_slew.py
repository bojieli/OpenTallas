#!/usr/bin/env python3
"""TOOL-CLANDLIB/slew 12-03: static precheck of the forwarded clocks at hard clock-landing macros, from a kit's planned
positions (land_slots.json, io.tcl, macro_place.tcl, macros/<master>.lef).  The chain on a long port -> macro fclk pin net
is built by the stock CTS (TritonCTS -repair_clock_nets); cland_fclk_slew.tcl (end of cts_post.tcl) checks the slew it
leaves, fail closed.  This precheck names, before any run, the nets that depend on that repair, and refuses a kit whose
CTS recipe drops it while a bare net would be over the limit.

Bare-wire slew model, fitted on the nine placed KV HG kits (TT, calibrated placement RC): slew ~= BARE_K * len^2
(303 um 538 ps, 275 um 476 ps, 229 um 336 ps, 217 um 312 ps, 110 um 82 ps).

    python3 tools/die_plan/cland_fclk_slew.py KITDIR [KITDIR ...]
"""
import json
import re
import shutil
import sys
from pathlib import Path

HOOK = "cland_fclk_slew.tcl"
LIMIT_PS = 320.0       # OT_PLACE_MAX_TRANSITION
BARE_K = 0.0065        # ps / um^2


def bare_slew(length_um):
    return BARE_K * length_um * length_um


def placed_xy(x, y, w, h, orient, px, py):
    """die position of macro-local point (px, py) for a master w x h placed with lower-left (x, y)"""
    t = {"R0": (px, py), "MX": (px, h - py), "MY": (w - px, py), "R180": (w - px, h - py),
         "R90": (h - py, px), "R270": (py, w - px), "MXR90": (py, px), "MYR90": (h - py, w - px)}
    dx, dy = t[orient]
    return x + dx, y + dy


def lef_pin(lef_text, pin):
    """((w, h), (x, y) centre of the first RECT of PIN pin) or None"""
    size = re.search(r"\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)", lef_text)
    m = re.search(r"\bPIN\s+" + re.escape(pin) + r"\s*\n(.*?)\bEND\s+" + re.escape(pin) + r"\s*\n", lef_text, re.S)
    if not size or not m:
        return None
    r = re.search(r"\bRECT\s+(?:MASK\s+\d+\s+)?([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)", m[1])
    if not r:
        return None
    x0, y0, x1, y1 = map(float, r.groups())
    return (float(size[1]), float(size[2])), ((x0 + x1) / 2, (y0 + y1) / 2)


def _unbrace(s):
    return s.strip("{}").replace("\\", "")


def ports(io_tcl):
    """{port without [0]: (x, y)} of every place_pin"""
    out = {}
    for m in re.finditer(r"^place_pin\s+-pin_name\s+(\{[^}]*\}|\S+)\s.*?-location\s+\{\s*([\d.-]+)\s+([\d.-]+)\s*\}", io_tcl, re.M):
        out[re.sub(r"\[0\]$", "", _unbrace(m[1]))] = (float(m[2]), float(m[3]))
    return out


def places(macro_tcl):
    """{instance: (x, y, orient)} of every place_macro"""
    out = {}
    for m in re.finditer(r"place_macro\s+-macro_name\s+(\{[^}]*\}|\S+)\s+-location\s+\{\s*([\d.-]+)\s+([\d.-]+)\s*\}\s+-orientation\s+(\w+)", macro_tcl):
        out[_unbrace(m[1])] = (float(m[2]), float(m[3]), m[4])
    return out


def hard_rows(land_slots):
    return [(b, v) for b, v in sorted(((land_slots or {}).get("buses") or {}).items())
            if isinstance(v, dict) and v.get("form") == "hard_child" and v.get("port") == "d"
            and v.get("clock_port") == "fclk_in_" + b]   # not the ring_start copies (cland_fclk_target.hard_rows)


def plan(kd, land_slots=None):
    """one dict per hard cland forwarded clock: bus, inst, port, len_um (None = positions unreadable), bare_ps"""
    kd = Path(kd)
    if land_slots is None:
        f = kd / "land_slots.json"
        land_slots = json.loads(f.read_text()) if f.is_file() else {}
    rows = hard_rows(land_slots)
    if not rows:
        return []
    read = lambda n: (kd / n).read_text() if (kd / n).is_file() else ""
    pp, mp = ports(read("io.tcl")), places(read("macro_place.tcl"))
    out = []
    for bus, v in rows:
        r = dict(bus=bus, inst=v["instance"], port=v["clock_port"], len_um=None, bare_ps=None)
        lef = kd / "macros" / (v["master"] + ".lef")
        lp = lef_pin(lef.read_text(), v.get("clock_pin", "fclk")) if lef.is_file() else None
        if lp and v["instance"] in mp and v["clock_port"] in pp:
            (w, h), (px, py) = lp
            x, y, o = mp[v["instance"]]
            qx, qy = placed_xy(x, y, w, h, o, px, py)
            bx, by = pp[v["clock_port"]]
            length = abs(qx - bx) + abs(qy - by)
            r.update(len_um=round(length, 1), bare_ps=round(bare_slew(length), 1))
        out.append(r)
    return out


def long_rows(rows, limit=LIMIT_PS):
    """the nets whose bare wire would be over the limit: they depend on the CTS long-wire repair"""
    return [r for r in rows if r["len_um"] is not None and r["bare_ps"] > limit]


def cts_repairs(config_mk):
    """False when the kit's config.mk replaces the stock CTS arguments (CTS_ARGS) without -repair_clock_nets"""
    args = re.findall(r"^(?:override\s+)?export\s+CTS_ARGS\s*(?::=|\?=|=)(.*)$", config_mk, re.M)
    return not args or "-repair_clock_nets" in args[-1]


def lines(rows, limit=LIMIT_PS):
    out = []
    for r in rows:
        if r["len_um"] is None:
            out.append(f"OT_CLAND_FCLK_PLAN {r['inst']} {r['port']} WARN position not readable from the kit (post-CTS check decides)")
        else:
            out.append(f"OT_CLAND_FCLK_PLAN {r['inst']} {r['port']} len={r['len_um']:.1f} um bare_slew~{r['bare_ps']:.0f} ps"
                       + (" needs CTS long-wire repair" if r["bare_ps"] > limit else ""))
    return out


def emit(land_slots, kd, log=print):
    """gen_phys hook: print the plan, ship the post-CTS check, refuse a kit that drops the CTS repair a long net needs"""
    kd = Path(kd)
    rows = plan(kd, land_slots)
    if not rows:
        return rows
    for s in lines(rows):
        log(s)
    cfg = kd / "config.mk"
    bad = long_rows(rows)
    if bad and cfg.is_file() and not cts_repairs(cfg.read_text()):
        raise ValueError("cland_fclk_slew: CTS_ARGS drops -repair_clock_nets and a bare forwarded clock is over the slew limit: "
                         + ", ".join(f"{r['port']} {r['len_um']} um ~{r['bare_ps']:.0f} ps" for r in bad[:5]))
    shutil.copyfile(Path(__file__).with_name(HOOK), kd / HOOK)
    return rows


def main(argv):
    for kd in argv:
        rows = plan(kd)
        cfg = Path(kd) / "config.mk"
        ok = not cfg.is_file() or cts_repairs(cfg.read_text())
        print(f"== {kd}: {len(rows)} hard clock-landing forwarded clocks")
        for s in lines(rows):
            print(s)
        print(f"OT_CLAND_FCLK_PLAN SUMMARY bare_over_limit={len(long_rows(rows))} cts_long_wire_repair={'yes' if ok else 'NO'} "
              f"unreadable={sum(1 for r in rows if r['len_um'] is None)}")
    bad = [k for k in argv if long_rows(plan(k)) and (Path(k) / "config.mk").is_file()
           and not cts_repairs((Path(k) / "config.mk").read_text())]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
