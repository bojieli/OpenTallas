"""Screen ASAP7 M4/M5 prl_tip_plan edits on local KLayout geometry.

Recheck the interval planner's 48 nm same-track and 40 nm adjacent-track
facing budgets on both original views, including manual enlargements.
Callers must also honor any narrower owner-specific allowances.

Use complete aligned polygons around every affected tip, including neighboring
tracks, via cuts and fixed exclusions. Pair and edit coordinates are integer
nm. All Region coordinates use the caller's positive integer dbu_per_nm.
Only the output Region of added metal is new. No layout is changed.

This local rejection filter does not prove source identities or substitute
for native owner, connectivity, clearance, full DRC and timing checks.
"""
from fractions import Fraction

import klayout.db as k

if __package__:
    from .prl_tip_plan import _facing, _mask_key
else:
    from prl_tip_plan import _facing, _mask_key


def _edges(region, layer, distance, along, *, length=None, notch=False):
    check = region.notch_check if notch else region.space_check
    result = set()
    for edge in check(distance, False, k.Region.Projection).edges().merged().each():
        if (edge.dx() == 0) != ((layer == 'M5') == along):
            continue
        if length is not None and edge.length() >= length:
            continue
        b = edge.bbox()
        result.add((b.left, b.bottom, b.right, b.top))
    return result


def _spacing(region, layer, scale):
    # Preserve the deck's vertical growth in both M4 and M5 tip checks.
    grown = region.sized(0, 48 * scale, 2)
    return {
        'S.1': _edges(region, layer, 24 * scale, True),
        'S.2': _edges(region, layer, 40 * scale, False),
        'S.3': _edges(grown, layer, 40 * scale, False),
        'S.4': _edges(grown, layer, 40 * scale, False, notch=True),
        'S.5': _edges(region, layer, 25 * scale, True, length=44 * scale),
    }


def _check_facing(region, layer, scale, edits, label):
    # Use complete bars, not just the endpoints of named targets. Cropping
    # into a facing gap or treating two converging extensions independently
    # would give both sides credit for the same clearance.
    def axes(box):
        if layer == "M5":
            return box.left, box.right, box.bottom, box.top
        return box.bottom, box.top, box.left, box.right

    _, _, start, end = axes(region.bbox())
    section = {}
    for track, old, new, _ in edits:
        for lane in (track - 48, track, track + 48):
            if lane in section:
                continue
            spans = []
            lo, hi = (lane - 12) * scale, (lane + 12) * scale
            strip = k.Box(lo, start, hi, end) if layer == 'M5' else k.Box(start, lo, end, hi)
            # Clip first. A wide polygon's full bounding box can hide
            # a facing endpoint which is present only inside this lane.
            for poly in (region & k.Region(strip)).each_merged():
                _, _, a, b = axes(poly.bbox())
                spans.append((Fraction(a, scale), Fraction(b, scale)))
            ends = []
            for a, b in sorted(spans):
                if ends and a <= ends[-1]:
                    ends[-1] = max(ends[-1], b)
                else:
                    ends.extend((a, b))
            section[lane] = ends
    shifts = {(track, old): new - old for track, old, new, _ in edits}
    for tip, shift in shifts.items():
        direction = 1 if shift > 0 else -1
        for facing, budget in _facing(section, tip, direction):
            opposing = max(0, -direction * shifts.get(facing, 0))
            if abs(shift) + opposing > budget:
                raise ValueError(f"{label} facing clearance at {tip} against {facing}")


def check_extensions(layer, edits, targets, *, dbu_per_nm, parent, owners,
                     child, cuts, exclusions, protected):
    """Return the added Region or raise ValueError for an unsafe batch.

    edits are (track, old, new, net) tuples. targets are the resolved Pair
    rows only. parent includes every parent shape on this layer, owners maps
    editable signal names to their original metal, child contains hard-core
    metal, cuts contains both adjacent via layers, and exclusions contains
    blockages and other forbidden areas. Include clock names in protected.
    The S.3 and S.4 checks compare raw vertically grown spacing and notch
    edges. This conservative screen does not apply deck-specific subtractions.
    """
    s = dbu_per_nm
    if layer not in ('M4', 'M5') or type(s) is not int or s < 1:
        raise ValueError("expected M4 or M5 and integer DBU per nm")

    def xy(track, pos):
        return (track * s, pos * s) if layer == 'M5' else (pos * s, track * s)

    edits = list(edits)
    aimed = set()
    allowed = set()
    for p in targets:
        if (p.layer != layer or any(type(v) is not int for v in (p.low, p.high, p.start, p.end))
                or p.high - p.low != 24 or not 0 < p.end - p.start < 44):
            raise ValueError("invalid paired projection")
        for edge in (p.low, p.high):
            aimed.add((*xy(edge, p.start), *xy(edge, p.end)))
        for track, name in ((p.low - 12, p.lower), (p.high + 12, p.upper)):
            allowed.update(((track, p.start, -1, name), (track, p.end, 1, name)))
    if isinstance(protected, (str, bytes)):
        raise ValueError("supply a collection of protected net names")
    blocked = {_mask_key(name) for name in protected}
    aliases = {_mask_key(name) for name in owners}
    if len(aliases) != len(owners):
        raise ValueError("ambiguous owner aliases")
    additions = k.Region()
    base = parent.merged()
    for track, old, new, net in edits:
        if any(type(v) is not int for v in (track, old, new)) or old == new:
            raise ValueError("invalid extension")
        if _mask_key(net) in blocked or net not in owners:
            raise ValueError(f"unavailable owner {net}")
        direction = 1 if new > old else -1
        if (track, old, direction, net) not in allowed:
            raise ValueError(f"extension unrelated to paired tip on {net}")
        lo, hi = sorted((old, new))
        extra = k.Region(k.Box(*xy(track - 12, lo), *xy(track + 12, hi)))
        a, b = sorted((old, old - direction))
        anchor = k.Region(k.Box(*xy(track - 12, a), *xy(track + 12, b)))
        if not (anchor - owners[net]).is_empty() or not (anchor - base).is_empty():
            raise ValueError(f"missing owner metal {net}")
        if any(name != net and not (anchor & other).is_empty() for name, other in owners.items()):
            raise ValueError(f"ambiguous owner metal {net}")
        if not (extra & base).is_empty():
            raise ValueError(f"extension covers existing parent metal on {net}")
        touch = extra.sized(1)
        if not (touch & (child + cuts + exclusions + additions)).is_empty():
            raise ValueError(f"new contact or exclusion on {net}")
        if not ((touch & base) - anchor).is_empty():
            raise ValueError(f"additional parent contact on {net}")
        additions += extra

    if additions.is_empty() or not aimed:
        raise ValueError("empty trial")
    for label, before in [('parent', base), ('merged', (base + child).merged())]:
        after = (before + additions).merged()
        if before.count() != after.count() or before.holes().count() != after.holes().count():
            raise ValueError(f"{label} topology changed")
        earlier = _spacing(before, layer, s)
        later = _spacing(after, layer, s)
        if label == 'merged' and not aimed <= earlier['S.5']:
            raise ValueError("missing original projection")
        if aimed & later['S.5']:
            raise ValueError(f"{label} projection remains")
        for key, edges in later.items():
            if edges - earlier[key]:
                raise ValueError(f"new {label} {layer}.{key} edge")
    _check_facing(base, layer, s, edits, "parent")
    _check_facing((base + child).merged(), layer, s, edits, "merged")
    return additions
