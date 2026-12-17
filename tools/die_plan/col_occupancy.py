"""C-STREET-COL occupancy model (QC-R3-SUL1ST 11-29, Fable colfix diagnosis): ONE model of every planned geometry of a
partition type, used by street_lanes.py colfix to place (try_chain / try_ft) and to audit (fail closed).

Why: colfix modelled each obstacle kind separately and accepted on the col_v / channel_h proxy only, so it created
collisions it never checked (pin legs through ft station cells, ft cells in soft landing bands, stations in another
chain's channel, leaf rows through ft blocks, ft legs through cores ...).

Parts
  REGISTRY   plan key path -> kind (or IGN(reason)).  check_keys() RAISES UnmodelledKey on any coordinate-bearing key of
             the type without an entry: a new plan key cannot stay invisible.
  Occ        raster of the type (GX x GY um): one owner raster per site class + exact leg lists + vdem / hdem track
             demand (DB-um bins) + station density (DENS-um bins).
  RULES      (subject, object) -> FORBID / CAPACITY / ALLOW; complete over SUBJECTS x OBJECTS (rule()).
  Ctx        geometry builders from the plan alone: chain_geom (per-bit kit route, stations, pin rows, leaf row with
             thickness, leaf -> core-pin fan), ft_geom, fixed().
  audit      rebuild from a plan, every owner tried against all others; compare() = fail-closed verdict vs the base.

Model notes (stated, not hidden):
  * a bundle of n legs the kit plans on ONE line (leaf row, along_first face column, leaf -> pin fan) is spread over
    n / (FILL x tracks per um) centred on the line, clear of cores: that is its thickness (U8).
  * the bit -> core-pin map lives in the bound RTL, not in the plan.  The pin window of a core chain is the
    len(core_bits) consecutive pins of the launch / capture port on the face run nearest the leaf whose centroid is
    nearest the leaf; the leaf -> pin leg of EVERY bit is charged the worst pin of the window (upper bound).
  * hop of a bit = L / (n + 1) + leaf -> pin leg (the hop next to the core is station -> leaf -> core pin): <= KIT_HOP.
"""
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path

import numpy as np

import istation_channel as IC

GX, GY = 0.54, 0.27          # site raster (half a 1.08 column step, one row)
DB = 2.16                    # track-demand bin
DENS = 10.8                  # station-density bin
CELL = (1.404, 0.27)
CAPV = 0.75 / 0.036 + 0.75 / 0.048       # V tracks / um (M3 + M5, TRACK_DERATE 0.75) = street_lanes.COL_CAP
CAPH = 0.75 / 0.036 + 0.75 / 0.048
FILL = 0.7                   # track use of a spread bundle
DENS_FILL = 0.7
SELF_KEYS = ("hdem", "density")   # the leaf end: leaf row + fan (H) and the rank on the leaf row; never the column (V) demand
SELF_TOL = 1.0               # cells: slack of the SELF-BUNCH density comparison (bin partition of an unchanged bunch)
KIT_HOP = IC.KIT_LIMIT_UM    # the ONE hop limit (D7)
HOP_MARGIN = 3.0             # colfix places and audits at KIT_HOP - HOP_MARGIN = 400 um (review su_l r3 A)
HOP_LIMIT = KIT_HOP - HOP_MARGIN
HALO = 4.32
CORE_TOL = 0.5               # kit MACRO_TOL_UM: a leg may touch a core box, not enter it by more
EXCL_UTIL = 0.5              # a naturally spread leg band is exclusive from this track use on
BAND_MIN = 5.0               # um: shorter leg groups make no exclusive band
BAND_SPLIT = 2.16            # um: a gap this wide between the legs of a group ends a band
PT_HALF = (0.7, 0.135)
PT_ACCESS = 2.0              # tracks of its DB bin (each direction) a fixed point cell books for its own pin access
PINWIN_MAX = 216.0           # um: depth of a pin-entry window when no core stack bounds it

FAN = "#fan"                 # owner suffix of a chain's leaf -> core-pin fan
FORBID, CAPACITY, ALLOW = "FORBID", "CAPACITY", "ALLOW"
# site classes: RASTER classes (many small cells) keep one owner raster each, REGION classes (few rects) exact rect lists
SITE = ("core", "corein", "halo", "soft", "ft", "sta", "pt", "pin", "vband", "row", "pinwin")
RASTER = ("ft", "sta", "pt", "pin", "corein")
REGION = ("core", "corein", "halo", "soft", "vband", "row", "pinwin")
BAND_GAP = 0.54              # exclusive V bands keep two M3 tracks apart (street_lanes.COL_GAP)
SUBJECTS = ("leg", "ftleg", "sta", "ft", "vband", "row", "pt")
OBJECTS = ("corein", "core", "halo", "soft", "ft", "sta", "pt", "pin", "vband", "row", "pinwin", "leg", "ftleg")
_F, _C, _A = FORBID, CAPACITY, ALLOW
RULES = {
    # chain bit legs (pin row, channel, leaf row, leaf -> pin fan)
    ("leg", "corein"): _F,      # T18 / kit chain_macro_hits
    ("leg", "ft"): _F,          # U1 U4 U13: a bit leg through an ft station block
    # U9 (reset relays, landing local resets / stages, relay sites, straps, taps): wires do not collide with a cell,
    # cells do.  FORBID: a station / ft cell on a point cell (sta x pt, ft x pt), a point in a core.  Wires over a point
    # cell are track demand: every point cell books PT_ACCESS tracks of its bin in both directions (vdem / hdem), and
    # points under a band are COUNTED in the audit table (INFO).  Strict FORBID of points under bands was tried on
    # base_r002g: the 214 collector relays alone leave no legal channel for any 250+ bit chain of sle_su_l1.
    ("leg", "pt"): _C,
    ("leg", "pin"): _A,         # landing pins / edge clock taps are boundary metal (M7), bus pins M4 / M6: reported only
    ("leg", "soft"): _C,        # legs over a landing ring: track demand only
    ("leg", "core"): _A, ("leg", "halo"): _A, ("leg", "sta"): _A, ("leg", "vband"): _A, ("leg", "row"): _A,
    ("leg", "leg"): _C, ("leg", "ftleg"): _C,
    # ft bundle legs
    ("ftleg", "corein"): _F,    # U10
    ("ftleg", "ft"): _F,        # review B adv (a): pin legs through another slot's station block
    ("ftleg", "pt"): _A, ("ftleg", "pin"): _A, ("ftleg", "soft"): _C, ("ftleg", "core"): _A, ("ftleg", "halo"): _A,
    ("ftleg", "sta"): _A, ("ftleg", "vband"): _A, ("ftleg", "row"): _A, ("ftleg", "leg"): _C, ("ftleg", "ftleg"): _C,
    # chain station sites
    ("sta", "core"): _F, ("sta", "halo"): _F,      # U12
    ("sta", "soft"): _C,        # station targets in a landing ring band share its area: density, with the ring's own flops
                                #     counted in the band's bins (the kit legalises stations; only ft cells are FIRM blocks, U3)
    ("sta", "ft"): _F,          # U2
    ("sta", "pt"): _F, ("sta", "pin"): _A,
    # U7: a station target inside another chain's channel / leaf row lies under that chain's wires, not on its cells:
    # it is a density question (the stations of both chains share the bins; dens raster) and is COUNTED in the audit
    # table (INFO), not forbidden.  Strict FORBID was tried on base_r002g: 4 of 42 items of sle_su_l1 placeable.
    ("sta", "vband"): _C,
    ("sta", "row"): _C,
    ("sta", "sta"): _C,         # U14 density
    ("sta", "corein"): _A, ("sta", "leg"): _A, ("sta", "ftleg"): _A,
    # ft station cells
    ("ft", "core"): _F, ("ft", "halo"): _F, ("ft", "soft"): _F,      # U3
    ("ft", "ft"): _F, ("ft", "sta"): _F, ("ft", "pt"): _F, ("ft", "pin"): _A,
    ("ft", "vband"): _F, ("ft", "row"): _F,                             # U4
    ("ft", "leg"): _F, ("ft", "ftleg"): _F, ("ft", "corein"): _A,
    ("ft", "pinwin"): _F,       # review su_l r3 A adv 1: no ft station block inside a face-bus pin-entry window
    ("leg", "pinwin"): _A, ("ftleg", "pinwin"): _A, ("sta", "pinwin"): _A, ("vband", "pinwin"): _A, ("row", "pinwin"): _A, ("pt", "pinwin"): _A,
    # exclusive V bands (channels, stacked V bundles, ft bundle columns)
    ("vband", "corein"): _F, ("vband", "ft"): _F, ("vband", "pt"): _C,
    ("vband", "vband"): _C,     # two bands on the same columns: V track demand (vdem raster), counted in the table (INFO)
    ("vband", "sta"): _C,
    ("vband", "pin"): _A, ("vband", "soft"): _C, ("vband", "core"): _A, ("vband", "halo"): _A, ("vband", "row"): _A,
    ("vband", "leg"): _A, ("vband", "ftleg"): _A,
    # exclusive H bands (leaf rows with thickness)
    ("row", "corein"): _F, ("row", "ft"): _F, ("row", "pt"): _C, ("row", "sta"): _C, ("row", "row"): _C,
    ("row", "pin"): _A, ("row", "soft"): _C, ("row", "core"): _A, ("row", "halo"): _A, ("row", "vband"): _A,
    ("row", "leg"): _A, ("row", "ftleg"): _A,
    # fixed point cells (only core moves place them)
    ("pt", "core"): _F, ("pt", "ft"): _F, ("pt", "sta"): _F, ("pt", "vband"): _C, ("pt", "row"): _C, ("pt", "leg"): _C,
    ("pt", "corein"): _A, ("pt", "halo"): _A, ("pt", "soft"): _A, ("pt", "pt"): _A, ("pt", "pin"): _A, ("pt", "ftleg"): _A,
}
# pairs the audit counts (one direction per physical pair; try_geom also checks the reverse direction)
CANON = (("leg", "corein"), ("leg", "ft"), ("ftleg", "corein"), ("ftleg", "ft"),
         ("sta", "core"), ("sta", "halo"), ("sta", "ft"), ("sta", "pt"),
         ("ft", "core"), ("ft", "halo"), ("ft", "soft"), ("ft", "ft"), ("ft", "pt"), ("ft", "vband"), ("ft", "row"), ("ft", "pinwin"),
         ("vband", "corein"), ("row", "corein"))
# CAPACITY pairs the audit also counts (reported, never a reject by themselves: their capacity is the dens / vdem raster)
INFO = (("sta", "vband"), ("sta", "row"), ("vband", "vband"), ("vband", "pt"), ("row", "pt"))


