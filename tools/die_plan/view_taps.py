#!/usr/bin/env python3
"""view_taps PLAN.json VIEWDIR OUT.json: die clock taps follow the blocks' real clock pins.

For every partition type with an exported view VIEWDIR/<type>/<module>.lef, clock.view_taps = its clk / clk_t<k> pins
(centre of the first PORT rect, type frame).  schema.tap_grid then returns exactly these, so no routed block is rebuilt
for a tap mismatch.  Types without a view keep the plan's taps.  Write OUT beside the plan (plan-relative sidecars).

DIE-QC2 12-22: EVERY clock pin the plan names follows the view, not only clk / clk_t<k>:
  clock.view_core_taps  the clk_c<k> pins of a type with clock.core_taps == early (schema.core_taps returns them);
  clock.edge_clocks[].tap_um and clock.landing_contract.pins[].xy_um are set to the view pin centres in place (PHY edge clocks
  fclk_in_*, landing pins cland_*: 70 and 122 differed on the QC plan, up to 66.4 um).
A clock pin of the plan (core tap, edge clock, landing pin) that has no pin in the view, a pin defined twice, or a clock table this reader does not know
(clock.child_root_taps) is a STOP (ValueError), never a skip."""
import json
import re
import sys
from pathlib import Path

CLK = re.compile(r"clk(_t(\d+))?$")
CORE = re.compile(r"clk_c(\d+)$")
RECT = re.compile(r"\bRECT\s+(?:MASK\s+\d+\s+)?([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)")


def clock_pins(lef):
    """[[name, x, y]] of the clk / clk_t<k> pins of a macro LEF, in tap-number order"""
    pins, cur = {}, None
    with open(lef) as f:
        for line in f:
            s = line.split()
            if not s:
                continue
            if s[0] == "OBS":
                break
            if s[0] == "PIN":
                cur = s[1].replace("[0]", "") if CLK.match(s[1].replace("[0]", "")) else None
            elif cur and s[0] == "END" and len(s) > 1:
                cur = None
            elif cur and cur not in pins:
                m = RECT.search(line)
                if m:
                    x0, y0, x1, y1 = map(float, m.groups())
                    pins[cur] = [cur, round((x0 + x1) / 2, 4), round((y0 + y1) / 2, 4)]
    return [pins[k] for k in sorted(pins, key=lambda n: int(CLK.match(n).group(2) or 0))]


def core_pins(lef):
    """[[name, x, y]] of the clk_c<k> (early core tap) pins of a macro LEF, centre of the first PORT rect, in k order.
    Two PIN entries for one k (clk_c0 and clk_c0[0], or a pin defined twice) are AMBIGUOUS: ValueError, never a guess."""
    pins, cur, seen = {}, None, set()
    with open(lef) as f:
        for line in f:
            s = line.split()
            if not s:
                continue
            if s[0] == "OBS":
                break
            if s[0] == "PIN":
                nm = s[1].replace("[0]", "")
                if CORE.match(nm):
                    if nm in seen:
                        raise ValueError(f"{lef}: core tap pin {nm} is defined twice (ambiguous)")
                    seen.add(nm)
                    cur = nm
                else:
                    cur = None
            elif cur and s[0] == "END" and len(s) > 1:
                cur = None
            elif cur and cur not in pins:
                m = RECT.search(line)
                if m:
                    x0, y0, x1, y1 = map(float, m.groups())
                    pins[cur] = [cur, round((x0 + x1) / 2, 4), round((y0 + y1) / 2, 4)]
    return [pins[k] for k in sorted(pins, key=lambda n: int(CORE.match(n).group(1)))]


