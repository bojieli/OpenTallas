"""Legal pin widths (across the routing direction) of the ASAP7 tech LEF, asap7_tech_1x_201209.lef, LEF58_WIDTHTABLE.

A pin box is final metal: a width that is not in the table is a DRC violation of the signed core (M4.W.3 / M5.W.3: no even
multiple of the minimum width).  check_drc does not report it, so the kits must draw a legal width from the start.
Layers without a table in the LEF (M8, M9) are not judged.
"""
import re

LEF = "asap7_tech_1x_201209.lef"
WIDTHS_NM = dict(M2=(18, 90, 162, 234, 306, 378), M3=(18, 90, 162, 234, 306, 378),
                 M4=(24, 120, 216, 312, 408),
                 M5=(24, 120, 216, 312, 408, 504, 600, 696, 792, 888, 984),
                 M6=(32, 160, 288, 416, 544), M7=(32, 160, 288, 416, 544))
VERTICAL = ("M3", "M5", "M7")
# Interior clock entry on M5: minimum width, 0.48 um long, centre on the routing track.  The length is the via access
# (DRT-0255 came from a pin that was small AND off its track); 0.048 wide, used until 2026-12-25, is not a legal width.
CLOCK_ENTRY_SIZE = (0.024, 0.48)
RETIRED_CLOCK_WIDTH = 0.048


def retired(text):
    """a generated clock pin script as the tools before 2026-12-25 wrote it: the same text with 48 nm wide entry pins"""
    return text.replace("{%g %g}" % CLOCK_ENTRY_SIZE, "{%g %g}" % (RETIRED_CLOCK_WIDTH, CLOCK_ENTRY_SIZE[1]))


def parse_lef(text):
    """tech LEF text -> {layer: widths in nm}"""
    out, layer = {}, None
    for line in text.splitlines():
        m = re.match(r"^LAYER\s+(\S+)", line)
        if m:
            layer = m.group(1)
        m = re.search(r"\bWIDTHTABLE((?:\s+[\d.]+)+)", line)
        if m and layer:
            out[layer] = tuple(round(float(x) * 1000) for x in m.group(1).split())
    return out


def legal(layer, w, h):
    """True if a w x h um pin box on layer has a width of the LEF table (or the layer has no table)"""
    table = WIDTHS_NM.get(layer)
    nm = (w if layer in VERTICAL else h) * 1000
    return table is None or any(abs(nm - t) < 1e-3 for t in table)


def error(layer, w, h):
    return None if legal(layer, w, h) else f"{layer} pin {w:g}x{h:g} um: width not in the {LEF} table {WIDTHS_NM[layer]} nm"
