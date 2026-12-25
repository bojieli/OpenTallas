#!/usr/bin/env python3
"""partial_layer_abstract.py -- TILE-ABSTRACT lane: partial-layer tile abstract post-processor.

Problem (S81-COLMERGE seam merge): a tile abstract LEF written by a plain, non-bloat
`write_abstract_lef` call declares OBS rectangles that exactly match the tile's real internal
metal, per layer -- but the global router marks a routing-grid cell "blocked" on a layer if
ANY obstruction geometry overlaps it there, regardless of how little of that cell is really
covered.  Measured on the four pv9ae398c2 tiles (et1/et2/et3/bf exact LEFs, 5 um scan grid):
M1-M5 are genuinely dense (70-93% of area, >=95% of cells touched: real, expected).  M6-M8
cover only 9-30% of real area, yet already touch 64-99% of 5 um cells (PG straps on M8 are
thin but run the full tile height/width at an 8.64 um pitch; clock/signal landings spread M6/M7
sparsely but widely) -- so a gcell-granular global router effectively sees M6-M8 as blocked
over nearly the whole tile despite the low real density.  M9 already carries zero obstruction
in these tiles and is not, by itself, the bottleneck.  This was already measured with the
current *exact* (non-bloat) per-tile abstracts (S81-COLMERGE's arm2/diag), so per-RECT
fidelity alone does not relieve the global router's blockage; the new lever this tool adds is
an explicit, flagged, per-layer decision to drop the OBS declaration outright on named layers.

Modes (both no-ops, byte-identical output, when --free-layers is empty -- the default):
  whole-layer (region_um <= 0, the default): for each layer in --free-layers, drop every OBS
    RECT and the LAYER statement entirely for that layer, over the whole tile.  This is the
    variant S81-COLMERGE's arms A/B are meant to try on M6-M9.
  per-region (region_um > 0): for each layer in --free-layers, split the tile into a grid of
    region_um x region_um cells; a cell whose real-RECT area on that layer, as a fraction of
    the cell's area, is below --region-min-frac (default 0.5) has its RECTs on that layer
    dropped; a cell at or above the threshold keeps its RECTs completely unchanged (no RECT is
    ever enlarged/merged/bloated -- this can only ever remove obstruction, never add any beyond
    what the exact input already declares).

PIN sections are never touched by either mode, on any layer: macro pins are always preserved
byte-for-byte. Only OBS geometry is rewritten, and only for layers named in --free-layers.

This is a pure text-level LEF transform: it never reads an ODB and never calls OpenROAD, so it
has no runtime dependency beyond this file and is fully unit-testable on tiny synthetic LEF
fixtures (see test_partial_layer_abstract.py).

Usage:
  partial_layer_abstract.py --in TILE.lef --out TILE.partial.lef \
      --free-layers M6,M7,M8,M9 [--region-um 20.0] [--region-min-frac 0.5]

Exit 0 on success. Raises ValueError on a malformed input LEF (unterminated OBS block).
"""
import argparse
import re
import sys

RECT_RE = re.compile(r'^(\s*)RECT\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*;\s*$')
LAYER_RE = re.compile(r'^(\s*)LAYER\s+(\S+)\s*;\s*$')
OBS_RE = re.compile(r'^\s*OBS\s*$')
END_RE = re.compile(r'^\s*END\s*$')


def _tokenize_obs(lines):
    """Split an OBS block's body lines into [(layer, [line, ...]), ...] groups, each group
    being one `LAYER L ;` statement (lines[0]) followed by its RECT/other geometry lines, in
    original order. Lines before the first LAYER statement (there should be none) are dropped."""
    groups = []
    cur_layer = None
    cur_lines = []
    for ln in lines:
        m = LAYER_RE.match(ln)
        if m:
            if cur_layer is not None:
                groups.append((cur_layer, cur_lines))
            cur_layer = m.group(2)
            cur_lines = [ln]
        elif cur_layer is not None:
            cur_lines.append(ln)
    if cur_layer is not None:
        groups.append((cur_layer, cur_lines))
    return groups