def pin_centres(lef):
    """{pin name without [0]: [x, y]} centre of the first PORT rect of every pin of a macro LEF (OBS excluded).  The same name
    twice (pin and pin[0], or a pin defined twice) is AMBIGUOUS: ValueError."""
    out, cur = {}, None
    with open(lef) as f:
        for line in f:
            s = line.split()
            if not s:
                continue
            if s[0] == "OBS":
                break
            if s[0] == "PIN":
                cur = s[1].replace("[0]", "")
                if cur in out:
                    raise ValueError(f"{lef}: pin {cur} is defined twice (ambiguous)")
                out[cur] = None
            elif cur and s[0] == "END" and len(s) > 1:
                cur = None
            elif cur and out.get(cur) is None:
                m = RECT.search(line)
                if m:
                    x0, y0, x1, y1 = map(float, m.groups())
                    out[cur] = [round((x0 + x1) / 2, 4), round((y0 + y1) / 2, 4)]
    return {k: v for k, v in out.items() if v}


def pin_boxes(lef):
    """{pin name without [0]: [layer, x0, y0, x1, y1]} of the first PORT rect of every pin (the REAL box, um, type frame; OBS excluded)"""
    out, cur, layer = {}, None, None
    with open(lef) as f:
        for line in f:
            s = line.split()
            if not s:
                continue
            if s[0] == "OBS":
                break
            if s[0] == "PIN":
                cur, layer = s[1].replace("[0]", ""), None
            elif cur and s[0] == "END" and len(s) > 1:
                cur = None
            elif cur and s[0] == "LAYER":
                layer = s[1]
            elif cur and cur not in out:
                m = RECT.search(line)
                if m and layer:
                    out[cur] = [layer] + [float(v) for v in m.groups()]
    return out


WAIVE = set()      # {(type, pin a, pin b)}: TRIAL waiver by name of a counted-view pin pair that violates the M7 gap rule (never for a die that counts)


ABSENT = []      # (type, added tap name) of plan added_taps without a view pin: superseded by view_taps, listed in the CLI line
REPORT = {}      # {"edge_clocks": n set, "landing_pins": n set, "core_taps": n} of the last apply() (for the CLI line)


def sync_plan_clock_pins(tn, t, lef):
    """edge clocks (clock.edge_clocks[].tap_um, the PHY fclk_in_* pins) and landing pins (clock.landing_contract.pins[].xy_um)
    := the view's pin centres, in place.  Every clock pin the plan names must exist in the view; a clock table this reader
    does not know (clock.child_root_taps) is a STOP, not a skip."""
    ck = t.get("clock") or {}
    if ck.get("child_root_taps") is not None:
        raise ValueError(f"{tn}: clock.child_root_taps is not read by view_taps (its clock pins would keep plan positions): stop")
    pc = pin_centres(lef)
    fixed = set()
    for e in ck.get("edge_clocks") or []:
        q = pc.get(e["port"])
        if q is None:
            raise ValueError(f"{tn}: plan edge clock {e['port']} has no pin in the view")
        e["tap_um"] = list(q)
        fixed.add(e["port"])
        REPORT["edge_clocks"] = REPORT.get("edge_clocks", 0) + 1
    for p in (ck.get("landing_contract") or {}).get("pins") or []:
        if "xy_um" not in p:
            continue
        q = pc.get(p["name"])
        if q is None:
            raise ValueError(f"{tn}: plan landing pin {p['name']} has no pin in the view")
        p["xy_um"] = list(q)
        fixed.add(p["name"])
        REPORT["landing_pins"] = REPORT.get("landing_pins", 0) + 1
    fixed = {n for n in fixed if (tn, n) not in UNFIX}
    if fixed:
        # a counted block's pin does not move: the plan loader (landing_contract.separate_pins) may move the OTHER pin of a close pair
        # but never these (stop when two fixed pins touch)
        ck["view_fixed_pins"] = sorted(fixed)
        bx = pin_boxes(lef)
        ck["view_fixed_boxes"] = {n: bx[n] for n in sorted(fixed) if n in bx}
        ck["view_fixed_waived_pairs"] = sorted([a, b] for (tt, a, b) in WAIVE if tt == tn and a in fixed and b in fixed)
    for a in ck.get("added_taps") or []:
        if a["name"] not in pc:
            # grid+explicit "added" taps are superseded by clock.view_taps (schema.tap_grid returns the view pins first), so a plan
            # tap the counted view does not have never reaches the die clock: reported, not a stop
            ABSENT.append((tn, a["name"]))


