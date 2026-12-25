"""QC-TRANSPORT-FIX-3 11-08: bound-transport shape of the QC fabric and result stations (asbuilt.param_regen, opt-in).

Enabled only by asbuilt key qc_fabric_transport = true (the second QC switch): RTL defaults stay as built and a bind
without the key is unchanged.  Every value is derived from the bound depths of this plan (landed minus as-built per
crossing plus INNER intra-partition tree pads); nothing is a table.  Fail closed: an unreachable or non-uniform shape
raises (the bind reports PARAM_REGEN).

Fabric: a column head launches the 516-b corridor word; the Morton tree nodes of a cluster fault on any a/b valid
mismatch, so all tile return legs of a cluster must join on one edge.  N_PAD / S_PAD on qfd_dv_s5_xhead3 are the minimum
per-column head pads (per side, smallest total stages) that make every join of the near and far cluster of that side
balance.

Stations: E(r) = the stream arrival shift of the far S word.  SKEW_S / SKEW_N make the near word meet the far word in each
pair, HI_PAD delays the N pair sum so both pair sums meet (mode 1 and mode 2), and the region's result shifts by E(r).
RD_PAD / NB_PAD align r_d and nb_od at their shared-valid join (the valid comes from region 0 only).  NB_IN_PAD delays the
received neighbour word by E(r) - E(0) so that the mode-2 result keeps the same region shape as modes 0/1.  The bt_q return
needs no change when its lane shift equals E(r) - E(0); that is asserted.

BT_LAT (QC-RC97-BT2 11-24, rc97 registered btab read): a slice whose plan region hard cores pin param_wrap BT_LAT b != 1
(the st_a u_r0-u_r3 masters, e.g. sta_region_nb0_*_bt2) binds BT_LAT b on ALL EIGHT regions of the slice: the st_b
regions u_r4-u_r7 read the same btab (bt_qh) and their r_d joins ctl on region 0's r_v, so one value per slice is
required.  The +1 edge itself is the registered-read btab core (verilog define OT_BTAB_S4R on the slice's st_a type);
the hook fails closed when the define and BT_LAT 2 do not come together.  A plan without such a row binds unchanged.
QC-STA-BTLAT3 11-25: BT_LAT 3 = OT_BTAB_S4R + OT_BTAB_RQ (request-leg register at the SRAM stack, +2 edges on the round
trip); same slice-wide rule, fail closed on any other define / BT_LAT pairing."""

SLICES = ["W5", "W4", "W3", "W2", "W1", "W0", "E0", "E1", "E2", "E3", "E4", "E5"]
HOST = {(1, 0): (1, 0), (1, 1): (0, 1), (1, 2): (2, 0), (1, 3): (3, 1), (1, 4): (0, 2), (1, 5): (0, 3), (1, 6): (3, 2),
        (1, 7): (3, 3), (2, 0): (1, 1), (2, 1): (2, 1), (2, 2): (1, 3), (2, 3): (2, 3), (3, 0): (2, 2), (3, 1): (1, 2),
        (4, 0): (0, 0)}
NEAR = {"S": 1, "N": 2}
FAR = {"S": 0, "N": 3}
PORT = {"S": ".s_d", "N": ".n_d"}
SKEW0 = 14                       # as-built near->far line of the station
W_HEAD, W_HI, W_RD, W_NB = 516, 74, 64, 66
MAX_COLUMN_PAD = 9