def _region_cells(x0, y0, x1, y1, region_um):
    """All (ix, iy) region-grid cells a rect's bbox overlaps, snapped to a region_um grid."""
    ix0, ix1 = int(x0 // region_um), int((x1 - 1e-9) // region_um)
    iy0, iy1 = int(y0 // region_um), int((y1 - 1e-9) // region_um)
    for ix in range(ix0, ix1 + 1):
        for iy in range(iy0, iy1 + 1):
            yield (ix, iy)


def _rect_region(x0, y0, x1, y1, region_um):
    """The single region a rect is assigned to for the per-region density test: the cell
    containing its centroid (a rect straddling a region boundary is judged by its center)."""
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    return (int(cx // region_um), int(cy // region_um))


def _rewrite_layer_group_whole(layer, grp_lines, free_layers):
    if layer not in free_layers:
        return grp_lines
    return []  # drop the LAYER stmt and everything under it


def _rewrite_layer_group_region(layer, grp_lines, free_layers, region_um, region_min_frac):
    if layer not in free_layers:
        return grp_lines
    rects = []
    other = []
    for ln in grp_lines[1:]:
        m = RECT_RE.match(ln)
        if m:
            rects.append((float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)), ln))
        elif ln.strip():
            other.append(ln)
    if other:
        # Non-RECT geometry (POLYGON, VIA, ...) under a free layer: cannot safely judge region
        # density for it, so conservatively keep the whole group untouched.
        return grp_lines
    if not rects:
        return []
    cell_area = {}
    for x0, y0, x1, y1, _ in rects:
        a = (x1 - x0) * (y1 - y0)
        for c in _region_cells(x0, y0, x1, y1, region_um):
            cell_area[c] = cell_area.get(c, 0.0) + a  # overlap-counted upper bound is fine: it only ever keeps more, never drops more
    region_area = region_um * region_um
    kept = []
    for x0, y0, x1, y1, ln in rects:
        c = _rect_region(x0, y0, x1, y1, region_um)
        if cell_area.get(c, 0.0) / region_area >= region_min_frac:
            kept.append(ln)
    if not kept:
        return []
    return [grp_lines[0]] + kept


def rewrite_obs_block(body_lines, free_layers, region_um, region_min_frac):
    out = []
    for layer, grp_lines in _tokenize_obs(body_lines):
        if region_um and region_um > 0:
            out.extend(_rewrite_layer_group_region(layer, grp_lines, free_layers, region_um, region_min_frac))
        else:
            out.extend(_rewrite_layer_group_whole(layer, grp_lines, free_layers))
    return out


def transform(text, free_layers, region_um=0.0, region_min_frac=0.5):
    if not free_layers:
        return text
    lines = text.split('\n')
    out = []
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        if OBS_RE.match(ln):
            out.append(ln)
            j = i + 1
            while j < n and not END_RE.match(lines[j]):
                j += 1
            if j >= n:
                raise ValueError("unterminated OBS block (no matching END)")
            body = lines[i + 1:j]
            out.extend(rewrite_obs_block(body, free_layers, region_um, region_min_frac))
            out.append(lines[j])  # END
            i = j + 1
            continue
        out.append(ln)
        i += 1
    return '\n'.join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--in', dest='inp', required=True, help='input exact abstract LEF')
    ap.add_argument('--out', dest='out', required=True, help='output LEF path')
    ap.add_argument('--free-layers', default='',
                     help='comma list of layers to free, e.g. M6,M7,M8,M9 (default: empty -> byte-identical copy, flag OFF)')
    ap.add_argument('--region-um', type=float, default=0.0,
                     help='>0 selects per-region mode with this grid cell size in microns; <=0 (default) selects whole-layer mode')
    ap.add_argument('--region-min-frac', type=float, default=0.5,
                     help='per-region mode only: a region keeps its real RECTs if real-area/region-area >= this (default 0.5)')
    a = ap.parse_args(argv)
    free_layers = set(x for x in a.free_layers.split(',') if x)
    text = open(a.inp, 'r').read()
    out_text = transform(text, free_layers, a.region_um, a.region_min_frac)
    if not free_layers:
        assert out_text == text, "flag off must be byte-identical"
    open(a.out, 'w').write(out_text)
    return 0


if __name__ == '__main__':
    sys.exit(main())
