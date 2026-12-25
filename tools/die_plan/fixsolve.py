"""FIXSOLVE: fixed-value solver for the QC fabric/station parameters (QC-START 12-24, COORD order).

Counted units are constants: their built parameter values (PARAM-MATCH-195 counted_value) are the targets.  Unknowns are
only land pads (die-side), expressed as overrides on the bound depths that qc_fabric_transport.derive() reads:
  head output pad   : delta of the NEAR cluster column entry  c16_<s>_<near>.u_fab.u_x_<c>_0.b_d  (all 516 bits)
  region N pad      : delta of <sub>.u_r<r>.rs_n_{lo,hi}_p and rs_n_c_p (bits 0..3), equal on all of them
  r_d data pad      : delta of <sub>.u_ctl.r_d bits 64r..64r+63
  nb_od data pad    : delta of <sub>.u_fup.l9_c bits 64r..64r+63
  nb_d_p input pad  : delta of <sub>.u_r<r>.nb_d_p
Each move is admissible only as the bench table allows (correction_table.json): HI_PAD built < die = N-pair inputs,
RD/NB data-only, NB built > die = control; BT_LAT is a hard per-slice condition and is never repaired outside.
The result is always re-checked by running the REAL derive() over the captured depths plus the pads.
"""
import json

HEAD_W = 516


def region_ports(sub, r):
    u = f"{sub}.u_r{r}"
    return [(u, "rs_n_lo_p", 0, 513), (u, "rs_n_hi_p", 0, 513), (u, "rs_n_c_p", 0, 3)]


# bits crossing one region input: rs_n_lo_p 64 + rs_n_hi_p 64 + rs_n_c_p 4 (the 514-bit pad range is wider than the port's landed members; 22,704 flops over 12 slices, measured from the r8 members)
REGION_N_BITS = 132


Z_KEEP = ("bt_q_p",)      # the one st_b input the relay must NOT delay: the bt return (x_st_a lane bt_q bundle, regions r4..r7)


def z_members(table, s):
    """r8 landing members whose sink is the st_b partition of slice s, minus the bt_q bundle (option Z relay set)"""
    return [m for m in (table or []) if m["sink_part"] == f"sl_{s}_st_b" and m["sink_port"] not in Z_KEEP]


ST_A = (0, 1, 2, 3)        # regions in st_a (counted-free derive params); st_b = 4..7


def rd_lift(pads, sub, n):
    """delay the r_d reference group at the ctl sink by n: r_d of the st_a regions and the control that follows region 0 (r_v, r_idx, r_last, fault)"""
    u = f"{sub}.u_ctl"
    add_pad(pads, (u, "r_d"), 0, 64 * len(ST_A) - 1, n)
    for port, hi_ in (("r_v", 0), ("r_idx", 7), ("r_last", 0), ("stn_fault", 0)):
        add_pad(pads, (u, port), 0, hi_, n)


def nb_lift(pads, sub, n):
    """delay the l9_c reference group at the fe sink by n: control (nb_oc, flt) and the data of the st_a regions"""
    k = (f"{sub}.u_fup", "l9_c")
    add_pad(pads, k, 0, 64 * len(ST_A) - 1, n)
    add_pad(pads, k, NB_CTRL[0], NB_CTRL[1], n)


def add_pad(pads, key, lo, hi, a):
    pads.setdefault(key, []).append((lo, hi, a))


