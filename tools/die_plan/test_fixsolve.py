"""FIXSOLVE tests: solver closed forms against a stub of qc_fabric_transport (same interface derive() has on CtxView/CapView).

The stub derive() is a linear model of the real one: pad(side,c) = Q_c - a_c - min(Q - a) with a_c the delta of the near cluster
column entry; HI_PAD = sh - nh; RD/NB/NB_IN = built value - the land pad of their port.  Scenarios take (F, V) so the mutate
guards (test_fixsolve_mutate.py) can run them against a deliberately broken copy of fixsolve.py."""
import json, os, sys, tempfile, types, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixsolve as F0
import fixsolve_view as V0
import fixsolve_run as R0

S = "E0"
SUB = f"dvs_{S}.u_core.u_sub"
QC = {"S": (2, 0, 3, 1), "N": (1, 0, 2, 4)}
HI_BASE, RD_BASE, NB_BASE, NBIN_BASE = 5, 4, 3, 2


def _leaf(landed=0, built=0):
    return {"kind": "intra", "landed_stages": landed, "asbuilt_stages": built, "source": "x", "source_port": "o"}


def make_cap(hi_base=HI_BASE, rd=RD_BASE, nb=NB_BASE, nbin=NBIN_BASE):
    bits = {}
    for side, near in (("S", 0), ("N", 1)):
        for c in range(4):
            bits[f"c16_{S}_{near}.u_fab.u_x_{c}_0|b_d"] = [(0, 515, _leaf())]
    bits[f"{SUB}.u_frs|rs_s"] = [(0, 1027, _leaf(hi_base, 0))]      # sh - nh = hi_base
    bits[f"{SUB}.u_fn|rs_n"] = [(0, 1027, _leaf())]
    for r in range(8):
        u = f"{SUB}.u_r{r}"
        for p in ("rs_s_hi_p", "rs_n_hi_p", "rs_n_lo_p", "nb_d_p"):
            bits[f"{u}|{p}"] = [(0, 513, _leaf())]
        bits[f"{u}|rs_n_c_p"] = [(0, 3, _leaf())]
    bits[f"{SUB}.u_ctl|r_d"] = [(0, 511, _leaf())]
    bits[f"{SUB}.u_fup|l9_c"] = [(0, 511, _leaf())]
    return dict(bits=bits, hi={f"{SUB}.u_r{r}": hi_base for r in range(8)}, bt={}, has_port={}, source={},
                base=dict(rd=rd, nb=nb, nbin=nbin))


class StubQ:
    NEAR = {"S": 0, "N": 1}
    FAR = {"S": 1, "N": 0}
    SLICES = [S]

    @staticmethod
    def _a(view, side, c):
        return view.delta(f"c16_{S}_{StubQ.NEAR[side]}.u_fab.u_x_{c}_0", "b_d")

    @staticmethod
    def _column_pads(view, s, side):
        v = [QC[side][c] - StubQ._a(view, side, c) for c in range(4)]
        m = min(v)
        return tuple(x - m for x in v)

    @staticmethod
    def _cluster(view, s, k, pads):
        return 10, []

    @staticmethod
    def derive(view):
        base = view.cap["base"]
        params = {}
        for side in "SN":
            for c, p in enumerate(StubQ._column_pads(view, S, side)):
                if p:
                    params.setdefault(f"{SUB}.u_xh{c}", {})[f"{side}_PAD"] = p
        for r in range(8):
            u = f"{SUB}.u_r{r}"
            sh = view.delta(f"{SUB}.u_frs", "rs_s", (514, 1027)) + view.delta(u, "rs_s_hi_p")
            nh = view.delta(f"{SUB}.u_fn", "rs_n", (514, 1027)) + view.delta(u, "rs_n_hi_p")
            row = dict(HI_PAD=sh - nh,
                       RD_PAD=base["rd"] - view.delta(f"{SUB}.u_ctl", "r_d", (64 * r, 64 * r + 63)),
                       NB_PAD=base["nb"] - view.delta(f"{SUB}.u_fup", "l9_c", (64 * r, 64 * r + 63)),
                       NB_IN_PAD=base["nbin"] - view.delta(u, "nb_d_p"))
            params[u] = row
        return params, {}