def rule(a, b):
    try:
        return RULES[(a, b)]
    except KeyError:
        raise KeyError(f"col_occupancy: RULES has no entry for ({a}, {b})") from None


class UnmodelledKey(Exception):
    pass


class IGN(str):
    """registry value of a coordinate-bearing key that is deliberately no geometry (the reason is the string)"""


REGISTRY = {
    "outline_um": "outline",
    "buses[]/window_um": IGN("pin window; the pins come from gen_phys.type_pins"),
    "hard_cores[]/origin_um": "core", "hard_cores[]/outline_um": "core",
    "hard_cores[]/track_offset_um": IGN("sub-track offset"),
    "contents[]/outline_um": IGN("size of a flattened child, no origin"),
    "contents[]/origin_um": IGN("flattened child reference origin (no blockage)"),
    "ft_slots[]/bit_sites_um[][]": "ft", "ft_slots[]/bit_site_cell_um": "ft",
    "ft_slots[]/regs_um[]": "ft (station representative; a slot without bit_sites_um seats its stations here)",
    "ft_slots[]/out_window_um": IGN("pin window"),
    "internal_stations[]/leaf_um": "chain", "internal_stations[]/channel_um": "chain",
    "internal_stations[]/start_um[]": "chain", "internal_stations[]/regs_um[]": "chain (mean of the per-bit sites; station sites of a non per-bit chain)",
    "internal_stations[]/from_um": IGN("chain endpoint, kept equal to the leaf / start by colfix (D2)"),
    "internal_stations[]/to_um": IGN("chain endpoint, kept equal to the leaf / start by colfix (D2)"),
    "internal_stations[]/bit_sites_um[][]": "chain", "internal_stations[]/face_bit_sites_um[]": "chain",
    "internal_stations[]/bit_site_cell_um": "chain",
    "clock/tap_um": "pt", "clock/taps[]/xy": "pt", "clock/added_taps[]/xy": "pt",
    "clock/edge_clocks[]/tap_um": "pin",
    "clock/landing_contract/pins[]/xy_um": "pin",
    "clock/landing_contract/bands/*/rect_um": "soft (hard_core band: the core record)",
    "clock/landing_contract/bands/*/rects_um[]": "soft",
    "clock/landing_contract/bands/*/resized_from_um": IGN("history"),
    # KV-CLAND-CLIP 12-16: the other three band-history rects.  band_anchored_from_um is this lane's;
    # halo_repaired_from_um and repaired_from_um were never registered, and they are present on 19 and 24 bands of
    # the counted KV plan of record (plan_row_KV-AREA-C5, sha 8357b39a47656d5b...), so UnmodelledKey would refuse
    # that plan today.  All four are history: the live geometry is rect_um / rects_um.
    "clock/landing_contract/bands/*/halo_repaired_from_um": IGN("history"),
    "clock/landing_contract/bands/*/repaired_from_um": IGN("history"),
    "clock/landing_contract/bands/*/band_anchored_from_um": IGN("history"),
    "clock/landing_contract/bands/*/shape/outline_um": IGN("ring child shape request (the core record carries it)"),
    "clock/landing_contract/group_rects_um/*": IGN("grouping hint"),
    "clock/landing_contract/collector_children[]/xy_um": "pt",
    "clock/landing_contract/collector_children[]/status_pins_xy_um[]": "pin",
    "clock/landing_contract/collector_local_sources[]/xy_um": "pin",
    "clock/landing_contract/collector_local_sources[]/pin_xy_um": "pin",
    "clock/landing_contract/collector_local_sources[]/status_pins_xy_um[]": "pin",
    "clock/landing_contract/collector_local_sources[]/band/rect_um": IGN("sidecar copy of the landing band (the kit reads landing_contract.bands)"),
    "clock/landing_contract/collector_local_sources[]/band/resized_from_um": IGN("history"),
    # KV-CLAND-CLIP 12-16 review: anchor_hard_bands writes band_anchored_from_um into the SECOND copy as well as bands/*
    # (418 of 418 hardened bands have a second copy), so the repaired plan raised UnmodelledKey here until this was registered.
    "clock/landing_contract/collector_local_sources[]/band/band_anchored_from_um": IGN("history"),
    "clock/landing_contract/collector_tree/relays[]/xy": "pt",
    "clock/landing_contract/collector_tree/core_resets[]/xy": "pt",
    "clock/landing_contract/collector_tree/core_resets[]/pin_um": "pin",
    "clock/landing_contract/collector_tree/outs[]": "pin",
    "clock/landing_contract/collector_tree/root": "pin",
    "clock/landing_contract/collector_tree/start_in": "pin",
    "clock/landing_local_resets[]/xy_um": "pt",
    "clock/landing_reader_start/branches/*/stages[]/xy_um": "pt",
    "clock/landing_writer_start/branches/*/stages[]/xy_um": "pt",
    "clock/landing_reader_start/origin_rect_um": IGN("search window"),
    "clock/landing_writer_start/origin_rect_um": IGN("search window"),
    "clock/reset_tree_anchor/relays/*/xy": "pt",
    "clock/sink_sites_um[]": IGN("clock sink census of cells modelled by their own keys"),
    "count_straps[]/sites_um[]": "pt",
    "relay_rank_sites/*/line_um[]": "pt (line)",
    "relay_sites/*": "pt",
    "reset/consumer_sites_um[]": "pt", "reset/tap_um": "pt",
}
_COORD_NAME = re.compile(r"_um$|xy|site|rect|origin|outline|line|^root$|^outs$|^start_in$|^pin")


def _is_coord(key, v):
    if not isinstance(v, list) or not 2 <= len(v) <= 4:
        return False
    nums = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
    if len(nums) < 2 or any(not isinstance(x, (int, float, str)) or isinstance(x, bool) for x in v):
        return False
    return any(isinstance(x, float) for x in nums) or bool(_COORD_NAME.search(key))


def _match(path, pat):
    """path: tuple of segments (a plan key may itself contain '/'); pat: REGISTRY key"""
    b = pat.split("/")
    return len(path) == len(b) and all(q == "*" or p == q for p, q in zip(path, b))


def coord_paths(t):
    """{path segments: count} of every coordinate-bearing key of a type (a list level adds [] to its segment)"""
    out = Counter()

    def walk(v, path, key):
        if _is_coord(key, v):
            out[path] += 1
        elif isinstance(v, dict):
            for k, x in v.items():
                walk(x, path + (k,), k)
        elif isinstance(v, list):
            for x in v:
                walk(x, path[:-1] + (path[-1] + "[]",), key)
    for k, x in t.items():
        walk(x, (k,), k)
    return out


def check_keys(t, registry=None):
    """fail closed: every coordinate-bearing key of the type has a REGISTRY entry"""
    reg = REGISTRY if registry is None else registry
    miss = sorted("/".join(p) for p in coord_paths(t) if not any(_match(p, q) for q in reg))
    if miss:
        raise UnmodelledKey("col_occupancy: coordinate-bearing plan key(s) without an extractor (add the kind or IGN(reason) "
                            f"to REGISTRY): {miss[:12]}")


def _elems(lst):
    out = []
    for el in [x.strip() for x in lst.split(",")]:
        ps = re.fullmatch(r"([\w$]+)\s*\[(\d+):(\d+)\]", el)
        p1 = re.fullmatch(r"([\w$]+)\s*\[(\d+)\]", el)
        if ps:
            out += [(ps.group(1), x) for x in range(int(ps.group(2)), int(ps.group(3)) - 1, -1)]
        elif p1:
            out.append((p1.group(1), int(p1.group(2))))
        else:
            out.append((el, None))
    return out


def bound_bitmap(tn, rtl_dirs):
    """{core inst: (c_i {(bus, bit): pin index}, c_o {(bus, bit): pin index})} from the type's bound RTL <dir>/<tn>.sv
    (review su_l r3 A method: the core instance's .c_i({...}) / .c_o({...}) concatenations and the u_bout_<bus> .d
    lists); None when no directory has the file"""
    for d in rtl_dirs or ():
        f = Path(d) / f"{tn}.sv"
        if not f.exists():
            continue
        txt = f.read_text()
        bout = {}
        for m in re.finditer(r"u_bout_(\w+)\s*\(.*?\.d\(\{(.*?)\}\)", txt, re.S):
            el = _elems(m.group(2))
            for i, w in enumerate(el):
                bout[w] = (re.sub(r"_pad\d+$", "", m.group(1)), len(el) - 1 - i)
        res = {}
        for m in re.finditer(r"^\s*[\w$]+\s+(u_[\w$]+)\s*\((.*?)\);\s*$", txt, re.M | re.S):
            body = m.group(2)
            ci, co = re.search(r"\.c_i\(\{(.*?)\}\)", body, re.S), re.search(r"\.c_o\(\{(.*?)\}\)", body, re.S)
            if not (ci or co):
                continue
            cin, cout = {}, {}
            if ci:
                el = _elems(ci.group(1))
                for i, (nm, b) in enumerate(el):
                    mm = re.fullmatch(r"(.*?)(?:_p\d+)?_q", nm)
                    if mm and b is not None:
                        cin[(mm.group(1), b)] = len(el) - 1 - i
            if co:
                el = _elems(co.group(1))
                for i, w in enumerate(el):
                    if w in bout:
                        cout[bout[w]] = len(el) - 1 - i
            res[m.group(1)] = (cin, cout)
        return res or None
    return None


# ------------------------------------------------------------------ geometry record
class Geom:
    """planned geometry of one owner.  sites[class] = (n, 4) rects; V = (n, 3) x y0 y1; H = (n, 3) y x0 x1"""

    def __init__(self, owner, ftleg=False):
        self.owner = owner
        self.legk = "ftleg" if ftleg else "leg"
        self.sites = {}
        self.V = np.zeros((0, 3))
        self.H = np.zeros((0, 3))
        self.info = {}
        self.fan = None            # chain: the leaf -> core-pin fan as its own owner "<chain>#fan" (Ctx.chain_geom)

    def add(self, cls, rects):
        r = np.asarray(rects, float).reshape(-1, 4)
        if len(r):
            self.sites[cls] = np.concatenate([self.sites[cls], r]) if cls in self.sites else r

    def add_legs(self, V=None, H=None):
        if V is not None and len(V):
            V = np.asarray(V, float).reshape(-1, 3)
            V = V[V[:, 2] - V[:, 1] > 1e-6]
            self.V = np.concatenate([self.V, V])
        if H is not None and len(H):
            H = np.asarray(H, float).reshape(-1, 3)
            H = H[H[:, 2] - H[:, 1] > 1e-6]
            self.H = np.concatenate([self.H, H])

    def sig(self):
        h = hashlib.sha1()
        for k in sorted(self.sites):
            a = np.round(self.sites[k], 3)
            h.update(k.encode() + a[np.lexsort(a.T[::-1])].tobytes())
        for a in (self.V, self.H):
            a = np.round(a, 3)
            h.update(a[np.lexsort(a.T[::-1])].tobytes() if len(a) else b"-")
        return h.hexdigest()


