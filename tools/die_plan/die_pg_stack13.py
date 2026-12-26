#!/usr/bin/env python3
"""die_pg_stack13: die power grid of a stitched die ODB on ASAP7 + 4 added layers (tools/die_plan/stack13.py; OWNER 12-08:
die PG / clock / reset on the thick pair M12-M13).  Successor of die_pg_stack14.py; defaults are assumed.

  stripes   M12 horizontal, one net per row, centres y = 2.16 + 4.32 k (the block pad rows; VDD on even k), width w12;
            M13 vertical, centres x = x0_13 + half13 k, width w13, nets alternate (VDD first); block terminals on M13.
  vias      M12-M13 cut array at every same-net crossing.
  jog       a pin rectangle that no same-net M12 row crosses (short strap pieces; PG_JOG=0 turns this off): the same pad
            stack inside the rectangle up to M11, then an M11 strap (pad width) to the nearest same-net M12 row, at most
            MAX_JOG away, and VIAM11_M12 there.  die_pg_connect_check.py proves every rectangle from the written database.
            When the pad cannot sit inside the rectangle (block M8 / M9 metal in its column) or an opposite-net rectangle of the
            same height leaves no vertical room, the pad may overhang the rectangle by up to PAD_REACH (the VIA78 cut keeps its
            M7-side metal inside the pin, cut_y) with the same blocked / metal / reservation clearances; pins whose pads cannot
            clear each other at any y inside their own rectangles (staggered_pins) are solved as a pair: VDD takes the lowest
            pad centre, VSS the highest.
  contacts  for every block M7 supply pin rectangle and every M12 stripe of its net whose pad row lies inside the block
            (4.411 um off the S / N edges): one via stack M7 -> M12 through the reserved pad (M8..M11, strap width x
            0.20 um).  The stack ends on the lower thick layer, so no M13 stripe is in its way.  Each block supply ITerm
            is connected to its die net (without it the power-grid check sees floating pads).
  gaps      PG_M12_GAPS=gaps.json (off without it): the M12 rows are cut where a die clock tap lands (M12Gaps below).  What
            remains of a row keeps a complete M12-M13 crossing or is left out; no contact is put on a cut place.
  proof     the same fail-closed block-metal proof as die_pg_stack14: PG_BLOCKED (slide) / PG_BLOCK_METAL (skip) lists,
            PG_NAME_MAP; the run exits 1 unless every block instance has a list and a contact (PG_ALLOW_UNLISTED=1 keeps
            exit 0, the verdict stays FAIL).  PG_PLAN: power domains.  PG_K: contact thinning (default 4).
NOT done: IR / EM, die-level standard cells, die clock and reset (die_stack13_grt.py).
  PG_IN=die.odb PG_OUT=die_pg.odb PG_STATS=s.json [PG_BLOCKED=b.json] openroad -no_init -python -exit die_pg_stack13.py
Everything above build() is pure geometry in dbu, importable without odb (test_stack13_die.py)."""
import bisect
import collections
import json
import os
import sys

sys.path.insert(0, os.environ.get("PG_TOOLS") or os.path.dirname(os.path.abspath(globals().get("__file__", sys.argv[0]))))
from die_pg_stack14 import (DBU, EDGE, NETS, PAD_H, PAD_W, ROW, blocked_of, m13_stripes, m14_rows, metal_proof, net_at,
                            place_rect, plan_domains, slide, snap_domains, stripe_pieces, thin)

SCHEMA = "opentallas.die_pg_stack13.v1"
DEFAULTS = dict(w12=1080, w13=1800, half13=21600, x0_13=10800)
PAD_LAYERS = ("M8", "M9", "M10", "M11")
PAIR_VIAS = ("VIA78", "VIA89", "VIAM9_M10")      # two each, side by side
ONE_VIAS = ("VIAM10_M11", "VIAM11_M12")          # one each: the 62 / 180 nm cuts do not fit twice in the pad
CUT_PITCH_1213 = 700                             # M12-M13 cuts: 360 nm, spacing 340
PG_PAD_SPACING = 62                              # M10/M11 min space (stack13)
PG_LOWER_FEATURE = 40                            # M8/M9.L.1
PG_LOWER_SPACING = 120                           # M8/M9.S.6 for the 200 nm pad sides
PG_LOWER_TRIM = PG_LOWER_SPACING - PG_PAD_SPACING
M11_TOP_LANDING_HALF_HEIGHT = 110                # VIAM11_M12's M11 enclosure


def lower_pad_width(width):
    return width if width == PAD_W else width - PG_LOWER_TRIM


M12_LANDING_HALF = 180                           # VIAM11_M12's M12 landing half height
MIN_PAD_WIDTH = 180                              # VIAM11_M12's M11 landing width
VIA78_CUT_PITCH = 77                            # 32 nm cut plus 45 nm edge spacing
M7_VIA_HALF_WIDTH = 16                          # VIA78 M7-side metal half-width
M7_PAIR_MIN_WIDTH = 172                          # VIA78 pair +/-70 with M7-side enclosure +/-16
VIA78_M7_HALF_HEIGHT = 27                        # VIA78 M7-side metal half height (stack13.lef: RECT -0.016 -0.027 0.016 0.027)
VIA78_M8_HALF_HEIGHT = 20                        # VIA78 M8-side metal half height (RECT -0.027 -0.020 0.027 0.020)
PAD_REACH = PAD_H // 2 - VIA78_M8_HALF_HEIGHT    # the M8 pad still covers the VIA78 M8 enclosure when its centre is this far off the cut


