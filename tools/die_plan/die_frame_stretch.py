#!/usr/bin/env python3
"""die_frame_stretch.py PLAN_IN PLAN_OUT --types REGEX [--elastic REGEX] [--gap-um 100] [--seam-gap-um G2 --seam-re RE]
                        [--cluster-re RE] [--split-multi] [--reset-post] [--no-cross] [--passive-x elastic|rigid] [--passive-y elastic|rigid] [--grid-um 8.64] [--report R.json]
(COL-DIEFRAME 2026-12-06; the die-level form of channel_stretch.py)

RADICAL channel arm in the DIE frame.  channel_stretch.py stretches one type in its own frame, so its faces and bus windows
move while the die's partitions / ports / lanes stay: 149 schema errors 'port geometry != src type geometry != dst type
geometry in the die frame'.  Here ONE monotone step map per die axis is solved on the hard cores of every --types partition
placed in the die (every facing core pair of a partition >= --gap-um apart, --seam-re instances >= --seam-gap-um, and, unless
--no-cross, facing cores of two neighbouring --types partitions too) and that one map moves everything:

  * partitions (origin; a partition a step falls into grows, its type outline with it), die outline, die channels / io / pg
    rows, clock feed taps and landing relays, reset die relays, port windows (xo_* / x_*_out / rt_* / fi_* ...);
  * every coordinate row of every type a step cuts (the type-frame restriction of the die map, through the instance's
    orient): hard cores and contents (rigid, moved by their die-frame lower-left corner; a point inside a core follows the
    core), taps, relay sites / polylines / rank sites, internal stations, ft slots (windows, regs, bit sites), bus windows
    (rigid, moved by their die-frame low end), band / keep-out rects (corner by corner);
  * grid+explicit clock taps are re-derived on the new outline (channel_stretch.rederive_taps).

Abutment and port agreement hold by construction: two faces on one die line map to one line, a window is moved by the same
step count from both sides, every shift is a multiple of --grid-um (8.64 = the PG / track period, so on-track pins stay
on-track in both frames).

Partitions that are not --elastic (default: the --types regex) and are cut by a step are PASSIVE:
  elastic (default)  they stretch with the die map (empty bands open inside them; their types change);
  rigid              they keep their type and move as one body with the uncut partitions they share ports with (their
                     rigid cluster); refused when the cluster's uncut members disagree.
S81: --elastic '^col_' --passive-x rigid --passive-y elastic  (x steps only arise inside the two column wings: the serdes
rows under / over the wings stay whole and follow the middle; y steps cut every middle type).

With --reset-post the reset side is re-derived after the move (die_frame_reset.py; opt-in until proven die-wide): every landing reference rst_rl_<k> and
reset_tree_anchor follows its place through the map onto the re-solved tree, reset.die_relays are re-planned, tap window rows
of the re-derived taps are filled.

NOT recomputed here (the static gate lists them): path-length rows (relay_depth / relay_branch path_um and stages,
internal_stations stage counts), sink_bins_file, die lane latency; a hop that crosses a new band is longer.
--report lists per type what moved and every numeric row the walker did not know (so nothing is skipped silently)."""
import argparse, bisect, copy, json, math, re, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import channel_stretch as CS

EPS = 1e-6
DIE_PART = "$die"
FLIP = {0: ("MY", "R180"), 1: ("MX", "R180")}

POINT_KEYS = {"xy", "xy_um", "pin_xy_um", "tap_um", "sites_um", "bit_sites_um", "regs_um", "from_um", "to_um", "src_um",
              "line_um", "polyline_um", "local_taps_um", "centre_um", "collector_egress_um", "sink_sites_um", "pin_um",
              "root_um", "relay_sites", "tap", "origin_um"}
RECT_KEYS = {"rect_um", "rects_um", "origin_rect_um", "reseated_from_um", "resited_from_um", "resized_from_um",
             "tap_windows_um", "band_tap_windows_um", "keepouts_um", "tap_reserved_um", "box_um", "bbox_um", "exclude_um",
             "esd_um", "core_strip_um", "phy_macro_um",
             # KV-CLAND-CLIP 12-16: the remaining band-history rects, so a stretched type does not leave them in the
             # old frame beside a moved rect_um -- the exact defect the KV-AREA 12-08 note below records for other rows
             "halo_repaired_from_um", "repaired_from_um", "band_anchored_from_um"}
BOX_PARENTS = {"hard_cores", "contents"}          # rigid bodies: origin_um + outline_um
RIGID_RECT_PARENTS = {"macro_under_ft"}           # rigid rect_um
# KV-AREA 12-08 (gates A / C1-C3): rows the walker did not know, so they stayed in the old frame inside stretched types, silently
# (export relay legs 975-1893 um at G0; "collector root moved"; die islands / reserved sites left behind).
POINT_KEYS |= {"export_relay_xy_um", "status_pins_xy_um", "reset_sites_um", "start_sites_um", "leaf_um", "collector_root_xy",
               "root", "start_in", "outs", "reach_fix_sinks"}
RECT_KEYS |= {"stack_um", "die_islands_um", "freg_rect_um", "keepout_um"}
# small site rects (a flop stack, a die island): a corner on each side of a step is not a band -- they keep their size
SITE_RECT_KEYS = {"stack_um", "die_islands_um", "freg_rect_um"}
# lengths, sizes, limits, counts: never coordinates
LENGTH_KEYS = {"outline_um", "halo_um", "track_offset_um", "bit_site_cell_um", "max_hop_um", "reach_um", "plan_reach_um",
               "tap_reach_um", "tol_um", "max_extent_um", "max_pin_to_band_hop_um", "tap_offset_um", "pin_slide_um",
               "path_um", "span_um", "stage_um", "stage0_um", "relay_um", "grid_um", "tap_pitch_um", "tap_radius_um",
               "tap_span_um", "tap_clear_um", "station_res_um", "pitch_um", "width_um", "offset_um", "rep_um",
               "phy_pg_clip_um", "phy_pg_floor_um", "phy_pg_south_notch_um", "phy_pg_west_notch_um", "bits", "window_um", "in_window_um", "out_window_um"}