class Solver:
    def __init__(self, Q, V, cap, table, z_relay=False, z_delay=2):
        self.Q, self.V, self.cap, self.table = Q, V, cap, table
        # option Z (COORD 12-24): st_b regions keep their built BT_LAT 1 while st_a is 3; the die delays every st_b input except bt_q by
        # z_delay (= 3 - 1) so the bt return arrives bt_q-earlier relative to the region data (T = BT_LAT + 1 for both).  `table` = the r8
        # landing members.
        self.z_relay, self.z_delay = z_relay, z_delay
        self.bt = None   # None = plan pins as captured; {} = plan follows the built BT_LAT 1 (no btab define, no pin row)

    def view(self, pads, hi=None):
        return self.V.CapView(self.cap, pads=pads, hi_targets=hi, bt_targets=self.bt, bt_st_b=(1 if self.z_relay else None))

    def solve_slice(self, s, counted, pin_counted=True):
        """counted: {'heads': {c: {'S_PAD':n,'N_PAD':n}}, 'regions': {r: {'HI_PAD':..,'RD_PAD':..,'NB_PAD':..,'NB_IN_PAD':..,'BT_LAT':..}}}
        keys missing/None = unknown (free).  Returns dict(pads, hi_targets, moves, unsolved)."""
        Q = self.Q
        sub = f"dvs_{s}.u_core.u_sub"
        pads, moves, unsolved = {}, [], []
        if self.z_relay:
            # option Z: delay every st_b input of this slice except the bt_q bundle by z_delay (die landing pads on the st_b sinks)
            z = z_members(self.table, s)
            if not z:
                unsolved.append(dict(unit=f"{s} st_b", param="BT_LAT", rule="option Z needs the r8 landing members of the st_b partition"))
            for m in z:
                for lo, hi_ in m["sink_bits"]:
                    add_pad(pads, (m["sink"], m["sink_port"]), lo, hi_, self.z_delay)
            moves.append(dict(kind="st_b_z_relay", stages=self.z_delay, members=len(z), bits=sum(b - a + 1 for m in z for a, b in m["sink_bits"]),
                              ports=sorted({m["sink_port"] for m in z})))
        hi = dict(self.cap["hi"])
        reg = counted.get("regions", {})
        # pin the plan's HI_PAD hard-core pins to the counted values (a plan row, not a counted unit)
        if pin_counted:
            for r, v in reg.items():
                u = f"{sub}.u_r{r}"
                if u in hi and v.get("HI_PAD") is not None:
                    hi[u] = int(v["HI_PAD"])
        # 1. head columns.  derive's head pad of column c is p_c = Q_c - a_c - min(Q - a) (Q = the tree's required column
        #    offset, a = extra land pad at the near cluster column entry u_x_c_0, which shifts column c in BOTH clusters), plus the
        #    uniform hold k on the N side.  Closed form: a_c = (bal0_c - tgt_c) - min over specified columns; tgt = counted - k.
        near = {"S": Q.NEAR["S"], "N": Q.NEAR["N"]}
        want = {c: counted.get("heads", {}).get(c, {}) for c in range(4)}
        base = self.view(pads, hi)
        kc = None
        for side in "SN":
            w = {c: want[c].get(f"{side}_PAD") for c in range(4) if want[c].get(f"{side}_PAD") is not None}
            if not w:
                continue
            bal0 = Q._column_pads(base, s, side)
            m = min(w.values())
            k = m if side == "N" else 0            # the uniform hold lives on the N side (S needs no hold, k < 0 is not handled)
            if side == "S" and m > 0:
                k = 0
            tgt = {c: v - k for c, v in w.items()}
            diff = {c: bal0[c] - tgt[c] for c in tgt}
            mm = min(diff.values())
            freeb = [bal0[c] for c in range(4) if c not in diff]
            C = min([mm] + freeb)                    # derive re-normalises to min pad 0: free columns may not drop below it
            if min(tgt.values()) != 0:
                unsolved.append(dict(unit=f"{s} {side} heads", param=f"{side}_PAD", counted=sorted(set(w.values())),
                                     rule="counted pads have no zero column after the uniform hold: needs a hold on this side"))
            av = {c: (diff[c] - C if c in diff else 0) for c in range(4)}
            if side == "N":
                kc = k
            cl = f"c16_{s}_{near[side]}"
            for c in range(4):
                if av[c] > 0:
                    add_pad(pads, (f"{cl}.u_fab.u_x_{c}_0", "b_d"), 0, HEAD_W - 1, av[c])
                    moves.append(dict(kind="head_column_entry_pad", side=side, column=c, stages=av[c], width=HEAD_W))
        view = self.view(pads, hi)
        spad = Q._column_pads(view, s, "S"); npad = Q._column_pads(view, s, "N")
        sub_s = self.Q.FAR["S"]
        def sh_nh(r, extra=None):
            u = f"{sub}.u_r{r}"
            v = self.view(pads, hi)
            sh = Q._cluster(v, s, Q.FAR["S"], spad)[0] + v.delta(f"{sub}.u_frs", "rs_s", (514, 1027)) + v.delta(u, "rs_s_hi_p")
            nh = Q._cluster(v, s, Q.FAR["N"], npad)[0] + v.delta(f"{sub}.u_fn", "rs_n", (514, 1027)) + v.delta(u, "rs_n_hi_p")
            return sh, nh
        regions = sorted(reg)
        # target arrival difference per region; counted HI_PAD h_r:  HI_r = sh - nh - dN_r - k (k = hold pad) = h_r
        dn = {}
        for r in regions:
            h = reg[r].get("HI_PAD")
            if h is None:                      # counted value unknown: the plan master's own HI_PAD (traced 15..18) is the target
                h = hi.get(f"{sub}.u_r{r}")
            if h is None:
                continue
            sh, nh = sh_nh(r)
            have = sh - nh - (kc or 0)
            dn[r] = have - h          # pad N-pair inputs of region r by this much
        # pinned regions fix k: need = sh - nh - dN - pin must equal kc; only dN differences between pinned regions matter
        for r, v in dn.items():
            if v < 0:
                unsolved.append(dict(unit=f"{s} region {r}", param="HI_PAD", counted=reg[r]["HI_PAD"], die=reg[r]["HI_PAD"] + v,
                                     rule="counted HI_PAD larger than the die arrival difference: not fixable on the N side (bench: not tested)"))
        for r, v in dn.items():
            if v > 0:
                for (u, port, lo, hi_) in region_ports(sub, r):
                    add_pad(pads, (u, port), lo, hi_, v)
                moves.append(dict(kind="region_N_pad", region=r, stages=v, width=REGION_N_BITS))
        # 3. RD / NB / NB_IN: run the real derive() once, then delay exactly the signal group the bench allows
        lifts = {"rd": 0, "nb": 0}
        while True:
            try:
                params, rec = Q.derive(self.view(pads, hi))
                break
            except ValueError as e:
                msg = str(e)
                # option Z: the delayed st_b regions return r_d / nb_od later than region 0: derive wants region 0 latest, so lift the
                # reference (region 0's output die pad) by one and retry
                kind = "rd" if "r_d of region 0 is not the latest" in msg else "nb" if "nb_od of region 0 is not the latest" in msg else None
                if not (self.z_relay and kind) or lifts[kind] >= 8:
                    unsolved.append(dict(unit=s, param="derive", rule=f"derive refuses the head/N stage: {e}"))
                    return dict(pads=pads, hi=hi, moves=moves, unsolved=unsolved, k=kc)
                (rd_lift if kind == "rd" else nb_lift)(pads, sub, 1)
                lifts[kind] += 1
        for kind, n in lifts.items():
            if n:
                moves.append(dict(kind=f"{kind}_reference_lift", regions=list(ST_A), stages=n, width=(64 * len(ST_A) + 11 if kind == "rd" else 64 * len(ST_A) + 2),
                                  why="region 0 output must be the latest (derive rule): the st_a reference group and its control follow"))
        nb_lag = {}
        if self.z_relay:
            # option Z: the delayed st_b regions return r_d later, so a built RD_PAD (RD die pad = max over regions - own) can exceed the die
            # value.  Pads only delay, so lift the REFERENCE: delay region 0's r_d (the latest by derive's rule) by the shortfall; every
            # other region's die pad grows by the same amount and the counted regions then land exactly.
            short = max([reg[r]["RD_PAD"] - params[f"{sub}.u_r{r}"]["RD_PAD"] for r in regions
                         if reg[r].get("RD_PAD") is not None] + [0])
            if short > 0:
                rd_lift(pads, sub, short)
                moves.append(dict(kind="rd_reference_lift", regions=list(ST_A), stages=short, width=64 * len(ST_A) + 11,
                                  why="built RD_PAD above the die value"))
                try:
                    params, rec = Q.derive(self.view(pads, hi))
                except ValueError as e:
                    unsolved.append(dict(unit=s, param="derive", rule=f"derive refuses after the RD reference lift: {e}"))
                    return dict(pads=pads, hi=hi, moves=moves, unsolved=unsolved, k=kc)
        for r in regions:
            u = f"{sub}.u_r{r}"
            got = params[u]
            for p, port_key in (("RD_PAD", ("u_ctl", "r_d")), ("NB_PAD", ("u_fup", "l9_c")), ("NB_IN_PAD", None)):
                c = reg[r].get(p)
                if c is None:
                    continue
                diff = got[p] - c
                if diff == 0:
                    continue
                if diff < 0:
                    if p == "NB_PAD":
                        # built LATER than the die (counted NB_PAD > die): the die cannot make the built st_b data earlier, so the
                        # rest of the l9_c word (control + every NOT-lagging region's data) is delayed by the same amount
                        nb_lag[r] = -diff
                    else:
                        unsolved.append(dict(unit=f"{s} region {r}", param=p, counted=c, die=got[p], rule="built value larger than the die value: no bench-proven outside move"))
                    continue
                if p == "NB_IN_PAD":
                    add_pad(pads, (u, "nb_d_p"), 0, 513, diff)
                    moves.append(dict(kind="nb_in_pad", region=r, stages=diff, width=66, bench="NOT BENCHED"))
                else:
                    path = f"{sub}.{port_key[0]}"
                    add_pad(pads, (path, port_key[1]), 64 * r, 64 * r + 63, diff)
                    moves.append(dict(kind=("rd_data_pad" if p == "RD_PAD" else "nb_od_data_pad"), region=r, stages=diff, width=64 if p == "RD_PAD" else 66))
        if nb_lag:
            if len(set(nb_lag.values())) > 1:
                unsolved.append(dict(unit=s, param="NB_PAD", counted=sorted(nb_lag.items()),
                                     rule="regions are built later than the die by different amounts: one uniform l9_c lag required"))
            else:
                d = next(iter(nb_lag.values()))
                keep = [r for r in range(8) if r not in nb_lag]
                for r in keep:
                    add_pad(pads, (f"{sub}.u_fup", "l9_c"), 64 * r, 64 * r + 63, d)
                add_pad(pads, (f"{sub}.u_fup", "l9_c"), NB_CTRL[0], NB_CTRL[1], d)
                moves.append(dict(kind="nb_word_pad_non_lagging", regions=keep, lagging=sorted(nb_lag), stages=d,
                                  width=64 * len(keep) + NB_CTRL[1] - NB_CTRL[0] + 1,
                                  note="whole l9_c word except the lagging regions' data, delayed in the landing (die glue); downstream follows the "
                                       f"{d}-edge stream lag (bench: absorbed by the c8/c9 counter buffer)"))
        bad = check_nb_control_lane(pads, sorted(set(nb_lag) | (set(range(4, 8)) if lifts["nb"] else set())), sub)
        if bad:
            unsolved.append(dict(unit=s, param="NB_PAD", rule=bad))
        return dict(pads=pads, hi=hi, moves=moves, unsolved=unsolved, k=kc)


