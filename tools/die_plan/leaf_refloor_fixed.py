#!/usr/bin/env python3
"""leaf_refloor_fixed.py -- fixed-coordinate kit records under moved macros (S81-LEAF-OVF 12-16).

A leaf_refloor solution moves macros; the kit's fixed-coordinate records (ft_bit_sites.tcl, istations.tcl, vpw_bank_sites.tsv)
stay where the old floorplan put them, so some now stand under a moved macro.  This module finds them (whole CELL box against the
moved macro's new footprint, not the site point) and relocates each record GROUP rigidly (the bits of one stage / one bank keep
their relative positions) to the nearest clear spot, then checks the hop to the neighbouring stage (<= HOP_MAX um, or no worse than
before).  Everything is computed in memory first; the caller writes nothing unless `relocate` returns no refusal.

Group = the unit that moves together:  ft_bit_sites (slot, stage);  istations is_exact_bank (inst) / is_packed_exact_banks (inst, stage)
/ is_soft_cs_banks (bank id);  vpw_bank_sites.tsv (instance row = name up to the last '.').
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

    def moved(self):
        return self.pts != self.orig


# ---- solution geometry -------------------------------------------------------------------------------------------------------
def cores_of(sol):
    """[(old box, new box, moved)] from x, y, w, h, dx, dy only"""
    out = []
    for c in sol["cores"]:
        dx, dy = c.get("dx", 0.0), c.get("dy", 0.0)
        out.append(((c["x"], c["y"], c["x"] + c["w"], c["y"] + c["h"]),
                    (c["x"] + dx, c["y"] + dy, c["x"] + dx + c["w"], c["y"] + dy + c["h"]), bool(dx or dy)))
    return out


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


def parse_vpw(text):
    """group = a run of consecutive rows on one y with x step <= 4 um (one bank row of the generated sites)"""
    groups, cur = [], None
    lines = text.split("\n")
    for i, ln in enumerate(lines[1:], 1):
        f = ln.split("\t")
        if len(f) < 3:
            continue
        x, y = float(f[1]), float(f[2])
        if cur is None or y != cur.pts[-1][1] or not (0 <= x - cur.pts[-1][0] <= 4.0):
            cur = Grp("vpw_bank_sites.tsv", ("vpw", len(groups), f[0].rsplit(".", 1)[0][-40:]), [], DEF_CELL, ids=[])
            groups.append(cur)
        cur.pts.append([x, y]); cur.orig.append([x, y]); cur.ids.append(i)
    return groups


def write_vpw(text, groups):
    lines = text.split("\n")
    for g in groups:
        for i, p in zip(g.ids, g.pts):
            f = lines[i].split("\t")
            f[1], f[2] = fmt(p[0]), fmt(p[1])
            lines[i] = "\t".join(f)
    return "\n".join(lines)


RS_ITEM = re.compile(r"\{([^{}]+)\} \{(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)\}")
SOFT_ID = re.compile(r"^(.*_s)_(\d+)(_u.*)$")


def _ist_groups(line, ln):
    """-> [(group, substring holding its pairs)] of one istations.tcl call line, in order of appearance"""
    if line.startswith("is_exact_bank "):
        e = tcl_split(line)
        return [(Grp("istations.tcl", ("xb", e[1], ln), [[float(a), float(b)] for a, b in PAIR.findall(e[3])], (float(e[4]), float(e[5]))), e[3])]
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


class Engine:
    def __init__(self, sol, W, H, groups):
        self.cores, self.W, self.H, self.groups = cores_of(sol), W, H, groups
        self.occ = set()
        for g in groups:
            for p in g.pts:
                self.occ.add((round(p[0] / SX), round(p[1] / SY)))
        self.chains = {}
        for g in groups:
            if g.chain is not None:
                self.chains.setdefault(g.chain, {})[g.order] = g

    # hop of a group at points `pts` to the neighbouring stages (per bit when ids are known, else centroid), max over neighbours
    def hop(self, g, pts):
        if g.chain is None:
            return 0.0
        worst = 0.0
        for o in (g.order - 1, g.order + 1):
            n = self.chains[g.chain].get(o)
            if n is None:
                continue
            if g.ids and n.ids:
                nb = dict(zip([bitkey(i) for i in n.ids], n.pts))
                for i, p in zip(g.ids, pts):
                    q = nb.get(bitkey(i))
                    if q is not None:
                        worst = max(worst, abs(p[0] - q[0]) + abs(p[1] - q[1]))
            else:
                cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
                nx = sum(p[0] for p in n.pts) / len(n.pts); ny = sum(p[1] for p in n.pts) / len(n.pts)
                worst = max(worst, abs(cx - nx) + abs(cy - ny))
        return worst

    def stranded(self, g, pts=None):
        return [i for i, p in enumerate(pts or g.pts) if stranded_cell(cell_box(p, g.cell), self.cores)]

    def feasible(self, g, d, hop0, strict=True):
        pts = [[p[0] + d[0], p[1] + d[1]] for p in g.pts]
        keys = set()
        own = {(round(q[0] / SX), round(q[1] / SY)) for q in g.pts} if strict else ()
        for p in pts:
            if not (0 <= p[0] and p[0] + g.cell[0] <= self.W and 0 <= p[1] and p[1] + g.cell[1] <= self.H):
                return None
            if blocked_cell(cell_box(p, g.cell), self.cores):
                return None
            k = (round(p[0] / SX), round(p[1] / SY))
            if strict and k in self.occ and k not in own:
                return None
            keys.add(k)
        h = self.hop(g, pts)
        if h > max(HOP_MAX, hop0) + 1e-6:
            return None
        return pts, h

    def candidates(self, g, d0):
        """single-step pushes that clear every blocked cell of the group (shifted by d0) from one core, snapped outward"""
        out = set()
        by = {}
        for p in g.pts:
            b = cell_box((p[0] + d0[0], p[1] + d0[1]), g.cell)
            for _, new, _ in self.cores:
                if ov(b, new):
                    by.setdefault(new, []).append(b)
        for new, bs in by.items():
            out.add((d0[0] + snap_dn(min(new[0] - b[2] - HALO for b in bs), SX), d0[1]))
            out.add((d0[0] + snap_up(max(new[2] - b[0] + HALO for b in bs), SX), d0[1]))
            out.add((d0[0], d0[1] + snap_dn(min(new[1] - b[3] - HALO for b in bs), SY)))
            out.add((d0[0], d0[1] + snap_up(max(new[3] - b[1] + HALO for b in bs), SY)))
        return out

    def relocate(self, g, relaxed=False):
        """nearest rigid delta (BFS of pushes, depth 3) with every cell clear, unoccupied, in the die and the hop kept -> bool"""
        hop0 = self.hop(g, g.pts)
        seen = {(0.0, 0.0)}; front = [(0.0, 0.0)]
        for _ in range(3):
            cand = set()
            for d in front:
                cand |= self.candidates(g, d)
            cand -= seen
            seen |= cand
            for d in sorted(cand, key=lambda d: abs(d[0]) + abs(d[1])):
                r = self.feasible(g, d, hop0) or (self.feasible(g, d, hop0, False) if relaxed else None)
                if r:
                    for p in g.pts:
                        self.occ.discard((round(p[0] / SX), round(p[1] / SY)))
                    g.pts = [[round(a, 4), round(b, 4)] for a, b in r[0]]
                    for p in g.pts:
                        self.occ.add((round(p[0] / SX), round(p[1] / SY)))
                    return True
            front = sorted(cand, key=lambda d: abs(d[0]) + abs(d[1]))[:12]
        return False


def _relocate_runs(self, g):
    """a group no rigid delta clears as a whole: split it into runs of consecutive stranded / clear bits and move each stranded run
    rigidly (its bits stay together; the hop to the neighbouring stage is still checked per bit)"""
    bad = {i for i in self.stranded(g)}
    runs, cur = [], []
    for i in range(len(g.pts)):
        if (i in bad) and (not cur or cur[-1] == i - 1):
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
        if not (self.relocate(sub) or self.relocate(sub, relaxed=True)):
            for p in saved:
                pass
            for i, q in enumerate(saved):                      # undo this group's runs, occupancy included
                for p in g.pts:
                    self.occ.discard((round(p[0] / SX), round(p[1] / SY)))
            g.pts = saved
            for p in g.pts:
                self.occ.add((round(p[0] / SX), round(p[1] / SY)))
            return False
        for i, q in zip(r, sub.pts):
            g.pts[i] = q
    return True


Engine.relocate_runs = _relocate_runs


def relocate_groups(sol, W, H, groups):
    """relocate every group with a stranded cell.  -> dict(moved=[...], refused=[...], stranded_after=n, max_hop=um, max_shift=um)"""
    E = Engine(sol, W, H, groups)
    moved, refused = [], []
    for g in groups:
        if not E.stranded(g):
            continue
        if E.relocate(g) or E.relocate(g, relaxed=True) or E.relocate_runs(g):    # a clear site not shared with another record first, else a shared one (the kit legaliser seats it); last, each run of consecutive stranded bits as its own rigid block
            moved.append(g)
        else:
            refused.append("%s %s: %d of %d cell(s) under a moved macro, no clear rigid spot keeping the hop <= %g um" % (
                g.file, g.key, len(E.stranded(g)), len(g.pts), HOP_MAX))
    # final verification over EVERY group (a neighbour moved later can stretch an earlier hop)
    strand = sum(len(E.stranded(g)) for g in groups)
    mh = 0.0
    for g in moved:
        h = E.hop(g, g.pts)
        mh = max(mh, h)
        if h > HOP_MAX + 1e-6 and h > E.hop(g, g.orig) + 1e-6:
            refused.append("%s %s: hop %.1f um > %g after the move" % (g.file, g.key, h, HOP_MAX))
    shift = max((abs(p[0] - o[0]) + abs(p[1] - o[1]) for g in moved for p, o in zip(g.pts, g.orig)), default=0.0)
    return dict(moved=moved, refused=refused, stranded_after=strand, max_hop_um=round(mh, 2), max_shift_um=round(shift, 2))


def kit_relocate(sol, W, H, rd, exists, wr, log):
    """read the three record files through rd, relocate, write through wr (the caller defers the real write).  -> refusal list"""
    files = {}
    groups = []
    if exists("ft_bit_sites.tcl"):
        t = rd("ft_bit_sites.tcl"); g = parse_ft(t); files["ft"] = (t, g); groups += g
    if exists("vpw_bank_sites.tsv"):
        t = rd("vpw_bank_sites.tsv"); g = parse_vpw(t); files["vpw"] = (t, g); groups += g
    per = None
    if exists("istations.tcl"):
        t = rd("istations.tcl"); g, per = parse_ist(t); files["ist"] = (t, g); groups += g
    r = relocate_groups(sol, W, H, groups)
    cnt = {}
    for g in r["moved"]:
        cnt[g.file] = cnt.get(g.file, 0) + 1
    log.append("fixed records under moved macros: %d group(s) relocated %s, stranded after %d, max hop %.1f um, max shift %.1f um, %d refused"
               % (len(r["moved"]), cnt, r["stranded_after"], r["max_hop_um"], r["max_shift_um"], len(r["refused"])))
    if r["refused"] or r["stranded_after"]:
        return r["refused"] + (["%d cell(s) still stranded" % r["stranded_after"]] if r["stranded_after"] else [])
    if "ft" in files and any(g.moved() for g in files["ft"][1]):
        wr("ft_bit_sites.tcl", write_ft(files["ft"][0], files["ft"][1]))
    if "vpw" in files and any(g.moved() for g in files["vpw"][1]):
        wr("vpw_bank_sites.tsv", write_vpw(files["vpw"][0], files["vpw"][1]))
    if "ist" in files and any(g.moved() for g in files["ist"][1]):
        wr("istations.tcl", write_ist(files["ist"][0], per))
    return []


def scan(sol, W, H, texts):
    """the post-refloor check: texts {file: text}.  -> dict(stranded=n, by_file={file: n}, examples=[...])"""
    groups = []
    if "ft_bit_sites.tcl" in texts: groups += parse_ft(texts["ft_bit_sites.tcl"])
    if "vpw_bank_sites.tsv" in texts: groups += parse_vpw(texts["vpw_bank_sites.tsv"])
    if "istations.tcl" in texts: groups += parse_ist(texts["istations.tcl"])[0]
    E = Engine(sol, W, H, groups)
    by, ex = {}, []
    for g in groups:
        for i in E.stranded(g):
            by[g.file] = by.get(g.file, 0) + 1
            if len(ex) < 5:
                ex.append((g.file, str(g.key), g.pts[i]))
    mh = max((E.hop(g, g.pts) for g in groups if g.chain is not None), default=0.0)
    return dict(stranded=sum(by.values()), by_file=by, examples=ex, max_hop_um=round(mh, 2))