class CtxView:
    """Bound depths from the binder: delta = landed - as-built over the bits of a port, one value required."""
    def __init__(self, ctx):
        self.ctx = ctx
        self.index = ctx.cell_index()
        self.memo = {}

    def _bits(self, path, port):
        if (path, port) not in self.memo:
            self.memo[(path, port)] = self.ctx.timing_depths(path, port)
        return self.memo[(path, port)]

    def _leafs(self, d):
        if d["kind"] in ("or", "and"):
            for x in d["inputs"]:
                yield from self._leafs(x)
        elif d["kind"] in ("intra", "crossing"):
            yield d

    def delta(self, path, port, bits=None):
        if path not in self.index:
            raise ValueError(f"{path}: no such leaf")
        view = self._bits(path, port)
        v = set()
        for i, d in view.items():
            if bits is None or bits[0] <= i <= bits[1]:
                v |= {x["landed_stages"] - x["asbuilt_stages"] for x in self._leafs(d)}
        if len(v) > 1:
            raise ValueError(f"{path}.{port}{bits or ''}: shifts {sorted(v)} (one value required)")
        return v.pop() if v else 0

    def hi_pad_targets(self):
        """FABLE-FIX-QC-N 11-17 (QC event N2): {station leaf path: HI_PAD} of every plan hard core whose param_wrap pins
        HI_PAD.  A hard master is built with that pad, so it is an input: derive() balances the pair sums with uniform
        head-column pads on the other side instead of asking for another master (N START: +1 on hc2->cws2 raised HI_PAD on
        44 st_a rows).  A plan whose masters already match needs k = 0 and binds the same RTL as before."""
        ctx = self.ctx
        pt = ctx.plan.get("partition_types") or {}
        out = {}
        for p in ctx.plan.get("partitions") or []:
            for hc in (pt.get(p["type"]) or {}).get("hard_cores") or []:
                hp = ((hc.get("param_wrap") or {}).get("params") or {}).get("HI_PAD")
                if hp is None:
                    continue
                hit = [ci for ci in (ctx.members.get(p["name"]) or []) if hc["inst"] in (ctx.rel_of(ci), "u_" + ctx.rel_of(ci))]
                if len(hit) != 1:
                    raise ValueError(f"HI_PAD hold {p['name']}: hard core {hc['inst']} binds {len(hit)} leaves (need 1)")
                out[ctx.F.cells[hit[0]].path] = int(hp)
        return out

    def bt_lat_st_b(self):
        """QC-START 12-24 (option Z): BT_LAT the st_b region cores (r4..r7, counted flat units) were BUILT with, from the plan key
        qc_bt_lat_st_b.  None (key absent) = legacy: one BT_LAT for all eight regions of the slice."""
        v = (self.ctx.plan or {}).get("qc_bt_lat_st_b")
        return None if v is None else int(v)

    def bt_lat_targets(self):
        """QC-RC97-BT2 11-24: {station leaf path: (BT_LAT, btab define level of its partition type: 0, 1 OT_BTAB_S4R,
        2 OT_BTAB_S4R + OT_BTAB_RQ)} of every
        plan hard core whose param_wrap pins BT_LAT; derive() binds that BT_LAT on all eight regions of the slice.
        A type with the define but no BT_LAT 2 region core is refused (a registered btab read with BT_LAT 1 consumers)."""
        ctx = self.ctx
        pt = ctx.plan.get("partition_types") or {}
        out = {}
        for p in ctx.plan.get("partitions") or []:
            t = pt.get(p["type"]) or {}
            dfs = t.get("verilog_defines") or []
            rq = "OT_BTAB_RQ" in dfs
            if rq and "OT_BTAB_S4R" not in dfs:
                raise ValueError(f"BT_LAT {p['name']}: type {p['type']} defines OT_BTAB_RQ without OT_BTAB_S4R")
            # QC-STA-BTLAT3 11-25: the define level = added btab edges (0 none, 1 OT_BTAB_S4R, 2 + OT_BTAB_RQ request leg)
            dfn = (2 if rq else 1) if "OT_BTAB_S4R" in dfs else 0
            bls = []
            for hc in t.get("hard_cores") or []:
                bl = ((hc.get("param_wrap") or {}).get("params") or {}).get("BT_LAT")
                if bl is None:
                    continue
                bls.append(int(bl))
                hit = [ci for ci in (ctx.members.get(p["name"]) or []) if hc["inst"] in (ctx.rel_of(ci), "u_" + ctx.rel_of(ci))]
                if len(hit) != 1:
                    raise ValueError(f"BT_LAT {p['name']}: hard core {hc['inst']} binds {len(hit)} leaves (need 1)")
                out[ctx.F.cells[hit[0]].path] = (int(bl), dfn)
            if dfn and dfn + 1 not in bls:
                raise ValueError(f"BT_LAT {p['name']}: type {p['type']} defines OT_BTAB_S4R{' + OT_BTAB_RQ' if rq else ''} "
                                 f"but no region core binds BT_LAT {dfn + 1}")
        return out

    def source(self, path, port):
        for d in self._bits(path, port).values():
            for x in self._leafs(d):
                return f"{x['source']}.{x['source_port']}"
        raise ValueError(f"{path}.{port}: no driver")