def solve(F, V, counted, cap=None):
    cap = cap or make_cap()
    sol = F.Solver(StubQ, V, cap, None)
    sol.bt = {}
    r = sol.solve_slice(S, counted)
    params, _ = StubQ.derive(V.CapView(cap, pads=r["pads"], hi_targets=r["hi"], bt_targets={}))
    return r, params


def heads(side, tgt):
    return {c: {f"{side}_PAD": v} for c, v in enumerate(tgt)}


def sc_head_columns(F, V):
    r, params = solve(F, V, {"heads": heads("S", (1, 0, 2, 0)), "regions": {}})
    assert not r["unsolved"], r["unsolved"]
    for c, v in enumerate((1, 0, 2, 0)):
        assert params.get(f"{SUB}.u_xh{c}", {}).get("S_PAD", 0) == v, (c, params)
    assert {(m["column"], m["stages"]) for m in r["moves"]} == {(0, 1), (2, 1), (3, 1)}, r["moves"]


def sc_head_free_column_floor(F, V):
    # column 1 (the zero column of QC S) has no counted pad: derive re-normalises to min pad 0, so the others may not drop
    c = {"heads": {0: {"S_PAD": 0}, 2: {"S_PAD": 1}, 3: {"S_PAD": 0}}, "regions": {}}
    r, params = solve(F, V, c)
    assert not r["unsolved"]
    for col, v in ((0, 0), (2, 1), (3, 0)):
        assert params.get(f"{SUB}.u_xh{col}", {}).get("S_PAD", 0) == v, (col, params)


def sc_head_no_zero_column(F, V):
    r, _ = solve(F, V, {"heads": {c: {"N_PAD": 2 + c} for c in range(4)}, "regions": {}})
    # counted pads with no zero column need a hold on N: k absorbs min; S has none
    assert r["k"] == 2 and not r["unsolved"], r
    r, _ = solve(F, V, {"heads": {c: {"S_PAD": 2 + c} for c in range(4)}, "regions": {}})
    assert any("no zero column" in u["rule"] for u in r["unsolved"]), r["unsolved"]


def sc_region_n_pad(F, V):
    r, params = solve(F, V, {"heads": {}, "regions": {2: {"HI_PAD": 3}}})
    assert not r["unsolved"], r["unsolved"]
    assert params[f"{SUB}.u_r2"]["HI_PAD"] == 3
    mv = [m for m in r["moves"] if m["kind"] == "region_N_pad"]
    assert mv == [dict(kind="region_N_pad", region=2, stages=HI_BASE - 3, width=132)], mv
    assert params[f"{SUB}.u_r1"]["HI_PAD"] == HI_BASE


def sc_hi_larger_than_die(F, V):
    r, _ = solve(F, V, {"heads": {}, "regions": {0: {"HI_PAD": HI_BASE + 2}}})
    assert [u["param"] for u in r["unsolved"]] == ["HI_PAD"], r["unsolved"]
    assert not r["moves"]


def sc_rd_nb_nbin(F, V):
    c = {"heads": {}, "regions": {5: {"RD_PAD": 1, "NB_PAD": 1, "NB_IN_PAD": 0}}}
    r, params = solve(F, V, c)
    assert not r["unsolved"], r["unsolved"]
    p = params[f"{SUB}.u_r5"]
    assert (p["RD_PAD"], p["NB_PAD"], p["NB_IN_PAD"]) == (1, 1, 0), p
    kinds = {m["kind"]: m for m in r["moves"]}
    assert kinds["rd_data_pad"]["stages"] == RD_BASE - 1 and kinds["rd_data_pad"]["width"] == 64
    assert kinds["nb_od_data_pad"]["stages"] == NB_BASE - 1 and kinds["nb_od_data_pad"]["width"] == 66
    assert kinds["nb_in_pad"]["stages"] == NBIN_BASE and kinds["nb_in_pad"]["bench"] == "NOT BENCHED"
    # only region 5 bits are padded: region 4 is untouched
    assert params[f"{SUB}.u_r4"]["RD_PAD"] == RD_BASE