def isnum(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


class Step:
    """monotone step map in integer grid units: n(v) = cumulative steps of every threshold u <= v"""

    def __init__(self, thr):                     # [(u, cumulative n)] sorted by u
        self.u = [u for u, _ in thr]
        self.c = [c for _, c in thr]

    def __call__(self, v):
        i = bisect.bisect_right(self.u, v + EPS)
        return self.c[i - 1] if i else 0

    @property
    def total(self):
        return self.c[-1] if self.c else 0

    def cuts(self, lo, hi):
        """a threshold in (lo, hi]: the far edge moves more than the near edge"""
        return self(hi) != self(lo)


def ceil_units(v, grid):
    k = v / grid
    return int(round(k)) if abs(k - round(k)) < 1e-9 else int(math.ceil(k))


def part_rect(part, types):
    w, h = types[part["type"]]["outline_um"]
    x, y = part["origin_um"]
    return [x, y, x + w, y + h]


def type_to_die(part, wh, pt):
    """type-frame point -> die frame (schema.Plan.to_die)"""
    w, h = wh
    o = part.get("orient", "R0")
    x, y = pt[0], pt[1]
    X = w - x if o in FLIP[0] else x
    Y = h - y if o in FLIP[1] else y
    return part["origin_um"][0] + X, part["origin_um"][1] + Y


def die_cores(part, types):
    """[(die box, inst)] of the hard cores and placed contents of one partition"""
    t = types[part["type"]]
    wh = t["outline_um"]
    out = []
    for key in BOX_PARENTS:
        for c in t.get(key) or []:
            if not (isinstance(c.get("origin_um"), list) and isinstance(c.get("outline_um"), list)):
                continue
            b = CS.box(c)
            p0, p1 = type_to_die(part, wh, b[:2]), type_to_die(part, wh, b[2:])
            out.append(([min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1])], c.get("inst", ""), key))
    return out


def rigid_sets(lst, keys, ax):
    """lst: [(die box, inst)] of one partition, keys: cluster key per core (None = free).  -> (anchor low edge per core, set id per
    core, n absorbed).  The members of a cluster move as ONE body, by the step count at the lowest member low edge (the anchor).
    A free core that sits inside the cluster's span on this axis and faces a member from the low side would be pushed into that
    member (it would move more than the body), so it joins the body; bodies that interleave that way merge."""
    o = 1 - ax
    n = len(lst)
    sid = list(range(n))

    def find(i):
        while sid[i] != i:
            sid[i] = sid[sid[i]]
            i = sid[i]
        return i
    first = {}
    for i, k in enumerate(keys):
        if k is not None:
            if k in first:
                sid[find(i)] = find(first[k])
            else:
                first[k] = i
    absorbed = 0
    changed = True
    while changed:
        changed = False
        members = defaultdict(list)
        for i in range(n):
            members[find(i)].append(i)
        for r, mem in members.items():
            if len(mem) < 2:
                continue
            lo = min(lst[i][0][ax] for i in mem)
            for k in range(n):
                if find(k) == r:
                    continue
                bk = lst[k][0]
                if bk[ax] < lo - EPS:
                    continue
                for m in mem:
                    bm = lst[m][0]
                    if bk[ax + 2] <= bm[ax] + EPS and min(bk[o + 2], bm[o + 2]) - max(bk[o], bm[o]) > EPS:
                        sid[find(k)] = find(r)
                        absorbed += 1
                        changed = True
                        break
            if changed:
                break
    members = defaultdict(list)
    for i in range(n):
        members[find(i)].append(i)
    anchor = [0.0] * n
    out_id = [None] * n
    for r, mem in members.items():
        lo = min(lst[i][0][ax] for i in mem)
        for i in mem:
            anchor[i] = lo
            out_id[i] = r if len(mem) > 1 else None
    return anchor, out_id, absorbed


def solve_axis(groups, cross, ax, gap, seam_gap, seam_rx, grid, cluster=None, stats=None, anchors=None):
    """groups: {part: [(die box, inst)]}; cross: [(part a, part b)] neighbouring pairs.  Longest path over the core anchors:
    n(anchor b) - n(anchor a) >= ceil((g - sep) / grid) for every facing pair with 0 <= sep < g; n monotone.  -> Step
    cluster: {(part, inst): key}: a cluster is one rigid body (rigid_sets); pairs inside a body keep their spacing (counted in
    stats: cluster_pairs between two members, absorbed_pairs when a free core had to join).  anchors (out): {(part, inst): anchor}."""
    o = 1 - ax
    cluster = cluster or {}
    cores = []                                   # (anchor lo, box, seam, group, body id)
    n_abs = n_body = 0
    for g, lst in groups.items():
        keys = [cluster.get((g, inst)) for _, inst in lst]
        if any(k is not None for k in keys):
            anc, sid, ab = rigid_sets(lst, keys, ax)
            n_abs += ab
            n_body += len({x for x in sid if x is not None})
        else:
            anc, sid = [b[ax] for b, _ in lst], [None] * len(lst)
        for (b, inst), a_, s_, k in zip(lst, anc, sid, keys):
            cores.append((a_, b, bool(seam_rx and seam_rx.search(inst)), g, None if s_ is None else (g, s_), k is not None))
            if anchors is not None and s_ is not None:
                anchors[(g, inst)] = a_
    if stats is not None:
        stats.update(bodies=n_body, absorbed_cores=n_abs, cluster_pairs=0, absorbed_pairs=0, unordered_pairs=0)
    idx_of = defaultdict(list)
    for i, c in enumerate(cores):
        idx_of[c[3]].append(i)
    preds = defaultdict(list)

    def pairs(ia, ib):
        for i in ia:
            a = cores[i][1]
            for j in ib:
                if i == j:
                    continue
                b = cores[j][1]
                sep = b[ax] - a[ax + 2]
                if sep < -EPS:
                    continue
                g = seam_gap if (cores[i][2] or cores[j][2]) else gap
                if sep < g - EPS and min(a[o + 2], b[o + 2]) - max(a[o], b[o]) > EPS:
                    if cores[i][4] is not None and cores[i][4] == cores[j][4]:
                        if stats is not None:
                            stats["cluster_pairs" if cores[i][5] and cores[j][5] else "absorbed_pairs"] += 1
                    elif cores[j][0] - cores[i][0] <= EPS:
                        if stats is not None:
                            stats["unordered_pairs"] += 1
                    else:
                        preds[j].append((i, ceil_units(g - sep, grid)))

    for g, ia in idx_of.items():
        pairs(ia, ia)
    for ga, gb in cross:
        if ga in idx_of and gb in idx_of:
            pairs(idx_of[ga], idx_of[gb])
            pairs(idx_of[gb], idx_of[ga])
    order = sorted(range(len(cores)), key=lambda i: cores[i][0])
    n = {}
    run, thr, k = 0, [], 0
    while k < len(order):
        j = k
        while j < len(order) and cores[order[j]][0] - cores[order[k]][0] <= EPS:
            j += 1
        grp = order[k:j]
        val = run
        for b in grp:
            for a, need in preds.get(b, ()):
                if a not in n:
                    raise SystemExit("die_frame_stretch: zero-width core in a facing pair")
                val = max(val, n[a] + need)
        for b in grp:
            n[b] = val
        if val > run:
            thr.append((cores[order[k]][0], val))
            run = val
        k = j
    return Step(thr)


