#!/usr/bin/env python3
"""rowb_measure.py (KV-LANDREACH 11-29, FABLE-KV-PV-CLKRST Row B PVCUT-SEAM-ORDER, measure only).

For every cut-route pair measured by cutroute_stage (rep_<tag>.json rows: piece-a out bus o_X_p, its launch point = route[0]),
find the piece-b in bus (lane dst) and its readers in the piece-b bound RTL (BFS through soft cells / assigns until a hard core
instance or a u_bout_<Y> face register), then for every seam-pin position y along the shared edge (grid step) compute
    a(y) = routed distance launch_a -> seam(y)        (piece a, around its hard cores + halo)
    b(y) = max over sinks routed distance seam(y) -> sink box   (piece b)
and the wire_pipe stations n(a)+n(b), at the CURRENT pin y and at the best y (min stations, then min a+b).  Pins of one face
compete for slots: the report lists each bus's width and preferred y so a slot assignment rule can be drafted.
usage: rowb_measure.py PLAN REP_A.json BOUND_RTL_DIR --rt RT --out OUT.json [--grid 8.64] [--halo 4.32]"""
import argparse
import heapq
import json
import re
import sys
from pathlib import Path

INST = re.compile(r"^\s*(?:\(\*[^*]*\*\)\s*)?([A-Za-z_]\w*)\s*(#\s*\((?:[^()]|\([^()]*\))*\))?\s+(u_\w+)\s*\((.*?)\);", re.S | re.M)


def regs_of(mod, params):
    """register stages a soft cell adds on its data path (pad trunks / stations / relays); 0 = combinational or unknown"""
    if mod == "ot_dp_dly_keep":
        m = re.search(r"\.D\((\d+)\)", params or "")
        return int(m.group(1)) if m else 1
    if mod in ("ot_dp_st", "ot_dp_ste", "ot_dp_rrelay", "ot_dp_rrelay_nl") or mod.startswith("qkd_rlyi"):
        return 1
    return 0
PINX = re.compile(r"\.(\w+)\s*\(((?:[^()]|\([^()]*\))*)\)", re.S)
ASSIGN = re.compile(r"^\s*assign\s+([A-Za-z_]\w*)\s*(?:\[[^\]]*\])?\s*=\s*(.*?);", re.M | re.S)
IDENT = re.compile(r"[A-Za-z_]\w*")
OUTPIN = {"q", "eq", "o", "y", "z"}


def netlist(txt):
    """net -> list of (inst, module, out_nets) readers; assigns as pseudo instances"""
    rd = {}
    for m in INST.finditer(txt):
        mod, prm, inst, body = m.group(1), m.group(2), m.group(3), m.group(4)
        if mod in ("module", "assign", "wire", "input", "output"):
            continue
        ins, outs = set(), set()
        for pin, expr in PINX.findall(body):
            ids = set(IDENT.findall(expr))
            if pin in OUTPIN or any(i == f"w_{inst[2:]}_{pin}" for i in ids) or pin.startswith("out"):
                outs |= ids
            else:
                ins |= ids
        for n in ins:
            rd.setdefault(n, []).append((inst, mod, sorted(outs), regs_of(mod, prm)))
    for m in ASSIGN.finditer(txt):
        for n in set(IDENT.findall(m.group(2))):
            rd.setdefault(n, []).append(("assign", "assign", [m.group(1)], 0))
    return rd


def sinks_of(rd, net, cores, tgt, depth=80):
    """sinks reached from net -> {(kind, name): min register stages on the way} (registers credited, never crossed as wire)"""
    best = {net: 0}
    todo = [net]
    out = {}
    for _ in range(depth):
        nxt = []
        for n in todo:
            r0 = best[n]
            for inst, mod, outs, rg in rd.get(n, []):
                if inst in cores:
                    k = ("core", inst)
                    out[k] = min(out.get(k, 1 << 30), r0)
                    continue
                mb = re.fullmatch(r"u_bout_(\w+)", inst)
                if mb and mb.group(1) in tgt:
                    k = ("face", mb.group(1))
                    out[k] = min(out.get(k, 1 << 30), r0)
                    continue
                for o in outs:
                    if r0 + rg < best.get(o, 1 << 30):
                        best[o] = r0 + rg
                        nxt.append(o)
        todo = nxt
        if not todo:
            break
    return out


FLIP = {"R0": (0, 0), "MX": (0, 1), "MY": (1, 0), "R180": (1, 1)}


def to_die(Pc, p):
    (ox, oy), W, H, o = Pc
    fx, fy = FLIP[o]
    return (ox + (W - p[0] if fx else p[0]), oy + (H - p[1] if fy else p[1]))


