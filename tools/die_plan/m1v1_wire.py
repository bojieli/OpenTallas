#!/usr/bin/env python3
"""Make a kit load m1v1_route_rules.tcl before detail route: `m1v1_wire.py KIT`.

Before global route: sourced first in the kit's POST_GLOBAL_ROUTE_TCL (stored in 5_1_grt.odb, detail route loads it).
With a 5_1_grt.odb already there, or with no such hook: PRE_DETAIL_ROUTE_TCL, or first in the file it already names.
A kit that has routed is left alone."""
import re
import shutil
import sys
from pathlib import Path

RULES = "m1v1_route_rules.tcl"
LINE = "source /work/%s\n" % RULES


def hook_file(config, var):
    """the /work file the last `export <var> =` line of a config.mk text names, else None"""
    found = re.findall(r"^(?:override\s+)?export\s+%s\s*[:?]?=\s*/work/(\S+)\s*$" % var, config, re.M)
    return found[-1] if found else None


def stage_file(kd, name):
    return any(Path(kd).glob("run/results/asap7/*/*/" + name))


def install(kd):
    """-> what was done (one line)"""
    kd = Path(kd)
    mk = kd / "config.mk"
    config = mk.read_text()
    if stage_file(kd, "5_2_route.odb"):
        return "left alone: already routed"
    shutil.copyfile(Path(__file__).with_name(RULES), kd / RULES)
    variables = ["PRE_DETAIL_ROUTE_TCL"] if stage_file(kd, "5_1_grt.odb") else ["POST_GLOBAL_ROUTE_TCL", "PRE_DETAIL_ROUTE_TCL"]
    for var in variables:
        name = hook_file(config, var)
        if name is None:
            continue
        if name != RULES:
            hook = kd / name
            if not hook.is_file():
                raise SystemExit("m1v1_wire: %s = /work/%s is not a kit file" % (var, name))
            text = hook.read_text()
            if LINE not in text:
                hook.write_text(LINE + text)
        return "loaded by %s (/work/%s)" % (var, name)
    if re.search(r"^(?:override\s+)?export\s+PRE_DETAIL_ROUTE_TCL\b", config, re.M):
        raise SystemExit("m1v1_wire: PRE_DETAIL_ROUTE_TCL is not a /work file; add `%s` to that hook by hand" % LINE.strip())
    mk.write_text(config.rstrip("\n") + "\nexport PRE_DETAIL_ROUTE_TCL = /work/%s\n" % RULES)
    return "config.mk: export PRE_DETAIL_ROUTE_TCL added (RESYNTH-GUARD may now see config.mk as newer than restored results)"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    print("M1V1-WIRE", install(sys.argv[1]))