class Field:
    """the die displacement: per partition and axis either the die step map (elastic) or one constant (rigid body)"""

    def __init__(self, raw, types_re, elastic_re=None, gap=100.0, seam_gap=None, seam_re=None, grid=8.64, cross=True,
                 passive=("elastic", "elastic"), cluster_re=None):
        self.grid = grid
        self.types = raw["partition_types"]
        self.parts = {p["name"]: p for p in raw["partitions"]}
        self.rect = {n: part_rect(p, self.types) for n, p in self.parts.items()}
        rx, ex = re.compile(types_re), re.compile(elastic_re or types_re)
        sel = [n for n, p in self.parts.items() if rx.search(p["type"]) and self.types[p["type"]].get("hard_cores")]
        if not sel:
            raise SystemExit("die_frame_stretch: no partition type matched --types")
        self.selected = sel
        self.cores = {n: die_cores(p, self.types) for n, p in self.parts.items()}
        groups = {n: [(b, i) for b, i, k in self.cores[n] if k == "hard_cores"] for n in sel}
        seam_rx = re.compile(seam_re) if seam_re else None
        g2 = seam_gap or gap
        near = []
        if cross:
            m = max(gap, g2)
            for i, a in enumerate(sel):
                ra = self.rect[a]
                for b in sel[i + 1:]:
                    rb = self.rect[b]
                    if ra[0] - m < rb[2] and rb[0] - m < ra[2] and ra[1] - m < rb[3] and rb[1] - m < ra[3]:
                        near.append((a, b))
        # --cluster-re: cores whose instance names give the same capture groups form one rigid body (fixed-latency loops)
        cluster = {}
        if cluster_re:
            crx = re.compile(cluster_re)
            for n in sel:
                for b, i in groups[n]:
                    m = crx.search(i)
                    if m:
                        cluster[(n, i)] = "/".join(x or "" for x in m.groups())
        self.cluster_stats = [{}, {}]
        self.clusters = len({(n, k) for (n, i), k in cluster.items()})
        self.anchor = [{}, {}]                   # per axis {(part, inst): die anchor of its rigid body}
        self.step = [solve_axis(groups, near, ax, gap, g2, seam_rx, grid, cluster, self.cluster_stats[ax], self.anchor[ax]) for ax in (0, 1)]
        # per partition, per axis: None = the die step map, int = rigid constant
        self.const = {}
        self.rigid_cut = [[], []]
        for ax in (0, 1):
            st = self.step[ax]
            cut = {n: st.cuts(r[ax], r[ax + 2]) for n, r in self.rect.items()}
            elastic = {n: bool(ex.search(self.parts[n]["type"])) or (cut[n] and passive[ax] == "elastic") for n in self.parts}
            need = [n for n in self.parts if cut[n] and not elastic[n]]
            val = {}
            if need:
                adj = defaultdict(set)
                for pr in raw.get("ports", []):
                    a, b = pr["src"]["part"], pr["dst"]["part"]
                    if a in self.parts and b in self.parts and not elastic[a] and not elastic[b]:
                        adj[a].add(b); adj[b].add(a)
                seen = set()
                for s in need:
                    if s in seen:
                        continue
                    comp, stack = [], [s]
                    seen.add(s)
                    while stack:
                        u = stack.pop()
                        comp.append(u)
                        for v in adj[u]:
                            if v not in seen:
                                seen.add(v); stack.append(v)
                    vals = sorted({st(self.rect[u][ax]) for u in comp if not cut[u]})
                    if len(vals) != 1:
                        raise SystemExit("die_frame_stretch: axis %s rigid cluster of %s (%d partitions) has %s: no single rigid move "
                                         "(make it elastic or stretch it)" % ("xy"[ax], s, len(comp), "no uncut member" if not vals else "uncut members at steps %s" % vals))
                    for u in comp:
                        if cut[u]:
                            val[u] = vals[0]
                self.rigid_cut[ax] = sorted(val)
            for n in self.parts:
                self.const.setdefault(n, [None, None])[ax] = val.get(n) if n in val else (None if elastic[n] and cut[n] else st(self.rect[n][ax]))
        # cut rigid bodies of elastic partitions: a point inside one follows it
        self.cutbox = {}
        for n in self.parts:
            cb = [[], []]
            for ax in (0, 1):
                if self.const[n][ax] is None:
                    st = self.step[ax]
                    anc = self.anchor[ax]
                    has_body = any((n, i) in anc for _, i, _ in self.cores[n])
                    # a partition with rigid bodies lists every core (a point inside any core follows that core), then the hull of
                    # each body (a point between its members follows the body)
                    cb[ax] = [(b, st(anc.get((n, i), b[ax]))) for b, i, _ in self.cores[n] if has_body or st.cuts(b[ax], b[ax + 2])]
                    hull = {}
                    for b, i, _ in self.cores[n]:
                        if (n, i) in anc:
                            h = hull.setdefault(anc[(n, i)], list(b))
                            h[0], h[1], h[2], h[3] = min(h[0], b[0]), min(h[1], b[1]), max(h[2], b[2]), max(h[3], b[3])
                    cb[ax] += [(h, st(a_)) for a_, h in hull.items()]
            self.cutbox[n] = cb

    # ---- step counts
    def n_plain(self, part, ax, v):
        c = self.const[part][ax]
        return self.step[ax](v) if c is None else c

    def n_pt(self, part, Q):
        out = []
        for ax in (0, 1):
            c = self.const[part][ax]
            if c is None:
                for b, nb in self.cutbox[part][ax]:
                    if b[0] - EPS <= Q[0] <= b[2] + EPS and b[1] - EPS <= Q[1] <= b[3] + EPS:
                        c = nb
                        break
                else:
                    c = self.step[ax](Q[ax])
            out.append(c)
        return out

    def edges(self, part):
        """(n_lo, n_hi) per axis of the partition rect"""
        r = self.rect[part]
        return [(self.n_plain(part, ax, r[ax]), self.n_plain(part, ax, r[ax + 2])) for ax in (0, 1)]

    def changed(self, part):
        return any(lo != hi for lo, hi in self.edges(part))

    def new_origin(self, part):
        e = self.edges(part)
        o = self.parts[part]["origin_um"]
        return [round(o[0] + e[0][0] * self.grid, 6), round(o[1] + e[1][0] * self.grid, 6)]

    def new_outline(self, part):
        e = self.edges(part)
        w, h = self.types[self.parts[part]["type"]]["outline_um"]
        return [round(w + (e[0][1] - e[0][0]) * self.grid, 6), round(h + (e[1][1] - e[1][0]) * self.grid, 6)]

    # ---- die-frame rows
    def locate(self, Q, tol=600.0):
        """partition holding die point Q (else the nearest within tol, else None)"""
        best, bd = None, None
        for n, r in self.rect.items():
            dx = max(r[0] - Q[0], 0.0, Q[0] - r[2])
            dy = max(r[1] - Q[1], 0.0, Q[1] - r[3])
            d = dx + dy
            if d <= EPS:
                return n
            if d <= tol and (bd is None or d < bd):
                best, bd = n, d
        return best

    def die_pt(self, Q, part=None):
        part = part or self.locate(Q)
        n = self.n_pt(part, Q) if part else [self.step[0](Q[0]), self.step[1](Q[1])]
        return [round(Q[0] + n[0] * self.grid, 6), round(Q[1] + n[1] * self.grid, 6)] + list(Q[2:])

    def die_rect(self, r, W, H, W2, H2):
        c = [(r[0] + r[2]) / 2.0, (r[1] + r[3]) / 2.0]
        part = None
        for n, q in self.rect.items():
            if q[0] - EPS <= c[0] <= q[2] + EPS and q[1] - EPS <= c[1] <= q[3] + EPS:
                part = n
                break
        a, b = self.die_pt(r[:2], part), self.die_pt(r[2:], part)
        out = [a[0], a[1], b[0], b[1]]
        for i, (old, new) in enumerate(((W, W2), (H, H2), (W, W2), (H, H2))):      # rows on the die outline stay on it
            if abs(r[i]) <= EPS:
                out[i] = 0.0
            elif abs(r[i] - old) <= EPS:
                out[i] = new
        return out

    def face_window(self, part, die_face, win):
        """die-frame window on a partition face: rigid, by the step count at its low end"""
        ax = 1 if die_face in "EW" else 0
        n = self.n_plain(part, ax, min(win))
        return [round(v + n * self.grid, 6) for v in win]


