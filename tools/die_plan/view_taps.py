#!/usr/bin/env python3
"""view_taps PLAN.json VIEWDIR OUT.json: die clock taps follow the blocks' real clock pins.

For every partition type with an exported view VIEWDIR/<type>/<module>.lef, clock.view_taps = its clk / clk_t<k> pins
(centre of the first PORT rect, type frame).  schema.tap_grid then returns exactly these, so no routed block is rebuilt
for a tap mismatch.  Types without a view keep the plan's taps.  Write OUT beside the plan (plan-relative sidecars)."""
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
        if t["clock"].get("core_taps") == "early":
            # core taps (clock.taps[] kind core -> ports clk_c<k>) follow the view's clk_c<k> pins as well (DIE-QC2 12-22:
            # 139 of 302 plan core taps were off their pin, up to 150.7 um).  No pin / an ambiguous pin = stop.
            cps = core_pins(lef)
            if not cps:
                raise ValueError(f"{tn}: the plan has early core taps but the view has no clk_c<k> pin")
            t["clock"]["view_core_taps"] = cps
        added += len(pins)
        changed.append(tn)
    return changed, missing, added


def main():
    plan = json.loads(Path(sys.argv[1]).read_text())
    changed, missing, taps = apply(plan, sys.argv[2])
    Path(sys.argv[3]).write_text(json.dumps(plan, indent=1) + "\n")
    print(f"VIEW_TAPS types from views {len(changed)} (taps {taps}), kept plan taps {len(missing)}")


if __name__ == "__main__":
    main()
