#!/usr/bin/env python3
"""R-REACH-1 die-level relays (RULEBOOK-1113): registered relays on the die START provider and the landing monitor edges.

Plan step (opt-in, guarded): nothing else in the plan changes.

  START provider (landing_network.start_tree.provider, emitted_start_stage_rows): every stage -> stage edge whose
    conservative row-envelope hop exceeds the 405-um gate (TRIGGER) gets k = max(1, ceil(hop / TRUNK) - 1) relay stages
    (TRUNK 340 um), each one START flop + one bounded-reset relay flop (kind 'relay', module ot_die_start_relay,
    clocked from the PARENT stage's die clock-tree node net, row segment beside the trunk leg).  The stage keeps its logical parent and records fed_by (last relay) + relay_cycles k; the
    sidecar count_aligned region of that stage takes PAD += k and the report lists it as count_align_edge_pad (the
    count_align_plan --edge-pad input), so the count-aligned bind prices the boot cycles (K re-derived modulo the ring
    count width absorbs them; START is count-aligned).  No data cycle changes.
  Monitor edges (cland_mon_{ready,fault[,clk]}__<pid>): every bundle with an edge over the 405-um gate gets k relay sites
    shared by the bundle.  Seam bundle (with cland_mon_clk): the status is re-registered on its own forwarded clock at
    each site (falling-edge capture, rising-edge relaunch) and the clock passes through (fwd_clock_relay).  Same-region
    bundle (no clock edge): one region-clock flop per status bit at each site (die_clock_relay).  Status is level-sensitive: + k cycles
    of status latency, no data cycle.

  Relay sites: beside a die clock-tree trunk leg between two provider stage clock nodes (straight legs; for a START
  relay also either L of its own parent -> child leg) -- the same die-level site model as the existing provider stages
  (physical_qualified stays False; QC types declare no die_islands_um).

  Existing-clock forms (S81 J5 'die_start_stages', no landing_network.start_tree.provider): the START relay step is
  skipped (nothing to relay: the die start stages are the clock_landings top RTL's), and monitor relays are sited at
  their Manhattan targets off hard partitions / hard cores; a die_clock_relay site takes the die H-tree leaf node over
  it (clock.spine, spine.py model) as its clock node.

  Die reset relays (reset.release wavefront; S81-DIE-R4 11-20, CBC rule 4): every wavefront hop over reset.hop_um
  (300 um) gets registered die-top relays (reset_tree.plan_die_relays -> plan reset.die_relays), each segment
  <= hop_um - 25; reset_tree.wf_plan prices +1 release cycle per relay for the child's whole subtree.  --no-reset-relays
  skips it.

  Reach: relay segments are planned at min(395, cbc_rules.REACH_UM_PER_HOP - SITE_MARGIN_UM) (300-um generator rule:
  295); START edges over min(405, REACH_UM_PER_HOP) are relayed; monitor bundles over the 405-um gate.

  plan PLAN SIDECAR --out-plan OUT --out-sidecar OUT_SIDE --report REPORT.json [--skip-unplaced-monitor]
  exit 2 if any relay could not be placed within SITE_MAX of both neighbours (nothing written).
"""
import argparse
import copy
import hashlib
from functools import cache
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cbc_rules as CBC  # noqa: E402
import schema as S  # noqa: E402
import start_provider_plan as SP  # noqa: E402
import start_cell_geom as G  # noqa: E402

SITE_MAX = min(395.0, CBC.REACH_UM_PER_HOP - CBC.SITE_MARGIN_UM)   # planned relay site reach (each segment)
TRIGGER = 405.0      # a monitor edge is relayed only when it fails the 405-um reach gate
START_TRIGGER = min(TRIGGER, CBC.REACH_UM_PER_HOP)   # START stage edges: relayed over the generator reach (300 um)
TRUNK = SITE_MAX * 340.0 / 395.0
FLOP_W = 1.08
ROW = 0.27
CLK_HALF = 0.81
GAP = 0.54
MAX_LOADS = 48
JOG_UM = 2.0        # a built leg whose cells are off axis by at most this much is a straight leg that site legalisation slid (COORD 12-23): not a course the router chooses
# start_stage_emit relay instance (ot_die_start_relay): one START flop + its one-flop bounded-reset relay
START_RELAY_MODULE = "ot_die_start_relay"
START_RELAY_FLOPS = 2
# clock_landings monitor relays: fwd_clock_relay = per status bit a falling-edge capture + rising-edge relaunch on the
# bundle's forwarded clock (ot_die_mon_relay_fwd); die_clock_relay = one region-clock flop per bit (ot_die_mon_relay)


class RelayError(ValueError):
    pass


def centre(r):
    return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)


def targets(a, b, k):
    """k points at i/(k+1) of the Manhattan L path a -> b (x leg first)."""
    L = abs(b[0] - a[0]) + abs(b[1] - a[1])
    out = []
    for i in range(1, k + 1):
        d = L * i / (k + 1)
        dx = abs(b[0] - a[0])
        if d <= dx:
            out.append((a[0] + math.copysign(d, b[0] - a[0]), a[1]))
        else:
            out.append((b[0], a[1] + math.copysign(d - dx, b[1] - a[1])))
    return out


def _along(a, b, d):
    """point at Manhattan distance d from a on the L path a -> b (x leg first)"""
    dx = abs(b[0] - a[0])
    if d <= dx:
        return (a[0] + math.copysign(d, b[0] - a[0]), a[1])
    return (b[0], a[1] + math.copysign(d - dx, b[1] - a[1]))


def overlaps(r, rects):
    return any(r[0] < q[2] - 1e-6 and q[0] < r[2] - 1e-6 and r[1] < q[3] - 1e-6 and q[1] < r[3] - 1e-6 for q in rects)


