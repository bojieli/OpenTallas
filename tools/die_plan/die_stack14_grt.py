#!/usr/bin/env python3
"""die_stack14_grt COMBO.tcl KIT_TRACKS.tcl OUT.tcl [--stack14-lef /s14/stack14.lef]

Turns a combined die global-route script (signal kit + die clock tree) into its 14-layer form (ASAP7 + 5 added layers,
every added value ASSUMED, stack14.py): stack14 tech LEF, M10-M14 tracks, signals M4-M12, die clock on M13-M14, M13/M14
capacity reduced for the die PG.  Fails closed if any expected line is absent or repeated."""
import argparse
import re
from pathlib import Path

import stack14

ADJ = ((10, 0.1), (11, 0.1), (12, 0.1), (13, 0.2), (14, 0.2))
LAYERS_OLD = "set_routing_layers -signal M4-M7 -clock M8-M9"
LAYERS_RE = re.compile(r"set_routing_layers -signal M4-M[789] -clock M8-M9")
LAYERS_NEW = "set_routing_layers -signal M4-M12 -clock M13-M14"
LAST_ADJ = "set_global_routing_layer_adjustment M9 0.4\n"
TRACKS = "source /work/grt/tracks.tcl"


def convert(script, kit_tracks, lef="/s14/stack14.lef"):
    script, n = re.subn(r"read_lef \S*asap7_tech_1x_201209\.lef", "read_lef " + lef, script)
    if n != 1:
        raise ValueError(f"expected one base tech LEF read, found {n}")
    n = len(LAYERS_RE.findall(script))
    if n != 1:
        raise ValueError(f"expected one die routing-layer line, found {n}")
    for key in (TRACKS, LAST_ADJ):
        if script.count(key) != 1:
            raise ValueError(f"expected exactly one {key.strip()!r}, found {script.count(key)}")
    script = script.replace(TRACKS, TRACKS + "\n" + stack14.tracks_lines(kit_tracks).rstrip("\n"))
    script = LAYERS_RE.sub(LAYERS_NEW, script)
    return script.replace(LAST_ADJ, LAST_ADJ + "".join(f"set_global_routing_layer_adjustment M{i} {a}\n" for i, a in ADJ))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("combo")
    ap.add_argument("kit_tracks")
    ap.add_argument("out")
    ap.add_argument("--stack14-lef", default="/s14/stack14.lef")
    a = ap.parse_args()
    Path(a.out).write_text(convert(Path(a.combo).read_text(), Path(a.kit_tracks).read_text(), a.stack14_lef))


if __name__ == "__main__":
    main()