def pad_widths(pins):
    # A narrow M7 fragment uses a centered VIA78. Narrow both opposing
    # pads where their fixed centers cannot fit both full pad rectangles.
    centers = sorted(((pin[0] + pin[2]) // 2, net, pin) for net, pin in pins)
    xs = [x for x, _, _ in centers]
    widths = {}
    for x, net, pin in centers:
        start = bisect.bisect_right(xs, x - PAD_W - PG_PAD_SPACING)
        end = bisect.bisect_left(xs, x + PAD_W + PG_PAD_SPACING)
        for other_x, other_net, other_pin in centers[start:end]:
            if other_net == net or min(pin[2] - pin[0], other_pin[2] - other_pin[0]) >= M7_PAIR_MIN_WIDTH:
                continue
            if max(pin[1], other_pin[1]) >= min(pin[3], other_pin[3]):
                continue
            width = (abs(x - other_x) - PG_PAD_SPACING) // 2 * 2
            if MIN_PAD_WIDTH <= width < PAD_W:
                widths[net, pin] = min(widths.get((net, pin), PAD_W), width)
    return widths


def full_contact_lower_widths(pins, widths):
    """Keep both cuts and the full M10/M11 landing while clearing M8/M9."""
    minimum = 2 * (70 + 27)  # paired offsets +/-70 and VIA78 M8 enclosure +/-27
    centers = sorted(((pin[0] + pin[2]) // 2, net, pin) for net, pin in pins
                     if pin[2] - pin[0] >= M7_PAIR_MIN_WIDTH and (net, pin) not in widths)
    xs = [x for x, _, _ in centers]
    lower = {}
    for i, (x, net, pin) in enumerate(centers):
        first = bisect.bisect_left(xs, x + max(minimum + PG_LOWER_SPACING, PAD_W + PG_PAD_SPACING), i + 1)
        last = bisect.bisect_left(xs, x + PAD_W + PG_LOWER_SPACING, first)
        for peer_x, peer_net, peer in centers[first:last]:
            if net == peer_net or max(pin[1], peer[1]) >= min(pin[3], peer[3]):
                continue
            width = (peer_x - x - PG_LOWER_SPACING) // 2 * 2
            lower[net, pin] = min(lower.get((net, pin), PAD_W), width)
            lower[peer_net, peer] = min(lower.get((peer_net, peer), PAD_W), width)
    return lower


def same_net_rails(pins):
    """Same-net M7 rectangles that abut a pin along its entire vertical edge."""
    low_edges = collections.defaultdict(list)
    high_edges = collections.defaultdict(list)
    for net, pin in pins:
        low_edges[net, pin[0]].append(pin)
        high_edges[net, pin[2]].append(pin)
    for net, pin in pins:
        x0, y0, x1, y1 = pin
        neighbors = high_edges[net, x0] + low_edges[net, x1]
        rails = [r for r in neighbors if r[1] <= y0 and y1 <= r[3]]
        if rails:
            yield net, pin, rails


def narrow_pin_access(pins):
    """Fit a centered VIA78 into a pin and its edge-connected same-net M7 neighbor."""
    access = {}
    for net, pin, rails in same_net_rails(pins):
        x0, _, x1, _ = pin
        if x1 - x0 >= 2 * M7_VIA_HALF_WIDTH:
            continue
        nominal_x = (x0 + x1) // 2
        candidates = []
        for nx0, _, nx1, _ in rails:
            lo = min(x0, nx0) + M7_VIA_HALF_WIDTH
            hi = max(x1, nx1) - M7_VIA_HALF_WIDTH
            if lo <= hi:
                candidates.append(max(lo, min(hi, nominal_x)))
        if candidates:
            access[net, pin] = min(candidates, key=lambda x: (abs(x - nominal_x), x))
    return access


def clear_lower_feature_edges(pins, widths, lower_widths, access):
    """Trim a neighboring same-net pad if a shifted fragment leaves a short edge."""
    for net, pin, rails in same_net_rails(pins):
        anchor = access.get((net, pin))
        if anchor is None:
            continue
        pin_lower = lower_widths.get((net, pin), lower_pad_width(widths.get((net, pin), PAD_W)))
        for rail in rails:
            key = net, rail
            center = (rail[0] + rail[2]) // 2
            width = widths.get(key, PAD_W)
            lower = lower_widths.get(key, lower_pad_width(width))
            if not rail[0] <= anchor <= rail[2]:
                continue
            distance = abs(center - anchor)
            edge = distance + (pin_lower - lower) // 2
            if not 0 < edge < PG_LOWER_FEATURE:
                continue
            trimmed = lower - 2 * (PG_LOWER_FEATURE - edge)
            paired = width == PAD_W and rail[2] - rail[0] >= M7_PAIR_MIN_WIDTH
            minimum = 2 * (70 + 27) if paired else 2 * 27
            if minimum <= trimmed and distance < (trimmed + pin_lower) // 2:
                lower_widths[key] = trimmed


def via78_cut_deltas(pins, widths):
    """Keep a single cut clear of the pair on its wider same-net M7 rail."""
    offsets = {}
    for net, pin, rails in same_net_rails(pins):
        x0, _, x1, _ = pin
        if not 2 * M7_VIA_HALF_WIDTH <= x1 - x0 < M7_PAIR_MIN_WIDTH:
            continue
        nominal_x = (x0 + x1) // 2
        paired_cuts = [x
                       for rail in rails if rail[2] - rail[0] >= M7_PAIR_MIN_WIDTH and (net, rail) not in widths
                       for x in ((rail[0] + rail[2]) // 2 - 70, (rail[0] + rail[2]) // 2 + 70)]
        if all(abs(x - nominal_x) >= VIA78_CUT_PITCH for x in paired_cuts):
            continue
        lower, upper = x0 + M7_VIA_HALF_WIDTH, x1 - M7_VIA_HALF_WIDTH
        pad_half_width = lower_pad_width(widths.get((net, pin), PAD_W)) // 2
        # VIA78 has an M8 enclosure of +/-27 nm around its cut center.
        lower = max(lower, nominal_x - pad_half_width + 27)
        upper = min(upper, nominal_x + pad_half_width - 27)
        candidates = [x for center in paired_cuts for x in (center - VIA78_CUT_PITCH, center + VIA78_CUT_PITCH)
                      if lower <= x <= upper and all(abs(x - peer) >= VIA78_CUT_PITCH for peer in paired_cuts)]
        if candidates:
            offsets[net, pin] = min(candidates, key=lambda x: (abs(x - nominal_x), x)) - nominal_x
    return offsets


def via78_neighbor_offsets(pins, widths, lower_widths, access, deltas):
    """Clear the movable rail cut from a fixed cut seated from a narrow fragment."""
    by_rail = collections.defaultdict(set)
    for net, pin, rails in same_net_rails(pins):
        anchor = access.get((net, pin))
        if anchor is None:
            continue
        for rail in rails:
            if rail[0] <= anchor <= rail[2] and rail[2] - rail[0] >= 2 * M7_VIA_HALF_WIDTH:
                by_rail[net, rail].add(anchor)
    result = {}
    for key, anchors in by_rail.items():
        _, (x0, _, x1, _) = key
        middle = (x0 + x1) // 2
        width = widths.get(key, PAD_W)
        lower = lower_widths.get(key, lower_pad_width(width))
        paired = width == PAD_W and x1 - x0 >= M7_PAIR_MIN_WIDTH
        preferred = (-70, 70) if paired else (deltas.get(key, 0),)
        actual = [middle + offset for offset in preferred]
        lo = max(x0 + M7_VIA_HALF_WIDTH, middle - lower // 2 + 27)
        hi = min(x1 - M7_VIA_HALF_WIDTH, middle + lower // 2 - 27)
        for i, center in enumerate(actual):
            if all(abs(center - a) >= VIA78_CUT_PITCH for a in anchors):
                continue
            other_centers = anchors.union(actual[:i], actual[i + 1:])
            targets = [x for c in other_centers for x in (c - VIA78_CUT_PITCH, c + VIA78_CUT_PITCH)
                       if lo <= x <= hi and all(abs(x - other) >= VIA78_CUT_PITCH for other in other_centers)]
            if targets:
                actual[i] = min(targets, key=lambda x: (abs(x - center), x))
        offsets = tuple(x - middle for x in actual)
        if offsets != preferred:
            result[key] = offsets
    return result


def pad_y_range(pin, bounds=None):
    """(lowest, highest) pad centre y for a jog whose pad may overhang the pin: the VIA78 cut keeps its M7-side metal inside the
    pin rectangle (cut_y) and the pad still covers the VIA78 M8 enclosure.  bounds = (y_min, y_max) the pad must stay within
    (the block instance).  None when the pin is too short for a VIA78."""
    y0, y1 = pin[1], pin[3]
    if y1 - y0 < 2 * VIA78_M7_HALF_HEIGHT:
        return None
    lo, hi = y0 + VIA78_M7_HALF_HEIGHT - PAD_REACH, y1 - VIA78_M7_HALF_HEIGHT + PAD_REACH
    if bounds is not None:
        lo, hi = max(lo, bounds[0] + PAD_H // 2), min(hi, bounds[1] - PAD_H // 2)
    return (lo, hi) if lo <= hi else None


def cut_y(pin, pad_y):
    """VIA78 cut centre for a pad centred at pad_y: inside the pin with its M7-side enclosure."""
    return max(pin[1] + VIA78_M7_HALF_HEIGHT, min(pin[3] - VIA78_M7_HALF_HEIGHT, pad_y))


class PgPadReservations:
    # Previously assigned M8-M11 pads and M11 jogs in die coordinates.

    def __init__(self):
        self.bins = collections.defaultdict(list)
        self.x_bucket = PAD_W + PG_PAD_SPACING

    def add(self, net, x, lo, hi, width=PAD_W, pad_y=None, lower_width=None):
        if lower_width is None:
            lower_width = lower_pad_width(width)
        if pad_y is None:
            pad_y = (lo + hi) // 2
        for y_bucket in range(lo // ROW, hi // ROW + 1):
            self.bins[x // self.x_bucket, y_bucket].append((net, x, lo, hi, width, pad_y, lower_width))

    def opposite_y(self, net, x, lo, hi, width=PAD_W, upper_only=False, lower_width=None):
        if lower_width is None:
            lower_width = lower_pad_width(width)
        span = set()
        search_dx = PAD_W + PG_LOWER_SPACING
        for x_bucket in range((x - search_dx) // self.x_bucket, (x + search_dx) // self.x_bucket + 1):
            for y_bucket in range((lo - PG_LOWER_SPACING) // ROW, (hi + PG_LOWER_SPACING) // ROW + 1):
                for owner, cx, a, b, other_width, py, other_lower in self.bins.get((x_bucket, y_bucket), ()):
                    if owner == net:
                        continue
                    dx = abs(cx - x)
                    gap = dx - (other_width + width) // 2
                    if gap < PG_PAD_SPACING and a - PG_PAD_SPACING < hi and b + PG_PAD_SPACING > lo:
                        span.add((a - PG_PAD_SPACING, b + PG_PAD_SPACING))
                    if upper_only or (lower_width == other_lower == PAD_W):
                        continue
                    lower_gap = dx - (lower_width + other_lower) // 2
                    lower_margin = PAD_H // 2 + PG_LOWER_SPACING
                    if lower_gap < PG_LOWER_SPACING and py - lower_margin < hi and py + lower_margin > lo:
                        span.add((py - lower_margin, py + lower_margin))
        return span


def m11_cap_bridges(rows, reservations):
    """Continue two already overlapping same-net M11 landings through their cap edges."""
    half_width = MIN_PAD_WIDTH // 2
    for (net, y), columns in rows.items():
        ordered = sorted(columns.items())
        y0, y1 = y - M11_TOP_LANDING_HALF_HEIGHT, y + M11_TOP_LANDING_HALF_HEIGHT
        for (left, left_width), (right, right_width) in zip(ordered, ordered[1:]):
            gap = right - left - 2 * half_width
            if not 0 < gap < PG_PAD_SPACING or right - left >= (left_width + right_width) // 2:
                continue
            if left_width == right_width == PAD_W:
                continue
            x0, x1 = left + half_width, right - half_width
            center = (x0 + x1) // 2
            search_width = 2 * ((gap + 1) // 2)
            if not reservations.opposite_y(net, center, y0, y1, search_width, upper_only=True):
                yield net, (x0, y0, x1, y1)


def pad_separation(net_a, x_a, w_a, lower_a, net_b, x_b, w_b, lower_b):
    """smallest centre-to-centre y distance at which opposite-net pads of two pins clear each other, by the reservation rule
    itself (0 when they clear at the same y)."""
    for dy in range(0, 2 * ROW, 2):
        r = PgPadReservations()
        r.add(net_a, x_a, -PAD_H // 2, PAD_H // 2, w_a, pad_y=0, lower_width=lower_a)
        if not r.opposite_y(net_b, x_b, dy - PAD_H // 2, dy + PAD_H // 2, w_b, lower_width=lower_b):
            return dy
    return 2 * ROW


def staggered_pins(pins, widths, lower_widths, access):
    """{(net, pin): "low" | "high"} for the M7 supply pins whose pad cannot sit beside an opposite-net pad of another pin
    without a vertical offset that neither pin's own rectangle can give (pads are PAD_H tall and keep PG_PAD_SPACING /
    PG_LOWER_SPACING from the opposite net; a short pin leaves only its height minus PAD_H of travel).  The pair is solved
    together: VDD takes the lowest pad centre the pin allows and VSS the highest, so the opposite net's pad no longer
    depends on which of the two was seated first.  Pins that clear each other at some y inside their own rectangles are not
    listed."""
    info = []
    for net, pin in pins:
        width = widths.get((net, pin), PAD_W)
        info.append(((access.get((net, pin), (pin[0] + pin[2]) // 2)), net, pin, width, lower_widths.get((net, pin), lower_pad_width(width))))
    info.sort()
    xs = [i[0] for i in info]
    out = {}
    reach = PAD_W + PG_LOWER_SPACING
    for n, (x, net, pin, width, lower) in enumerate(info):
        for other in info[bisect.bisect_left(xs, x - reach):bisect.bisect_right(xs, x + reach)]:
            ox, onet, opin, owidth, olower = other
            if onet == net or max(pin[1], opin[1]) >= min(pin[3], opin[3]):
                continue
            need = pad_separation(net, x, width, lower, onet, ox, owidth, olower)
            if not need:
                continue
            have = max(opin[3] - PAD_H // 2 - (pin[1] + PAD_H // 2), pin[3] - PAD_H // 2 - (opin[1] + PAD_H // 2), 0)
            if need > have:
                out[net, pin] = "low" if net == "VDD" else "high"
                out[onet, opin] = "low" if onet == "VDD" else "high"
    return out


def pad_clear(x, y, x_metal, width):
    half_w, half_h = width // 2, PAD_H // 2
    return not any(a < x + half_w and c > x - half_w and b < y + half_h and d > y - half_h
                   for a, b, c, d in x_metal)


def pad_candidates(target, lower, upper, forbidden):
    half = PAD_H // 2
    points = {target, lower, upper}
    points.update(point for a, b in forbidden for point in (a - half, b + half))
    return sorted((p for p in points if lower <= p <= upper and
                   all(a >= p + half or b <= p - half for a, b in forbidden)),
                  key=lambda p: (abs(p - target), p))


def contacts13(pin, net, inst_y0, inst_y1, rows, metal=(), blocked_y=(), w12=DEFAULTS["w12"], domains=(), reservations=None, width=PAD_W, access_x=None, lower_width=None):
    """one block M7 supply pin rect (die frame) -> ([(x, y)], {reason: count})"""
    x0, y0, x1, y1 = pin
    x = (x0 + x1) // 2 if access_x is None else access_x
    got, why = [], collections.Counter()
    ys = [r[0] for r in rows]
    first = bisect.bisect_left(ys, y0 + PAD_H // 2)
    for k, (y, n) in enumerate(rows[first:bisect.bisect_right(ys, y1 - PAD_H // 2)], first):
        if domains and n is not None:
            n = net_at(k, n, x, y, domains)
        if n != net or y - inst_y0 < EDGE or inst_y1 - y < EDGE:
            continue
        row_y = y
        if blocked_y:
            # Keep the full M12 via enclosure inside the stripe, including after a slide.
            moved = slide(y, blocked_y, w12 // 2 - M12_LANDING_HALF)
            if moved is None:
                why["no_free_y"] += 1
                continue
            why["slid"] += moved != y
            y = moved
        if not pad_clear(x, y, metal, width):
            why["block_metal"] += 1
            continue
        half = PAD_H // 2
        if reservations is not None and reservations.opposite_y(net, x, y - half, y + half, width, lower_width=lower_width):
            reach = w12 // 2 - M12_LANDING_HALF
            lower = max(y0 + half, inst_y0 + EDGE, row_y - reach)
            upper = min(y1 - half, inst_y1 - EDGE, row_y + reach)
            forbidden = reservations.opposite_y(net, x, lower - half, upper + half, width, lower_width=lower_width)
            forbidden.update((a - 40, b + 40) for a, b in blocked_y)
            forbidden.update((b, d) for a, b, c, d in metal if a < x + width // 2 and c > x - width // 2)
            moved = next(iter(pad_candidates(y, lower, upper, forbidden)), None)
            if moved is None:
                why["opposite_net_pad_blocked"] += 1
                continue
            why["opposite_net_pad_slid"] += 1
            y = moved
        got.append((x, y))
    return got, why


def master_names(names, blk):
    """{die master name: list key}.  A map written the other way round ({list key: master}, die kit.json order) is
    inverted: the right direction is the one whose values are list keys."""
    if sum(k in blk for k in names) > sum(v in blk for v in names.values()):
        return {v: k for k, v in names.items()}
    return names


MAX_JOG = 2 * 8640                               # two same-net row pitches


def jog13(pin, net, rows, metal=(), blocked_y=(), domains=(), max_jog=MAX_JOG, upper_y=(), reservations=None, width=PAD_W, access_x=None, lower_width=None, stagger=None, bounds=None):
    """a pin rect without a direct contact -> (x, y_pad, y_row) or None: the pad inside the rect (clear of blocked ranges
    and block metal: its via stack passes M8 / M9), then the nearest same-net row.  The M11 strap and the M11-M12 via lie
    above every block layer (blocks stop at M9), so only upper_y = block metal on M11 / M12 can block that path.
    The pad stays inside the rectangle first.  When that finds nothing the pad may overhang the rectangle (pad_y_range: the
    VIA78 cut stays in the pin, see cut_y) with the same blocked / metal / reservation clearances; a pin in `stagger`
    ("low" / "high", staggered_pins) starts from that end of the range."""
    x0, y0, x1, y1 = pin
    x = (x0 + x1) // 2 if access_x is None else access_x
    half = PAD_H // 2

    def clear(a, b):                                           # the pad column from y = a to y = b
        if any(lo < b + 40 and hi > a - 40 for lo, hi in blocked_y):
            return False
        return not any(c < x + width // 2 and e > x - width // 2 and d < b and f > a for c, d, e, f in metal)

    mid = (y0 + y1) // 2
    lo, hi = y0 + half, y1 - half
    if lo > hi:
        lo = hi = mid
    forbidden = () if reservations is None else reservations.opposite_y(net, x, y0 - max_jog - half, y1 + max_jog + half, width, lower_width=lower_width)
    ranges = list(forbidden) + [(a - 40, b + 40) for a, b in blocked_y]
    strict = [c for c in pad_candidates(mid, lo, hi, ranges) if clear(c - half, c + half)]
    reach = pad_y_range(pin, bounds)
    over = []
    if reach is not None:
        target = {"low": reach[0], "high": reach[1]}.get(stagger, mid)
        over = [c for c in pad_candidates(target, reach[0], reach[1], ranges) if clear(c - half, c + half)]
    ys = [r[0] for r in rows]
    # a staggered pin tries its end of the range first; every other pin keeps the inside-the-pin pads first
    tiers = [over, strict] if stagger and over else [strict, [c for c in over if c not in strict]]
    for pads in tiers:
        for yp in pads:
            i0, i1 = bisect.bisect_left(ys, yp - max_jog), bisect.bisect_right(ys, yp + max_jog)
            for k in sorted(range(i0, i1), key=lambda k: (abs(ys[k] - yp), ys[k])):
                yr, n = rows[k]
                if domains and n is not None:
                    n = net_at(k, n, x, yr, domains)
                a, b = min(yp, yr) - half, max(yp, yr) + half
                upper_half = M11_TOP_LANDING_HALF_HEIGHT if width != PAD_W else half
                pg_clear = reservations is None or not reservations.opposite_y(
                    net, x, min(yp, yr) - upper_half, max(yp, yr) + upper_half, width, upper_only=True)
                if n == net and pg_clear and not any(lo_ < b + 40 and hi_ > a - 40 for lo_, hi_ in upper_y):
                    return x, yp, yr
    return None


M12_GAP_HALF = 540                               # clock landing half width 180 + M12 space 360
M12_GAP_REACH = 540                              # the same in y: a landing this far beyond a row's edge is still too close to it
SAME_NET_ROWS = 2                                # nets alternate: the next row of the same net


class M12Gaps:
    """Where the M12 supply rows are open for die clock taps.  spec = {"source": text, "gaps": [{"x_um", "y_um", "name"[, "half_um"]}][,
    "neighbours_ok": [[{"name", "x_um", "y_um"}, {...}], ...]]}; a gap opens the full width of the row nearest to y over x -/+ half
    (default 0.54 um).  Refused (ValueError with every reason): a gap where no row comes closer than the M12 space to the landing
    (needless, or its place is wrong) or outside the die; two gaps in neighbouring rows of the same net that overlap in x (they share
    the way around), unless the list's owner accepts that very pair in neighbours_ok (both names and places); an accepted pair that is
    not there."""

    def __init__(self, spec, rows, width, w12):
        self.cut, bad, placed = collections.defaultdict(list), [], collections.defaultdict(list)
        ys = [y for y, _n in rows]

        def key(g):
            return str(g.get("name", "")), round(float(g["x_um"]) * DBU), round(float(g["y_um"]) * DBU)
        for i, g in enumerate(spec["gaps"]):
            (_, x, y), half = key(g), round(float(g.get("half_um", M12_GAP_HALF / DBU)) * DBU)
            j = bisect.bisect_left(ys, y)
            k = min((c for c in (j - 1, j) if 0 <= c < len(ys)), key=lambda c: abs(ys[c] - y))
            if half <= 0 or not 0 <= x <= width or abs(ys[k] - y) >= w12 // 2 + M12_GAP_REACH:
                bad.append(f"gap {i} {g.get('name', '')} at ({g['x_um']}, {g['y_um']}): no M12 row within reach")
            else:
                placed[k].append((max(0, x - half), min(width, x + half), key(g)))
        self.count = sum(map(len, placed.values()))
        for k, v in placed.items():
            self.cut[k] = self.merged([(a, b) for a, b, _ in v])
        near = {frozenset((p, q)) for k in placed for a, b, p in placed[k] for c, d, q in placed.get(k + SAME_NET_ROWS, ()) if c < b and d > a}
        agreed = {frozenset(map(key, pair)) for pair in spec.get("neighbours_ok") or ()}
        self.neighbours = len(near)
        for text, pairs in (("lie side by side in neighbouring rows of the same net and are not accepted", near - agreed),
                            ("are accepted as neighbours but not in the list", agreed - near)):
            bad += [" and ".join(f"{n} ({x / DBU:g}, {y / DBU:g})" for n, x, y in sorted(pair)) + " " + text for pair in sorted(pairs, key=sorted)]
        if bad:
            raise ValueError(f"PG_M12_GAPS: {len(bad)} entries refused: " + "; ".join(bad[:20]))

    @staticmethod
    def merged(spans):
        out = []
        for a, b in sorted(spans):
            if out and a <= out[-1][1]:
                out[-1] = (out[-1][0], max(b, out[-1][1]))
            else:
                out.append((a, b))
        return out

    def open(self, k, a, b):
        """does row k miss metal anywhere in [a, b]"""
        return any(c < b and d > a for c, d in self.cut.get(k, ()))

    def pieces(self, k, piece, crossings):
        """[(a, b, net)] left of one drawn row piece.  crossings = [(a, b)] every same-net M13 crossing (full via array width); a rest
        without a complete one would hang in the air: it is left out and becomes part of the gap."""
        a, b, net = piece
        rest, at = [], a
        for c, d in self.cut.get(k, ()):
            if d <= a or c >= b:
                continue
            if c > at:
                rest.append((at, c))
            at = d
        if at < b:
            rest.append((at, b))
        if rest == [(a, b)]:
            return [piece], 0
        keep = [r for r in rest if any(r[0] <= c and d <= r[1] for c, d in crossings)]
        lost = [r for r in rest if r not in keep]
        if lost:
            self.cut[k] = self.merged(self.cut[k] + lost)
        return [(c, d, net) for c, d in keep], len(lost)

    def rows_at(self, rows, x, half, y0, y1):
        """the row list with no net where a row between y0 and y1 is open at x -/+ half: contacts and jogs then pass it by.  The list
        itself when none is (nearly every pin)."""
        k0, k1 = ((y - rows[0][0]) // ROW for y in (y0, y1))
        shut = [k for k in range(max(0, k0), min(len(rows), k1 + 2)) if k in self.cut and self.open(k, x - half, x + half)]
        if not shut:
            return rows
        out = list(rows)
        for k in shut:
            out[k] = (rows[k][0], None)
        return out


def jog_stack_ops(pin, x, yp, yr, width, lower_width, via_offsets, bottom_offsets):
    """geometry of one jog, as ("box", layer, x0, y0, x1, y1) / ("via", via, x, y) in emission order: the pad M8..M11 at yp, its
    cuts (VIA78 at cut_y(pin, yp): inside the pin, M8 enclosure covered), VIAM10_M11, and the M11 strap up to the row yr (the
    VIAM11_M12 landing at yr is added by the caller)."""
    ops = []
    for lay in PAD_LAYERS:
        half_w = (lower_width if lay in ("M8", "M9") else width) // 2
        ops.append(("box", lay, x - half_w, yp - PAD_H // 2, x + half_w, yp + PAD_H // 2))
    for v in PAIR_VIAS:
        for offset in bottom_offsets if v == "VIA78" else via_offsets:
            ops.append(("via", v, x + offset, cut_y(pin, yp) if v == "VIA78" else yp))
    ops.append(("via", ONE_VIAS[0], x, yp))
    ops.append(("box", "M11", x - width // 2, min(yp, yr) - PAD_H // 2, x + width // 2, max(yp, yr) + PAD_H // 2))
    return ops


def build(env=os.environ):
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, env["PG_IN"])
    block, tech = db.getChip().getBlock(), db.getTech()
    p = {k: int(env.get("PG_" + k.upper(), v)) for k, v in DEFAULTS.items()}
    die = block.getDieArea()
    W, H = die.xMax(), die.yMax()
    layer = {n: tech.findLayer(n) for n in PAD_LAYERS + ("M7", "M12", "M13")}
    vias = {n: tech.findVia(n) for n in PAIR_VIAS + ONE_VIAS + ("VIAM12_M13",)}
    missing = [n for n, v in list(layer.items()) + list(vias.items()) if v is None]
    if missing:
        raise SystemExit("die_pg_stack13: database is not on the stack13 tech LEF, missing %s" % missing)
    if tech.findLayer("M14") is not None:
        raise SystemExit("die_pg_stack13: this is a 14-layer database")
    rows, s13 = m14_rows(H, p["w12"]), m13_stripes(W, p["w13"], p["half13"], p["x0_13"])
    metal = json.load(open(env["PG_BLOCK_METAL"])) if env.get("PG_BLOCK_METAL") else {}
    blk = json.load(open(env["PG_BLOCKED"])) if env.get("PG_BLOCKED") else {}
    names = master_names(json.load(open(env["PG_NAME_MAP"])) if env.get("PG_NAME_MAP") else {}, blk)
    K = max(1, int(env.get("PG_K", 4)))
    domains = snap_domains(plan_domains(json.load(open(env["PG_PLAN"]))) if env.get("PG_PLAN") else [], W, H)
    dnets = sorted({n for n, _r in domains})
    allnets = NETS + tuple(dnets)
    wires, pins, nets = {}, {}, {}
    for name in allnets:
        net = block.findNet(name) or odb.dbNet.create(block, name)
        net.setSpecial()
        net.setSigType("GROUND" if name == "VSS" else "POWER")
        nets[name] = net
        wires[name] = odb.dbSWire.create(net, "ROUTED")
        bt = block.findBTerm(name) or odb.dbBTerm.create(net, name)
        bt.setSigType("GROUND" if name == "VSS" else "POWER")
        bt.setSpecial()
        pins[name] = odb.dbBPin.create(bt)
        pins[name].setPlacementStatus("FIRM")

    pad_boxes = []                       # every M8..M11 rectangle written below: the die's M8..M11 PG metal (die_infra.pg_pads reads exactly this list)

    def box(net, lay, a, b, c, d):
        if lay in PAD_LAYERS:
            pad_boxes.append({"net": net, "layer": lay, "um": [a / DBU, b / DBU, c / DBU, d / DBU]})
        odb.dbSBox_create(wires[net], layer[lay], a, b, c, d, "STRIPE")

    def via(net, v, x, y):
        odb.dbSBox_create(wires[net], vias[v], x, y, "STRIPE")

    m11_caps = collections.defaultdict(dict)

    def top_landing(net, x, y, width):
        via(net, ONE_VIAS[1], x, y)
        columns = m11_caps[net, y]
        columns[x] = max(columns.get(x, 0), width)

    gaps, left_out, half13 = None, 0, p["w13"] // 2
    if env.get("PG_M12_GAPS"):
        gaps = M12Gaps(json.load(open(env["PG_M12_GAPS"])), rows, W, p["w12"])
    for k, (y, n) in enumerate(rows):
        for a, b, m in stripe_pieces(k, n, y, W, p["w12"], True, domains):
            kept = [(a, b, m)]
            if gaps is not None and gaps.open(k, a, b):
                kept, lost = gaps.pieces(k, (a, b, m), [(x - half13, x + half13) for j, (x, base) in enumerate(s13)
                                                       if a <= x <= b and net_at(j, base, x, y, domains) == m])
                left_out += lost
            for c, d, m_ in kept:
                box(m_, "M12", c, y - p["w12"] // 2, d, y + p["w12"] // 2)
    for j, (x, n) in enumerate(s13):
        for a, b, m in stripe_pieces(j, n, x, H, p["w13"], False, domains):
            box(m, "M13", x - p["w13"] // 2, a, x + p["w13"] // 2, b)
            odb.dbBox.create(pins[m], layer["M13"], x - p["w13"] // 2, a, x + p["w13"] // 2, b)
    n1213 = lost1213 = 0
    span = (p["w13"] // 2 - 200) // CUT_PITCH_1213
    for k, (y, base12) in enumerate(rows):
        for j, (x, base13) in enumerate(s13):
            n = net_at(k, base12, x, y, domains)
            if n == net_at(j, base13, x, y, domains):
                if gaps is not None and gaps.open(k, x - half13, x + half13):
                    lost1213 += 1
                    continue
                for i in range(-span, span + 1):
                    via(n, "VIAM12_M13", x + CUT_PITCH_1213 * i, y)
                    n1213 += 1
    print("DIE_PG_STACK13 stripes", len(rows), len(s13), "M12-M13 vias", n1213, flush=True)
    stats, unlisted, dead = collections.Counter(), set(), []
    reservations = PgPadReservations()
    master_pin_rules = {}
    unseated = []
    for inst in block.getInsts():
        master = inst.getMaster()
        if not master.isBlock():
            continue
        if not any(t.getName() in allnets for t in master.getMTerms()):
            stats["block_instances_without_supply_pins"] += 1      # route-only anchors: nothing to power or list
            continue
        loc = inst.getLocation()
        w, h = master.getWidth(), master.getHeight()
        orient = inst.getOrient()
        stats["instances"] += 1
        stats["instances_off_row_lattice"] += bool(loc[1] % ROW)
        bm = blocked_of(master.getName(), blk, names)
        stats["instances_with_blocked_list"] += bm is not None
        listed = bm is not None or master.getName() in metal
        stats["instances_listed"] += listed
        if not listed:
            unlisted.add(master.getName())
        bm = bm or {}
        before, rects_before = stats["stacks"], stats["pin_rects"]
        if master.getName() not in master_pin_rules:
            native_pins = [
                (term.getName(), (g.xMin(), g.yMin(), g.xMax(), g.yMax()))
                for term in master.getMTerms() if term.getName() in allnets
                for mpin in term.getMPins() for g in mpin.getGeometry()
                if g.getTechLayer() is not None and g.getTechLayer().getName() == "M7"
            ]
            widths = pad_widths(native_pins)
            lower_widths = full_contact_lower_widths(native_pins, widths)
            access = narrow_pin_access(native_pins)
            clear_lower_feature_edges(native_pins, widths, lower_widths, access)
            cut_deltas = via78_cut_deltas(native_pins, widths)
            neighbor_cuts = via78_neighbor_offsets(native_pins, widths, lower_widths, access, cut_deltas)
            stagger = staggered_pins(native_pins, widths, lower_widths, access)
            master_pin_rules[master.getName()] = widths, lower_widths, access, cut_deltas, neighbor_cuts, stagger
        widths, lower_widths, access, cut_deltas, neighbor_cuts, stagger = master_pin_rules[master.getName()]
        m = metal.get(master.getName(), {})
        placed = [place_rect(orient, loc[0], loc[1], w, h, r) for lay in PAD_LAYERS for r in m.get(lay, ())]
        for mterm in master.getMTerms():
            name = mterm.getName()
            if name not in allnets:
                continue
            it = inst.findITerm(name)
            if it is not None and it.getNet() is None:
                it.connect(nets[name])
                stats["supply_iterms_connected"] += 1
            for mpin in mterm.getMPins():
                for g in mpin.getGeometry():
                    if g.getTechLayer() is None or g.getTechLayer().getName() != "M7":
                        continue
                    local_pin = g.xMin(), g.yMin(), g.xMax(), g.yMax()
                    pin = place_rect(orient, loc[0], loc[1], w, h, local_pin)
                    width = widths.get((name, local_pin), PAD_W)
                    lower_width = lower_widths.get((name, local_pin), lower_pad_width(width))
                    local_center = (local_pin[0] + local_pin[2]) // 2
                    shift = access.get((name, local_pin), local_center) - local_center
                    contact_x = None
                    if shift:
                        local_x = local_center + shift
                        contact_x = loc[0] + (w - local_x if orient in ("MY", "R180") else local_x)
                    stats["pin_rects_with_reseated_via78"] += bool(shift)
                    via_offsets = (0,) if width != PAD_W or local_pin[2] - local_pin[0] < M7_PAIR_MIN_WIDTH else (-70, 70)
                    bottom_offsets = neighbor_cuts.get((name, local_pin))
                    if bottom_offsets is None:
                        delta = cut_deltas.get((name, local_pin), 0)
                        bottom_offsets = (delta,) if delta else via_offsets
                    moved_cut = bottom_offsets != via_offsets
                    if moved_cut and orient in ("MY", "R180"):
                        bottom_offsets = tuple(-offset for offset in reversed(bottom_offsets))
                    stats["narrow_pad_pin_rects"] += width != PAD_W
                    stats["full_pad_pin_rects_with_narrow_m8_m9"] += width == PAD_W and lower_width < PAD_W
                    near = [r for r in placed if r[0] < pin[2] + PAD_W and r[2] > pin[0] - PAD_W]
                    cx = (g.xMin() + g.xMax()) // 2
                    col = next((v for kx, v in bm.items() if abs(int(kx) - cx) <= 2), ())
                    col = [(loc[1] + h - b, loc[1] + h - a) if orient in ("MX", "R180") else (loc[1] + a, loc[1] + b)
                           for a, b in col]
                    here = rows if gaps is None else gaps.rows_at(rows, contact_x if contact_x is not None else (pin[0] + pin[2]) // 2, max(width // 2, M12_LANDING_HALF),
                                                                  pin[1] - MAX_JOG, pin[3] + MAX_JOG)
                    got, why = contacts13(pin, name, loc[1], loc[1] + h, here, near, col, p["w12"], domains, reservations, width, access_x=contact_x, lower_width=lower_width)
                    stats.update(why)
                    stats["pin_rects"] += 1
                    if not got and env.get("PG_JOG", "1") != "0":
                        j = jog13(pin, name, here, near, col, domains, reservations=reservations, width=width, access_x=contact_x, lower_width=lower_width,
                                  stagger=stagger.get((name, local_pin)), bounds=(loc[1], loc[1] + h))
                        if j:
                            x, yp, yr = j
                            for op in jog_stack_ops(pin, x, yp, yr, width, lower_width, via_offsets, bottom_offsets):
                                if op[0] == "box":
                                    box(name, *op[1:])
                                else:
                                    via(name, *op[1:])
                            stats["jogged_pad_overhangs_pin"] += not pin[1] + PAD_H // 2 <= yp <= pin[3] - PAD_H // 2
                            stats["jogged_staggered"] += (name, local_pin) in stagger
                            top_landing(name, x, yr, width)
                            radius = M11_TOP_LANDING_HALF_HEIGHT if width != PAD_W else PAD_H // 2
                            reservations.add(name, x, min(yp, yr) - radius, max(yp, yr) + radius, width, pad_y=yp, lower_width=lower_width)
                            stats["jogged"] += 1
                            stats["stacks"] += 1
                            got = [(x, yp)]
                            thin_got = []
                        else:
                            stats["pin_rects_without_contact"] += 1
                            if why["opposite_net_pad_blocked"] or jog13(pin, name, here, near, col, domains, width=width, access_x=contact_x, lower_width=lower_width,
                                                                          stagger=stagger.get((name, local_pin)), bounds=(loc[1], loc[1] + h)):
                                stats["opposite_net_unseated"] += 1
                            thin_got = []
                    else:
                        stats["pin_rects_without_contact"] += not got
                        stats["opposite_net_unseated"] += not got and bool(why["opposite_net_pad_blocked"])
                        thin_got = thin(got, K)
                    stats["pin_rects_with_via78_clearance"] += bool(moved_cut and got)
                    if not got:
                        unseated.append({"inst": inst.getName(), "master": master.getName(), "net": name,
                                         "pin": pin, "pad_width": width, "contact_x": contact_x, "blocked": dict(why)})
                    for x, y in thin_got:
                        for lay in PAD_LAYERS:
                            half_w = (lower_width if lay in ("M8", "M9") else width) // 2
                            box(name, lay, x - half_w, y - PAD_H // 2, x + half_w, y + PAD_H // 2)
                        for v in PAIR_VIAS:
                            for offset in bottom_offsets if v == "VIA78" else via_offsets:
                                via(name, v, x + offset, y)
                        via(name, ONE_VIAS[0], x, y)
                        top_landing(name, x, y, width)
                        radius = M11_TOP_LANDING_HALF_HEIGHT if width != PAD_W else PAD_H // 2
                        reservations.add(name, x, y - radius, y + radius, width, lower_width=lower_width)
                        stats["stacks"] += 1
        if listed:
            stats["pin_rects_listed"] += stats["pin_rects"] - rects_before
        if stats["stacks"] == before:
            dead.append(inst.getName())
    for name, bridge in m11_cap_bridges(m11_caps, reservations):
        box(name, "M11", *bridge)
        stats["m11_same_net_cap_bridges"] += 1
    odb.write_db(db, env["PG_OUT"])
    out = dict(schema=SCHEMA, params=p, m12_stripes=len(rows), m13_stripes=len(s13), vias_m12_m13=n1213,
               **({} if gaps is None else dict(m12_gaps=dict(asked=gaps.count, beside_a_gap_in_the_next_row=gaps.neighbours, crossings_left_out=lost1213,
                                                            row_pieces_left_out=left_out, half_um=M12_GAP_HALF / DBU))),
               k=K, domains=len(domains), domain_nets=dnets, masters_without_list=sorted(unlisted), **stats)
    proof = metal_proof(stats["instances"], stats["instances_listed"], stats["pin_rects"], stats["pin_rects_listed"],
                        unlisted, dead)
    if stats["opposite_net_unseated"]:
        proof["verdict"] = "FAIL"
        proof["reasons"].append("%d M7 PG contacts have no clear stack or jog" % stats["opposite_net_unseated"])
    out.update(unseated_pins=unseated)
    out.update(checked=proof["verdict"] == "PASS", metal_proof=proof)
    if env.get("PG_PADS_OUT"):           # the pad-stack file the stack-13 PG model reads ($OT_DIE_PG_PADS); its sha256 goes into the kit record
        import gzip
        import hashlib
        text = json.dumps(pad_boxes, sort_keys=True).encode()
        with (gzip.GzipFile(env["PG_PADS_OUT"], "wb", mtime=0) if env["PG_PADS_OUT"].endswith(".gz") else open(env["PG_PADS_OUT"], "wb")) as f:
            f.write(text)
        out.update(pads_out=env["PG_PADS_OUT"], pads_sha256=hashlib.sha256(open(env["PG_PADS_OUT"], "rb").read()).hexdigest(), pads_count=len(pad_boxes))
    json.dump(out, open(env["PG_STATS"], "w"), indent=1)
    print("DIE_PG_STACK13", json.dumps(out))
    print("DIE_PG_STACK13_PROOF", proof["verdict"], json.dumps(proof["coverage"]), "; ".join(proof["reasons"]), flush=True)
    if stats["opposite_net_unseated"] or (proof["verdict"] != "PASS" and env.get("PG_ALLOW_UNLISTED") != "1"):
        sys.stdout.flush()
        os._exit(1)                        # `openroad -python -exit` swallows SystemExit
    return out


if os.environ.get("PG_IN") and __name__ in ("__main__", "builtins"):
    build()