class TypeMap:
    """the type-frame restriction of the field through one instance"""

    def __init__(self, F, part):
        self.F, self.part = F, part
        self.p = F.parts[part]
        self.wh = F.types[self.p["type"]]["outline_um"]
        self.e = F.edges(part)
        o = self.p.get("orient", "R0")
        self.flip = [o in FLIP[0], o in FLIP[1]]
        self.g = F.grid

    def _d(self, n):
        """type-frame shift (um) of a die step count pair"""
        return [((self.e[ax][1] - n[ax]) if self.flip[ax] else (n[ax] - self.e[ax][0])) * self.g for ax in (0, 1)]

    def pt(self, q):
        d = self._d(self.F.n_pt(self.part, type_to_die(self.p, self.wh, q)))
        return [round(q[0] + d[0], 6), round(q[1] + d[1], 6)] + list(q[2:])

    def rect(self, r):
        a, b = self.pt(r[:2]), self.pt(r[2:])
        return [a[0], a[1], b[0], b[1]]

    def rigid(self, box, inst=None):
        """type-frame shift of a rigid body: by the step count at its die-frame lower-left corner (plain map: the body itself), or
        at the anchor of the cluster body it belongs to"""
        p0, p1 = type_to_die(self.p, self.wh, box[:2]), type_to_die(self.p, self.wh, box[2:])
        lo = [min(p0[0], p1[0]), min(p0[1], p1[1])]
        lo = [self.F.anchor[ax].get((self.part, inst), lo[ax]) for ax in (0, 1)]
        return self._d([self.F.n_plain(self.part, ax, lo[ax]) for ax in (0, 1)])

    def window(self, face, win):
        """1-D window along a type face: rigid, by the step count at its die-frame low end"""
        ax = 1 if face in "EW" else 0
        ext = self.wh[ax]
        base = self.p["origin_um"][ax]
        die = [base + (ext - v if self.flip[ax] else v) for v in win]
        n = self.F.n_plain(self.part, ax, min(die))
        d = ((self.e[ax][1] - n) if self.flip[ax] else (n - self.e[ax][0])) * self.g
        return [round(v + d, 6) for v in win]


def _is_pt(v):
    return isinstance(v, list) and len(v) in (2, 3) and all(isnum(x) for x in v)


def _map_pts(v, f):
    if _is_pt(v):
        return f(v)
    if isinstance(v, list):
        return [_map_pts(x, f) for x in v]
    if isinstance(v, dict):
        return {k: _map_pts(x, f) for k, x in v.items()}
    return v


def _map_rects(v, f):
    if isinstance(v, list) and len(v) == 4 and all(isnum(x) for x in v):
        return f(v)
    if isinstance(v, list):
        return [_map_rects(x, f) for x in v]
    if isinstance(v, dict):
        return {k: _map_rects(x, f) for k, x in v.items()}
    return v