def pt_rects(pts):
    p = np.asarray(pts, float).reshape(-1, 2)
    return np.column_stack([p[:, 0] - PT_HALF[0], p[:, 1] - PT_HALF[1], p[:, 0] + PT_HALF[0], p[:, 1] + PT_HALF[1]])


def cell_rects(origins, cell=CELL):
    p = np.asarray(origins, float).reshape(-1, 2)
    return np.column_stack([p[:, 0], p[:, 1], p[:, 0] + cell[0], p[:, 1] + cell[1]])


# ------------------------------------------------------------------ the raster
class Occ:
    def __init__(self, W, H):
        self.W, self.H = float(W), float(H)
        self.nx, self.ny = int(math.ceil(W / GX)) + 2, int(math.ceil(H / GY)) + 2
        self.site_owner = {c: np.zeros((self.nx, self.ny), np.int32) for c in RASTER}
        self._reg = {}
        self.names, self.ids = [None], {}
        self.geoms = {}
        self.bx, self.by = int(math.ceil(W / DB)) + 1, int(math.ceil(H / DB)) + 1
        self.vdem = np.zeros((self.bx, self.by))
        self.hdem = np.zeros((self.bx, self.by))
        self.dx, self.dy = int(math.ceil(W / DENS)) + 1, int(math.ceil(H / DENS)) + 1
        self.dens = np.zeros((self.dx, self.dy))
        self.soft = np.zeros((self.bx, self.by))        # fraction of the bin's tracks a landing ring uses
        self.lim_v = self.lim_h = self.lim_d = None      # base demand (a placement may reach max(capacity, base))
        self._ver = Counter()
        self._pref = {}
        self._legs = None

    # ---- owners
    def oid(self, name):
        if name not in self.ids:
            self.ids[name] = len(self.names)
            self.names.append(name)
        return self.ids[name]

    def site_kind(self, i, j):
        """classes present at raster cell (i, j)"""
        x, y = (i + 0.5) * GX, (j + 0.5) * GY
        return [c for c in SITE if (c in RASTER and self.site_owner[c][i, j]) or
                (c in REGION and len(self.regions(c)[0]) and bool(((self.regions(c)[0][:, 0] < x) & (x < self.regions(c)[0][:, 2]) &
                                                                    (self.regions(c)[0][:, 1] < y) & (y < self.regions(c)[0][:, 3])).any()))]

    def regions(self, cls):
        """(rects (n, 4), owner ids (n,)) of a REGION class"""
        key = self._ver[cls]
        r = self._reg.get(cls)
        if r is None or r[0] != key:
            R, O = [], []
            for name, g in self.geoms.items():
                a = g.sites.get(cls)
                if a is not None and len(a):
                    R.append(a)
                    O.append(np.full(len(a), self.ids[name]))
            r = (key, np.concatenate(R) if R else np.zeros((0, 4)), np.concatenate(O) if O else np.zeros(0, int))
            self._reg[cls] = r
        return r[1], r[2]

    def _reg_hits(self, cls, rects, per_rect, grow=0.0):
        """exact: Counter {owner id: n subject rects meeting it (per_rect) | overlap area um2}"""
        out = Counter()
        R, O = self.regions(cls)
        q = np.asarray(rects, float).reshape(-1, 4)
        if not len(R) or not len(q):
            return out
        for s0 in range(0, len(q), 20000):
            a = q[s0:s0 + 20000]
            w = np.minimum(a[:, None, 2] + grow, R[None, :, 2]) - np.maximum(a[:, None, 0] - grow, R[None, :, 0])
            h = np.minimum(a[:, None, 3], R[None, :, 3]) - np.maximum(a[:, None, 1], R[None, :, 1])
            m = (w > 1e-6) & (h > 1e-6)
            if not m.any():
                continue
            for o in np.unique(O[m.any(axis=0)]):
                c = O == o
                out[int(o)] += int(m[:, c].any(axis=1).sum()) if per_rect else float(np.where(m[:, c], w[:, c] * h[:, c], 0.0).sum())
        if not per_rect:
            for o in list(out):
                out[o] = round(out[o], 1)
        return out

    # ---- raster helpers
    @staticmethod
    def _ix(r):
        r = np.asarray(r, float).reshape(-1, 4)
        i0 = np.floor(r[:, 0] / GX + 1e-6).astype(int)
        i1 = np.ceil(r[:, 2] / GX - 1e-6).astype(int)
        j0 = np.floor(r[:, 1] / GY + 1e-6).astype(int)
        j1 = np.ceil(r[:, 3] / GY - 1e-6).astype(int)
        return i0, np.maximum(i1, i0 + 1), j0, np.maximum(j1, j0 + 1)

    def _cells(self, rects):
        """flat (rect index, i, j) of every raster cell the rects cover"""
        i0, i1, j0, j1 = self._ix(rects)
        i0, j0 = np.clip(i0, 0, self.nx - 1), np.clip(j0, 0, self.ny - 1)
        i1, j1 = np.clip(i1, 1, self.nx), np.clip(j1, 1, self.ny)
        R, I, J = [], [], []
        ni, nj = i1 - i0, j1 - j0
        small = (ni * nj) <= 64
        for a, b in sorted(set(zip(ni[small].tolist(), nj[small].tolist()))):
            idx = np.flatnonzero(small & (ni == a) & (nj == b))
            if a <= 0 or b <= 0:
                continue
            di, dj = np.meshgrid(np.arange(a), np.arange(b), indexing="ij")
            R.append(np.repeat(idx, a * b))
            I.append((i0[idx, None] + di.ravel()[None, :]).ravel())
            J.append((j0[idx, None] + dj.ravel()[None, :]).ravel())
        if not R:
            z = np.zeros(0, int)
            return z, z, z, np.flatnonzero(~small)
        return np.concatenate(R), np.concatenate(I), np.concatenate(J), np.flatnonzero(~small)

    def _paint(self, cls, rects, oid):
        if cls not in RASTER:
            self._ver[cls] += 1
            return
        ras = self.site_owner[cls]
        R, I, J, big = self._cells(rects)
        if len(I):
            cur = ras[I, J]
            m = cur == 0
            ras[I[m], J[m]] = oid
        i0, i1, j0, j1 = self._ix(rects)
        for k in big:
            v = ras[max(i0[k], 0):i1[k], max(j0[k], 0):j1[k]]
            v[v == 0] = oid
        self._ver[cls] += 1

    def _hits(self, cls, rects, per_rect=False, cells=None):
        """Counter {other owner id: n} of raster cells (per_rect: of rects) of class cls under the rects"""
        if cls in REGION:
            return self._reg_hits(cls, rects, per_rect)
        ras = self.site_owner[cls]
        out = Counter()
        if not len(rects):
            return out
        R, I, J, big = cells if cells is not None else self._cells(rects)
        if len(I):
            o = ras[I, J]
            m = o != 0
            if m.any():
                if per_rect:
                    rr, first = np.unique(R[m], return_index=True)
                    o2 = o[m][first]
                else:
                    o2 = o[m]
                for k, n in zip(*np.unique(o2, return_counts=True)):
                    out[int(k)] += int(n)
        i0, i1, j0, j1 = self._ix(rects)
        for k in big:
            v = ras[max(i0[k], 0):i1[k], max(j0[k], 0):j1[k]]
            nz = v[v != 0]
            if len(nz):
                ks, ns = np.unique(nz, return_counts=True)
                if per_rect:
                    out[int(ks[np.argmax(ns)])] += 1
                else:
                    for a, n in zip(ks, ns):
                        out[int(a)] += int(n)
        return out

    def site_mask(self, rect, classes):
        """bool raster window (True = a cell of one of the classes) of rect -> (mask, i0, j0)"""
        i0, i1, j0, j1 = (int(v[0]) for v in self._ix([rect]))
        i0, j0 = max(i0, 0), max(j0, 0)
        m = np.zeros((max(0, min(i1, self.nx) - i0), max(0, min(j1, self.ny) - j0)), bool)
        for c in classes:
            if c in RASTER:
                m |= self.site_owner[c][i0:i0 + m.shape[0], j0:j0 + m.shape[1]] != 0
            else:
                for r in self.regions(c)[0]:
                    a, b_, c_, d = (int(v[0]) for v in self._ix([r]))
                    m[max(a - i0, 0):max(b_ - i0, 0), max(c_ - j0, 0):max(d - j0, 0)] = True
        return m, i0, j0

    def row_profile(self, x0, x1, classes, legs=True):
        """bool per raster row: something of the classes (or a bit leg) lies in the column x0..x1 at that row"""
        d = np.zeros(self.ny + 1, np.int32)
        i0, i1 = max(int(math.floor(x0 / GX + 1e-6)), 0), min(int(math.ceil(x1 / GX - 1e-6)), self.nx)
        blk = np.zeros(self.ny, bool)

        def mark(y0, y1):
            j0 = np.clip(np.floor(np.asarray(y0) / GY + 1e-6).astype(int), 0, self.ny)
            j1 = np.clip(np.ceil(np.asarray(y1) / GY - 1e-6).astype(int), 0, self.ny)
            j1 = np.maximum(j1, np.minimum(j0 + 1, self.ny))
            np.add.at(d, j0, 1)
            np.add.at(d, j1, -1)
        for c in classes:
            if c in RASTER:
                blk |= (self.site_owner[c][i0:i1, :] != 0).any(axis=0)
            else:
                R = self.regions(c)[0]
                R = R[(R[:, 0] < x1 - 1e-6) & (R[:, 2] > x0 + 1e-6)]
                if len(R):
                    mark(R[:, 1], R[:, 3])
        if legs:
            V, H = self._leg_arrays()
            v = V[(V[:, 0] > x0) & (V[:, 0] < x1)]
            if len(v):
                mark(v[:, 1], v[:, 2])
            h = H[(H[:, 1] < x1) & (H[:, 2] > x0)]
            if len(h):
                mark(h[:, 0], h[:, 0])
        return blk | (np.cumsum(d)[:-1] > 0)

    def _prefix(self, cls):
        key = (cls, self._ver[cls])
        p = self._pref.get(cls)
        if p is None or p[0] != key:
            m = self.site_owner[cls] != 0
            pv = np.zeros((self.nx, self.ny + 1), np.int32)
            np.cumsum(m, axis=1, out=pv[:, 1:])
            ph = np.zeros((self.nx + 1, self.ny), np.int32)
            np.cumsum(m, axis=0, out=ph[1:, :])
            I, J = np.nonzero(m)                     # sorted by i then j
            cs = np.searchsorted(I, np.arange(self.nx + 1))
            J2, I2 = np.nonzero(m.T)                 # sorted by j then i
            rs = np.searchsorted(J2, np.arange(self.ny + 1))
            p = (key, pv, ph, J, cs, I2, rs)
            self._pref[cls] = p
        return p

    def leg_hits(self, cls, V, H):
        """Counter {owner id: n legs} of the legs crossing a cell of class cls"""
        out = Counter()
        if not (len(V) or len(H)) or not self._ver[cls]:
            return out
        _, pv, ph, J, cs, I2, rs = self._prefix(cls)
        ras = self.site_owner[cls]
        if len(V):
            i = np.clip(np.floor(V[:, 0] / GX + 1e-9).astype(int), 0, self.nx - 1)
            j0 = np.clip(np.floor(V[:, 1] / GY + 1e-6).astype(int), 0, self.ny)
            j1 = np.clip(np.ceil(V[:, 2] / GY - 1e-6).astype(int), 0, self.ny)
            j1 = np.maximum(j1, j0)
            hit = pv[i, j1] - pv[i, j0] > 0
            if hit.any():
                ih = i[hit]
                own = ras[ih, J[cs[ih] + pv[ih, j0[hit]]]]
                for k, n in zip(*np.unique(own, return_counts=True)):
                    out[int(k)] += int(n)
        if len(H):
            j = np.clip(np.floor(H[:, 0] / GY + 1e-9).astype(int), 0, self.ny - 1)
            i0 = np.clip(np.floor(H[:, 1] / GX + 1e-6).astype(int), 0, self.nx)
            i1 = np.clip(np.ceil(H[:, 2] / GX - 1e-6).astype(int), 0, self.nx)
            i1 = np.maximum(i1, i0)
            hit = ph[i1, j] - ph[i0, j] > 0
            if hit.any():
                jh = j[hit]
                own = ras[I2[rs[jh] + ph[i0[hit], jh]], jh]
                for k, n in zip(*np.unique(own, return_counts=True)):
                    out[int(k)] += int(n)
        return out

    # ---- legs
    def _leg_arrays(self):
        if self._legs is None:
            V, H = [], []
            for name, g in self.geoms.items():
                o, f = self.ids[name], 1.0 if g.legk == "ftleg" else 0.0
                if len(g.V):
                    V.append(np.column_stack([g.V, np.full(len(g.V), o), np.full(len(g.V), f)]))
                if len(g.H):
                    H.append(np.column_stack([g.H, np.full(len(g.H), o), np.full(len(g.H), f)]))
            self._legs = (np.concatenate(V) if V else np.zeros((0, 5)), np.concatenate(H) if H else np.zeros((0, 5)))
        return self._legs

    def legs_in_rect(self, rect, skip=()):
        """Counter {owner name: n} of bit legs (chains and ft) that cross rect, owners in skip left out"""
        V, H = self._leg_arrays()
        x0, y0, x1, y1 = rect
        out = Counter()
        for a, m in ((V, (V[:, 0] > x0) & (V[:, 0] < x1) & (V[:, 1] < y1) & (V[:, 2] > y0)),
                     (H, (H[:, 0] > y0) & (H[:, 0] < y1) & (H[:, 1] < x1) & (H[:, 2] > x0))):
            if m.any():
                for k, n in zip(*np.unique(a[m, 3].astype(int), return_counts=True)):
                    if self.names[k] not in skip:
                        out[self.names[k]] += int(n)
        return out

    def _cells_vs_legs(self, rects):
        """Counter {(leg kind, owner id): n cells} of the (cell) rects a foreign bit leg crosses"""
        out = Counter()
        V, H = self._leg_arrays()
        r = np.asarray(rects, float)
        if not len(r) or not (len(V) or len(H)):
            return out
        bb = (r[:, 0].min(), r[:, 1].min(), r[:, 2].max(), r[:, 3].max())
        v = V[(V[:, 0] > bb[0]) & (V[:, 0] < bb[2]) & (V[:, 1] < bb[3]) & (V[:, 2] > bb[1])]
        h = H[(H[:, 0] > bb[1]) & (H[:, 0] < bb[3]) & (H[:, 1] < bb[2]) & (H[:, 2] > bb[0])]
        hitc = {}
        for legs, f in ((v, lambda q, c: (q[:, None, 0] > c[None, :, 0]) & (q[:, None, 0] < c[None, :, 2]) & (q[:, None, 1] < c[None, :, 3]) & (q[:, None, 2] > c[None, :, 1])),
                        (h, lambda q, c: (q[:, None, 0] > c[None, :, 1]) & (q[:, None, 0] < c[None, :, 3]) & (q[:, None, 1] < c[None, :, 2]) & (q[:, None, 2] > c[None, :, 0]))):
            for s in range(0, len(legs), 4000):
                q = legs[s:s + 4000]
                m = f(q, r)
                li, ci = np.nonzero(m)
                for key in set(zip(q[li, 4].astype(int).tolist(), q[li, 3].astype(int).tolist())):
                    sel = (q[li, 4].astype(int) == key[0]) & (q[li, 3].astype(int) == key[1])
                    hitc.setdefault(key, set()).update(ci[sel].tolist())
        for (f, o), cs_ in hitc.items():
            out[("ftleg" if f else "leg", o)] = len(cs_)
        return out

    # ---- demand
    def _dem(self, V, H):
        """(vdem, hdem) tracks used per DB bin by the legs (length in the bin / DB)"""
        out = []
        for a, n0, n1 in ((V, self.bx, self.by), (H, self.by, self.bx)):
            g = np.zeros((n0, n1 + 1))
            if len(a):
                c = np.clip((a[:, 0] / DB).astype(int), 0, n0 - 1)
                for col, sgn in ((2, 1.0), (1, -1.0)):
                    p = np.clip(a[:, col] / DB, 0, n1 - 1e-9)
                    k = p.astype(int)
                    np.add.at(g, (c, k), sgn * (p - k))
                    s = np.zeros((n0, n1 + 1))
                    np.add.at(s, (c, k), sgn)
                    g[:, :-1] += (np.cumsum(s[:, ::-1], axis=1)[:, ::-1])[:, 1:]
            out.append(g[:, :n1])
        return out[0], out[1].T

    def _dens(self, g):
        d = np.zeros((self.dx, self.dy))
        for c in ("sta", "ft", "pt"):
            r = g.sites.get(c)
            if r is not None and len(r):
                np.add.at(d, (np.clip(((r[:, 0] + r[:, 2]) / 2 / DENS).astype(int), 0, self.dx - 1),
                              np.clip(((r[:, 1] + r[:, 3]) / 2 / DENS).astype(int), 0, self.dy - 1)), 1.0)
        return d

    def caps(self):
        """(V capacity, H capacity, site capacity) rasters: tracks per bin less the landing-ring share; free sites"""
        if getattr(self, "_caps", None) is None:
            core = self.site_mask((0.0, 0.0, self.W, self.H), ("core",))[0]
            fi, fj = int(round(DENS / GX)), int(round(DENS / GY))
            free = np.zeros((self.dx, self.dy))
            for a in range(self.dx):
                for b in range(self.dy):
                    blk = core[a * fi:(a + 1) * fi, b * fj:(b + 1) * fj]
                    free[a, b] = blk.size - blk.sum()
            self._caps = (CAPV * DB * (1.0 - self.soft), CAPH * DB * (1.0 - self.soft),
                          DENS_FILL * free * GX * GY / (CELL[0] * CELL[1]))
        return self._caps

    # ---- pin / free / try
    def pin(self, g):
        """commit a geometry (no check)"""
        assert g.owner not in self.geoms, g.owner
        o = self.oid(g.owner)
        for cls, r in g.sites.items():
            self._paint(cls, r, o)
        if len(g.V) or len(g.H):
            dv, dh = self._dem(g.V, g.H)
            self.vdem += dv
            self.hdem += dh
            self._legs = None
        self.dens += self._dens(g)
        self.geoms[g.owner] = g
        if "core" in g.sites or "soft" in g.sites:
            self._caps = None

    def free_site(self, owner):
        """remove an owner's geometry; -> its Geom (None when absent)"""
        g = self.geoms.pop(owner, None)
        if g is None:
            return None
        o = self.ids[owner]
        for cls, r in g.sites.items():
            self._ver[cls] += 1
            if cls not in RASTER:
                continue
            ras = self.site_owner[cls]
            i0, i1, j0, j1 = self._ix(r)
            a, b, c, d = max(int(i0.min()), 0), int(i1.max()), max(int(j0.min()), 0), int(j1.max())
            v = ras[a:b, c:d]
            v[v == o] = 0
            self._ver[cls] += 1
            win = (a * GX, c * GY, b * GX, d * GY)
            for g2 in self.geoms.values():           # owners that shared cells with it get them back
                r2 = g2.sites.get(cls)
                if r2 is not None:
                    m = (r2[:, 0] < win[2]) & (r2[:, 2] > win[0]) & (r2[:, 1] < win[3]) & (r2[:, 3] > win[1])
                    if m.any():
                        self._paint(cls, r2[m], self.ids[g2.owner])
        if len(g.V) or len(g.H):
            dv, dh = self._dem(g.V, g.H)
            self.vdem -= dv
            self.hdem -= dh
            self._legs = None
        self.dens -= self._dens(g)
        if "core" in g.sites or "soft" in g.sites:
            self._caps = None
        return g

    def reserve_row(self, owner, y, thick, x0, x1):
        """reserve an H band (a leaf row with its thickness) for an owner not placed yet"""
        g = Geom(owner)
        g.add("row", [[x0, y - thick / 2, x1, y + thick / 2]])
        self.pin(g)
        return g

    def try_geom(self, g, canon_only=False, capacity=True, first=False):
        """violations of a geometry NOT in the raster against everything in it:
        Counter {(rule 'a x b', FORBID | CAPACITY, other owner name): n}.  first: return at the first violating rule"""
        out = Counter()
        nm = self.names

        def put(a, b, hits):
            if (a, b) in CANON or not canon_only or (a, b) in INFO:
                kind = rule(a, b)
                if kind == FORBID or (canon_only and (a, b) in INFO):
                    for k, n in hits.items():
                        if nm[k] != g.owner and not nm[k].startswith("resv:" + g.owner):
                            out[(f"{a} x {b}", kind, nm[k])] += n
        lk = g.legk
        for cls in ("corein", "ft", "pt"):
            if rule(lk, cls) == FORBID:
                put(lk, cls, self.leg_hits(cls, g.V, g.H))
                if first and out:
                    return out
        for sub in ("sta", "ft", "vband", "row", "pt"):
            r = g.sites.get(sub)
            if r is None or not len(r):
                continue
            cells = self._cells(r)
            for cls in SITE:
                if ((rule(sub, cls) == FORBID and ((sub, cls) in CANON or not canon_only)) or (canon_only and (sub, cls) in INFO)) and self._ver[cls]:
                    if cls in REGION:
                        put(sub, cls, self._reg_hits(cls, r, sub in ("sta", "ft", "pt"), BAND_GAP / 2 if (sub, cls) == ("vband", "vband") else 0.0))
                    else:
                        put(sub, cls, self._hits(cls, r, per_rect=sub in ("sta", "ft", "pt"), cells=cells))
                    if first and out:
                        return out
            if not canon_only and sub in ("ft", "pt"):
                for (k_, o), n in self._cells_vs_legs(r).items():
                    if rule(sub, k_) == FORBID:
                        put(sub, k_, {o: n})
        if capacity:
            for k, v in self.over(g).items():
                out[(k, CAPACITY, "*")] = v
        return out

    def over(self, g=None):
        """capacity overflow (bins) with geometry g added (g None: of the raster as it stands): a bin is over when its
        demand exceeds max(capacity, base demand)"""
        cv, ch, cd = self.caps()
        out = {}
        dv, dh = self._dem(g.V, g.H) if g is not None else (0.0, 0.0)
        dd = self._dens(g) if g is not None else 0.0
        for name, cur, add, cap, lim in (("vdem", self.vdem, dv, cv, self.lim_v), ("hdem", self.hdem, dh, ch, self.lim_h),
                                         ("density", self.dens, dd, cd, self.lim_d)):
            tot = cur + add
            cap2 = np.maximum(cap, lim + 1e-6) if lim is not None else cap
            if g is not None:
                # SELF-BUNCH: the kit seats one rank of every bit of a chain on its one leaf-row line and brings every
                # bit to the one leaf point before the fan to the core pins (bit_path), so a wide chain is a bunch by
                # itself wherever its leaf is; a bin that holds its cells / legs may be as full as the chain's own
                # fullest bin of the base (its own cells / its own row + fan legs alone), never fuller
                pk = getattr(self, "self_pk", {}).get(g.owner[:-len(FAN)] if g.owner.endswith(FAN) else g.owner)
                if pk is not None and name in SELF_KEYS:
                    cap2 = np.maximum(cap2, pk[name] + SELF_TOL)
            m = tot > cap2 * 1.0 + 0.5
            if g is not None:
                m &= np.asarray(add) > 1e-9
            if m.any():
                out[name] = int(m.sum())
        return out

    def rect_clear(self, rect, classes, legs=True, skip=()):
        """True when no cell of the classes and (legs) no bit leg lies in rect"""
        for c in classes:
            if c in REGION:
                if self._reg_hits(c, [rect], True):
                    return False
            elif self.site_mask(rect, (c,))[0].any():
                return False
        return not legs or not self.legs_in_rect(rect, skip)