def _cov(pads, bits):
    key = (f"{SUB}.u_fup", "l9_c")
    return {b: sum(a for lo, hi, a in pads.get(key, []) if lo <= b <= hi) for b in bits}


def sc_nb_built_later(F, V):
    # region 4 (st_b) built 2 later than the die: the die delays the whole rest of the l9_c word (control + regions 0-3,5-7) by 2
    r, _ = solve(F, V, {"heads": {}, "regions": {4: {"NB_PAD": NB_BASE + 2}}})
    assert not r["unsolved"], r["unsolved"]
    mv = r["moves"]
    assert len(mv) == 1 and mv[0]["kind"] == "nb_word_pad_non_lagging" and mv[0]["stages"] == 2, mv
    assert mv[0]["lagging"] == [4] and mv[0]["regions"] == [0, 1, 2, 3, 5, 6, 7] and mv[0]["width"] == 64 * 7 + 2, mv
    c = _cov(r["pads"], range(0, 514))
    assert all(c[b] == 2 for b in list(range(0, 256)) + list(range(320, 512)) + [512, 513]), "aligned data/control not delayed"
    assert all(c[b] == 0 for b in range(256, 320)), "lagging region data must not be delayed"


def sc_nb_control_lane_refused(F, V):
    # E5 as emitted before: control alone (or control + only some regions) delayed on the lane shared by all eight regions
    sub = SUB
    ctrl_only = {(f"{sub}.u_fup", "l9_c"): [(512, 513, 2)]}
    assert F.check_nb_control_lane(ctrl_only, [4, 5, 6, 7], sub), "control-only move must be refused"
    some = {(f"{sub}.u_fup", "l9_c"): [(512, 513, 2), (0, 63, 2)]}
    assert F.check_nb_control_lane(some, [4, 5, 6, 7], sub), "move missing aligned regions 1-3 must be refused"
    full = {(f"{sub}.u_fup", "l9_c"): [(512, 513, 2), (0, 255, 2)]}
    assert F.check_nb_control_lane(full, [4, 5, 6, 7], sub) == "", F.check_nb_control_lane(full, [4, 5, 6, 7], sub)
    assert F.check_nb_control_lane({}, [4], sub) == ""


def sc_rd_built_larger(F, V):
    r, _ = solve(F, V, {"heads": {}, "regions": {4: {"RD_PAD": RD_BASE + 1}}})
    assert [u["param"] for u in r["unsolved"]] == ["RD_PAD"], r["unsolved"]


def sc_hi_pin_follows_counted(F, V):
    r, _ = solve(F, V, {"heads": {}, "regions": {3: {"HI_PAD": 2}}})
    assert r["hi"][f"{SUB}.u_r3"] == 2 and r["hi"][f"{SUB}.u_r0"] == HI_BASE


def sc_unknown_counted_hi_keeps_plan_master(F, V):
    # st_a: counted HI_PAD unknown (scan artefact 0): the plan master's own HI_PAD is the target, so region 0 gets its N pad
    cap = make_cap()
    cap["hi"][f"{SUB}.u_r0"] = HI_BASE - 2
    r, params = solve(F, V, {"heads": {}, "regions": {0: {}}}, cap)
    assert not r["unsolved"], r["unsolved"]
    assert params[f"{SUB}.u_r0"]["HI_PAD"] == HI_BASE - 2, params[f"{SUB}.u_r0"]
    assert [m for m in r["moves"] if m["kind"] == "region_N_pad"] == [dict(kind="region_N_pad", region=0, stages=2, width=132)]


