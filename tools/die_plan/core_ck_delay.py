#!/usr/bin/env python3
"""core_ck_delay: opt-in plan row hard_cores[i].clk_pin_delay = {"pin": "clk", "cell": CELL}   (XTAP2 2026-12-05)

One delay cell on the clock pin of a hard core, inserted after clock-tree synthesis (core_ck_delay.tcl, sourced by
cts_post.tcl after every clock balance pass).  For a seam that is joined macro pin to macro pin (abutted or across a
declared gap) no data cell is legal, so its FF hold is closed on the clock: delaying the launching core's clock pin.
Every instance of a module in a type must carry the same row (the hook selects macros by master and checks the count).
No row: no file, no config line (kits unchanged)."""
import shutil
from pathlib import Path

KEY = "clk_pin_delay"
ENV = "OT_CORE_CK_DELAY"
TCL = "core_ck_delay.tcl"
TSV = "core_ck_delay.tsv"


def rows(t):
    """-> sorted [(module, pin, cell, instance count)] of a partition type; raises on a partly declared module"""
    spec, n, total = {}, {}, {}
    for c in t.get("hard_cores") or []:
        m = c.get("physical_master") or c.get("module")
        total[m] = total.get(m, 0) + 1
        d = c.get(KEY)
        if d is None:
            continue
        v = (d["pin"], d["cell"])
        if spec.setdefault(m, v) != v:
            raise ValueError(f"{KEY}: instances of {m} declare different rows {spec[m]} / {v}")
        n[m] = n.get(m, 0) + 1
    for m in spec:
        if n[m] != total[m]:
            raise ValueError(f"{KEY}: {n[m]} of {total[m]} instances of {m} carry the row; all or none")
    return [(m, spec[m][0], spec[m][1], n[m]) for m in sorted(spec)]


def install(t, kd):
    """write the kit sidecar and the hook; -> config.mk lines ([] when the type has no row)"""
    r = rows(t)
    if not r:
        return []
    kd = Path(kd)
    (kd / TSV).write_text("".join("\t".join(map(str, x)) + "\n" for x in r))
    shutil.copyfile(Path(__file__).with_name(TCL), kd / TCL)
    return ["# XTAP2 12-05 hard_cores[].clk_pin_delay: delay cell on hard-core clock pins after CTS (core_ck_delay.tcl)",
            f"export {ENV} = 1"]