def _moved_same_size(r, pt):
    """a site rect moved by its low corner (type frame: mirrored instances agree), size unchanged"""
    a = pt(r[:2])
    return [a[0], a[1], round(a[0] + r[2] - r[0], 6), round(a[1] + r[3] - r[1], 6)]


def walk(o, pt, rect, unknown, path=""):
    """generic row walker: point / rect keys through pt / rect; everything it does not know and that looks like a coordinate is
    counted in `unknown`"""
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k in POINT_KEYS:
                o[k] = _map_pts(v, pt)
            elif k in SITE_RECT_KEYS:
                o[k] = _map_rects(v, lambda r: _moved_same_size(r, pt))
            elif k in RECT_KEYS:
                o[k] = _map_rects(v, rect)
            elif k in LENGTH_KEYS or isnum(v) or isinstance(v, (str, bool)) or v is None:
                continue
            elif isinstance(v, list) and v and all(isnum(x) for x in v):
                if len(v) in (2, 3, 4) and any(isinstance(x, float) for x in v) and re.search(r"_um$|xy|rect|site|window|line", k):
                    unknown[path + "." + k] += 1
            else:
                walk(v, pt, rect, unknown, path + "." + (k if not re.search(r"\d", k) else "*"))
    elif isinstance(o, list):
        for x in o:
            walk(x, pt, rect, unknown, path)


def map_type(t, M, unknown):
    """every coordinate row of one type through TypeMap M (in place); outline_um set by the caller"""
    for key in BOX_PARENTS:
        for c in t.get(key) or []:
            d = None
            if isinstance(c.get("origin_um"), list) and isinstance(c.get("outline_um"), list):
                d = M.rigid(CS.box(c), c.get("inst") if key == "hard_cores" else None)
                c["origin_um"] = [round(c["origin_um"][0] + d[0], 6), round(c["origin_um"][1] + d[1], 6)]
            # WIDEN-BIND 12-06 (RDA100: 16 KITFIT-OVERLAP serdes__t13/t14 + 12 pg_domain errors): the placed macros of a content
            # (contents[].physical_parts: the SerDes PMA tx / rx bodies, type frame) stayed behind while the hard cores moved.  They are
            # ONE rigid body: they follow their content, or, when the content has no box of its own, the lower-left of their union.
            parts = [q for q in c.get("physical_parts") or [] if isinstance(q, dict) and _is_pt(q.get("origin_um")) and _is_pt(q.get("outline_um"))]
            if parts:
                if d is None:
                    bx = [part_box(q) for q in parts]
                    d = M.rigid([min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx)])
                for q in parts:
                    q["origin_um"] = [round(q["origin_um"][0] + d[0], 6), round(q["origin_um"][1] + d[1], 6)]
    for key in RIGID_RECT_PARENTS:
        for c in t.get(key) or []:
            if isinstance(c, dict) and isinstance(c.get("rect_um"), list) and len(c["rect_um"]) == 4:
                d = M.rigid(c["rect_um"])
                r = c["rect_um"]
                c["rect_um"] = [round(r[0] + d[0], 6), round(r[1] + d[1], 6), round(r[2] + d[0], 6), round(r[3] + d[1], 6)]
    for b in t.get("buses") or []:
        if b.get("window_um") and b.get("face") in ("N", "S", "E", "W"):
            old = list(b["window_um"])
            b["window_um"] = M.window(b["face"], old)
            if isinstance(b.get("pin_um"), list) and all(isnum(x) for x in b["pin_um"]):
                d = b["window_um"][0] - old[0]
                b["pin_um"] = [round(x + d, 6) for x in b["pin_um"]]
    for s in (t.get("ft_slots") or []):
        for fk, wk in (("in_face", "in_window_um"), ("out_face", "out_window_um")):
            if s.get(wk) and s.get(fk) in ("N", "S", "E", "W"):
                s[wk] = M.window(s[fk], s[wk])
    for s in t.get("spare_slots") or []:
        if s.get("window_um") and s.get("face") in ("N", "S", "E", "W"):
            s["window_um"] = M.window(s["face"], s["window_um"])
    skip = BOX_PARENTS | RIGID_RECT_PARENTS | {"buses", "spare_slots", "outline_um"}
    for k in list(t):
        if k in skip:
            continue
        if k in POINT_KEYS:
            t[k] = _map_pts(t[k], M.pt)
        elif k in SITE_RECT_KEYS:
            t[k] = _map_rects(t[k], lambda r: _moved_same_size(r, M.pt))
        elif k in RECT_KEYS:
            t[k] = _map_rects(t[k], M.rect)
        elif isinstance(t[k], (dict, list)):
            walk(t[k], M.pt, M.rect, unknown, "." + k)


def part_box(q):
    """type-frame box of a placed physical part (die_io.bound_phy_macro: a 90-degree orient swaps the footprint)"""
    x, y = q["origin_um"][:2]
    w, h = q["outline_um"][:2]
    if q.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
        w, h = h, w
    return [x, y, x + w, y + h]


def rederive_phy_macros(new):
    """die.pg.domains[].phy_macro_um with a compound phy_macro_binding IS the die-frame union of the bound physical parts (G0
    'phy_macro_um differs from actual bound PHY body'): a derived row, written from the moved parts.  -> [domain names rewritten]"""
    done = []
    parts = {p["name"]: p for p in new.get("partitions") or []}
    for dom in ((new.get("die") or {}).get("pg") or {}).get("domains") or []:
        b = dom.get("phy_macro_binding")
        if not (isinstance(b, dict) and isinstance(b.get("physical_parts"), list) and dom.get("phy_macro_um") and b.get("part") in parts):
            continue
        p = parts[b["part"]]
        t = new["partition_types"].get(p["type"]) or {}
        qs = [q for c in t.get("contents") or [] if c.get("inst") == b.get("inst") for q in c.get("physical_parts") or []
              if isinstance(q, dict) and q.get("physical_inst") in b["physical_parts"] and _is_pt(q.get("origin_um")) and _is_pt(q.get("outline_um"))]
        if len(qs) != len(b["physical_parts"]):
            continue
        pts = [type_to_die(p, t["outline_um"], c) for q in qs for bx in [part_box(q)] for c in (bx[:2], bx[2:])]
        dom["phy_macro_um"] = [round(min(v[0] for v in pts), 6), round(min(v[1] for v in pts), 6),
                               round(max(v[0] for v in pts), 6), round(max(v[1] for v in pts), 6)]
        done.append(dom.get("name"))
    return done