# ------------------------------------------------------------------ plan -> geometry
def _free_span(cores, axis, c, a, b, lo, hi):
    """(lo, hi) free interval around coordinate c (axis 0: x of a V line spanning y a..b; 1: y of an H line spanning
    x a..b) between the cores the line passes beside; unchanged when the line itself runs inside a core"""
    for k in cores:
        s0, s1, t0, t1 = (k[0], k[2], k[1], k[3]) if axis == 0 else (k[1], k[3], k[0], k[2])
        if t0 < b and a < t1:
            if s0 < c < s1:
                continue
            if s1 <= c:
                lo = max(lo, s1)
            elif s0 >= c:
                hi = min(hi, s0)
    return lo, hi


class Ctx:
    """geometry builders of one type.  SL = the street_lanes module (chain_starts / type pins / kit helpers)"""

    def __init__(self, SL, P, tn, t=None, pins_dirs=(), rtl_dirs=()):
        self.SL, self.P, self.tn = SL, P, tn
        self.t = t if t is not None else P.types[tn]
        self.W, self.H = self.t["outline_um"]
        self.pins = SL._pins(P, tn)
        self.at = SL.pins_by_bus(P, tn)
        self.buses = {b["name"]: b for b in self.t.get("buses", [])}
        self.pins_dirs = [Path(p) for p in pins_dirs]
        if rtl_dirs:
            SL.register_bound_widths(tn, self.t, rtl_dirs)
        self.bitmap = bound_bitmap(tn, rtl_dirs)     # {inst: (c_i {(bus, bit): index}, c_o {...})} or None
        self._cp = {}
        self._st = {}
        self.refresh()

    def refresh(self):
        self.cores = self.SL.core_rects(self.t)
        self._st.clear()
        self._cp.clear()
        self._pw = {}

    # ---- names (D1: unique by index)
    def chain_name(self, i):
        e = self.t["internal_stations"][i]
        c = e.get("core")
        return f"is{i}:{str(e.get('conn', ''))[4:]}>{'+'.join([c] if isinstance(c, str) else c) if c else 'leaf'}"

    def ft_name(self, j):
        return "ft:" + self.t["ft_slots"][j]["name"]

    # ---- core pins
    def core_pins(self, inst):
        """{port: [(index, x, y)] sorted} absolute pins of a hard core, None when the core references none or the context has no pins dirs"""
        if inst not in self._cp:
            hc = next((h for h in self.t.get("hard_cores", []) if h["inst"] == inst), None)
            res = None
            if hc is not None and hc.get("pins_file"):
                for d in self.pins_dirs:
                    f = Path(hc["pins_file"]) if Path(hc["pins_file"]).is_absolute() else d / hc["pins_file"]
                    if f.exists():
                        ox, oy = hc["origin_um"]
                        res = {}
                        for p in json.loads(f.read_text())["pins"]:
                            m = re.fullmatch(r"(\w+?)(?:\[(\d+)\])?", p["name"])
                            res.setdefault(m.group(1), []).append((int(m.group(2) or 0), ox + float(p["x"]), oy + float(p["y"])))
                        for v in res.values():
                            v.sort()
                        break
                # with a search path given, a referenced file that is not on it is an error; a caller that gives none asks for no pins
                if res is None and self.pins_dirs:
                    raise FileNotFoundError("col_occupancy: hard core %s: pins_file %r not found under %s" % (
                        inst, hc["pins_file"], [str(d) for d in self.pins_dirs]))
            self._cp[inst] = res
        return self._cp[inst]

    def pin_exact(self, e, ks):
        """(pins (m, 2), bit index into ks (m,), face letters) of the bits the bound RTL maps to a core pin; None when
        there is no bound RTL for the type or it maps none of the chain's bits"""
        if not self.bitmap:
            return None
        cl = [e["core"]] if isinstance(e.get("core"), str) else list(e.get("core") or [])
        bus = str(e.get("conn", ""))[4:]
        b = self.buses.get(bus) or {}
        port, sel = ("c_i", 0) if b.get("dir") == "in" else ("c_o", 1)
        want = {int(x) for x in e.get("core_bits") or []}
        P, K = [], []
        for inst in cl:
            cp, mp = self.core_pins(inst), self.bitmap.get(inst)
            if cp is None or mp is None or port not in cp:
                return None
            byi = {i: (x, y) for i, x, y in cp[port]}
            for n_, k in enumerate(ks.tolist()):
                idx = mp[sel].get((bus, k))
                if k in want and idx is not None and idx in byi:
                    P.append(byi[idx])
                    K.append(n_)
        if not P:
            return None
        P = np.array(P, float)
        F = np.empty(len(P), "U1")
        for inst in cl:
            hc = next(h for h in self.t["hard_cores"] if h["inst"] == inst)
            (x0, y0), (w, h) = hc["origin_um"], hc["outline_um"]
            d = np.stack([P[:, 0] - x0, x0 + w - P[:, 0], P[:, 1] - y0, y0 + h - P[:, 1]], axis=1)
            on = np.abs(d).min(axis=1) < 1.0
            F[on] = np.array(list("WESN"))[np.argmin(np.abs(d[on]), axis=1)]
        return P, np.array(K, int), F

    def pin_window(self, e, leaf=None):
        """[(n, 2) pins, face] per core of a core chain (model note in the module doc); None when unresolved"""
        cl = [e["core"]] if isinstance(e.get("core"), str) else list(e.get("core") or [])
        lx, ly = leaf if leaf is not None else e["leaf_um"]
        port = None
        for k in ("launch", "capture"):
            v = str(e.get(k, ""))
            if "." in v and v.split(".")[0].split("+")[0] in cl:
                port = v.split(".", 1)[1]
        if not cl or port is None:
            return None
        out = []
        nb = len(e.get("core_bits") or []) or int(e.get("bits", 1))
        for inst in cl:
            cp = self.core_pins(inst)
            if cp is None or port not in cp:
                return None
            hc = next(h for h in self.t["hard_cores"] if h["inst"] == inst)
            (x0, y0), (w, h) = hc["origin_um"], hc["outline_um"]
            a = np.array([(x, y) for _, x, y in cp[port]], float)
            d = np.stack([a[:, 0] - x0, x0 + w - a[:, 0], a[:, 1] - y0, y0 + h - a[:, 1]], axis=1)
            face = np.array(list("WESN"))[np.argmin(d, axis=1)]
            runs, s = [], 0
            for k in range(1, len(a) + 1):
                if k == len(a) or face[k] != face[s]:
                    runs.append((s, k))
                    s = k
            best = None
            for s, k in runs:
                seg = a[s:k]
                dist = max(seg[:, 0].min() - lx, lx - seg[:, 0].max(), 0) + max(seg[:, 1].min() - ly, ly - seg[:, 1].max(), 0)
                if best is None or dist < best[0]:
                    best = (dist, s, k)
            _, s, k = best
            seg, f = a[s:k], face[s]
            n = min(nb, len(seg))
            along = seg[:, 1] if f in "EW" else seg[:, 0]
            want = ly if f in "EW" else lx
            cen = np.convolve(along, np.ones(n) / n, mode="valid")
            w0 = int(np.argmin(np.abs(cen - want)))
            out.append((seg[w0:w0 + n], str(f)))
        return out

    # ---- chains
    def starts(self, i, e):
        key = (i, id(e.get("start_um")), len(e.get("start_um") or []), tuple(e["start_um"][0]) if e.get("start_um") else None)
        if key not in self._st:
            b = self.buses.get(str(e.get("conn", ""))[4:])
            try:
                st, nb = self.SL.chain_starts(self.P, self.tn, self.t, e, b, self.pins)
                ks = np.array(sorted(st))
                self._st[key] = (ks, np.array([st[k] for k in ks], float), nb, st)
            except SystemExit as ex:
                self._st[key] = str(ex)[:120]
        return self._st[key]

    def _spread(self, n, axis, c, a, b, cap):
        """coordinates of n legs planned on one line c (axis 0: V line at x = c, y a..b), spread to their thickness"""
        th = n / (FILL * cap)
        lo, hi = _free_span(self.cores, axis, c, a, b, 0.0, self.W if axis == 0 else self.H)
        if hi - lo <= th:
            s0, s1 = lo, hi
        else:
            s0 = min(max(c - th / 2, lo), hi - th)
            s1 = s0 + th
        return s0 + (s1 - s0) * (np.arange(n) + 0.5) / n, (s0, s1)

    def _add_group(self, g, pa, pb, role, channel=False):
        """one leg per bit pa -> pb (all V or all H or mixed); stacked groups are spread; exclusive bands recorded"""
        dx, dy = np.abs(pa[:, 0] - pb[:, 0]), np.abs(pa[:, 1] - pb[:, 1])
        for axis, m in ((0, (dx < 1e-6) & (dy > 1e-6)), (1, (dy < 1e-6) & (dx > 1e-6))):
            n = int(m.sum())
            if not n:
                continue
            c = pa[m, axis]
            a, b = np.minimum(pa[m, 1 - axis], pb[m, 1 - axis]), np.maximum(pa[m, 1 - axis], pb[m, 1 - axis])
            cap = CAPV if axis == 0 else CAPH
            ext = float(b.max() - a.min())
            stacked = n > 1 and float(np.ptp(c)) < 1e-6
            bands = []                                   # (lo, hi, along lo, along hi, legs)
            if stacked:
                c, band = self._spread(n, axis, float(c[0]), float(a.min()), float(b.max()), cap)
                bands.append((band[0], band[1], float(a.min()), float(b.max()), n))
            elif n > 1:
                # one band per run of legs (a channel chain: its slice of the bus band; the epoch leg at the top of the
                # band is a leg of its own, not a band over the empty columns between)
                o = np.argsort(c, kind="stable")
                for grp in np.split(o, np.where(np.diff(c[o]) > BAND_SPLIT)[0] + 1):
                    wid = float(np.ptp(c[grp]))
                    if len(grp) > 1 and (channel or len(grp) / max(wid, 1e-6) >= EXCL_UTIL * cap):
                        bands.append((float(c[grp].min()), float(c[grp].max()), float(a[grp].min()), float(b[grp].max()), len(grp)))
            legs = np.column_stack([c, a, b])
            if axis == 0:
                g.add_legs(V=legs)
            else:
                g.add_legs(H=legs)
            for b0, b1, e0, e1, m in bands:
                if e1 - e0 > BAND_MIN and (m >= 8 or channel):
                    pad = 0.0 if b1 - b0 > 0.3 else 0.27
                    r = [b0 - pad, e0, b1 + pad, e1]
                    g.add("vband" if axis == 0 else "row", [r] if axis == 0 else [[r[1], r[0], r[3], r[2]]])
                    g.info.setdefault("bands", []).append((role, "V" if axis == 0 else "H", [round(v, 2) for v in r]))

    def chain_geom(self, i, e=None, fan=True):
        """Geom of chain i (e: a trial copy of its entry).  info: modelled / why, hop (worst L / (n + 1)), lp (worst
        leaf -> pin um, None = unresolved), hop_total"""
        e = e if e is not None else self.t["internal_stations"][i]
        g = Geom(self.chain_name(i))
        b = self.buses.get(str(e.get("conn", ""))[4:])
        regs = e.get("regs_um") or []
        why = None
        if b is None:
            why = "no bus"
        elif e.get("bit_route") != "per_bit":
            why = "not per_bit"
        elif not e.get("leaf_um"):
            why = "no leaf"
        elif b.get("face") not in ("N", "S", "E", "W"):
            why = "face " + str(b.get("face"))
        st = None if why else self.starts(i, e)
        if isinstance(st, str):
            why = "chain_starts: " + st
        if why:
            if regs:
                g.add("sta", pt_rects(regs))
            g.info.update(modelled=False, why=why, hop=None, lp=None, hop_total=None)
            return g
        ks, xy, nb, _ = st
        n = len(ks)
        lx, ly = map(float, e["leaf_um"])
        face = b["face"]
        leaf = np.tile([lx, ly], (n, 1))
        if e.get("leg_order") == "channel":
            lo, hi = IC.entry_channel(e)
            col = lo + (hi - lo) * (ks + 0.5) / max(1, nb)
            if face in "EW":
                P = [xy, np.column_stack([col, xy[:, 1]]), np.column_stack([col, leaf[:, 1]]), leaf]
            else:
                P = [xy, np.column_stack([xy[:, 0], col]), np.column_stack([leaf[:, 0], col]), leaf]
        else:
            along = e.get("leg_order", "normal_first") == "along_first"
            c = np.column_stack([leaf[:, 0], xy[:, 1]]) if (face in "EW") != along else np.column_stack([xy[:, 0], leaf[:, 1]])
            P = [xy, c, leaf]
        seg = [np.abs(q - p).sum(axis=1) for p, q in zip(P, P[1:])]
        L = np.sum(seg, axis=0)
        nreg = len(regs)
        chan = e.get("leg_order") == "channel"
        for s, (p, q) in enumerate(zip(P, P[1:])):
            self._add_group(g, p, q, "pin" if s == 0 else ("tail" if s == len(P) - 2 else "mid"), channel=chan and s == 1)
        if e.get("bit_sites_um") or e.get("face_bit_sites_um"):
            c2 = e.get("bit_site_cell_um") or CELL
            org = [p for stn in (e.get("bit_sites_um") or []) for p in stn] + list(e.get("face_bit_sites_um") or [])
            g.add("sta", cell_rects(org, c2))
        elif nreg:
            din = b.get("dir") == "in"
            pts = []
            for k in range(1, nreg + 1):
                tgt = L * (k / (nreg + 1) if din else 1 - k / (nreg + 1))
                pos = np.array(P[-1], float)
                acc = np.zeros(n)
                done = np.zeros(n, bool)
                for (p, q), sl in zip(zip(P, P[1:]), seg):
                    m = ~done & (tgt <= acc + sl + 1e-9)
                    f = np.where(sl > 1e-9, (tgt - acc) / np.maximum(sl, 1e-9), 0.0)
                    pos[m] = p[m] + (q[m] - p[m]) * f[m, None]
                    done |= m
                    acc += sl
                pts.append(pos)
            g.add("sta", cell_rects(np.concatenate(pts) - np.array([CELL[0] / 2, CELL[1] / 2])))
        hopb = L / (nreg + 1)
        hop = float(hopb.max())
        lp, tot, src = 0.0, hop, None
        if e.get("core"):
            ck = (i, round(lx, 3), round(ly, 3))
            if fan and ck not in self._pw:
                self._pw[ck] = (self.pin_exact(e, ks), self.pin_window(e))
            ex, pw = self._pw[ck] if fan else (None, None)
            if pw is None:
                lp = tot = None
            else:
                wl = max(float((np.abs(pp[:, 0] - lx) + np.abs(pp[:, 1] - ly)).max()) for pp, f in pw)
                if ex is not None:                  # bit-exact legs; bits the RTL does not map are charged the window worst
                    d = np.abs(ex[0][:, 0] - lx) + np.abs(ex[0][:, 1] - ly)
                    per = np.full(n, wl if len(set(ex[1].tolist())) < len(e.get("core_bits") or []) else 0.0)
                    np.maximum.at(per, ex[1], d)
                    per[np.unique(ex[1])] = 0.0
                    np.maximum.at(per, ex[1], d)
                    lp, tot, src = float(per.max()), float((hopb + per).max()), f"bound RTL ({len(set(ex[1].tolist()))} bits exact)"
                    pw = [(ex[0][ex[2] == f], f) for f in sorted(set(ex[2].tolist())) if f]
                else:
                    lp, tot, src = wl, hop + wl, "pin window (upper bound)"
                # the fan is its own owner: it depends on the leaf and the core pins only, so a chain whose channel moves
                # while its leaf stays keeps the SAME fan (unmoved owner: its base violations are kept rows, not rejects)
                gf = Geom(g.owner + FAN)
                for pp, f in pw:
                    m = len(pp)
                    lf = np.tile([lx, ly], (m, 1))
                    knee = np.column_stack([lf[:, 0], pp[:, 1]]) if f in "EW" else np.column_stack([pp[:, 0], lf[:, 1]])
                    self._add_group(gf, lf, knee, "fan")
                    self._add_group(gf, knee, pp, "fan-pin")
                if len(gf.V) or len(gf.H):
                    g.fan = gf
        g.info.update(modelled=True, why=None, hop=hop, lp=lp, hop_total=tot, lp_source=src, bits=n, face=face)
        return g

    # ---- ft
    def ft_geom(self, j, s=None):
        s = s if s is not None else self.t["ft_slots"][j]
        g = Geom(self.ft_name(j), ftleg=True)
        bs = s.get("bit_sites_um") or []
        cw, ch = s.get("bit_site_cell_um") or CELL
        if not bs:
            if len(s.get("regs_um") or []) > 2:
                g.add("ft", pt_rects(s["regs_um"][1:-1]))
            g.info.update(hop=None)
            return g
        for stn in bs:
            g.add("ft", cell_rects(stn, (cw, ch)))
        a, b = self.at.get(s["name"] + "_i", {}), self.at.get(s["name"] + "_o", {})
        bits = [k for k in sorted(a) if k in b and all(k < len(stn) for stn in bs)]
        hop = None
        if bits:
            chain = [np.array([a[k][:2] for k in bits], float)] + \
                    [np.asarray(stn, float)[bits] + np.array([cw / 2, ch / 2]) for stn in bs] + [np.array([b[k][:2] for k in bits], float)]
            hop = 0.0
            for p, q in zip(chain, chain[1:]):
                hop = max(hop, float(np.abs(q - p).sum(axis=1).max()))
                hf = np.abs(q[:, 0] - p[:, 0]) >= np.abs(q[:, 1] - p[:, 1])
                knee = np.where(hf[:, None], np.column_stack([q[:, 0], p[:, 1]]), np.column_stack([p[:, 0], q[:, 1]]))
                for pa, pb in ((p, knee), (knee, q)):
                    dx, dy = np.abs(pa[:, 0] - pb[:, 0]), np.abs(pa[:, 1] - pb[:, 1])
                    mv, mh = (dx < 1e-6) & (dy > 1e-6), (dy < 1e-6) & (dx > 1e-6)
                    g.add_legs(V=np.column_stack([pa[mv, 0], np.minimum(pa[mv, 1], pb[mv, 1]), np.maximum(pa[mv, 1], pb[mv, 1])]),
                               H=np.column_stack([pa[mh, 1], np.minimum(pa[mh, 0], pb[mh, 0]), np.maximum(pa[mh, 0], pb[mh, 0])]))
                    if mv.sum() >= 8:                 # exclusive bundle column(s): one per x cluster of its V legs
                        v = np.column_stack([pa[mv, 0], np.minimum(pa[mv, 1], pb[mv, 1]), np.maximum(pa[mv, 1], pb[mv, 1])])
                        v = v[np.argsort(v[:, 0])]
                        for grp in np.split(v, np.where(np.diff(v[:, 0]) > 10.0)[0] + 1):
                            if len(grp) >= 8 and grp[:, 2].max() - grp[:, 1].min() > BAND_MIN:
                                # the band is the stretch every leg of the cluster runs (station blocks at its ends stay out)
                                y0, y1 = float(np.median(grp[:, 1])), float(np.median(grp[:, 2]))
                                if y1 - y0 > BAND_MIN + 2.0:
                                    g.add("vband", [[grp[:, 0].min(), y0 + 1.0, grp[:, 0].max(), y1 - 1.0]])
        g.info.update(hop=hop)
        return g

    # ---- pin-entry windows
    def pinwin_rects(self, over=None, skip=(), full=False):
        """{bus: rect} pin-entry window of every per-bit E / W face bus: its pin-row y span from the face to the REACH of
        its pin rows as planned (review su_l r3 A adv 1 by intent: an ft block between the face and the channel a pin
        row turns into stands in the pin rows; a block stack-side of every channel of the bus does not).  Reach of a
        face-fed chain: channel -> the channel edge; along_first -> the face (no pin row); normal_first -> the leaf x.
        A bus whose chains all start at a landing core reaches its landing band.  Bounded by the core stack.
        over {chain index: trial entry}; skip: chain indices not placed yet (no reach); full: the whole span to the
        stack (the reservation colfix holds while it places ft blocks before the chains)."""
        t = self.t
        over = over or {}
        bands = ((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}
        out = {}
        for bn, b in self.buses.items():
            if b.get("face") not in ("E", "W"):
                continue
            ch = [(i, over.get(i, e)) for i, e in enumerate(t.get("internal_stations", []) or [])
                  if e.get("bit_route") == "per_bit" and str(e.get("conn", ""))[4:] == bn]
            bp = self.pins.get(bn) or {}
            if not ch or len(bp) < 2:
                continue
            ys = [y for _, y in bp.values()]
            y0, y1 = min(ys), max(ys)
            east = b["face"] == "E"
            big = [c for c in self.cores if c[1] < y1 and y0 < c[3] and (c[2] - c[0]) >= 0.3 * self.W]
            stack = max([c[2] for c in big] + [self.W - PINWIN_MAX]) if east else min([c[0] for c in big] + [PINWIN_MAX])
            reach = stack
            if not full:
                rs = []
                fed = [(i, e) for i, e in ch if not e.get("start_core") and e.get("leaf_um")]
                for i, e in fed:
                    if i in skip:
                        continue
                    if e.get("leg_order") == "channel":
                        lo, hi = IC.entry_channel(e)
                        st = self.starts(i, e)
                        if isinstance(st, str):
                            rs.append(lo if east else hi)
                        else:                           # the outermost column the chain's bits take in the band
                            ks, nb = st[0], max(1, st[2])
                            rs.append(lo + (hi - lo) * (float(ks.min()) + 0.5) / nb if east else lo + (hi - lo) * (float(ks.max()) + 0.5) / nb)
                    elif e.get("leg_order", "normal_first") == "along_first":
                        rs.append(self.W if east else 0.0)
                    else:
                        rs.append(float(e["leaf_um"][0]))
                if not fed:
                    bd = bands.get(bn) or bands.get(bn + "_i") or {}
                    r_ = bd.get("rect_um") or ((bd.get("rects_um") or [None])[0])
                    if r_:
                        rs.append(float(r_[0] if east else r_[2]))
                    else:
                        rs.append(stack)
                if not rs:
                    rs.append(self.W if east else 0.0)
                reach = max(stack, min(min(rs), self.W)) if east else min(stack, max(max(rs), 0.0))
            out[bn] = [reach, y0, self.W, y1] if east else [0.0, y0, reach, y1]
        return out

    # ---- fixed geometry
    def fixed(self):
        """[Geom] of everything colfix does not place: cores (+ halo), landing bands, point cells, boundary pins"""
        t = self.t
        out = []
        ck = t.get("clock") or {}
        lc = ck.get("landing_contract") or {}
        for h in t.get("hard_cores", []) or []:
            (x, y), (w, hh) = h["origin_um"], h["outline_um"]
            g = Geom("core:" + h["inst"])
            g.add("core", [[x, y, x + w, y + hh]])
            g.add("halo", [[x - HALO, y - HALO, x + w + HALO, y + hh + HALO]])
            if w > 2 * (CORE_TOL + GX) and hh > 2 * (CORE_TOL + GY):       # whole raster cells inside the tolerance box
                g.add("corein", [[math.ceil((x + CORE_TOL) / GX - 1e-6) * GX, math.ceil((y + CORE_TOL) / GY - 1e-6) * GY,
                                  math.floor((x + w - CORE_TOL) / GX + 1e-6) * GX, math.floor((y + hh - CORE_TOL) / GY + 1e-6) * GY]])
            out.append(g)
        for bn, bd in (lc.get("bands") or {}).items():
            if not isinstance(bd, dict) or bd.get("hard_core"):
                continue
            rs = bd.get("rects_um") or ([bd["rect_um"]] if bd.get("rect_um") else [])
            if rs:
                g = Geom("band:" + bn)
                g.add("soft", rs)
                g.info["flops"] = bd.get("padded_data_storage_flops") or bd.get("live_data_storage_flops") or 0
                out.append(g)
        for bn, r in self.pinwin_rects().items():  # pin-entry windows of the per-bit face buses (E / W faces)
            g = Geom("pinwin:" + bn)
            g.add("pinwin", [r])
            out.append(g)
        pts, pins = {}, {}

        def P_(d, kind, name, xy):
            if xy is not None and len(xy) >= 2:
                d.setdefault(f"{kind}:{name}", []).append([float(xy[-2]), float(xy[-1])])
        if ck.get("tap_um"):
            P_(pts, "ctap", "root", ck["tap_um"])
        for tp in ck.get("taps") or []:
            P_(pts, "ctap", tp.get("name"), tp.get("xy"))
        for tp in ck.get("added_taps") or []:
            P_(pts, "ctap", "added:" + str(tp.get("name")), tp.get("xy"))
        for ec in ck.get("edge_clocks") or []:
            P_(pins, "etap", ec.get("port"), ec.get("tap_um"))
        for p in lc.get("pins") or []:
            P_(pins, "lpin", p.get("name"), p.get("xy_um"))
        for c in lc.get("collector_children") or []:
            P_(pts, "cchild", c.get("node"), c.get("xy_um"))
            for q in c.get("status_pins_xy_um") or []:
                P_(pins, "cpin", c.get("node"), q)
        for c in lc.get("collector_local_sources") or []:
            P_(pins, "cpin", c.get("name"), c.get("xy_um"))
            P_(pins, "cpin", c.get("name"), c.get("pin_xy_um"))
            for q in c.get("status_pins_xy_um") or []:
                P_(pins, "cpin", c.get("name"), q)
        ct = lc.get("collector_tree") or {}
        for r in ct.get("relays") or []:
            P_(pts, "crelay", r.get("name"), r.get("xy"))
        for r in ct.get("core_resets") or []:
            P_(pts, "crst", r.get("inst"), r.get("xy"))
            P_(pins, "cpin", r.get("inst"), r.get("pin_um"))
        for q in ct.get("outs") or []:
            P_(pins, "cpin", "out", q)
        for k in ("root", "start_in"):
            if ct.get(k):
                P_(pins, "cpin", k, ct[k])
        for r in ck.get("landing_local_resets") or []:
            P_(pts, "lres", r.get("name"), r.get("xy_um"))
        for k in ("landing_reader_start", "landing_writer_start"):
            for bn, br in ((ck.get(k) or {}).get("branches") or {}).items():
                for sg in br.get("stages") or []:
                    P_(pts, "lstage", f"{k[8]}:{bn}", sg.get("xy_um"))
        for k, r in ((ck.get("reset_tree_anchor") or {}).get("relays") or {}).items():
            P_(pts, "rrl", k, r.get("xy"))
        rs = t.get("reset") or {}
        if rs.get("tap_um"):
            P_(pts, "rtap", "root", rs["tap_um"])
        for r in rs.get("consumer_sites_um") or []:
            P_(pts, "rcons", str(r[0]), r)
        for s in t.get("count_straps") or []:
            for q in s.get("sites_um") or []:
                P_(pts, "strap", s.get("name"), q)
        relay = t.get("relay_sites") or {}
        if relay:
            g = Geom("pt:relay_sites")
            g.add("pt", pt_rects(list(relay.values())))
            out.append(g)
        for k, v in (t.get("relay_rank_sites") or {}).items():
            (x0, y0), (x1, y1) = v["line_um"]
            g = Geom("pt:rank:" + k)
            g.add("pt", [[min(x0, x1) - PT_HALF[0], min(y0, y1) - PT_HALF[1], max(x0, x1) + PT_HALF[0], max(y0, y1) + PT_HALF[1]]])
            out.append(g)
        for d, cls in ((pts, "pt"), (pins, "pin")):
            for name, xy in d.items():
                g = Geom(("pt:" if cls == "pt" else "pin:") + name)
                g.add(cls, pt_rects(xy))
                out.append(g)
        return out

    def build(self, skip=(), chains=True, ft=True):
        """Occ of the type as planned; owners in skip are left out.  -> occ"""
        check_keys(self.t)
        occ = Occ(self.W, self.H)
        for g in self.fixed():
            if g.owner not in skip:
                if g.owner in occ.geoms:             # two records of one name: merge
                    g0 = occ.free_site(g.owner)
                    for c, r in g0.sites.items():
                        g.add(c, r)
                occ.pin(g)
                if "soft" in g.sites:
                    for r in g.sites["soft"]:
                        area = max((r[2] - r[0]) * (r[3] - r[1]), 1.0)
                        use = min(0.5, g.info.get("flops", 0) * CELL[0] * CELL[1] / area * 0.5)
                        occ.soft[int(r[0] / DB):int(r[2] / DB) + 1, int(r[1] / DB):int(r[3] / DB) + 1] = use
                        nfl = g.info.get("flops", 0) / max(1, len(g.sites["soft"]))
                        for a_ in range(int(r[0] / DENS), min(int(r[2] / DENS) + 1, occ.dx)):       # the ring's flops: density
                            for b_ in range(int(r[1] / DENS), min(int(r[3] / DENS) + 1, occ.dy)):
                                ov = max(0.0, min(r[2], (a_ + 1) * DENS) - max(r[0], a_ * DENS)) * max(0.0, min(r[3], (b_ + 1) * DENS) - max(r[1], b_ * DENS))
                                occ.dens[a_, b_] += nfl * ov / area
        occ._caps = None
        for g in occ.geoms.values():                 # pin access of the fixed point cells
            r = g.sites.get("pt")
            if r is not None and g.owner.startswith("pt:"):
                idx = (np.clip(((r[:, 0] + r[:, 2]) / 2 / DB).astype(int), 0, occ.bx - 1), np.clip(((r[:, 1] + r[:, 3]) / 2 / DB).astype(int), 0, occ.by - 1))
                np.add.at(occ.vdem, idx, PT_ACCESS)
                np.add.at(occ.hdem, idx, PT_ACCESS)
        if ft:
            for j in range(len(self.t.get("ft_slots") or [])):
                if self.ft_name(j) not in skip:
                    occ.pin(self.ft_geom(j))
        if chains:
            for i in range(len(self.t.get("internal_stations") or [])):
                if self.chain_name(i) not in skip:
                    g = self.chain_geom(i)
                    occ.pin(g)
                    if g.fan is not None:
                        occ.pin(g.fan)
        return occ


# ------------------------------------------------------------------ audit
def audit(ctx, base=None):
    """rebuild the raster from the plan alone and try every chain / ft / point owner against all the others.
    -> dict(viol {(rule, kind, a, b): n}, sig {owner: sig}, hops {chain: info}, cap {name: bins}, rasters)"""
    occ = ctx.build()
    if base is not None:
        occ.lim_v, occ.lim_h, occ.lim_d = base["vdem"], base["hdem"], base["dens"]
    viol = Counter()
    hops = {}
    for name in list(occ.geoms):
        if not name.startswith(("is", "ft:", "pt:")):
            continue
        g = occ.free_site(name)
        for (rl, kind, other), n in occ.try_geom(g, canon_only=True, capacity=False).items():
            viol[(rl, kind, name, other)] += n
        occ.pin(g)
        if name.endswith(FAN):
            continue
        if name.startswith("is"):
            hops[name] = {k: g.info.get(k) for k in ("modelled", "why", "hop", "lp", "hop_total", "lp_source")}
        elif name.startswith("ft:"):
            hops[name] = dict(hop=g.info.get("hop"))
    cv, ch, cd = occ.caps()
    own = {n: own_use(occ, n) for n in occ.geoms if n.startswith("is") and not n.endswith(FAN)}
    return dict(viol=viol, sig={n: g.sig() for n, g in occ.geoms.items()}, hops=hops,
                self_pk={n: {k: float(a.max()) for k, a in u.items()} for n, u in own.items()},
                vdem=occ.vdem.copy(), hdem=occ.hdem.copy(), dens=occ.dens.copy(), capv=cv, caph=ch, capd=cd, occ=occ)


def own_use(occ, n):
    """{vdem, hdem, density}: the rasters of chain n's own legs (route + fan) and station cells alone"""
    g, f = occ.geoms[n], occ.geoms.get(n + FAN)
    V = np.concatenate([g.V] + ([f.V] if f is not None else []))
    H = np.concatenate([g.H] + ([f.H] if f is not None else []))
    dv, dh = occ._dem(V, H)
    return dict(vdem=dv, hdem=dh, density=occ._dens(g))


def _cap_new(b, o, carried=None):
    """capacity overflow bins of the output that are new or worse than the base: {name: (bins, worst excess)}.
    carried (list): gets (owner, bins, cells) of the SELF-BUNCH density bins (Occ.over): bins over capacity that hold
    a chain's cells / legs and are no fuller than that chain's own fullest base bin -- its bunch, carried along with its leaf"""
    out = {}
    for name, cap in (("vdem", "capv"), ("hdem", "caph"), ("dens", "capd")):
        # a nudged tap carries its PT_ACCESS booking into the next bin: that much is not a colfix overflow
        m = (o[name] > o[cap] + 0.5) & (o[name] > b[name] + 0.5 + (PT_ACCESS if name != "dens" else 1.0))
        if m.any():
            key = "density" if name == "dens" else name
            for n in sorted(b.get("self_pk", {}) if key in SELF_KEYS else ()):
                pk = b["self_pk"][n][key]
                if n not in o["occ"].geoms or pk <= float(o[cap].min()) or not (m & (o[name] <= pk + SELF_TOL + 0.5)).any():
                    continue
                c = m & (own_use(o["occ"], n)[key] > 1e-9) & (o[name] <= pk + SELF_TOL + 0.5)
                if c.any():
                    if carried is not None:
                        carried.append((n, key, int(c.sum()), round(float(o[name][c].max()), 1)))
                    m &= ~c
        if m.any():
            out[name] = (int(m.sum()), round(float((o[name] - np.maximum(o[cap], b[name]))[m].max()), 1))
    return out


def _moved(gb, go):
    """an owner is moved when its geometry differs; point owners that only lost points or were nudged by less than one
    raster cell (tap nudge 0.108 um) are not"""
    if gb is None or go is None:
        return True
    if gb.sig() == go.sig():
        return False
    if set(gb.sites) | set(go.sites) <= {"pt", "pin"} and not (len(gb.V) or len(go.V) or len(gb.H) or len(go.H)):
        a = np.concatenate([v for v in gb.sites.values()]) if gb.sites else np.zeros((0, 4))
        b = np.concatenate([v for v in go.sites.values()]) if go.sites else np.zeros((0, 4))
        if len(b) <= len(a):
            sa = {tuple(r) for r in np.round(a, 3).tolist()}
            if all(tuple(r) in sa for r in np.round(b, 3).tolist()):
                return False
            if len(a) == len(b) and float(np.abs(a - b).max()) < GX:
                return False
    return True


def compare(base, out, hop_limit=HOP_LIMIT):
    """fail-closed verdict of an output audit against the base audit.
    -> dict(ok, reject [reasons], table [rows], kept [rows of unmoved owners], moved [owners], cap_new, summary)"""
    gb, go = base["occ"].geoms, out["occ"].geoms
    moved = sorted(n for n in set(gb) | set(go) if _moved(gb.get(n), go.get(n)))
    # a pin-entry window is derived from the chains of its bus: it follows them, it is never the mover of a pair
    mv = {n for n in moved if not n.startswith("pinwin:")}
    rows, kept, reject = [], [], []
    for key in sorted(set(base["viol"]) | set(out["viol"])):
        rl, kind, a, b = key
        nb_, no = base["viol"].get(key, 0), out["viol"].get(key, 0)
        flag = []
        if no > nb_:
            flag.append("NEW" if nb_ == 0 else "WORSE")
        if no and (a in mv or b in mv):
            flag.append("MOVED")
        row = dict(rule=rl, kind=kind, a=a, b=b, base=nb_, out=no, flag="+".join(flag))
        rows.append(row)
        if kind == FORBID and flag:
            reject.append(row)
        elif kind != FORBID:
            row["flag"] = "INFO"
        elif no and kind == FORBID:
            kept.append(row)
    carried = []
    cap_new = _cap_new(base, out, carried)
    for k, v in cap_new.items():
        reject.append(dict(rule="capacity " + k, kind=CAPACITY, a="*", b="*", base=0, out=v[0], flag=f"NEW/WORSE bins, worst +{v[1]}"))
    hop_bad = []
    for n, h in out["hops"].items():
        tot = h.get("hop_total") if n.startswith("is") else h.get("hop")
        if n.startswith("is") and h.get("modelled") and h.get("lp") is None and n in mv:
            hop_bad.append(dict(owner=n, why="leaf -> core-pin leg unresolved (pins file) on a moved chain"))
        elif tot is not None and tot > hop_limit + 1e-6:
            b0 = base["hops"].get(n, {})
            tb = b0.get("hop_total") if n.startswith("is") else b0.get("hop")
            if n in mv:
                hop_bad.append(dict(owner=n, hop=round(tot, 1), base=None if tb is None else round(tb, 1), why=f"moved owner over the {hop_limit:g}-um hop limit"))
            else:
                kept.append(dict(rule="hop", kind="LIMIT", a=n, b="-", base=None if tb is None else round(tb, 1), out=round(tot, 1), flag=""))
    for r in hop_bad:
        reject.append(dict(rule="hop", kind="LIMIT", a=r["owner"], b="-", base=r.get("base"), out=r.get("hop"), flag=r["why"]))

    def tot(a_, kind):
        return sum(n for (rl, k, _a, _b), n in a_["viol"].items() if k == kind)
    over = {nm: (int((base[nm] > base[c] + 0.5).sum()), int((out[nm] > out[c] + 0.5).sum())) for nm, c in (("vdem", "capv"), ("hdem", "caph"), ("dens", "capd"))}
    summary = dict(forbid_base=tot(base, FORBID), forbid_out=tot(out, FORBID), forbid_pairs_base=sum(1 for (_r, k, _a, _b), v in base["viol"].items() if v and k == FORBID),
                   forbid_pairs_out=sum(1 for (_r, k, _a, _b), v in out["viol"].items() if v and k == FORBID),
                   info_base={r: round(v) for r, v in by_rule(base, CAPACITY).items()}, info_out={r: round(v) for r, v in by_rule(out, CAPACITY).items()}, new_or_moved=len([r for r in reject if r["kind"] == FORBID]),
                   cap_over_bins=over, cap_new=cap_new, self_bunch=carried, moved=len(moved), hop_rejects=len(hop_bad),
                   worst_hop=round(max([h.get("hop_total") or h.get("hop") or 0.0 for h in out["hops"].values()] or [0.0]), 1))
    return dict(ok=not reject, reject=reject, table=rows, kept=kept, moved=moved, cap_new=cap_new, summary=summary)


def by_rule(a, kind=FORBID):
    c = Counter()
    for (rl, k, _a, _b), n in a["viol"].items():
        if k == kind:
            c[rl] += n
    return dict(sorted(c.items()))
