"""Measure routed demand / capacity in the facing channels used by chan_cap.py.

Run with OpenROAD -python, passing a routed ODB and an output JSON. Each cut
sums the preferred-direction layers across the channel. Report the highest
50-um moving-window ratio along the channel and the worst single cut.
"""
import bisect
import json
from pathlib import Path
import sys

import odb

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chan_cap import DEFAULTS, find_channels


def window_peak(cuts, size):
    width = min(size, len(cuts))
    use = sum(row[0] for row in cuts[:width])
    cap = sum(row[1] for row in cuts[:width])
    ratios = []
    for index in range(len(cuts) - width + 1):
        if cap:
            ratios.append((use / cap, use, cap, index))
        elif use:
            raise ValueError("nonzero demand on a cut window with no capacity")
        if index + width < len(cuts):
            use += cuts[index + width][0] - cuts[index][0]
            cap += cuts[index + width][1] - cuts[index][1]
    return max(ratios) if ratios else None


def main(odb_path, output):
    db = odb.dbDatabase.create()
    odb.read_db(db, odb_path)
    blk = db.getChip().getBlock()
    scale = blk.getDbUnitsPerMicron()
    def rect(box):
        return [v / scale for v in (box.xMin(), box.yMin(), box.xMax(), box.yMax())]
    macros = []
    for inst in blk.getInsts():
        if inst.getMaster().isBlock():
            x0, y0, x1, y1 = rect(inst.getBBox())
            macros.append(dict(name=inst.getName(), x0=x0, y0=y0, x1=x1, y1=y1))
    channels = find_channels(macros, rect(blk.getDieArea()), DEFAULTS)
    grid = blk.getGCellGrid()
    if grid is None:
        raise ValueError("missing GCell grid")
    # GCell grid coordinates give lower edges. Use cell centers for membership.
    def centers(lines, end):
        return [(a + b) / (2 * scale) for a, b in zip(lines, lines[1:] + [end])]
    xs = centers(grid.getGridX(), blk.getDieArea().xMax())
    ys = centers(grid.getGridY(), blk.getDieArea().yMax())
    layers = [db.getTech().findLayer(name) for name in DEFAULTS["layers"]]
    for ch in channels:
        vertical = ch["axis"] == "V"
        selected = [l for l in layers if str(l.getDirection()).startswith(ch["axis"])]
        if not selected:
            raise ValueError(f"no routing layers in direction {ch['axis']}")
        xx = range(bisect.bisect_left(xs, ch["x0"]), bisect.bisect_left(xs, ch["x1"]))
        yy = range(bisect.bisect_left(ys, ch["y0"]), bisect.bisect_left(ys, ch["y1"]))
        along, across = (yy, xx) if vertical else (xx, yy)
        if not along or not across:
            raise ValueError(f"empty sampled channel: {ch}")
        cuts = []
        for pos in along:
            use = cap = 0
            for offset in across:
                x, y = (offset, pos) if vertical else (pos, offset)
                for layer in selected:
                    use += grid.getUsage(layer, x, y)
                    cap += grid.getCapacity(layer, x, y)
            cuts.append((use, cap))
        coords = ys if vertical else xs
        width = max(1, round(DEFAULTS["win_um"] / (coords[1] - coords[0])))
        peak = window_peak(cuts, width)
        peak_cut = window_peak(cuts, 1)
        if peak is None or peak_cut is None:
            raise ValueError(f"channel has no stored GRT capacity: {ch}")
        ch.update(peak_window_util=peak[0], window_demand=peak[1], window_capacity=peak[2],
                  start_um=coords[along[peak[3]]], peak_cut_util=peak_cut[0],
                  cut_count=len(cuts), window_cut_count=min(width,len(cuts)))
    channels.sort(key=lambda row: -row["peak_window_util"])
    Path(output).write_text(json.dumps(channels, indent=1, allow_nan=False) + "\n")
    print("channels", len(channels), "peak_window_util", channels[0]["peak_window_util"],
          "peak_cut_util", max(c["peak_cut_util"] for c in channels))


if __name__ == "__main__":
    main(*sys.argv[1:])