def channel_gap(ra, rb):
    """schema.Plan.channel_rect for two placed rects"""
    if ra[2] <= rb[0] + EPS or rb[2] <= ra[0] + EPS:
        l, r = (ra, rb) if ra[2] <= rb[0] + EPS else (rb, ra)
        return [l[2], max(l[1], r[1]), r[0], min(l[3], r[3])], 0
    lo, hi = (ra, rb) if ra[3] <= rb[1] + EPS else (rb, ra)
    return [max(lo[0], hi[0]), lo[3], min(lo[2], hi[2]), hi[1]], 1


def resolve_root(plan_path, repo_root=None, environ=None, cwd=None):
    """the tree whose physical/ the plan's repo-relative inputs (core pin tables, sink bins) resolve in.  --repo-root, else the first
    of $OT_REPO_ROOT, 3 levels above the plan, the working directory that holds physical/die_plan.  STRETCH 12-06: as the SECOND row
    of a row_gate the plan is <out>/work/apply_0.json, '3 levels above' was the lane directory, so every reset tree failed 'cannot
    uniquely resolve hard-core pin table' (RDA100: 129 types + reset.die_relays), nothing was re-anchored and normalize then refused
    318 types hours later.  -> (root or None, how)"""
    import os
    if repo_root:
        return str(Path(repo_root).resolve()), "--repo-root"
    env = os.environ if environ is None else environ
    cands = [(env.get("OT_REPO_ROOT"), "$OT_REPO_ROOT")]
    if plan_path:
        par = Path(plan_path).resolve().parents
        cands.append((str(par[3]) if len(par) > 3 else None, "3 levels above the plan"))
    cands.append((cwd or os.getcwd(), "working directory"))
    for c, how in cands:
        if c and (Path(c) / "physical" / "die_plan").is_dir():
            return str(Path(c).resolve()), how
    return None, "no candidate holds physical/die_plan (%s)" % ", ".join("%s=%s" % (h, c) for c, h in cands)


def reset_post_errors(rp):
    """every failure of die_frame_reset.post as one list (a failed step, a type whose tree did not solve, an unresolved reference)"""
    out = []
    for step, v in (rp or {}).items():
        if not isinstance(v, dict):
            continue
        if v.get("error"):
            out.append("%s: %s" % (step, v["error"]))
        out += ["%s: %s" % (step, e) for e in v.get("errors") or []]
        out += ["%s: %s: unresolved landing reference(s) %s" % (step, tn, t["unresolved"]) for tn, t in (v["types"] if isinstance(v.get("types"), dict) else {}).items()
                if isinstance(t, dict) and t.get("unresolved")]      # tap_rows reports types as a COUNT
    return out


def legalize_added_taps(new, tns, plan_path):
    """an added tap that the re-derived grid (or the outline / a halo) no longer leaves legal (taps.grid_explicit_sites: clear
    from the outline, every placement box and every earlier tap) moves to the nearest legal site (schema.tap_clear).
    -> {type: [[name, old xy, new xy]]}"""
    import schema as S
    from placement_obstacles import placement_boxes
    P = S.Plan(new, plan_path)
    out = {}
    eps = 1e-8
    for tn in tns:
        t = new["partition_types"][tn]
        table = (t.get("clock") or {}).get("added_taps") or []
        if not table:
            continue
        clear = S.type_tap_clear(t)
        w, h = t["outline_um"]
        boxes = list(placement_boxes(t, halo=clear).values())
        taken = [(x, y) for _, x, y in S._grid_taps(P, tn)]
        for p in table:
            x, y = map(float, p["xy"])
            legal = (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
                     and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
                     and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))
            if not legal:
                nx, ny = S.tap_clear(t, x, y, taken, strict=True)
                out.setdefault(tn, []).append([p["name"], [x, y], [round(nx, 6), round(ny, 6)]])
                p["xy"] = [round(nx, 6), round(ny, 6)]
                x, y = p["xy"]
            taken.append((x, y))
    return out


