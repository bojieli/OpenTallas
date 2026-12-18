#!/usr/bin/env python3
"""leaf_refloor_fixed.py -- fixed-coordinate kit records under moved macros (S81-LEAF-OVF 12-16).

A leaf_refloor solution moves macros; the kit's fixed-coordinate records (ft_bit_sites.tcl, istations.tcl)
stay where the old floorplan put them, so some now stand under a moved macro.  This module finds them (whole CELL box against the
moved macro's new footprint, not the site point) and relocates each record GROUP rigidly (the bits of one stage / one bank keep
their relative positions) to the nearest spot that is inside CORE_AREA, clear of every macro AND of every other record (cell boxes of
both files, moved or not), then checks the hop to the neighbouring stage (<= HOP_MAX um, or no worse than before).
vpw_bank_sites.tsv is not touched: s81_vpw_bank.tcl writes it during place and nothing in the kit reads it.  Everything is computed in memory first; the caller writes nothing unless `relocate` returns no refusal.

Group = the unit that moves together:  ft_bit_sites (slot, stage);  istations is_exact_bank (inst) / is_packed_exact_banks (inst, stage)
/ is_soft_cs_banks (bank id) / rs_place_all (one relay).
Solutions need only x, y, w, h, dx, dy per core (nx / ny are not used).
"""
import math, re

HOP_MAX = 405.0
SX, SY = 0.054, 0.27                     # site grid
HALO = 0.0
DEF_CELL = (1.08, 0.27)
FT_RE = re.compile(r"(dict set ff_bit_sites (\{[^}]*\}) )\{(-?[\d.]+) (-?[\d.]+)\}")
CELL_RE = re.compile(r"dict set ff_bit_site_cells \{([^}]*)\} \{([\d.]+) ([\d.]+)\}")
PAIR = re.compile(r"\{(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)\}")


def tcl_split(s):
    out = []; i = 0; n = len(s)
    while i < n:
        c = s[i]
        if c.isspace():
            i += 1; continue
        if c == "{":
            d = 1; j = i + 1
            while d:
                if s[j] == "{" and s[j - 1] != "\\": d += 1
                elif s[j] == "}" and s[j - 1] != "\\": d -= 1
                j += 1
            out.append(s[i + 1:j - 1]); i = j
        else:
            j = i
            while j < n and not s[j].isspace(): j += 1
            out.append(s[i:j]); i = j
    return out


def fmt(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


def bitkey(i):
    return i.rsplit(",", 1)[-1] if isinstance(i, str) else i


class Grp:
    """one rigidly moving record group: pts [[x, y]], one cell (w, h), chain / order for the hop to the neighbouring stage"""
    def __init__(self, file, key, pts, cell, chain=None, order=None, ids=None):
        self.file, self.key, self.pts, self.cell, self.chain, self.order = file, key, [list(p) for p in pts], cell, chain, order
        self.ids = ids                       # bit ids (ft) so the hop is measured per bit
        self.orig = [list(p) for p in pts]
        self.uid, self.idxs, self.plen = None, None, None

    def moved(self):
        return self.pts != self.orig


# ---- solution geometry -------------------------------------------------------------------------------------------------------
MARGIN = (SX, SY)                         # one site around every macro's new footprint
MP_RE = re.compile(r"-macro_name \{(\S+)\} -location \{(-?[\d.]+) (-?[\d.]+)\}")


def mp_tail(inst):
    t = inst.replace("].", "_").replace("[", "_").replace("]", "").replace(".", "_")
    return re.sub(r"^u_lf_", "", t)


def cores_of(sol, mp_new=None, mp_old=None, margin=(0.0, 0.0)):
    """[(old box, new box, moved)].  With macro_place.tcl text the boxes come from the SNAPPED positions the kit really uses
    (location + the solution's w x h); a core with no unique macro there falls back to the solution's x + dx.  The new box grows by `margin`."""
    new_loc = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in MP_RE.finditer(mp_new or "")}
    old_loc = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in MP_RE.finditer(mp_old or "")}
    out, bad = [], []
    for c in sol["cores"]:
        dx, dy = c.get("dx", 0.0), c.get("dy", 0.0)
        old = (c["x"], c["y"]); new = (c["x"] + dx, c["y"] + dy)
        t = mp_tail(c["inst"])
        cand = [n for n in new_loc if n.endswith("_" + t) or n.endswith("." + t)]
        if len(cand) == 1:
            new = new_loc[cand[0]]
            old = old_loc.get(cand[0], (new[0] - dx, new[1] - dy))
        elif mp_new is not None:                 # macro_place.tcl given: no silent fallback to the solution's geometry
            bad.append("%s -> %s" % (c["inst"], cand or "no macro"))
        out.append(((old[0], old[1], old[0] + c["w"], old[1] + c["h"]),
                    (new[0] - margin[0], new[1] - margin[1], new[0] + c["w"] + margin[0], new[1] + c["h"] + margin[1]), bool(dx or dy)))
    if bad:
        raise ValueError("%d core(s) do not match exactly one macro in macro_place.tcl: %s" % (len(bad), bad[:8]))
    return out