class Grid:
    """bucketed rectangles for overlap queries"""
    B = 50.0

    def __init__(self, rects=()):
        self.b = {}
        for r in rects:
            self.add(r)

    def keys(self, r):
        for i in range(int(r[0] // self.B), int(r[2] // self.B) + 1):
            for j in range(int(r[1] // self.B), int(r[3] // self.B) + 1):
                yield i, j

    def add(self, r):
        for k in self.keys(r):
            self.b.setdefault(k, []).append(r)

    def hit(self, r):
        return any(overlaps(r, self.b.get(k, ())) for k in self.keys(r))

    def remove(self, r):
        for k in self.keys(r):
            self.b[k].remove(r)


def trunks(pv):
    """straight die clock-tree trunk legs between provider clock nodes (parent stage clock node -> child stage clock
    node, same x or same y): the die-level sites the provider already uses (its stages sit beside these nodes)"""
    by = {n["id"]: n for n in pv["nodes"]}
    out = set()
    for e in pv["edges"]:
        if "src_stage" in e and "dst_stage" in e and e.get("signal") != "reset":
            a, b = by[e["src_stage"]], by[e["dst_stage"]]
            if a.get("kind") == "relay" or b.get("kind") == "relay":
                continue
            p, q = tuple(a["clock_node_xy_um"]), tuple(b["clock_node_xy_um"])
            if (abs(p[0] - q[0]) < 1e-6 or abs(p[1] - q[1]) < 1e-6) and p != q:
                out.add((min(p, q), max(p, q), a["clock_node"], b["clock_node"]))
    return sorted(out)


def load_trunks(doc):
    """built clock (QC-REGION-1 opentallas.qc_trunk_nodes.v1): stages {provider id: built node}, and the straight legs of
    the BUILT tree as trunk segments (lo, hi, a, b); legs the kit detoured (detour_um) carry no relay.  meta[seg] = leg."""
    if doc.get("schema") != "opentallas.qc_trunk_nodes.v1":
        raise RelayError(f"trunks: schema {doc.get('schema')!r}")
    segs, meta = [], {}
    for lg in doc["legs"]:
        if lg.get("detour_um"):
            continue
        p, q = tuple(lg["a_xy_um"]), tuple(lg["b_xy_um"])
        if p == q:
            continue
        dx, dy = abs(p[0] - q[0]), abs(p[1] - q[1])
        jog = 0.0
        if not (dx < 1e-6 or dy < 1e-6):
            # a jog of JOG_UM or less is site legalisation of a straight leg: the leg runs along its major axis at the
            # source cell's minor coordinate; the site rules add the jog to every hop measured from it.  A real bend stays out.
            jog = min(dx, dy)
            if jog > JOG_UM + 1e-9:
                continue
            q = (q[0], p[1]) if dx >= dy else (p[0], q[1])
        sg = (min(p, q), max(p, q), lg["a"], lg["b"])
        segs.append(sg)
        meta[sg] = lg if not jog else dict(lg, jog_um=round(jog, 4))
    return doc["stages"], sorted(segs), meta


class LeafPool:
    """existing leaf clock cells of the built tree (trunk_nodes leaf_cells): a START relay may hang its one clock tap on one of
    them (COORD 12-23) while the leaf keeps at most max_sinks sinks, its sink span (sinks + the new relay flops) at most span_um,
    and its load (sinks x tap_load_ff) at most max_load_ff.  The limits come from the file (today's maximum over the built
    tree, the kit's span) and may only be lowered by the caller; a file without them is refused (no invented limit)."""
    CELL = 150.0

    def __init__(self, doc, max_sinks=None, max_load_ff=None):
        rules = doc.get("leaf_rules") or {}
        for k in ("max_sinks", "span_um", "tap_load_ff", "max_load_ff"):
            if not isinstance(rules.get(k), (int, float)) or rules[k] <= 0:
                raise RelayError(f"trunks: leaf_cells need leaf_rules.{k} (a positive number)")
        self.max_sinks = rules["max_sinks"] if max_sinks is None else min(rules["max_sinks"], max_sinks)
        self.max_load = rules["max_load_ff"] if max_load_ff is None else min(rules["max_load_ff"], max_load_ff)
        self.span, self.tap_ff = rules["span_um"], rules["tap_load_ff"]
        self.cells, self.grid, self.added = {}, {}, {}
        for c in doc["leaf_cells"]:
            if c["cell"] in self.cells:
                raise RelayError(f"trunks: leaf cell {c['cell']} listed twice")
            self.cells[c["cell"]] = dict(c, bbox_um=list(c["bbox_um"]))
            self.grid.setdefault((int(c["xy_um"][0] // self.CELL), int(c["xy_um"][1] // self.CELL)), []).append(c["cell"])

    def near(self, tg, region, n=400):
        """candidate leaf cells of the region, nearest (Manhattan) to tg first"""
        cx, cy = int(tg[0] // self.CELL), int(tg[1] // self.CELL)
        out = []
        for i in range(cx - 3, cx + 4):
            for j in range(cy - 3, cy + 4):
                for k in self.grid.get((i, j), ()):
                    c = self.cells[k]
                    if c.get("region") == region:
                        out.append((abs(c["xy_um"][0] - tg[0]) + abs(c["xy_um"][1] - tg[1]), k))
        return [self.cells[k] for _d, k in sorted(out)[:n]]

    def fits(self, c, rect):
        b = c["bbox_um"]
        sinks = c["sinks"] + self.added.get(c["cell"], 0) + 1
        span = max(max(b[2], rect[2]) - min(b[0], rect[0]), max(b[3], rect[3]) - min(b[1], rect[1]))
        return sinks <= self.max_sinks and span <= self.span + 1e-9 and sinks * self.tap_ff <= self.max_load + 1e-9

    def take(self, c, rect):
        b = c["bbox_um"]
        b[:] = [min(b[0], rect[0]), min(b[1], rect[1]), max(b[2], rect[2]), max(b[3], rect[3])]
        self.added[c["cell"]] = self.added.get(c["cell"], 0) + 1

    def release(self, c, old_bbox):
        self.added[c["cell"]] -= 1
        c["bbox_um"][:] = old_bbox


def check_trunks_binding(doc, plan_sha256):
    """the trunk file must be made for THIS plan: plan_sha256 (sha256 of the plan file bytes) present and equal, else it is stale or unbound"""
    got = doc.get("plan_sha256")
    if not got:
        raise RelayError("trunks: the file carries no plan_sha256 (unbound to a plan): regenerate it with trunk_nodes_from_tree.py")
    if got != plan_sha256:
        raise RelayError(f"trunks: STALE: the file was made for plan sha256 {got[:12]}, this plan is {plan_sha256[:12]}: regenerate it")


def by_region(segs, meta):
    out = {}
    for sg in segs:
        out.setdefault(meta[sg].get("region"), []).append(sg)
    return out


def rewrite_provider(pv, stages):
    """every emitted START stage takes its BUILT clock node (no fallback to the old die H-tree node)"""
    miss = [n["id"] for n in pv["nodes"] if n.get("kind") != "relay" and n["id"] not in stages]
    if miss:
        raise RelayError(f"trunks: {len(miss)} provider nodes have no built clock node: {miss[:5]}")
    moved = []
    for n in pv["nodes"]:
        if n.get("kind") == "relay":
            raise RelayError("trunks: rewrite on a relayed provider (apply on a clean provider)")
        b = stages[n["id"]]
        old = (n["clock_node"], list(n["clock_node_xy_um"]))
        n.update(clock_node=b["clock_node"], clock_node_xy_um=list(b["clock_node_xy_um"]), clock_net=b.get("clock_net"),
                 clock_region=b.get("region"), clock_region_kind=b.get("region_kind"))
        moved.append(abs(old[1][0] - n["clock_node_xy_um"][0]) + abs(old[1][1] - n["clock_node_xy_um"][1]))
    moved.sort()
    return dict(nodes=len(moved), node_move_um=dict(median=round(moved[len(moved) // 2], 1), max=round(moved[-1], 1)))


def project(tg, seg):
    (a, b) = seg[0], seg[1]
    if abs(a[0] - b[0]) < 1e-6:
        return (a[0], min(max(tg[1], a[1]), b[1]))
    return (min(max(tg[0], a[0]), b[0]), a[1])


def trunk_sites(tg, segs, n=300, shifts=20):
    """candidate trunk points near tg: projection on each leg (nearest legs first), then shifted along the leg"""
    cand = sorted(((abs(project(tg, sg)[0] - tg[0]) + abs(project(tg, sg)[1] - tg[1]), i) for i, sg in enumerate(segs)))[:n]
    for _d, i in cand:
        sg = segs[i]
        pt = project(tg, sg)
        vert = abs(sg[0][0] - sg[1][0]) < 1e-6
        for m in [0] + [s_ * k for k in range(1, shifts) for s_ in (1, -1)]:
            q = (pt[0], pt[1] + 2.0 * m) if vert else (pt[0] + 2.0 * m, pt[1])
            lo, hi = sg[0], sg[1]
            if (vert and lo[1] <= q[1] <= hi[1]) or (not vert and lo[0] <= q[0] <= hi[0]):
                yield q, sg


def flop_rect(cxy, side, j, n=1, width=None):
    """row of n flops beside a clock cell; width = the rectangle width (default n plain DFFs of 1.08 um: the data-bundle relays)"""
    w = FLOP_W * n if width is None else width
    x0 = cxy[0] + GAP if side > 0 else cxy[0] - GAP - w
    y0 = cxy[1] - ROW / 2 + j * ROW
    return [round(x0, 4), round(y0, 4), round(x0 + w, 4), round(y0 + ROW, 4)]


def free_rect(cxy, taken, ok, n=1, width=None):
    for side in (1, -1):
        for j in (0, 1, -1, 2, -2, 3, -3, 4, -4):
            r = flop_rect(cxy, side, j, n, width)
            if not taken.hit(r) and ok(r):
                return r
    return None


def start_relays(P, pv, side_regions, built=None, rejected=None, trigger=None, unplaced=None, leaves=None):
    """insert relay nodes on long stage -> stage edges; returns rows.  built = (segs, meta) of the built clock: relays
    sit on BUILT legs of the source stage's own clock region only (a leg of another region is rejected and counted).
    A built leg that is a straight leg with a jog of JOG_UM or less is used with the jog added to every hop from the site.
    leaves = LeafPool: where no leg has a site, a relay hangs on an existing leaf cell within reach (sink/span/load rules of the pool).
    unplaced = list: an edge with no site is appended (by position) and left unrelayed, nothing placed for it; None = raise."""
    nodes, edges = pv["nodes"], pv["edges"]
    by = {n["id"]: n for n in nodes}
    taken = Grid([tuple(n["rect_um"]) for n in nodes])
    segs = trunks(pv) if built is None else built[0]
    rows, new_edges = [], []
    for e in edges:
        if not ("src_stage" in e and "dst_stage" in e) or e.get("signal") == "reset":
            new_edges.append(e)
            continue
        n0, ne0, undo, failed = len(nodes), len(new_edges), [], False
        h = SP.hop(e["src_rect_um"], e["dst_rect_um"])
        if h <= (START_TRIGGER if trigger is None else trigger) + 1e-6:
            new_edges.append(e)
            continue
        src, dst = by[e["src_stage"]], by[e["dst_stage"]]
        if dst.get("kind") == "relay" or "fed_by" in dst:
            raise RelayError(f"stage {dst['id']} already relayed (apply on a clean provider)")
        k = max(1, math.ceil(h / TRUNK) - 1)
        prev, chain = src, []
        ca, cb = tuple(src["clock_node_xy_um"]), tuple(dst["clock_node_xy_um"])
        Lc = abs(cb[0] - ca[0]) + abs(cb[1] - ca[1])
        for i in range(k):
            last = i == k - 1
            best = None

            def ok(r, prev=prev, last=last, i=i, jog=0.0):
                return SP.hop(prev["rect_um"], r) + jog <= SITE_MAX and (not last or SP.hop(r, dst["rect_um"]) + jog <= SITE_MAX) and \
                    SP.hop(r, dst["rect_um"]) + jog <= SITE_MAX * (k - i)
            # the tree leg src node -> dst node: straight, or either L of it (its wire runs one of them)
            own = [(ca, cb)] if (abs(ca[0] - cb[0]) < 1e-6 or abs(ca[1] - cb[1]) < 1e-6) else \
                [(ca, (cb[0], ca[1])), ((cb[0], ca[1]), cb), (ca, (ca[0], cb[1])), ((ca[0], cb[1]), cb)]
            own = [(min(p_, q_), max(p_, q_), src["clock_node"], dst["clock_node"]) for p_, q_ in own]
            tg = _along(ca, cb, (i + 1) / (k + 1) * Lc)
            side = "src"
            if built is not None:       # the built tree: no implied src -> dst leg; legs of the source's clock region
                own = []
                cand = [(c, sg, "src") for c, sg in trunk_sites(tg, built[2].get(src.get("clock_region"), []))]
                # the last relay may sit on the FED stage's clock region instead (it then takes that stage's crossing:
                # start_stage_emit destination-side form, EDGE_FALL moved into the relay); never a third region
                if last and dst.get("clock_region") != src.get("clock_region"):
                    cand += [(c, sg, "dst") for c, sg in trunk_sites(tg, built[2].get(dst.get("clock_region"), []))]
            else:
                cand = [(c, sg, "src") for c, sg in trunk_sites(tg, segs)]
            leaf = None
            for cxy, sg, sd in [(c, sg, "src") for c, sg in trunk_sites(tg, own, 4, 60)] + cand:
                nf = START_RELAY_FLOPS * (2 if sd == "dst" else 1)
                jog = (built[1][sg].get("jog_um") or 0.0) if built is not None and sg in built[1] else 0.0
                r = free_rect(cxy, taken, lambda r_, ok=ok, jog=jog: ok(r_, jog=jog), n=nf, width=G.row_width_um(nf))   # START relays hold the real cells (start_cell_geom), like the stage rows
                if r:
                    best = ((dst if sd == "dst" else src)["clock_node"], (round(cxy[0], 4), round(cxy[1], 4)), r, sg)
                    side = sd
                    break
            if best is None and leaves is not None and built is not None:
                nf = START_RELAY_FLOPS
                for lc in leaves.near(tg, src.get("clock_region")):
                    cxy = tuple(lc["xy_um"])
                    r = free_rect(cxy, taken, lambda r_, lc=lc: ok(r_) and leaves.fits(lc, r_), n=nf, width=G.row_width_um(nf))
                    if r:
                        best = (src["clock_node"], (round(cxy[0], 4), round(cxy[1], 4)), r, None)
                        leaf, side = lc, "src"
                        break
            if best is None and built is not None and rejected is not None:
                near = [built[1][sg].get("region") for _c, sg in trunk_sites(tg, segs, 50, 1)]
                rejected.update((src["id"], dst["id"], g) for g in near if g not in (src.get("clock_region"), dst.get("clock_region")))
            if best is None:
                if unplaced is None:
                    raise RelayError(f"no relay site within {SITE_MAX} um for {src['id']} -> {dst['id']} (hop {h:.1f})")
                unplaced.append(dict(src=src["id"], dst=dst["id"], hop_um=round(h, 1), relays_needed=k, relay_index=i + 1,
                                     target_xy_um=[round(tg[0], 1), round(tg[1], 1)], src_clock_node_xy_um=list(ca),
                                     dst_clock_node_xy_um=list(cb), src_rect_um=src["rect_um"], dst_rect_um=dst["rect_um"]))
                for u in undo:                  # nothing stays placed for an edge that cannot be completed
                    u()
                for n_ in nodes[n0:]:
                    by.pop(n_["id"], None)
                del nodes[n0:]
                failed = True
                break
            cn, cxy, r, sg = best
            taken.add(tuple(r))
            if leaf is not None:
                old_bb = list(leaf["bbox_um"])
                leaves.take(leaf, r)
                undo.append(lambda lc=leaf, bb=old_bb: leaves.release(lc, bb))
            undo.append(lambda r=tuple(r): taken.remove(r))
            rid = f"{dst['id']}_rl{i + 1}"
            rn = dict(id=rid, region=f"{dst['region']}#rl{i + 1}", kind="relay", relay_for=dst["region"], rect_um=r,
                      clock_node=cn, clock_node_xy_um=list(cxy), clock_port=f"t_st_{rid}__clk",
                      clock_tap=f"trunk {sg[2]} -> {sg[3]}" if leaf is None else f"leaf {leaf['cell']}",
                      **({} if built is None else dict(clock_net=(dst if side == "dst" else src).get("clock_net"),
                                                       clock_region=(dst if side == "dst" else src).get("clock_region"),
                                                       site_net=built[1][sg].get("net") if leaf is None else leaf.get("net"))),
                      **({"leaf_cell": leaf["cell"]} if leaf is not None else {}),
                      **({"site_jog_um": built[1][sg]["jog_um"]} if leaf is None and built is not None and built[1][sg].get("jog_um") else {}),
                      **({"clock_side": "dst"} if side == "dst" else {}),
                      module=START_RELAY_MODULE, flops=START_RELAY_FLOPS * (2 if side == "dst" else 1), parent=prev["region"], root=False,
                      cell_model=G.model())
            nodes.append(rn)
            by[rid] = rn
            new_edges.append(dict(src_stage=prev["id"], dst_stage=rid, src_rect_um=prev["rect_um"], dst_rect_um=r,
                                  max_hop_um=405, source_registered=True, capture_registered=True))
            chain.append(rn)
            prev = rn
        if failed:
            del new_edges[ne0:]                 # the relay edges of the half-built chain go with its nodes
            new_edges.append(e)
            continue
        new_edges.append(dict(e, src_stage=prev["id"], src_rect_um=prev["rect_um"]))
        dst["fed_by"] = prev["region"]
        dst["relay_cycles"] = k
        reg = side_regions.get(dst["region"])
        if reg is None:
            raise RelayError(f"sidecar count_aligned has no region {dst['region']}")
        reg["pad"] = int(reg.get("pad", 0)) + k
        rows.append(dict(src=src["id"], dst=dst["id"], region=dst["region"], hop_um=round(h, 1), relays=k,
                         hops_um=[round(SP.hop(a, b), 1) for a, b in zip([src["rect_um"]] + [c["rect_um"] for c in chain],
                                                                        [c["rect_um"] for c in chain] + [dst["rect_um"]])],
                         clock_access_um=[round(SP.hop(list(c["clock_node_xy_um"]) * 2, c["rect_um"]), 2) for c in chain]))
    pv["edges"] = new_edges
    return rows


def pin_die(P, part, bus):
    q = [q for q in P.ptype(part)["clock"]["landing_contract"]["pins"] if q["name"] == bus]
    return tuple(P.to_die(part, q[0]["xy_um"]))


def htree_leaf(P, pt):
    """(node name, (x, y)) of the die H-tree leaf node over pt (clock.spine; the spine.htree_path model)"""
    import spine
    root, (W, H), _o, _ps, leaf = spine.spine_geom(P)
    lo, hi, node = [0.0, 0.0], [float(W), float(H)], [float(root[0]), float(root[1])]
    level = small = 0
    path = []
    while small < 2 and level < 64:
        ax = level % 2
        if hi[ax] - lo[ax] <= leaf + 1e-9:
            small += 1
            level += 1
            continue
        small = 0
        s_ = root[ax] if level < 2 else (lo[ax] + hi[ax]) / 2
        if not lo[ax] < s_ < hi[ax]:
            s_ = (lo[ax] + hi[ax]) / 2
        if pt[ax] < s_:
            hi[ax] = s_
            path.append("L")
        else:
            lo[ax] = s_
            path.append("H")
        node[ax] = (lo[ax] + hi[ax]) / 2
        level += 1
    return "htree_" + "".join(path), (round(node[0], 4), round(node[1], 4))


def free_sites(tg, reach=100.0, step=4.32):
    """candidate relay points around tg (nearest first; no clock leg: existing-clock form)"""
    n = int(reach // step)
    offs = sorted(((abs(i) + abs(j), i, j) for i in range(-n, n + 1) for j in range(-n, n + 1)))
    for _d, i, j in offs:
        yield (tg[0] + i * step, tg[1] + j * step), None


def mon_relays(P, ln, segs, taken, unplaced=None):
    groups = {}
    for e in ln["edges"]:
        if e["id"].startswith("cland_mon_"):
            groups.setdefault(e["id"].split("__", 1)[1], []).append(e)
    rows = []
    for g, es in sorted(groups.items()):
        pts = {e["id"]: (pin_die(P, e["src"]["part"], e["src"]["bus"]), pin_die(P, e["dst"]["part"], e["dst"]["bus"])) for e in es}

        def worst(e):
            ch = [pts[e["id"]][0]] + [tuple(r["xy_um"]) for r in e.get("relays", [])] + [pts[e["id"]][1]]
            return max(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(ch, ch[1:]))
        if max(worst(e) for e in es) <= TRIGGER + 1e-6:
            continue                                       # within reach (directly or through its relays): no-op
        h = max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in pts.values())
        clk = [e for e in es if e["kind"] == "clock"]
        if len(clk) > 1 or any((e["src"]["part"], e["dst"]["part"]) != (es[0]["src"]["part"], es[0]["dst"]["part"]) for e in es):
            raise RelayError(f"monitor bundle {g}: not (at most one forwarded clock +) status edges on the same parts")
        form = "fwd_clock_relay" if clk else "die_clock_relay"   # seam: status on the source's forwarded clock;
        lead = (clk or es)[0]                                     # same region: status on the die clock
        if any("relays" in e for e in es):
            raise RelayError(f"monitor bundle {g}: already relayed")
        k0 = max(1, math.ceil(h / TRUNK) - 1)
        a, b = pts[lead["id"]]
        bits = len([e for e in es if e["kind"] == "ctl"])
        for k in range(k0, k0 + (4 if segs is None else 1)):    # existing-clock form: one more relay when sites are blocked
            sites, nodes, rects = [], [], []
            for i, tg in enumerate(targets(a, b, k)):
                last = i == k - 1

                def ok(r, last=last, i=i, k=k):
                    for s_, d_ in pts.values():
                        p0 = sites[-1] if sites else s_
                        if SP.hop(list(p0) * 2, r) > SITE_MAX or (last and SP.hop(r, list(d_) * 2) > SITE_MAX):
                            return False
                        if not last and SP.hop(r, list(d_) * 2) > SITE_MAX * (k - i):
                            return False
                    return True
                best = None
                for cxy, sg in (trunk_sites(tg, segs) if segs is not None else free_sites(tg)):
                    r = free_rect(cxy, taken, ok, n=bits * (2 if clk else 1))
                    if r:
                        if sg is None:
                            sg = (None, None, None) + (htree_leaf(P, centre(r)),)
                        best = (r, cxy, sg)
                        break
                if best is None:
                    break
                taken.add(tuple(best[0]))
                rects.append(tuple(best[0]))
                sites.append(tuple(round(v, 4) for v in centre(best[0])))
                nd = best[2][3]
                nodes.append((round(best[1][0], 4), round(best[1][1], 4), nd) if not isinstance(nd, tuple) else
                             (nd[1][0], nd[1][1], nd[0]))
            if best is not None:
                break
            for r in rects:                       # retry with one more relay: release this attempt's sites
                for kk in taken.keys(r):
                    taken.b[kk].remove(r)
        if best is None:
            msg = f"monitor bundle {g}: no die-level relay site within {SITE_MAX} um (hop {h:.1f})"
            if unplaced is None:
                raise RelayError(msg)
            unplaced.append(dict(bundle=g, src=lead["src"]["part"], dst=lead["dst"]["part"], hop_um=round(h, 1),
                                 edges=[e["id"] for e in es], why=msg))
            continue
        for e in es:
            e["relays"] = [dict(id=f"rl_{g}_{i + 1}", kind=form, xy_um=list(s),
                                **({} if clk else dict(clock_node=nd[2], clock_node_xy_um=[nd[0], nd[1]])))
                           for i, (s, nd) in enumerate(zip(sites, nodes))]
            e["relay_group"] = f"cland_mon__{g}"
        seglen = []
        for s_, d_ in pts.values():
            chain = [s_] + sites + [d_]
            seglen.append(max(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(chain, chain[1:])))
        rows.append(dict(bundle=g, form=form, src=lead["src"]["part"], dst=lead["dst"]["part"], edges=len(es), hop_um=round(h, 1),
                         relays=k, sites=sites, max_segment_um=round(max(seglen), 1)))
    return rows


def reprice_monitor_budget(side, rows, raw_release_cycles=None):
    """Charge status-only relays in the existing collector boot model."""
    collector = side.get("collector")
    if not rows or not collector:
        return None
    if side.get("source_boot_readiness_contract"):
        raise RelayError("monitor relay changed a measured collector graph; remeasure the emitted boot RTL")
    targets = {(row["src"], row["dst"], row["bundle"]): row["relays"] for row in rows}
    edges = {}
    children = {}
    for edge in collector["edges"]:
        key = (edge["src"], edge["dst"], edge.get("port", edge["src"]))
        if key in targets:
            if key in edges:
                raise RelayError(f"ambiguous collector boot edge {key}")
            edges[key] = edge
        children.setdefault(edge["dst"], []).append(edge)
    if missing := targets.keys() - edges.keys():
        raise RelayError(f"monitor relay missing collector boot edge: {sorted(missing)}")

    budget = collector.get("boot_budget")
    depths = budget.get("local_registered_depths") if budget else None

    def ready_bound():
        train = budget["ring_train_max_cycles"]
        initial = budget["raw_reset_release_max_cycles"] + train

        @cache
        def deadline(part):
            arrivals = [initial]
            for edge in children.get(part, ()):
                transfer = edge["boot_transport_extra_cycles"]
                if edge["seam"]:
                    transfer = train + edge.get("monitor_relay_cycles", 0)
                arrivals.append(deadline(edge["src"]) + transfer)
            return max(arrivals) + depths[part]

        # ROW-18: the observer ready relay (observer_ready_relay_cycles, absent = 0) stays priced when the bound is re-derived
        return deadline(collector["root"]) + int(budget.get("observer_ready_relay_cycles", 0))

    previous = budget.get("ready_at_glue_max_cycles") if budget else None
    previous_release = budget.get("raw_reset_release_max_cycles") if budget else None
    reconstructed = ready_bound() if depths else None
    if budget is not None and raw_release_cycles is not None:
        budget["raw_reset_release_max_cycles"] = raw_release_cycles
    for key, count in targets.items():
        edge = edges[key]
        if edge.get("monitor_relay_cycles", 0):
            raise RelayError(f"collector monitor boot edge already priced: {key}")
        edge["monitor_relay_cycles"] = count
        edge["boot_transport_extra_cycles"] += count

    updated = None
    if depths:
        updated = ready_bound()
        budget["ready_at_glue_max_cycles"] = updated
    elif previous is not None:
        # The older collector format lacks per-part registered depths.
        additional_reset = (max(0, raw_release_cycles - previous_release)
                            if raw_release_cycles is not None and previous_release is not None else 0)
        updated = previous + sum(targets.values()) + additional_reset
        budget["ready_at_glue_max_cycles"] = updated
    if budget is not None:
        budget["source_causal_bound_qualified"] = False
        budget["physical_clock_phase_qualified"] = False
    return dict(previous_root_cycles=previous, reconstructed_previous_root_cycles=reconstructed,
                root_cycles=updated, status_cycles_per_bundle={k[2]: n for k, n in targets.items()},
                raw_reset_cycles=budget.get("raw_reset_release_max_cycles") if budget is not None else None,
                data_cycles_added=0)


def depth_stats(pv):
    by = {n["region"]: n for n in pv["nodes"]}
    memo = {}

    def d(r):
        if r in memo:
            return memo[r]
        n = by[r]
        f = SP.feed_region(n)
        memo[r] = (1 if f not in by else d(f)[0] + 1, (1 if n.get("kind") == "relay" else 0) + (0 if f not in by else d(f)[1]))
        return memo[r]
    ds = {r: d(r) for r in by}
    leaves = {e["src_stage"] for e in pv["edges"] if e.get("pin") == "cland_tstart_in"}
    ids = {n["id"]: n["region"] for n in pv["nodes"]}
    lv = [ds[ids[i]] for i in leaves]
    kids = {}
    for e in pv["edges"]:
        if "src_stage" in e and e.get("signal") != "reset":
            kids[e["src_stage"]] = kids.get(e["src_stage"], 0) + 1
    return dict(max_depth=max(x[0] for x in lv), max_relays_on_path=max(x[1] for x in lv),
                max_loads=max(kids.values()) if kids else 0)


class Blocked(Grid):
    """relay rects taken so far + fixed die boxes (hard partitions, hard cores) no relay flop may overlap"""

    def __init__(self, boxes):
        super().__init__()
        self.fixed = Grid()
        self.fixed.B = 200.0
        for r in boxes:
            self.fixed.add(r)

    def hit(self, r):
        return super().hit(r) or self.fixed.hit(r)


def reset_relays(P, raw):
    """reset.die_relays for the wavefront hops over reset.hop_um (reset_tree.plan_die_relays); returns the report."""
    import reset_tree as RT
    W0 = RT.wf_plan(P)
    before = dict(max_release=W0["max_release"], long_hops=len(W0["long_hops"]), unreachable=len(W0["unreachable"]),
                  max_die_hop_um=W0["max_die_hop_um"])
    decl, rows = RT.plan_die_relays(P)
    if decl:
        raw.setdefault("reset", {})["die_relays"] = decl
    else:
        raw.get("reset", {}).pop("die_relays", None)
    P.reset["die_relays"] = decl
    P.__dict__.get("_reset_tree_cache", {}).pop("wf_plan", None)   # the solve is unchanged (it never reads die_relays)
    W1 = RT.wf_plan(P)
    after = dict(max_release=W1["max_release"], long_hops=len(W1["long_hops"]), unreachable=len(W1["unreachable"]),
                 max_die_hop_um=W1["max_die_hop_um"])
    added = {p: W1["parts"][p]["release"] - W0["parts"][p]["release"] for p in W1["parts"]}
    return dict(hop_um=RT.hop_um(P), step_um=RT.hop_um(P) - RT.MARGIN_UM, hops=len(rows),
                relays=sum(r["relays"] for r in rows), over_hard=[r["part"] for r in rows if r["over_hard"]],
                before=before, after=after, release_cycles_added_max_part=max(added.values() or [0]),
                max_release_added=after["max_release"] - before["max_release"],
                long_hops_after=W1["long_hops"][:20], rows=rows)


class Unplaced(RelayError):
    """--list-unplaced: START edges with no relay site after legs (jog legs included) and leaf cells; nothing is written for them"""

    def __init__(self, unplaced, rows, stats):
        super().__init__(f"{len(unplaced)} START edges have no relay site (listed in the report by position)")
        self.unplaced, self.rows, self.stats = unplaced, rows, stats


def plan(raw, side, skip_unplaced=False, trunks_doc=None, reset=True, leaf_limits=None, list_unplaced=False):
    raw, side = copy.deepcopy(raw), copy.deepcopy(side)
    P = S.Plan(raw)
    ln = raw["clock"]["landing_network"]
    pv = (ln.get("start_tree") or {}).get("provider")
    srows, before, after, chk, rewrite, rejected = [], None, None, None, None, set()
    regions = side["count_aligned"]["regions"]
    if pv is not None:
        before = depth_stats(pv)
        built = None
        if trunks_doc is not None and not any(n.get("kind") == "relay" for n in pv["nodes"]):
            stages, bsegs, meta = load_trunks(trunks_doc)
            rewrite = rewrite_provider(pv, stages)
            rewrite.update(clock_build=trunks_doc.get("clock_build"), plan_sha256=trunks_doc.get("plan_sha256"),
                           legs=len(bsegs), legs_detoured=sum(1 for lg in trunks_doc["legs"] if lg.get("detour_um")))
            built = (bsegs, meta, by_region(bsegs, meta))
            # the build identity goes to the report (start_tree keys are a closed declaration)
        elif trunks_doc is not None:
            _s, bsegs, meta = load_trunks(trunks_doc)
            built = (bsegs, meta, by_region(bsegs, meta))
        segs = trunks(pv) if built is None else built[0]
        leaves = None
        if built is not None and trunks_doc.get("leaf_cells") is not None and leaf_limits is not False:
            leaves = LeafPool(trunks_doc, **(leaf_limits or {}))
        unpl = [] if list_unplaced else None
        srows = start_relays(P, pv, regions, built, rejected, unplaced=unpl, leaves=leaves)
        if unpl:
            raise Unplaced(unpl, srows, _site_stats(pv))
        taken = Grid([tuple(n["rect_um"]) for n in pv["nodes"]])
    else:
        # existing-clock form (die_start_stages, no provider): no START relay step; monitor relays off hard boxes
        import reset_tree as RT
        segs, taken = None, Blocked(RT._die_hard_boxes(P))
    unplaced = [] if skip_unplaced else None
    mrows = mon_relays(P, ln, segs, taken, unplaced)
    if pv is not None:
        after = depth_stats(pv)
        if after["max_loads"] > MAX_LOADS:
            raise RelayError(f"provider stage drives {after['max_loads']} loads > {MAX_LOADS}")
        chk = SP.check(S.Plan(raw), pv)
        start = dict(edges=len(srows), relays=sum(r["relays"] for r in srows), before=before, after=after,
                     boot_cycles_added_max_path=after["max_relays_on_path"],
                     # count_align_plan --edge-pad input (MESO-RECONCILE-1: per start-tree edge PAD, keyed by child
                     # region): the bind re-derives n_nominal and K from it (K mod ring count width: data latency kept)
                     count_align_edge_pad={r["region"]: int(regions[r["region"]]["pad"]) for r in srows},
                     provider_check=dict(errors=chk["errors"][:20], n_errors=len(chk["errors"]),
                                         max_hop_um=chk["max_hop_um"], max_clock_access_um=chk["max_clock_access_um"]),
                     rows=srows)
    else:
        start = dict(edges=0, relays=0, boot_cycles_added_max_path=0, count_align_edge_pad={}, rows=[],
                     provider_check=dict(errors=[], n_errors=0),
                     skipped=f"no landing_network.start_tree.provider (form {(ln.get('start_tree') or {}).get('form')!r})")
    rep = dict(schema="opentallas.reach_relay_plan.v1", site_max_um=SITE_MAX, trigger_um=TRIGGER,
               start_trigger_um=START_TRIGGER, trunk_um=TRUNK, start=start,
               monitor=dict(bundles=len(mrows), relays=sum(r["relays"] for r in mrows),
                            edges=sum(r["edges"] for r in mrows), status_cycles_added_max=max([r["relays"] for r in mrows] or [0]),
                            unplaced=unplaced or [], rows=mrows),
               data_cycles_added=0)
    import reset_tree as RT
    if reset and RT.wavefront(P):
        rep["reset"] = reset_relays(P, raw)
    actual_raw_release = rep["reset"]["after"]["max_release"] if "reset" in rep else None
    boot_reprice = reprice_monitor_budget(side, mrows, actual_raw_release)
    if boot_reprice is not None:
        rep["monitor"]["boot_budget"] = boot_reprice
    if trunks_doc is not None and pv is not None:
        rep["built_clock"] = dict(rewrite=rewrite, rejected_region_sites=len(rejected),
                                  relays_src_side=sum(1 for n in pv["nodes"] if n.get("kind") == "relay" and n.get("clock_side") != "dst"),
                                  relays_dst_side=sum(1 for n in pv["nodes"] if n.get("kind") == "relay" and n.get("clock_side") == "dst"),
                                  rejected_edges=len({(a, b) for a, b, _r in rejected}),
                                  rejected_examples=sorted(rejected)[:10],
                                  max_relay_segment_um=max([max(r["hops_um"]) for r in srows] or [0]),
                                  **_site_stats(pv))
        # a relay hung on a leaf cell takes over that leaf's clock: the START windows are not the ones that were proved
        rep["built_clock"]["proof_required"] = ["start_windows"] if rep["built_clock"]["relays_on_leaf_cells"] else []
    return raw, side, rep


def _site_stats(pv):
    rl = [n for n in pv["nodes"] if n.get("kind") == "relay"]
    return dict(relays=len(rl), relays_on_jog_legs=sum(1 for n in rl if n.get("site_jog_um")),
                max_site_jog_um=max([n.get("site_jog_um", 0.0) for n in rl] or [0.0]),
                relays_on_leaf_cells=sum(1 for n in rl if n.get("leaf_cell")),
                leaf_cells_used=len({n["leaf_cell"] for n in rl if n.get("leaf_cell")}))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("plan")
    p.add_argument("sidecar")
    p.add_argument("--out-plan", required=True)
    p.add_argument("--out-sidecar", required=True)
    p.add_argument("--report", required=True)
    p.add_argument("--skip-unplaced-monitor", action="store_true",
                   help="leave a monitor bundle with no relay site unchanged (listed in report.monitor.unplaced; its "
                        "reach rows stay in the gates) instead of failing the step")
    p.add_argument("--cell-model", choices=G.MODELS, help="START relay row sizing (default: start_cell_geom's, 'real'); must equal the stage folder's cell_model")
    p.add_argument("--no-reset-relays", action="store_true",
                   help="leave reset.die_relays alone (no die reset relays on wavefront hops over reset.hop_um)")
    p.add_argument("--trunks", help="built clock trunk_nodes.json (opentallas.qc_trunk_nodes.v1): rewrite the provider "
                   "clock nodes from it and seat relays on its legs (same clock region as the source stage)")
    p.add_argument("--no-leaf-cells", action="store_true", help="do not hang relays on existing leaf cells (trunk_nodes leaf_cells)")
    p.add_argument("--leaf-max-sinks", type=int, help="lower the leaf sink limit (the file's leaf_rules.max_sinks is the ceiling)")
    p.add_argument("--leaf-max-load-ff", type=float, help="lower the leaf load limit in fF (the kit's own figure, when it is below the file's)")
    p.add_argument("--list-unplaced", action="store_true",
                    help="START edges with no site are listed by position in --report (start.unplaced) and nothing else is written; exit 3")
    a = ap.parse_args(argv)
    if a.cell_model:
        G.set_model(a.cell_model)
    lim = False if a.no_leaf_cells else dict(max_sinks=a.leaf_max_sinks, max_load_ff=a.leaf_max_load_ff)
    try:
        trunks_doc = json.loads(Path(a.trunks).read_text()) if a.trunks else None
        if trunks_doc is not None:
            check_trunks_binding(trunks_doc, hashlib.sha256(Path(a.plan).read_bytes()).hexdigest())
        raw, side, rep = plan(json.loads(Path(a.plan).read_text()), json.loads(Path(a.sidecar).read_text()),
                              a.skip_unplaced_monitor, trunks_doc, not a.no_reset_relays,
                              leaf_limits=lim, list_unplaced=a.list_unplaced)
    except Unplaced as ex:
        Path(a.report).write_text(json.dumps(dict(schema="opentallas.reach_relay_plan.v1", status="UNPLACED", start=dict(
            unplaced=ex.unplaced, n_unplaced=len(ex.unplaced), placed_edges=len(ex.rows), **ex.stats)), indent=1))
        print(f"reach_relay_plan: {ex}; placed {len(ex.rows)} edges ({ex.stats['relays']} relays, {ex.stats['relays_on_jog_legs']} on jog legs, "
              f"{ex.stats['relays_on_leaf_cells']} on leaf cells)", file=sys.stderr)
        return 3
    except RelayError as ex:
        print(f"reach_relay_plan: NOT PLACED: {ex}", file=sys.stderr)
        return 2
    Path(a.report).write_text(json.dumps(rep, indent=1))
    Path(a.out_plan).write_text(json.dumps(raw, indent=1))
    Path(a.out_sidecar).write_text(json.dumps(side, indent=1))
    s = rep["start"]
    st = s.get("skipped") or (f"{s['edges']} edges +{s['relays']} relays (depth {s['before']['max_depth']} -> "
                              f"{s['after']['max_depth']}, max +{s['boot_cycles_added_max_path']} boot cycles on a path, "
                              f"provider errors {s['provider_check']['n_errors']})")
    r = rep.get("reset")
    rs = "" if r is None else (f"; reset {r['hops']} hops +{r['relays']} die relays (long hops {r['before']['long_hops']} -> "
                               f"{r['after']['long_hops']}, max release {r['before']['max_release']} -> "
                               f"{r['after']['max_release']}, over_hard {len(r['over_hard'])})")
    bc = rep.get("built_clock") or {}
    if bc.get("proof_required"):
        print(f"reach_relay_plan: PROOF REQUIRED: {bc['relays_on_leaf_cells']} relays hang on {bc['leaf_cells_used']} existing leaf cells and take over their clock: "
              f"prove the START windows again on this result (fixed last step)", file=sys.stderr)
    print(f"reach_relay_plan: START {st}; monitor {rep['monitor']['bundles']} bundles +{rep['monitor']['relays']} relays, "
          f"{len(rep['monitor']['unplaced'])} unplaced {[u['bundle'] for u in rep['monitor']['unplaced']]}{rs}")
    return 1 if s["provider_check"]["n_errors"] or (r and (r["after"]["long_hops"] or r["after"]["unreachable"])) else 0


if __name__ == "__main__":
    raise SystemExit(main())