SOLVER_SCENARIOS = [sc_unknown_counted_hi_keeps_plan_master, sc_head_columns, sc_head_free_column_floor, sc_head_no_zero_column, sc_region_n_pad, sc_hi_larger_than_die,
                    sc_rd_nb_nbin, sc_nb_built_later, sc_nb_control_lane_refused, sc_rd_built_larger, sc_hi_pin_follows_counted]


def _zmembers():
    def m(i, part, port, bits):
        return dict(id=i, sink=f"{SUB}.u_{part}", sink_part=f"sl_{S}_{part}", sink_port=port, sink_bits=[bits])
    return [m("a", "st_b", "bt_q_p", [0, 31]), m("b", "st_b", "rs_s_lo_p", [0, 63]), m("c", "st_b", "cfg_v_p", [0, 0]),
            m("d", "st_a", "rs_s_lo_p", [0, 63]), m("e", "st_b", "nb_c_p", [0, 1])]


def sc_z_relay_members(F, V):
    # option Z: every st_b input of the slice except the bt_q bundle; st_a inputs are not touched
    z = F.z_members(_zmembers(), S)
    assert sorted(m["id"] for m in z) == ["b", "c", "e"], z
    assert F.z_members(_zmembers(), "W3") == []


def sc_z_relay_pads(F, V):
    cap = make_cap()
    sol = F.Solver(StubQ, V, cap, _zmembers(), z_relay=True)
    sol.bt = {}
    r = sol.solve_slice(S, {"heads": {}, "regions": {}})
    p = r["pads"]
    assert p[(f"{SUB}.u_st_b", "rs_s_lo_p")] == [(0, 63, 2)] and p[(f"{SUB}.u_st_b", "cfg_v_p")] == [(0, 0, 2)], p
    assert (f"{SUB}.u_st_b", "bt_q_p") not in p, "bt_q must stay undelayed"
    mv = [m for m in r["moves"] if m["kind"] == "st_b_z_relay"]
    assert len(mv) == 1 and mv[0]["stages"] == 2 and mv[0]["members"] == 3 and mv[0]["bits"] == 67, mv


def sc_z_relay_missing_table_unsolved(F, V):
    sol = F.Solver(StubQ, V, make_cap(), [], z_relay=True)
    sol.bt = {}
    r = sol.solve_slice(S, {"heads": {}, "regions": {}})
    assert [u["param"] for u in r["unsolved"]] == ["BT_LAT"], r["unsolved"]


def sc_z_view_exposes_st_b_bt_lat(F, V):
    cap = make_cap()
    assert V.CapView(cap).bt_lat_st_b() is None
    assert V.CapView(cap, bt_st_b=1).bt_lat_st_b() == 1
    sol = F.Solver(StubQ, V, cap, _zmembers(), z_relay=True)
    assert sol.view({}, {}).bt_lat_st_b() == 1
    assert F.Solver(StubQ, V, cap, _zmembers()).view({}, {}).bt_lat_st_b() is None


Z_SCENARIOS = [sc_z_relay_members, sc_z_relay_pads, sc_z_relay_missing_table_unsolved, sc_z_view_exposes_st_b_bt_lat]


def sc_capview_pad_and_mixed(F, V):
    cap = make_cap()
    v = V.CapView(cap, pads={(f"{SUB}.u_ctl", "r_d"): [(0, 63, 2)]})
    assert v.delta(f"{SUB}.u_ctl", "r_d", (0, 63)) == 2
    assert v.delta(f"{SUB}.u_ctl", "r_d", (64, 127)) == 0
    try:
        v.delta(f"{SUB}.u_ctl", "r_d")
    except ValueError:
        return
    raise AssertionError("mixed shifts over one port must raise")