def ride_of(a, cores):
    """(dx, dy) of the macro nearest to rect a = [x0, y0, x1, y1] (old boxes): a landing band rides with the macro it stands by"""
    best = None
    for old, new, mv in cores:
        d = max(old[0] - a[2], a[0] - old[2], 0.0) + max(old[1] - a[3], a[1] - old[3], 0.0)
        if best is None or d < best[0]:
            best = (d, new[0] - old[0], new[1] - old[1])
    return (best[1], best[2]) if best else (0.0, 0.0)


def rect_stranded(a_new, a_old, cores):
    """the moved rect overlaps a MOVED macro's new box (cores carry the margin) that its old position did not overlap (old boxes = new - d)"""
    for old, new, mv in cores:
        if mv and ov(a_new, new) and not ov(a_old, old):
            return True
    return False


def ov(a, b, e=1e-6):
    return a[0] + e < b[2] and b[0] + e < a[2] and a[1] + e < b[3] and b[1] + e < a[3]


def cell_box(p, cell):
    return (p[0], p[1], p[0] + cell[0], p[1] + cell[1])


def stranded_cell(b, cores):
    """the cell box overlaps a MOVED core's new footprint and did not overlap that core's old footprint"""
    return any(mv and ov(b, new) and not ov(b, old) for old, new, mv in cores)


def blocked_cell(b, cores):
    """the cell box overlaps ANY core's new footprint (a place a relocated record must not land)"""
    return any(ov(b, new) for _, new, _ in cores)


# ---- parsers / writers -------------------------------------------------------------------------------------------------------
def parse_ft(text):
    cells = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in CELL_RE.finditer(text)}
    g = {}
    for m in FT_RE.finditer(text):
        parts = m.group(2).strip("{}").rsplit(",", 2)
        slot, stage = (parts[0], int(parts[1])) if len(parts) == 3 and parts[1].isdigit() else (m.group(2).strip("{}"), 0)
        k = (slot, stage)
        if k not in g:
            g[k] = Grp("ft_bit_sites.tcl", k, [], cells.get(slot, (1.404, 0.27)), chain=("ft", slot), order=int(stage), ids=[])
        g[k].pts.append([float(m.group(3)), float(m.group(4))]); g[k].orig.append(list(g[k].pts[-1]))
        g[k].ids.append(m.group(2).strip("{}"))
    return list(g.values())


def write_ft(text, groups):
    new = {i: p for g in groups for i, p in zip(g.ids, g.pts)}
    return FT_RE.sub(lambda m: "%s{%s %s}" % (m.group(1), fmt(new[m.group(2).strip("{}")][0]), fmt(new[m.group(2).strip("{}")][1])), text)


RS_ITEM = re.compile(r"\{([^{}]+)\} \{(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)\}")
XB_ID = re.compile(r"^(.*)_(\d+)$")
SOFT_ID = re.compile(r"^(.*_s)_(\d+)(_u.*)$")