UNFIX = set()      # {(type, pin)}: view pins the plan builder is told to leave movable (named on the command line, reported)


def apply(plan, views):
    """set clock.view_taps in the plan dict; -> (types changed, types without view, tap-name differences)"""
    changed, missing, added = [], [], 0
    for tn, t in plan["partition_types"].items():
        lef = Path(views) / tn / (t["module"] + ".lef")
        pins = clock_pins(lef) if lef.is_file() else []
        if not pins or pins[0][0] != "clk":
            missing.append(tn)
            continue
        t.setdefault("clock", {})["view_taps"] = pins
        sync_plan_clock_pins(tn, t, lef)
        if t["clock"].get("core_taps") == "early":
            # core taps (clock.taps[] kind core -> ports clk_c<k>) follow the view's clk_c<k> pins as well (DIE-QC2 12-22:
            # 139 of 302 plan core taps were off their pin, up to 150.7 um).  No pin / an ambiguous pin = stop.
            cps = core_pins(lef)
            if not cps:
                raise ValueError(f"{tn}: the plan has early core taps but the view has no clk_c<k> pin")
            t["clock"]["view_core_taps"] = cps
            REPORT["core_taps"] = REPORT.get("core_taps", 0) + len(cps)
        added += len(pins)
        changed.append(tn)
    return changed, missing, added


def check_loaded(plan_path, views, tol=1e-3):
    """the plan AS LOADED (schema.Plan: separate_pins and every other loader step applied) against the counted views:
    -> [(type, pin, plan xy, view xy)] of landing pins / edge-clock taps that are not at their view pin (0 expected)"""
    import schema as S
    P = S.Plan(S.load(plan_path), Path(plan_path))
    bad = []
    for tn, t in P.types.items():
        ck = t.get("clock") or {}
        fixed = set(ck.get("view_fixed_pins") or [])
        if not fixed:
            continue
        pc = pin_centres(Path(views) / tn / (t["module"] + ".lef"))
        for p in (ck.get("landing_contract") or {}).get("pins") or []:
            if p["name"] in fixed and "xy_um" in p and max(abs(a - b) for a, b in zip(p["xy_um"], pc[p["name"]])) > tol:
                bad.append((tn, p["name"], p["xy_um"], list(pc[p["name"]])))
        for e in ck.get("edge_clocks") or []:
            if e["port"] in fixed and max(abs(a - b) for a, b in zip(e["tap_um"], pc[e["port"]])) > tol:
                bad.append((tn, e["port"], e["tap_um"], list(pc[e["port"]])))
    return bad


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "check":
        bad = check_loaded(sys.argv[2], sys.argv[3])
        for b in bad:
            print("LOADED_PLAN_PIN_OFF_VIEW", *b)
        print(f"LOADED_PLAN_VS_VIEWS differences {len(bad)}")
        sys.exit(1 if bad else 0)
    args = [a for a in sys.argv[1:] if not a.startswith("--unfix=") and not a.startswith("--waive=")]
    for a in sys.argv[1:]:
        if a.startswith("--waive="):
            tt, pa, pb = a[8:].split(":")          # --waive=TYPE:PIN_A:PIN_B (TRIAL only, named in the receipt)
            WAIVE.add((tt, pa, pb))
        if a.startswith("--unfix="):
            UNFIX.add(tuple(a[8:].split(":", 1)))      # --unfix=TYPE:PIN (a view pin the loader may move; named in the report)
    plan = json.loads(Path(args[0]).read_text())
    changed, missing, taps = apply(plan, args[1])
    if UNFIX:
        print("VIEW_TAPS_UNFIXED (pins the loader may move)", sorted(UNFIX))
    Path(args[2]).write_text(json.dumps(plan, indent=1) + "\n")
    print(f"VIEW_TAPS types from views {len(changed)} (taps {taps}), kept plan taps {len(missing)}; synced from the view: {dict(REPORT)}; plan added taps without a view pin (superseded): {len(ABSENT)}")


if __name__ == "__main__":
    main()
