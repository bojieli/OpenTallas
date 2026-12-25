# DRC markers of a router report -> bay-box windows for bay_box_open.py (BOXES=<out json>, LAYERS=<printed layers>, MARGIN_NM small).
# usage: marker_boxes.py drt_drc.rpt out.json  ->  prints "MARKER_BOXES n layers=M3,M4,..." ; the json is [[x0, y0, x1, y1] die um], one per marker.
import json, re, sys


def parse(text):
    """[(layer, (x0, y0, x1, y1) um)] of every violation type record of an OpenROAD detailed-route DRC report."""
    out = []
    for rec in text.split("violation type")[1:]:
        m = re.search(r"bbox = \(([-\d.]+), ([-\d.]+)\) - \(([-\d.]+), ([-\d.]+)\) on Layer (\w+)", rec)
        if m:
            a, b, c, d = (float(v) for v in m.groups()[:4])
            out.append((m.group(5), (a, b, c, d)))
    return out


def main(argv):
    marks = parse(open(argv[1]).read())
    json.dump(sorted({tuple(b) for _, b in marks}), open(argv[2], "w"))
    layers = sorted({L for L, _ in marks}, key=lambda s: (len(s), s))
    print("MARKER_BOXES", len(marks), "layers=" + ",".join(layers))


if __name__ == "__main__":
    main(sys.argv)