NB_CTRL = (512, 513)        # l9_c control bits (nb_oc + flt), driven by region 0 and shared by all eight regions


def check_nb_control_lane(pads, lagging, sub):
    """Refuse a control move on the shared l9_c lane unless every region that is NOT lagging gets the same pad: the control
    is shared by all eight regions, so delaying it alone (or with only some regions) puts already aligned regions late.
    Returns an error text or ''."""
    key = (f"{sub}.u_fup", "l9_c")
    cov = {}
    for lo, hi_, a in pads.get(key, []):
        for b in range(lo, hi_ + 1):
            cov[b] = cov.get(b, 0) + a
    ctrl = {cov.get(b, 0) for b in range(NB_CTRL[0], NB_CTRL[1] + 1)}
    if ctrl == {0}:
        return ""
    if len(ctrl) != 1:
        return f"control bits carry different pads {sorted(ctrl)}"
    d = ctrl.pop()
    for r in range(8):
        got = {cov.get(b, 0) for b in range(64 * r, 64 * r + 64)}
        want = 0 if r in lagging else d
        if got != {want}:
            return (f"control pad {d} on the shared l9_c lane: region {r} data carries {sorted(got)}, needs {want} "
                    f"({'lagging region' if r in lagging else 'aligned region would arrive late'})")
    return ""


def derive_check(Q, V, cap, pads, hi, counted_by_unit):
    """run the real derive() over capture+pads; returns (params, record) or raises (the bind would report PARAM_REGEN)"""
    return Q.derive(V.CapView(cap, pads=pads, hi_targets=hi))