def _morton(i):
    c = r = 0
    for b in range(2):
        c |= ((i >> (2 * b)) & 1) << b
        r |= ((i >> (2 * b + 1)) & 1) << b
    return c, r


def start_shifts(view, s, k, pads):
    """Start shift of every tile of cluster k: head-column pad plus the column entry and tree-column landings."""
    cl = f"c16_{s}_{k}"
    src = view.source(f"{cl}.u_fab.u_x_0_0", "b_d")
    near = "u_xh" in src
    nb = None if near else int(src.split(".")[0].split("_")[-1])
    x = lambda c, name, rr: view.delta(f"{name}.u_fab.u_x_{c}_{rr}", "b_d")
    T = {}
    for c in range(4):
        for r in range(4):
            # QCRB3 12-25: every row entry b_d of the column chain (rows 1 and 3 are partition-internal: delta 0 unless an INNER row re-sizes them)
            v = x(c, cl, 0) if near else sum(x(c, f"c16_{s}_{nb}", q) for q in range(4)) + x(c, cl, 0)
            v += sum(x(c, cl, q) for q in range(1, r + 1))
            T[(c, r)] = v + pads[c]
    return T


def _cluster(view, s, k, pads):
    """Root shift and bad tree joins of cluster k, with per-column head pads."""
    cl = f"c16_{s}_{k}"
    T = start_shifts(view, s, k, pads)
    bad = []

    def out(lv, i):
        if lv == 0:
            return T[_morton(i)]
        h = HOST[(lv, i)]
        a = out(lv - 1, 2 * i) + view.delta(f"{cl}.u_t_{h[0]}_{h[1]}", "n_a")
        b = out(lv - 1, 2 * i + 1) + view.delta(f"{cl}.u_t_{h[0]}_{h[1]}", "n_b")
        if a != b:
            bad.append((lv, i, a, b))
        return max(a, b)

    return out(4, 0), bad


def _column_pads(view, s, side):
    import itertools
    near, far = NEAR[side], FAR[side]
    if PORT[side] not in view.source(f"c16_{s}_{near}.u_fab.u_x_0_0", "b_d"):
        raise ValueError(f"{s} {side}: cluster {near} is not the near cluster of this side")
    best = None
    for p in itertools.product(range(MAX_COLUMN_PAD + 1), repeat=4):
        if min(p) != 0 or (best is not None and sum(p) >= sum(best)):
            continue
        if not any(_cluster(view, s, k, p)[1] for k in (near, far)):
            best = p
    if best is None:
        raise ValueError(f"{s} {side}: no column pad up to {MAX_COLUMN_PAD} balances the tree")
    return best


def _heads(view, s, side):
    """column -> head leaf path, from the near cluster's column entries."""
    out = []
    for c in range(4):
        src = view.source(f"c16_{s}_{NEAR[side]}.u_fab.u_x_{c}_0", "b_d")
        if PORT[side] not in src or "u_xh" not in src:
            raise ValueError(f"{s} {side} column {c}: entry source {src} is not a head corridor")
        out.append(src.rsplit(".", 1)[0])
    return out