def to_local(Pc, q):
    (ox, oy), W, H, o = Pc
    fx, fy = FLIP[o]
    x, y = q[0] - ox, q[1] - oy
    return (W - x if fx else x, H - y if fy else y)


class Grid:
    def __init__(self, W, H, cores, g, halo):
        self.W, self.H, self.g = W, H, g
        self.nx, self.ny = int(W / g) + 1, int(H / g) + 1
        self.blk = bytearray(self.nx * self.ny)
        for i in range(self.nx):
            for j in range(self.ny):
                x, y = i * g, j * g
                if any(r[0] - halo < x < r[2] + halo and r[1] - halo < y < r[3] + halo for r in cores):
                    self.blk[i * self.ny + j] = 1

    def cell(self, p):
        return (min(max(int(round(p[0] / self.g)), 0), self.nx - 1), min(max(int(round(p[1] / self.g)), 0), self.ny - 1))

    def field(self, srcs):
        """Dijkstra distance (um) from a set of source cells (sources always free)"""
        INF = float("inf")
        d = [INF] * (self.nx * self.ny)
        h = []
        for c in srcs:
            k = c[0] * self.ny + c[1]
            d[k] = 0.0
            h.append((0.0, c[0], c[1]))
        heapq.heapify(h)
        while h:
            dd, i, j = heapq.heappop(h)
            if dd > d[i * self.ny + j]:
                continue
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < self.nx and 0 <= b < self.ny:
                    k = a * self.ny + b
                    if self.blk[k] and (a, b) not in srcs:
                        continue
                    nd = dd + self.g
                    if nd < d[k]:
                        d[k] = nd
                        heapq.heappush(h, (nd, a, b))
        return d

    def box_cells(self, r):
        """cells on the ring just outside a core box (+halo)"""
        out = set()
        i0, j0 = self.cell((r[0], r[1]))
        i1, j1 = self.cell((r[2], r[3]))
        for i in range(max(i0 - 1, 0), min(i1 + 2, self.nx)):
            for j in range(max(j0 - 1, 0), min(j1 + 2, self.ny)):
                if not self.blk[i * self.ny + j]:
                    out.add((i, j))
        return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("rep")
    ap.add_argument("rtl_dir")
    ap.add_argument("--rt", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--grid", type=float, default=8.64)
    ap.add_argument("--halo", type=float, default=4.32)
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.rt) / "tools" / "die_plan"))
    import schema as S          # noqa: E402
    import check as C           # noqa: E402
    import wire_pipe as WP      # noqa: E402
    raw = json.loads(Path(a.plan).read_text())
    P = S.Plan(json.loads(Path(a.plan).read_text()))
    cal = WP.load_calib()
    rep = json.loads(Path(a.rep).read_text())
    parts = {r["name"]: r for r in raw["partitions"]}
    lanes = {l["id"]: l for l in raw["lanes"]}
    TT = raw["partition_types"]
    grids, nets, tgts = {}, {}, {}

    def grid(tn):
        if tn not in grids:
            T = TT[tn]
            cores = [[h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0], h["origin_um"][1] + h["outline_um"][1]]
                     for h in T.get("hard_cores") or []]
            grids[tn] = (Grid(T["outline_um"][0], T["outline_um"][1], cores, a.grid, a.halo),
                         {("u_" + h["inst"]): c for h, c in zip(T.get("hard_cores") or [], cores)})
        return grids[tn]

    def rtl(tn):
        if tn not in nets:
            f = Path(a.rtl_dir) / f"{tn}_part.sv"
            if not f.is_file():
                f = Path(a.rtl_dir) / f"{tn}.sv"
            nets[tn] = netlist(f.read_text()) if f.is_file() else None
        return nets[tn]

    def tgt(tn):
        if tn not in tgts:
            tgts[tn] = C._bus_targets(P, tn)
        return tgts[tn]

    out = []
    for ta, tr in rep["types"].items():
        for r in tr["rows"]:
            for lid in r["lanes"]:
                l = lanes[lid]
                p0, p1 = P.ports[l["ports"][0]], P.ports[l["ports"][-1]]
                pa, pb = p0["src"]["part"], p1["dst"]["part"]
                bb = p1["dst"]["bus"]
                tb = parts[pb]["type"]
                ent = dict(type_a=ta, part_a=pa, bus_a=r["bus"], bits=r["bits"], lane=lid, part_b=pb, type_b=tb, bus_b=bb)
                oa_, ob_ = parts[pa].get("orient", "R0"), parts[pb].get("orient", "R0")
                if oa_ not in FLIP or ob_ not in FLIP:
                    ent["skip"] = f"orient {oa_}/{ob_} (rotations not measured)"
                    out.append(ent)
                    continue
                Wa, Ha = TT[ta]["outline_um"]
                Wb, Hb = TT[tb]["outline_um"]
                A = (parts[pa]["origin_um"], Wa, Ha, oa_)
                B = (parts[pb]["origin_um"], Wb, Hb, ob_)
                if r["bus"] not in tgt(ta) or bb not in tgt(tb):
                    ent["skip"] = "bus window unknown"
                    out.append(ent)
                    continue
                pa_die = to_die(A, tgt(ta)[r["bus"]][1])
                pb_die = to_die(B, tgt(tb)[bb][1])
                xa0, xa1 = A[0][0], A[0][0] + Wa
                xb0, xb1 = B[0][0], B[0][0] + Wb
                if abs(xa1 - xb0) < 1e-3:
                    xs = xa1
                elif abs(xb1 - xa0) < 1e-3:
                    xs = xa0
                else:
                    ent["skip"] = "pieces not abutted on an E/W seam"
                    out.append(ent)
                    continue
                if abs(pa_die[0] - xs) > 1.0 or abs(pb_die[0] - xs) > 1.0:
                    ent["skip"] = f"seam pins not on the shared edge x={xs:.2f} (a {pa_die}, b {pb_die})"
                    out.append(ent)
                    continue
                ga, _ = grid(ta)
                gb, cb = grid(tb)
                launch = r["route"][0]
                fa = ga.field({ga.cell(launch)})
                net = rtl(tb)
                sk = sinks_of(net, f"{bb}_q", set(cb), tgt(tb)) if net else {}
                if not sk:
                    ent["skip"] = "no reader resolved in piece b"
                    out.append(ent)
                    continue
                fbs = []
                for (kind, nm), rg in sorted(sk.items()):
                    f = gb.field(gb.box_cells(cb[nm])) if kind == "core" else gb.field({gb.cell(tgt(tb)[nm][1])})
                    fbs.append((f, rg))
                y0 = max(A[0][1], B[0][1])
                y1 = min(A[0][1] + Ha, B[0][1] + Hb)
                best, cur = None, None
                ycur = pa_die[1]
                y = y0
                while y <= y1 + 1e-6:
                    la, lb = to_local(A, (xs, y)), to_local(B, (xs, y))
                    ca, cbb = ga.cell(la), gb.cell(lb)
                    da = fa[ca[0] * ga.ny + ca[1]]
                    nb, db = 0, 0.0
                    for f, rg in fbs:
                        d = f[cbb[0] * gb.ny + cbb[1]]
                        if d == float("inf"):
                            nb = None
                            break
                        db = max(db, d)
                        nb = max(nb, max(0, WP.stages_needed(d, cal) - rg))
                    if da != float("inf") and nb is not None:
                        na = WP.stages_needed(da, cal)
                        v = dict(y_die=round(y, 2), a_um=round(da, 1), b_um=round(db, 1), n_a=na, n_b=nb)
                        key = (na + nb, da + db)
                        if best is None or key < best[0]:
                            best = (key, v)
                        if cur is None or abs(y - ycur) < abs(cur[0] - ycur):
                            cur = (y, v)
                    y += a.grid
                ent.update(sinks={f"{k}:{n}": rg for (k, n), rg in sorted(sk.items())}, launch=launch, now=cur[1] if cur else None, best=best[1] if best else None)
                out.append(ent)
    Path(a.out).write_text(json.dumps(out, indent=1) + "\n")
    gain = [e for e in out if e.get("now") and e.get("best") and e["best"]["n_a"] + e["best"]["n_b"] < e["now"]["n_a"] + e["now"]["n_b"]]
    print(f"rowb_measure: {len(out)} cut legs, {sum(1 for e in out if 'skip' in e)} skipped, {len(gain)} gain >= 1 station by seam order")
    for e in out:
        if "skip" in e:
            print(f"  {e['type_a']:14s} {e['bus_a'][:40]:40s} SKIP {e['skip']}")
            continue
        n, b = e["now"], e["best"]
        print(f"  {e['type_a']:14s} {e['bus_a'][:40]:40s} W{e['bits']:<4} {e['lane']:6s} now y {n['y_die']:7.1f} a {n['a_um']:6.0f} b {n['b_um']:6.0f} "
              f"st {n['n_a']}+{n['n_b']} | best y {b['y_die']:7.1f} a {b['a_um']:6.0f} b {b['b_um']:6.0f} st {b['n_a']}+{b['n_b']} | sinks {len(e['sinks'])} regs_b {min(e['sinks'].values())}-{max(e['sinks'].values())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