def apply(raw, types_re, elastic_re=None, gap=100.0, seam_gap=None, seam_re=None, grid=8.64, cross=True,
          passive=("elastic", "elastic"), plan_path=None, retap=True, cluster_re=None, reset_post=False, repo_root=None, split_multi=False):
    """-> (new plan, report)"""
    root, root_how = resolve_root(plan_path, repo_root) if plan_path else (repo_root, "--repo-root")
    if reset_post and plan_path and not root:
        raise SystemExit("die_frame_stretch: --reset-post needs the plan tree: %s; pass --repo-root TREE" % root_how)
    if root:                                     # before the first schema.Plan: tap re-derivation resolves repo-relative inputs too
        import os
        os.environ["OT_REPO_ROOT"] = root
    F = Field(raw, types_re, elastic_re, gap, seam_gap, seam_re, grid, cross, passive, cluster_re)
    new = copy.deepcopy(raw)
    old_types = raw["partition_types"]
    W, H = raw["die"]["outline_um"]
    W2, H2 = round(W + F.step[0].total * grid, 6), round(H + F.step[1].total * grid, 6)
    rep = {"die_outline_um": [[W, H], [W2, H2]], "steps": [len(F.step[0].u), len(F.step[1].u)],
           "selected_partitions": len(F.selected), "clusters": {"n": F.clusters, "x": F.cluster_stats[0], "y": F.cluster_stats[1]},
           "rigid_cut": {"x": F.rigid_cut[0], "y": F.rigid_cut[1]}, "types": {}}
    unknown = defaultdict(int)
    # types: one map per type, identical through every instance
    by_type = defaultdict(list)
    for n, p in F.parts.items():
        by_type[p["type"]].append(n)
    maps, split_of = {}, {}
    for tn, insts in sorted(by_type.items()):
        ch = [n for n in insts if F.changed(n)]
        if not ch:
            continue
        outs = []
        for n in insts:
            t = copy.deepcopy(old_types[tn])
            M = TypeMap(F, n)
            map_type(t, M, unknown if n == insts[0] else defaultdict(int))
            t["outline_um"] = F.new_outline(n)
            outs.append((n, t, M))
        groups = [[outs[0]]]                     # instances with one and the same mapped type
        for o in outs[1:]:
            for g in groups:
                if o[1] == g[0][1]:
                    g.append(o)
                    break
            else:
                groups.append([o])
        if len(groups) > 1 and not split_multi:
            raise SystemExit("die_frame_stretch: type %s: instances %s and %s are cut differently by the die map (--split-multi gives "
                             "each its own copy of the type, or keep it rigid)" % (tn, groups[0][0][0], groups[1][0][0]))
        for gi, g in enumerate(groups):
            name = tn if gi == 0 else "%s__i%d" % (tn, gi)
            if name != tn:
                if name in new["partition_types"]:
                    raise SystemExit("die_frame_stretch: --split-multi: type name %s exists" % name)
                split_of[name] = tn
                for n, _, _ in g:
                    next(p for p in new["partitions"] if p["name"] == n)["type"] = name
            new["partition_types"][name] = g[0][1]
            if name != tn and not (g[0][1].get("param_base_type") or g[0][1].get("landing_base_type")):
                # SPLIT-COPY-BASE (STACK-TOOLS 12-11, KV arms G/G2a: "native stations hroot_ES.o_idhr_Q_y: expected one outgoing lane"): the bind gives a
                # plan type its as-built plan_cells row only through its own row or an ancestor named by param_base_type / landing_base_type
                # (bind_plancells.CLONE_BASE_KEYS); a split copy is an exact copy of its parent type, so it names the parent.  A copy that
                # already names an ancestor keeps it (the chain reaches the parent's own row).  Plans without splits are untouched.
                g[0][1]["param_base_type"] = tn
            maps[name] = g[0][2]
            rep["types"][name] = {"outline_um": [old_types[tn]["outline_um"], g[0][1]["outline_um"]],
                                  "selected": bool(re.search(types_re, tn)), **({"split_of": tn, "instances": [n for n, _, _ in g]} if name != tn else {})}
    if split_of:
        # rows outside partition_types that name a split type follow it: a list of type names gains the copy, a dict keyed by
        # the type gains the copy's key (reset.in_sites is then moved by the copy's own map below)
        by_old = defaultdict(list)
        for name, tn in sorted(split_of.items()):
            by_old[tn].append(name)

        def follow(o):
            if isinstance(o, dict):
                for tn, names in by_old.items():
                    if tn in o:
                        for name in names:
                            o.setdefault(name, copy.deepcopy(o[tn]))
                for v in o.values():
                    follow(v)
            elif isinstance(o, list):
                if o and all(isinstance(x, str) for x in o):
                    for tn, names in by_old.items():
                        if tn in o:
                            o.extend(n for n in names if n not in o)
                else:
                    for v in o:
                        follow(v)
        for k in new:
            if k not in ("partition_types", "partitions", "ports", "lanes"):
                follow(new[k])
        rep["split_types"] = dict(sorted(split_of.items()))
    old_view = raw
    if split_of:                                 # a split copy starts from its parent type (tap re-derivation, reset post-steps)
        old_view = dict(raw, partition_types=dict(raw["partition_types"], **{n: raw["partition_types"][t] for n, t in split_of.items()}))
    # die rows
    for p in new["partitions"]:
        p["origin_um"] = F.new_origin(p["name"])
    new["die"]["outline_um"] = [W2, H2]
    nrect = {p["name"]: part_rect(p, new["partition_types"]) for p in new["partitions"]}
    dpt = lambda q: F.die_pt(q)
    drect = lambda r: F.die_rect(r, W, H, W2, H2)
    for c in new["die"].get("channels") or []:
        if "between" in c and all(n in nrect for n in c["between"]):
            r, vert = channel_gap(nrect[c["between"][0]], nrect[c["between"][1]])
            if "rect_um" in c:
                c["rect_um"] = [round(v, 6) for v in r]
            if "width_um" in c:
                w = round(r[2] - r[0] if not vert else r[3] - r[1], 6)
                if abs(w - c["width_um"]) > 1e-3:
                    rep.setdefault("channel_width_changed", []).append([c.get("name"), c["width_um"], w])
                    c["width_um"] = w
        elif "rect_um" in c:
            c["rect_um"] = drect(c["rect_um"])
    for k in ("io", "pg"):
        if k in new["die"]:
            walk({k: new["die"][k]}, dpt, drect, unknown, ".die")
    phy = rederive_phy_macros(new)
    if phy:
        rep["phy_macro_rederived"] = phy
    for k in ("clock", "reset"):
        if isinstance(new.get(k), dict):
            ins = new[k].pop("in_sites", None) if k == "reset" else None
            walk(new[k], dpt, drect, unknown, "." + k)
            if ins is not None:
                new[k]["in_sites"] = {tn: (maps[tn].pt(v) if tn in maps and _is_pt(v) else v) for tn, v in ins.items()}
    for pr in new.get("ports") or []:
        ends = [(s, pr[s]["part"]) for s in ("src", "dst") if pr[s]["part"] in F.parts]
        if not ends:
            continue
        part = ends[0][1]
        face = pr.get("face")
        if face and pr.get("window_um"):
            old = list(pr["window_um"])
            pr["window_um"] = F.face_window(part, face, old)
            d = pr["window_um"][0] - old[0]
            for sg in pr.get("segments") or []:          # a multi-window port is one rigid body: its envelope is the window
                if sg.get("window_um"):
                    sg["window_um"] = [round(v + d, 6) for v in sg["window_um"]]
    # overlaps / die bounds (the map is monotone; rigid bodies are the only way to break it)
    names = sorted(nrect, key=lambda n: nrect[n][0])
    bad = []
    for i, a in enumerate(names):
        ra = nrect[a]
        if ra[0] < -EPS or ra[1] < -EPS or ra[2] > W2 + EPS or ra[3] > H2 + EPS:
            bad.append("partition %s outside the die" % a)
        for b in names[i + 1:]:
            rb = nrect[b]
            if rb[0] >= ra[2] - EPS:
                break
            if min(ra[3], rb[3]) - max(ra[1], rb[1]) > EPS:
                bad.append("partitions %s and %s overlap" % (a, b))
    rep["placement_errors"] = bad
    # grid+explicit clock taps follow the new outlines
    if retap and plan_path:
        for tn, M in maps.items():
            ck = new["partition_types"][tn].get("clock") or {}
            if ck.get("tap_mode") == "grid+explicit":
                rep["types"][tn]["taps"] = CS.rederive_taps(old_view, new, tn, None, plan_path, mpt_fn=M.pt)
        moved = legalize_added_taps(new, [tn for tn in maps if "taps" in rep["types"][tn]], plan_path)
        for tn, lst in moved.items():
            rep["types"][tn]["added_taps_resited"] = lst
    # the reset side: landing references follow their place through the map, anchors re-recorded, die reset relays re-planned,
    # tap window rows filled (die_frame_reset.py; PRE classes DERIVEDNAME / LANDREMAP / TAPOFF-MISSING)
    if reset_post and plan_path:
        import die_frame_reset as DR
        rep["reset_post"] = DR.post(old_view, new, {tn: M.pt for tn, M in maps.items()}, plan_path, root)
        rep["reset_post_errors"] = reset_post_errors(rep["reset_post"])
    # collector egress nodes follow the relay renumbering of the stretch / reset_post (egress_remap.py; chain q t36: rst_rl_228 -> 378):
    # only stale or out-of-reach entries move, a plan with valid nodes is byte-identical.  OT_EGRESS_REMAP=0 turns it off.
    import os as _eg_os
    if _eg_os.environ.get("OT_EGRESS_REMAP", "1") != "0":
        import egress_remap as ER
        _n, _rep = ER.remap(new, set(maps))
        if _rep:
            rep["egress_remap"] = _rep
    rep["repo_root"] = [root, root_how]
    rep["tap_collapsed"] = {tn: v["taps"]["collapsed"] for tn, v in rep["types"].items() if (v.get("taps") or {}).get("collapsed")}
    rep["unknown_rows"] = dict(sorted(unknown.items()))
    rep["types_changed"] = len(maps)
    return new, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("out")
    ap.add_argument("--types", required=True, help="partition types that get the gap rule")
    ap.add_argument("--elastic", help="partition types that always stretch with the die map (default: --types)")
    ap.add_argument("--gap-um", type=float, default=100.0)
    ap.add_argument("--seam-gap-um", type=float, default=None)
    ap.add_argument("--seam-re", default=None)
    ap.add_argument("--cluster-re", help="instance-name regex with capture groups: cores with equal groups (in one partition) are one "
                    "cluster that keeps its spacing, e.g. a sequencer and its config ROMs (fixed-latency read loop)")
    ap.add_argument("--no-cross", action="store_true", help="no gap rule between cores of two neighbouring partitions")
    ap.add_argument("--passive-x", choices=("elastic", "rigid"), default="elastic")
    ap.add_argument("--passive-y", choices=("elastic", "rigid"), default="elastic")
    ap.add_argument("--grid-um", type=float, default=8.64)
    ap.add_argument("--no-retap", action="store_true")
    ap.add_argument("--split-multi", action="store_true", help="a type whose instances are cut differently by the die map gets one copy "
                    "per differing instance (<type>__i1, ...); rows outside partition_types that name the type follow the copy")
    ap.add_argument("--reset-post", action="store_true", help="run die_frame_reset.post after the move (landing references / anchors "
                    "re-sited through the map, reset.die_relays re-planned, tap window rows filled).  OPT-IN until its first die-wide "
                    "run on the S81 column plan is judged; it becomes the default then")
    ap.add_argument("--no-reset-post", action="store_true", help="never run die_frame_reset.post (wins over --reset-post)")
    ap.add_argument("--repo-root", help="tree root for repo-relative plan inputs (default: 3 levels above the plan)")
    ap.add_argument("--provisional", action="store_true", help="write the plan although reset post-steps failed or taps collapsed (the report "
                    "says provisional: true).  For private place / global-route DISCRIMINATOR runs only (OWNER 12-06: ignore clock pin "
                    "naming first, run the global routing in parallel); never a plan of record")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    raw = json.load(open(a.plan))
    new, rep = apply(raw, a.types, a.elastic, a.gap_um, a.seam_gap_um, a.seam_re, a.grid_um, not a.no_cross,
                     (a.passive_x, a.passive_y), plan_path=a.plan, retap=not a.no_retap, cluster_re=a.cluster_re,
                     reset_post=a.reset_post and not a.no_reset_post, repo_root=a.repo_root, split_multi=a.split_multi)
    if rep["placement_errors"]:
        print("\n".join(rep["placement_errors"][:20]), file=sys.stderr)
        sys.exit("die_frame_stretch: %d placement errors, nothing written" % len(rep["placement_errors"]))
    stale = ["reset post-step: " + e for e in rep.get("reset_post_errors") or []]
    stale += ["type %s: %d old grid tap(s) share a new tap (the new grid is smaller)" % (tn, len(v)) for tn, v in rep["tap_collapsed"].items()]
    rep["provisional"] = bool(stale)
    if a.report:                                 # the report is written on a refusal too: every failure at once, in the first minutes
        json.dump(rep, open(a.report, "w"), indent=1)
    if stale and not a.provisional:
        print("\n".join(stale[:40]), file=sys.stderr)
        sys.exit("die_frame_stretch: %d stale derived row(s) would be left in the plan, nothing written (report: %s; --provisional writes it "
                 "for a discriminator run)" % (len(stale), a.report))
    with open(a.out, "x") as f:
        json.dump(new, f, separators=(",", ":")); f.write("\n")
    print(json.dumps({k: (v if k != "reset_post" else {x: ({y: z for y, z in w.items() if y != "types"} if isinstance(w, dict) else w)
                                                       for x, w in v.items()}) for k, v in rep.items() if k != "types"})[:20000])


if __name__ == "__main__":
    main()