def derive(view):
    params, slices, flops = {}, {}, dict(head=0, hi=0, rd=0, nb_out=0, nb_in=0)
    targets = view.hi_pad_targets() if hasattr(view, "hi_pad_targets") else {}
    bt_targets = view.bt_lat_targets() if hasattr(view, "bt_lat_targets") else {}
    bt_b = view.bt_lat_st_b() if hasattr(view, "bt_lat_st_b") else None
    for s in SLICES:
        pads = {side: _column_pads(view, s, side) for side in "SN"}
        hold = None
        if targets:
            # HI_PAD = S far arrival - N far arrival.  A uniform pad k on all four head columns of one side moves both pair
            # words of that side by k (joins stay balanced, SKEW unchanged), so HI_PAD moves by k and nothing else in the
            # station changes.  One k for the whole slice is required (the heads are shared by its regions).
            sub = f"dvs_{s}.u_core.u_sub"
            need = set()
            for r in range(8):
                u = f"{sub}.u_r{r}"
                if u not in targets:
                    continue
                sh = _cluster(view, s, FAR["S"], pads["S"])[0] + view.delta(f"{sub}.u_frs", "rs_s", (514, 1027)) + view.delta(u, "rs_s_hi_p")
                nh = _cluster(view, s, FAR["N"], pads["N"])[0] + view.delta(f"{sub}.u_fn", "rs_n", (514, 1027)) + view.delta(u, "rs_n_hi_p")
                need.add(sh - nh - targets[u])
            if len(need) > 1:
                raise ValueError(f"{s}: HI_PAD hold needs different head pads per region {sorted(need)} (one value required)")
            k = need.pop() if need else 0
            if k:
                side = "N" if k > 0 else "S"
                pads[side] = tuple(p + abs(k) for p in pads[side])
                if max(pads[side]) > MAX_COLUMN_PAD:
                    raise ValueError(f"{s}: HI_PAD hold needs {side} column pads {pads[side]} above {MAX_COLUMN_PAD}")
            hold = dict(side=("N" if k > 0 else "S") if k else None, uniform_pad=abs(k))
        for side in "SN":
            for c, head in enumerate(_heads(view, s, side)):
                if pads[side][c]:
                    params.setdefault(head, {})[f"{side}_PAD"] = pads[side][c]
                    flops["head"] += pads[side][c] * W_HEAD
        root = {}
        for side in "SN":
            for k, kind in ((NEAR[side], "near"), (FAR[side], "far")):
                r, bad = _cluster(view, s, k, pads[side])
                if bad:
                    raise ValueError(f"{s} cluster {k}: joins still unbalanced {bad}")
                root[side + kind] = r
        sub = f"dvs_{s}.u_core.u_sub"
        lane = dict(SL=view.delta(f"{sub}.u_frs", "rs_s", (0, 513)), SH=view.delta(f"{sub}.u_frs", "rs_s", (514, 1027)),
                    NL=view.delta(f"{sub}.u_fn", "rs_n", (0, 513)), NH=view.delta(f"{sub}.u_fn", "rs_n", (514, 1027)))
        rows = {}
        for r in range(8):
            u = f"{sub}.u_r{r}"
            sl = root["Snear"] + lane["SL"] + view.delta(u, "rs_s_lo_p")
            sh = root["Sfar"] + lane["SH"] + view.delta(u, "rs_s_hi_p")
            nl = root["Nnear"] + lane["NL"] + view.delta(u, "rs_n_lo_p")
            nh = root["Nfar"] + lane["NH"] + view.delta(u, "rs_n_hi_p")
            for data, ctrl, bits in (("rs_s_lo_p", "rs_s_c_p", (0, 1)), ("rs_s_hi_p", "rs_s_c_p", (2, 3)),
                                     ("rs_n_lo_p", "rs_n_c_p", (0, 1)), ("rs_n_hi_p", "rs_n_c_p", (2, 3))):
                if view.delta(u, data) != view.delta(u, ctrl, bits):
                    raise ValueError(f"{u}: {ctrl}{bits} shift differs from {data}")
            if sh < nh:
                raise ValueError(f"{u}: N pair later than S pair ({nh} > {sh}); the pad belongs on the S sum")
            sks, skn = SKEW0 + sh - sl, SKEW0 + nh - nl
            if not (3 <= sks <= 27 and 3 <= skn <= 27):
                raise ValueError(f"{u}: skew {sks}/{skn} outside the delay-line range 3..27")
            rows[r] = dict(SKEW_S=sks, SKEW_N=skn, HI_PAD=sh - nh, E=sh)
            if u in targets and rows[r]["HI_PAD"] != targets[u]:
                raise ValueError(f"{u}: HI_PAD {rows[r]['HI_PAD']} after the hold, plan hard core has {targets[u]}")
        bts = {bt_targets[f"{sub}.u_r{r}"] for r in range(8) if f"{sub}.u_r{r}" in bt_targets}
        if len({b for b, _d in bts}) > 1:
            raise ValueError(f"{s}: region cores pin BT_LAT {sorted(bts)} (one value per slice required)")
        bt = None
        if bts and next(iter(bts))[0] != 1:
            bt = next(iter(bts))[0]
            # QC-STA-BTLAT3 11-25: BT_LAT 2 = OT_BTAB_S4R alone (registered read); BT_LAT 3 = OT_BTAB_S4R + OT_BTAB_RQ (request-leg
            # register at the SRAM stack too).  The define level of every st_a region core must equal BT_LAT - 1 (d is a bool
            # in older views: True == 1).
            if bt not in (2, 3) or not all(int(d) == bt - 1 for _b, d in bts):
                raise ValueError(f"{s}: BT_LAT {bt} needs BT_LAT 2 with OT_BTAB_S4R (registered btab read) or BT_LAT 3 with "
                                 f"OT_BTAB_S4R + OT_BTAB_RQ (request-leg register) on the st_a type")
        rd = [rows[r]["E"] + view.delta(f"{sub}.u_ctl", "r_d", (64 * r, 64 * r + 63)) for r in range(8)]
        if rd[0] != max(rd):
            raise ValueError(f"{s}: r_d of region 0 is not the latest; its r_v would need a pad")
        has_nb = _has_port(view, f"{sub}.u_r0", "nb_d_p")
        nbo = [rows[r]["E"] + view.delta(f"{sub}.u_fup", "l9_c", (64 * r, 64 * r + 63)) for r in range(8)] \
            if _has_port(view, f"{sub}.u_fup", "l9_c") else None
        if nbo and nbo[0] != max(nbo):
            raise ValueError(f"{s}: nb_od of region 0 is not the latest; its nb_oc would need a pad")
        nb0 = view.delta(f"{sub}.u_r0", "nb_d_p") if has_nb else 0
        bt0 = view.delta(f"{sub}.u_r0", "bt_q_p")
        for r in range(8):
            u = f"{sub}.u_r{r}"
            row = rows[r]
            row["RD_PAD"] = max(rd) - rd[r]
            row["NB_PAD"] = max(nbo) - nbo[r] if nbo else 0
            row["NB_IN_PAD"] = 0
            if has_nb:
                row["NB_IN_PAD"] = (row["E"] - rows[0]["E"]) - (view.delta(u, "nb_d_p") - nb0)
                if row["NB_IN_PAD"] < 0:
                    raise ValueError(f"{u}: neighbour word arrives later than the region shape needs")
            # round trip: a region is right when the bt return delay from its word to bt_q is BT_LAT + 1; relative to region 0 the
            # delay moves by (bt_q shift - region shift).  Legacy (bt_b None): one BT_LAT, so the two shifts must be equal.
            # QC-START 12-24 option Z: st_b regions (4..7) were built with BT_LAT bt_b, so they must differ by bt_b - BT_LAT(r0).
            want = (bt_b - (bt if bt is not None else 1)) if (bt_b is not None and r >= 4) else 0
            if (view.delta(u, "bt_q_p") - bt0) - (row["E"] - rows[0]["E"]) != want:
                raise ValueError(f"{u}: bt_q return shift differs from the region shift by "
                                 f"{(view.delta(u, 'bt_q_p') - bt0) - (row['E'] - rows[0]['E'])} (st_b BT_LAT {bt_b}, r0 BT_LAT {bt}, needs {want})")
            params[u] = {k: row[k] for k in ("SKEW_S", "SKEW_N", "HI_PAD", "NB_IN_PAD", "RD_PAD", "NB_PAD")}
            if bt_b is not None and r >= 4:
                params[u]["BT_LAT"] = bt_b
            elif bt is not None:
                params[u]["BT_LAT"] = bt
            flops["hi"] += row["HI_PAD"] * W_HI
            flops["rd"] += row["RD_PAD"] * W_RD
            flops["nb_out"] += row["NB_PAD"] * W_NB
            flops["nb_in"] += row["NB_IN_PAD"] * W_NB
        slices[s] = dict(column_pads=pads, roots=root, lanes=lane, regions=rows)
        if bt is not None:
            slices[s]["bt_lat"] = bt
        if hold is not None:
            slices[s]["hi_pad_hold"] = hold
    return params, dict(rule=__doc__.split("\n\n")[0], slices=slices, added_flops=flops, added_flops_total=sum(flops.values()))


def _has_port(view, path, port):
    if hasattr(view, "has_port"):
        return view.has_port(path, port)
    ctx = view.ctx
    return port in ctx.F.cells[view.index[path]].ports


def regen(ctx):
    if not ctx.ab.get("qc_fabric_transport"):
        return {}, None
    return derive(CtxView(ctx))