def _ist_groups(line, ln):
    """-> [(group, substring holding its pairs)] of one istations.tcl call line, in order of appearance"""
    if line.startswith("is_exact_bank "):
        e = tcl_split(line)
        m = XB_ID.match(e[1])          # u_ist_<name>_<k>: the k-th stage of its chain (the hop is checked to k-1 / k+1)
        return [(Grp("istations.tcl", ("xb", e[1], ln), [[float(a), float(b)] for a, b in PAIR.findall(e[3])], (float(e[4]), float(e[5])),
                     chain=("xb", m.group(1)) if m else None, order=int(m.group(2)) if m else None), e[3])]
    if line.startswith("is_packed_exact_banks "):
        e = tcl_split(line)
        fw, fh = float(e[5]), float(e[6])
        out = []
        for j, st in enumerate(tcl_split(e[4])):
            out.append((Grp("istations.tcl", ("pk", e[1], j), [[float(a), float(b)] for a, b in PAIR.findall(st)], (fw, fh), chain=("pk", e[1]), order=j), st))
        return out
    if line.startswith("rs_place_all "):         # relay sites: one point per relay
        out = []
        for m in RS_ITEM.finditer(line):
            out.append((Grp("istations.tcl", ("rs", m.group(1)), [[float(m.group(2)), float(m.group(3))]], DEF_CELL), m.group(0)))       # relay sites carry no stage-hop rule here: the kit re-seats relays on their own reach
        return out
    if line.startswith("is_soft_cs_banks "):
        out = []
        for ent in tcl_split(tcl_split(line)[1]):
            p = tcl_split(ent)
            m = SOFT_ID.match(p[0])
            cell = (float(p[3]), float(p[4])) if len(p) >= 5 else DEF_CELL
            out.append((Grp("istations.tcl", ("sc", p[0]), [[float(a), float(b)] for a, b in PAIR.findall(p[2])], cell,
                            chain=("sc", m.group(1) + m.group(3)) if m else None, order=int(m.group(2)) if m else None), p[2]))
        return out
    return []


def parse_ist(text):
    """-> (groups, [(line index, [(group, substring)])])"""
    L = text.split("\n"); gs = []; per = []
    for i, ln in enumerate(L):
        if ln.startswith(("is_exact_bank ", "is_packed_exact_banks ", "is_soft_cs_banks ", "rs_place_all ")):
            r = _ist_groups(ln, i)
            per.append((i, r)); gs += [g for g, _ in r]
    return gs, per


def write_ist(text, per):
    L = text.split("\n")
    for i, r in per:
        line = L[i]; cur = 0; out = []
        for g, sub in r:
            if not g.moved():
                continue
            k = line.find(sub, cur)
            assert k >= 0, "istations group substring not found"
            it = iter(g.pts)
            new = PAIR.sub(lambda m: "{%s %s}" % tuple(fmt(v) for v in next(it)), sub)
            out.append(line[cur:k] + new); cur = k + len(sub)
        L[i] = "".join(out) + line[cur:] if out else line
    return "\n".join(L)


# ---- search ------------------------------------------------------------------------------------------------------------------
def snap_up(v, s):
    return math.ceil(v / s - 1e-9) * s


def snap_dn(v, s):
    return math.floor(v / s + 1e-9) * s


BK = 8.0                                                      # record index bucket (um)
CORE_RE = re.compile(r"^export CORE_AREA = (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+)", re.M)


def core_area(config_text, W, H):
    m = CORE_RE.search(config_text or "")
    return tuple(float(v) for v in m.groups()) if m else (0.0, 0.0, W, H)