def sc_run_check_slice(F, V):
    """launch path: fixsolve_run.check_slice on real Solver + stub derive; BT_LAT is skipped only when the plan follows built"""
    cap = make_cap()
    allc = {"heads": {"0": {"S_PAD": 1}, "1": {"S_PAD": 0}, "2": {"S_PAD": 2}, "3": {"S_PAD": 0}},
            "regions": {"0": {"HI_PAD": 3, "BT_LAT": 1}, "4": {"RD_PAD": 1, "NB_IN_PAD": 0}}}
    res = R0.check_slice(StubQ, cap, allc, S, bt={})
    assert res["ok"] and not res["mismatch"], res
    res = R0.check_slice(StubQ, make_cap(), allc, S, bt=None)
    assert not res["ok"] and any(m["param"] == "BT_LAT" for m in res["mismatch"]), res
    allc["regions"]["4"]["RD_PAD"] = RD_BASE + 3          # unfixable on the die side: must not report ok
    assert not R0.check_slice(StubQ, make_cap(), allc, S, bt={})["ok"]


class FixsolveTests(unittest.TestCase):
    pass


for _f in SOLVER_SCENARIOS + Z_SCENARIOS + [sc_capview_pad_and_mixed, sc_run_check_slice]:
    setattr(FixsolveTests, "test_" + _f.__name__[3:], (lambda f: lambda self: f(F0, V0))(_f))


class CliTest(unittest.TestCase):
    def test_main_writes_result_and_exit_code(self):
        d = tempfile.mkdtemp()
        cap = make_cap()
        cap["bits"] = {k: v for k, v in cap["bits"].items()}
        json.dump(cap, open(f"{d}/cap.json", "w"))
        json.dump({S: {"heads": {}, "regions": {"1": {"HI_PAD": 4}}}}, open(f"{d}/c.json", "w"))
        qsrc = open(f"{d}/q.py", "w")
        qsrc.write("import sys\nsys.path.insert(0,%r)\nfrom test_fixsolve import StubQ\nNEAR=StubQ.NEAR;FAR=StubQ.FAR\n"
                   "_column_pads=StubQ._column_pads\n_cluster=StubQ._cluster\nderive=StubQ.derive\nSLICES=[]\n" % os.path.dirname(os.path.abspath(__file__)))
        qsrc.close()
        rc = R0.main([S, "--capture", f"{d}/cap.json", "--counted", f"{d}/c.json", "--qft", f"{d}/q.py", "--out", f"{d}/o.json"])
        self.assertEqual(rc, 0)
        self.assertTrue(json.load(open(f"{d}/o.json"))["ok"])


if __name__ == "__main__":
    unittest.main()


class RealInterfaceTest(unittest.TestCase):
    def test_real_qc_fabric_transport_has_what_the_solver_calls(self):
        import importlib.util
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "physical", "die_plan", "qwen_compute", "bind",
                         "qc_fabric_transport.py")
        spec = importlib.util.spec_from_file_location("qcft_real", p)
        q = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(q)
        for n in ("NEAR", "FAR", "SLICES", "_column_pads", "_cluster", "derive"):
            self.assertTrue(hasattr(q, n), n)
        self.assertEqual(sorted(q.NEAR), ["N", "S"])
        self.assertEqual(sorted(q.FAR), ["N", "S"])


def test_schema_knows_qc_bt_lat_st_b():
    import schema
    assert not any("qc_bt_lat_st_b" in e for e in schema.validate_structure({"qc_bt_lat_st_b": 1}))
    assert any("qc_bt_lat_st_b" in e for e in schema.validate_structure({"qc_bt_lat_st_b": 0}))


def test_hook_reads_key_from_bound_plan():
    """the param hook's view is built on ctx.plan (the bound plan): the key must reach CtxView.bt_lat_st_b"""
    import sys, types
    sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "physical/die_plan/qwen_compute/bind"))
    import qc_fabric_transport as Q
    v = Q.CtxView.__new__(Q.CtxView); v.ctx = types.SimpleNamespace(plan={"qc_bt_lat_st_b": 1})
    assert v.bt_lat_st_b() == 1
    v.ctx = types.SimpleNamespace(plan={})
    assert v.bt_lat_st_b() is None