class Engine:
    def __init__(self, sol, core, groups, cores=None):
        self.cores, self.core, self.groups = cores if cores is not None else cores_of(sol), core, groups
        self.grid, self.baseline, self.why = {}, set(), {}
        for u, g in enumerate(groups):
            g.uid, g.idxs, g.plen = u, list(range(len(g.pts))), len(g.pts)
            for i, p in enumerate(g.pts):
                self._add(u, i, cell_box(p, g.cell))
        self.chains = {}
        for g in groups:
            if g.chain is not None:
                self.chains.setdefault(g.chain, {})[g.order] = g

    # record index: bucket -> {(group, index): cell box}
    def _bk(self, b):
        for bx in range(int(b[0] // BK), int(b[2] // BK) + 1):
            for by in range(int(b[1] // BK), int(b[3] // BK) + 1):
                yield (bx, by)

    def _add(self, u, i, b):
        for k in self._bk(b):
            self.grid.setdefault(k, {})[(u, i)] = b

    def _del(self, u, i, b):
        for k in self._bk(b):
            self.grid.get(k, {}).pop((u, i), None)

    def rec_hits(self, b, skip_u=None, skip_idx=()):
        out = {}
        for k in self._bk(b):
            for key, ob in self.grid.get(k, {}).items():
                if key in out or (key[0] == skip_u and key[1] in skip_idx):
                    continue
                if ov(b, ob):
                    out[key] = ob
        return out

    def in_core(self, b):
        c = self.core
        return b[0] >= c[0] - 1e-6 and b[1] >= c[1] - 1e-6 and b[2] <= c[2] + 1e-6 and b[3] <= c[3] + 1e-6

    def pair_hop(self, g, pts, n, npts):
        """worst Manhattan hop between a group (at pts) and a chain neighbour (at npts): per bit when both carry bit ids or the same
        bit table, else centroid to centroid"""
        worst = 0.0
        if g.ids and n.ids:
            nb = dict(zip([bitkey(i) for i in n.ids], npts))
            for i, p in zip(g.ids, pts):
                q = nb.get(bitkey(i))
                if q is not None:
                    worst = max(worst, abs(p[0] - q[0]) + abs(p[1] - q[1]))
        elif g.plen == len(npts):
            for i, p in zip(g.idxs, pts):
                q = npts[i]
                worst = max(worst, abs(p[0] - q[0]) + abs(p[1] - q[1]))
        else:
            cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
            nx = sum(p[0] for p in npts) / len(npts); ny = sum(p[1] for p in npts) / len(npts)
            worst = abs(cx - nx) + abs(cy - ny)
        return worst

    def neighbours(self, g):
        if g.chain is None:
            return []
        return [n for n in (self.chains[g.chain].get(g.order - 1), self.chains[g.chain].get(g.order + 1)) if n is not None]

    def hop(self, g, pts, orig=False):
        return max([self.pair_hop(g, pts, n, n.orig if orig else n.pts) for n in self.neighbours(g)] or [0.0])

    # record overlaps that were not there before the refloor (baseline = the unmodified kit)
    def cid(self, u, i):
        return (self.groups[u].file, str(self.groups[u].key), i)

    def bad_cells(self, g):
        """indexes of cells of g that are stranded under a moved macro or overlap another record in a pair the unmodified kit did not have"""
        out = []
        for k, p in enumerate(g.pts):
            b = cell_box(p, g.cell)
            if stranded_cell(b, self.cores):
                out.append(k); continue
            for (u, j) in self.rec_hits(b, g.uid, {g.idxs[k]}):
                if u == g.uid:
                    continue
                if tuple(sorted((self.cid(g.uid, g.idxs[k]), self.cid(u, j)))) not in self.baseline:
                    out.append(k); break
        return out

    def overlap_pairs(self):
        out = set()
        for g in self.groups:
            for k, p in enumerate(g.pts):
                for (u, j) in self.rec_hits(cell_box(p, g.cell), g.uid, {g.idxs[k]}):
                    if u != g.uid:
                        out.add(tuple(sorted((self.cid(g.uid, g.idxs[k]), self.cid(u, j)))))
        return out

    def stranded(self, g, pts=None):
        return [i for i, p in enumerate(pts or g.pts) if stranded_cell(cell_box(p, g.cell), self.cores)]

    def feasible(self, g, d, hop0):
        pts = [[p[0] + d[0], p[1] + d[1]] for p in g.pts]
        own = set(g.idxs)
        for p in pts:
            b = cell_box(p, g.cell)
            why = "core" if not self.in_core(b) else "macro" if blocked_cell(b, self.cores) else "record" if self.rec_hits(b, g.uid, own) else None
            if why:
                self.why[why] = self.why.get(why, 0) + 1
                return None
        h = 0.0
        for n in self.neighbours(g):
            hn = self.pair_hop(g, pts, n, n.pts)
            if hn > max(HOP_MAX, hop0.get(id(n), 0.0)) + 1e-6:
                self.why["hop"] = self.why.get("hop", 0) + 1
                return None
            h = max(h, hn)
        return pts, h

    def candidates(self, g, d0):
        """single-step pushes that clear the group (shifted by d0) from one obstacle: a macro, or the cells of one other record group"""
        obst = {}
        own = set(g.idxs)
        for p in g.pts:
            b = cell_box((p[0] + d0[0], p[1] + d0[1]), g.cell)
            for _, new, _ in self.cores:
                if ov(b, new):
                    o = obst.setdefault(("m", new), [new, []]); o[1].append(b)
            for (u, i), ob in self.rec_hits(b, g.uid, own).items():
                o = obst.setdefault(("r", u), [list(ob), []])
                o[0] = [min(o[0][0], ob[0]), min(o[0][1], ob[1]), max(o[0][2], ob[2]), max(o[0][3], ob[3])]
                o[1].append(b)
        out = set()
        for ob, bs in obst.values():
            out.add((d0[0] + snap_dn(ob[0] - max(b[2] for b in bs), SX), d0[1]))
            out.add((d0[0] + snap_up(ob[2] - min(b[0] for b in bs), SX), d0[1]))
            out.add((d0[0], d0[1] + snap_dn(ob[1] - max(b[3] for b in bs), SY)))
            out.add((d0[0], d0[1] + snap_up(ob[3] - min(b[1] for b in bs), SY)))
        return out

    def commit(self, g, pts):
        for k, i in enumerate(g.idxs):
            self._del(g.uid, i, cell_box(g.pts[k], g.cell))
        g.pts = [[round(a, 4), round(b, 4)] for a, b in pts]
        for k, i in enumerate(g.idxs):
            self._add(g.uid, i, cell_box(g.pts[k], g.cell))

    def relocate(self, g, depth=8):
        """nearest rigid delta (BFS of pushes) with every cell clear of macros and of every other record, inside the core, hop kept"""
        hop0 = {id(n): self.pair_hop(g, g.orig, n, n.orig) for n in self.neighbours(g)}
        self.why = {}
        seen = {(0.0, 0.0)}; front = [(0.0, 0.0)]
        for _ in range(depth):
            cand = set()
            for d in front:
                cand |= self.candidates(g, d)
            cand -= seen
            seen |= cand
            for d in sorted(cand, key=lambda d: abs(d[0]) + abs(d[1])):
                r = self.feasible(g, d, hop0)
                if r:
                    self.commit(g, r[0])
                    return True
            front = sorted(cand, key=lambda d: abs(d[0]) + abs(d[1]))[:48]
        return False

    def relocate_runs(self, g):
        """a group no rigid delta clears as a whole: split it into runs of consecutive stranded bits and move each stranded run
        rigidly (its bits stay together; the hop to the neighbouring stage is still checked per bit)"""
        bad = set(self.bad_cells(g))
        runs, cur = [], []
        for i in range(len(g.pts)):
            if i in bad and (not cur or cur[-1] == i - 1):
                cur.append(i)
            elif i in bad:
                runs.append(cur); cur = [i]
            elif cur:
                runs.append(cur); cur = []
        if cur:
            runs.append(cur)
        saved = [list(p) for p in g.pts]
        for r in runs:
            sub = Grp(g.file, g.key, [g.pts[i] for i in r], g.cell, chain=g.chain, order=g.order, ids=[g.ids[i] for i in r] if g.ids else None)
            sub.uid, sub.idxs, sub.plen = g.uid, [g.idxs[i] for i in r], g.plen
            sub.orig = [list(g.orig[i]) for i in r]
            if not self.relocate(sub):
                for i, q in enumerate(g.pts):                 # undo the runs moved so far
                    self._del(g.uid, g.idxs[i], cell_box(q, g.cell))
                g.pts = saved
                for i, q in enumerate(g.pts):
                    self._add(g.uid, g.idxs[i], cell_box(q, g.cell))
                return False
            for i, q in zip(r, sub.pts):
                g.pts[i] = q
        return True

    def overlaps_of(self, g):
        """cells of g that overlap a cell of ANOTHER group"""
        n = 0
        for i, p in enumerate(g.pts):
            n += len([1 for (u, j) in self.rec_hits(cell_box(p, g.cell), g.uid, {g.idxs[i]}) if u != g.uid])
        return n


def relocate_groups(sol, core, groups, baseline=None, cores=None):
    """relocate every group with a stranded cell or a new record overlap.
    -> dict(moved, refused, stranded_after, new_overlaps, outside_core, hops, max_hop_um, max_shift_um)"""
    E = Engine(sol, core, groups, cores)
    E.baseline = baseline if baseline is not None else E.overlap_pairs()
    moved, refused = [], []
    for g in groups:
        bad = E.bad_cells(g)
        if not bad:
            continue
        if E.relocate(g) or E.relocate_runs(g):
            moved.append(g)
        else:
            refused.append("%s %s: %d of %d cell(s) stranded under a moved macro or overlapping another record, no clear rigid spot (inside the core, "
                           "clear of macros and other records) keeping the hop <= %g um (rejected candidates: %s)" % (g.file, g.key, len(bad), len(g.pts), HOP_MAX, E.why))
    strand = sum(len(E.stranded(g)) for g in groups)
    # whole chains of every moved group, pair by pair, against the original pair hop
    chk = {id(g): g for g in moved}
    for g in moved:
        for n in E.neighbours(g):
            chk[id(n)] = n
    hops, mh = [], 0.0
    for g in chk.values():
        hs = [(E.pair_hop(g, g.pts, n, n.pts), E.pair_hop(g, g.orig, n, n.orig)) for n in E.neighbours(g)]
        h, h0 = max([x[0] for x in hs] or [0.0]), max([x[1] for x in hs] or [0.0])
        if g.moved():
            hops.append((g.file, str(g.key), round(h, 1), round(h0, 1)))
            mh = max(mh, h)
        for hn, h0n in hs:
            if hn > HOP_MAX + 1e-6 and hn > h0n + 1e-6:
                refused.append("%s %s: hop %.1f um > %g (was %.1f) after the move" % (g.file, g.key, hn, HOP_MAX, h0n))
                break
    new_ov = len(E.overlap_pairs() - E.baseline)
    outside = sum(1 for g in groups for p in g.pts if not E.in_core(cell_box(p, g.cell)))
    outside0 = sum(1 for g in groups for p in g.orig if not E.in_core(cell_box(p, g.cell)))
    shift = max((abs(p[0] - o[0]) + abs(p[1] - o[1]) for g in moved for p, o in zip(g.pts, g.orig)), default=0.0)
    return dict(moved=moved, refused=refused, stranded_after=strand, new_overlaps=new_ov, outside_core=outside, outside_core_before=outside0,
                hops=sorted(hops, key=lambda h: -h[2]), max_hop_um=round(mh, 2), max_shift_um=round(shift, 2))


def kit_relocate(sol, W, H, rd, exists, wr, log, rd0=None):
    """read ft_bit_sites.tcl and istations.tcl through rd, relocate, write through wr (the caller defers the real write).  -> refusal list"""
    files, groups, per = {}, [], None
    if exists("ft_bit_sites.tcl"):
        t = rd("ft_bit_sites.tcl"); g = parse_ft(t); files["ft"] = (t, g); groups += g
    if exists("istations.tcl"):
        t = rd("istations.tcl"); g, per = parse_ist(t); files["ist"] = (t, g); groups += g
    core = core_area(rd("config.mk") if exists("config.mk") else "", W, H)
    # macro boxes from the rewritten macro_place.tcl (the snapped positions the kit places) plus one site of margin
    try:
        cores = cores_of(sol, rd("macro_place.tcl") if exists("macro_place.tcl") else None,
                         rd0("macro_place.tcl") if rd0 is not None and exists("macro_place.tcl") else None, MARGIN)
    except ValueError as e:
        return [str(e)]
    base = None
    if rd0 is not None:           # record overlaps the unmodified kit already had are not new
        g0 = []
        if exists("ft_bit_sites.tcl"): g0 += parse_ft(rd0("ft_bit_sites.tcl"))
        if exists("istations.tcl"): g0 += parse_ist(rd0("istations.tcl"))[0]
        base = Engine(sol, core, g0, cores).overlap_pairs()
    r = relocate_groups(sol, core, groups, base, cores)
    cnt = {}
    for g in r["moved"]:
        cnt[g.file] = cnt.get(g.file, 0) + 1
    log.append("fixed records under moved macros: %d group(s) relocated %s, stranded after %d, new record overlaps %d, cells outside the core %d (was %d), "
               "max moved hop %.1f um, max shift %.1f um, %d refused" % (len(r["moved"]), cnt, r["stranded_after"], r["new_overlaps"], r["outside_core"],
                                                                         r["outside_core_before"], r["max_hop_um"], r["max_shift_um"], len(r["refused"])))
    bad = list(r["refused"])
    if r["stranded_after"]:
        bad.append("%d cell(s) still stranded" % r["stranded_after"])
    if r["new_overlaps"]:
        bad.append("%d moved cell(s) overlap another record" % r["new_overlaps"])
    if r["outside_core"] > r["outside_core_before"]:
        bad.append("%d cell(s) outside the core" % (r["outside_core"] - r["outside_core_before"]))
    if bad:
        return bad
    if "ft" in files and any(g.moved() for g in files["ft"][1]):
        wr("ft_bit_sites.tcl", write_ft(files["ft"][0], files["ft"][1]))
    if "ist" in files and any(g.moved() for g in files["ist"][1]):
        wr("istations.tcl", write_ist(files["ist"][0], per))
    return []


RECT4 = re.compile(r"\s\{(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+)\}")
MP_TOL = 1.0                             # um: macro_place.tcl locations are snapped, never off by a micron


def landing_rect_count(text):
    """how many rectangles a landing_placement.tcl text holds.  The SIZE of that input -- scan reads it and does not judge it; see scan."""
    return sum(1 for _ in RECT4.finditer(text or ""))


def unapplied_macros(sol, mp_text):
    """moved cores whose macro_place.tcl location is still the PRE-move one: the kit was never rewritten, so nothing in it can be
    stranded and a clean scan would mean nothing.  -> list of instance names (empty when macro_place.tcl is absent: no claim to make)"""
    if not mp_text:
        return []
    loc = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in MP_RE.finditer(mp_text)}
    out = []
    for c in sol.get("cores", []):
        dx, dy = c.get("dx", 0.0), c.get("dy", 0.0)
        if not (dx or dy):
            continue
        cand = [n for n in loc if n.endswith("_" + mp_tail(c["inst"])) or n.endswith("." + mp_tail(c["inst"]))]
        if len(cand) != 1:
            continue                      # cores_of reports the match failure itself
        x, y = loc[cand[0]]
        if abs(x - (c["x"] + dx)) > MP_TOL or abs(y - (c["y"] + dy)) > MP_TOL:
            if abs(x - c["x"]) <= MP_TOL and abs(y - c["y"]) <= MP_TOL:
                out.append(c["inst"])
    return out


def scan(sol, W, H, texts):
    """the post-refloor check on a kit's FINAL bytes: texts {file: text} (config.mk gives the core).
    -> dict(stranded, by_file, rec_overlaps, outside_core, max_hop_um, examples, sizes, input_errors)

    What it CAN judge: a fixed record (ft_bit_sites / istations cell box) standing under a MOVED macro's new footprint.  A record is a
    point plus a cell size, so "under a macro" follows from the final coordinates alone.

    What it CANNOT judge, and so does NOT: landing_placement.tcl rectangles.  The old-box test that used to stand here rebuilt each
    rect's old position as (final rect - the core delta) and then asked whether the FINAL rect overlaps a moved macro's new box but not
    that old box.  A band that rode correctly has exactly that signature: a rect inside a moved macro's box + 3 um must overlap the
    macro's NEW footprint, and -- once the delta exceeds the band's own reach into the box -- must not overlap the OLD one.  So every
    correctly riding band was flagged (10 such flags on the refloored armH and armW kits, all false).  Nothing in the final kit tells
    "rode with its macro" from "left behind under it": the pre-move rect is unrecoverable, because kit_landing.move() is not invertible
    (which of its four branches a rect took depends on the pre-move coordinates), and landing_placement.tcl.orig is not a sound stand-in
    (apply_kit writes it only on the FIRST apply, so after a second apply it pairs post-B bytes against pre-A bytes).  The landing-rect
    gate therefore lives where it can be right: inside apply_kit / kit_landing, which hold both the old and the new rect and refuse
    atomically before anything is written.  Here only the rect COUNT is reported, as the size of an input read but not judged.

    Sizes and input_errors exist because a scan that read nothing prints the same clean numbers as a scan that found nothing wrong."""
    groups = []
    sizes = {"files_read": sorted(texts), "ft_groups": 0, "ist_groups": 0, "record_cells": 0, "macros": 0, "moved_macros": 0,
             "landing_rects_read": landing_rect_count(texts["landing_placement.tcl"]) if "landing_placement.tcl" in texts else None,
             "macro_src": "macro_place.tcl" if texts.get("macro_place.tcl") else "solution", "core_src": "config.mk" if texts.get("config.mk") else "outline"}
    errs = []
    if "ft_bit_sites.tcl" in texts:
        g = parse_ft(texts["ft_bit_sites.tcl"]); sizes["ft_groups"] = len(g); groups += g
    if "istations.tcl" in texts:
        g = parse_ist(texts["istations.tcl"])[0]; sizes["ist_groups"] = len(g); groups += g
    sizes["record_cells"] = sum(len(g.pts) for g in groups)
    empty = dict(stranded=0, by_file={}, rec_overlaps=0, outside_core=0, examples=[], max_hop_um=0.0, sizes=sizes)
    if not sizes["record_cells"]:
        errs.append("no fixed record read from %s: nothing to check, which is not the same as nothing wrong"
                    % (", ".join(f for f in ("ft_bit_sites.tcl", "istations.tcl") if f in texts) or "a kit holding neither ft_bit_sites.tcl nor istations.tcl"))
    if "landing_placement.tcl" in texts and not sizes["landing_rects_read"]:
        errs.append("landing_placement.tcl holds no rectangle: the reader read nothing")
    try:
        cores = cores_of(sol, texts.get("macro_place.tcl"), None, MARGIN)
    except ValueError as e:
        return dict(empty, input_errors=errs + ["macro_place.tcl: %s" % e])
    sizes["macros"] = len(cores); sizes["moved_macros"] = sum(1 for _, _, mv in cores if mv)
    stale = unapplied_macros(sol, texts.get("macro_place.tcl"))
    if stale:
        errs.append("%d moved core(s) still at their PRE-move location in macro_place.tcl (%s): the kit was not rewritten, so a clean "
                    "scan would prove nothing" % (len(stale), stale[:6]))
    if sol.get("cores") and not sizes["moved_macros"]:
        errs.append("the solution moves no macro: the stranded test has nothing to test against")
    if errs:
        return dict(empty, input_errors=errs)
    E = Engine(sol, core_area(texts.get("config.mk"), W, H), groups, cores)
    by, ex = {}, []
    for g in groups:
        for i in E.stranded(g):
            by[g.file] = by.get(g.file, 0) + 1
            if len(ex) < 5:
                ex.append((g.file, str(g.key), g.pts[i]))
    mh = max((E.hop(g, g.pts) for g in groups if g.chain is not None), default=0.0)
    ro = sum(E.overlaps_of(g) for g in groups) // 2
    out = sum(1 for g in groups for p in g.pts if not E.in_core(cell_box(p, g.cell)))
    return dict(stranded=sum(by.values()), by_file=by, rec_overlaps=ro, outside_core=out, examples=ex, max_hop_um=round(mh, 2),
                sizes=sizes, input_errors=[])