def test_rd_lift_exact_bits():
    pads = {}
    F0.rd_lift(pads, "S", 3)
    assert pads == {("S.u_ctl", "r_d"): [(0, 255, 3)], ("S.u_ctl", "r_v"): [(0, 0, 3)], ("S.u_ctl", "r_idx"): [(0, 7, 3)],
                    ("S.u_ctl", "r_last"): [(0, 0, 3)], ("S.u_ctl", "stn_fault"): [(0, 0, 3)]}, pads
    assert sum(hi - lo + 1 for v in pads.values() for lo, hi, _a in v) == 64 * 4 + 11


def test_nb_lift_exact_bits():
    pads = {}
    F0.nb_lift(pads, "S", 2)
    assert pads[("S.u_fup", "l9_c")][0] == (0, 255, 2) and pads[("S.u_fup", "l9_c")][1] == (F0.NB_CTRL[0], F0.NB_CTRL[1], 2), pads
    assert sum(hi - lo + 1 for v in pads.values() for lo, hi, _a in v) == 64 * 4 + 2


def _zsolve(counted_rd):
    cap = make_cap()
    sol = F0.Solver(StubQ, V0, cap, _zmembers(), z_relay=True)
    sol.bt = {}
    regions = {r: {"RD_PAD": counted_rd[r]} for r in counted_rd}
    return sol.solve_slice(S, {"heads": {}, "regions": regions})


def test_z_rd_reference_lift_end_to_end():
    base = RD_BASE                                         # the stub's die RD_PAD of every region is RD_BASE
    r = _zsolve({0: base + 2, 1: base})
    lifts = [m for m in r["moves"] if m["kind"] == "rd_reference_lift"]
    assert len(lifts) == 1 and lifts[0]["stages"] == 2, r["moves"]          # shortfall = counted - die = 2
    assert r["pads"][(f"{SUB}.u_ctl", "r_d")][0] == (0, 255, 2)
    for counted in ({0: base}, {0: base - 1}):             # equal or below the die value: no lift (threshold and sign)
        assert not [m for m in _zsolve(counted)["moves"] if m["kind"] == "rd_reference_lift"], counted


class _LiftQ(StubQ):
    """derive refuses ('r_d of region 0 is not the latest') until the r_d reference carries `need` lift stages"""
    need = 0

    @classmethod
    def derive(cls, view):
        n = len(view.pads.get((f"{SUB}.u_ctl", "r_d"), [])) if hasattr(view, "pads") else 0
        if n < cls.need:
            raise ValueError(f"{S}: r_d of region 0 is not the latest; its r_v would need a pad")
        return StubQ.derive(view)


def _lift_solve(need):
    _LiftQ.need = need
    sol = F0.Solver(_LiftQ, V0, make_cap(), _zmembers(), z_relay=True)
    sol.bt = {}
    return sol.solve_slice(S, {"heads": {}, "regions": {}})


def test_lift_cap_8_passes_9_refuses():
    ok = _lift_solve(8)
    assert not ok["unsolved"], ok["unsolved"]
    assert len(ok["pads"][(f"{SUB}.u_ctl", "r_d")]) == 8
    bad = _lift_solve(9)
    assert [u["param"] for u in bad["unsolved"]] == ["derive"], bad["unsolved"]


def test_rd_shortfall_of_exactly_one_lifts():
    r = _zsolve({0: RD_BASE + 1})
    assert [m["stages"] for m in r["moves"] if m["kind"] == "rd_reference_lift"] == [1]


def test_bind_py_calls_the_two_param_checks():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bind.py")).read()
    assert "Binder._param_wrap_check(self, tn, f, t)" in src
    assert "Binder._param_all_check(B, hard_core_param_all, out, fl)" in src
