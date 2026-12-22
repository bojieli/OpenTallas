"""Tests for land_age_check.py: mini netlists with planted errors.  The RTL sim tests run when iverilog and the land RTL
(physical/die_plan/s81/cores/views/crs4_signed_1029/source) are present; the rest are pure python."""
import json, os, shutil, subprocess, sys, types, unittest

sys.path.insert(0, os.path.dirname(__file__))
import land_age_check as LC

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RTL = os.path.join(ROOT, "physical/die_plan/s81/cores/views/crs4_signed_1029/source")
LAND, CG = os.path.join(RTL, "ot_s81_land.sv"), os.path.join(RTL, "ot_hdc_cg.sv")
HAVE_SIM = bool(shutil.which("iverilog")) and os.path.exists(LAND) and os.path.exists(CG)


def chain(prefix, depth, root="rst_n"):
    """depth dsfd_rly_1 flops from root; -> (lines, last net)"""
    lines, prev = [], root
    for i in range(depth):
        o = f"{prefix}{i}"
        lines.append(f"  dsfd_rly_1_WN st_{o} (.ck(ckx), .rs(rst_n), .i({prev}), .o({o}));")
        prev = o
    return lines, prev


def netlist(n=30, k=2, kw=3, r_rs=77, g=77, long_=False):
    a, rs = chain("rsl", r_rs)
    b, en = chain("enl", g)
    L = a + b + [f"  ICGx4_ASAP7_75t_R fwd_x (.CLK(cks), .ENA({en}), .SE(1'b0), .GCLK(nq_x_fck[0]));"]
    L += [f"  dsfd_dvrlyh_276_NS st_x_{i} (.i(w), .o(r{i}), .ck(nq_x_fck[{i}]), .ck_o(nq_x_fck[{i + 1}]), .rs(rs_z));" for i in range(n)]
    tile = "dsfd_dvland_276l" if long_ else "dsfd_dvland_276"
    L.append(f"  {tile} ld_x (.ck_f(nq_x_fck[{n}]), .i(wx), .ck(ckb), .rs({rs}), .k({kw}'d{k}), .o(wo));")
    return "\n".join(L)


def args(**kw):
    d = dict(period_ps=1000.0, rl=0, land_rtl=LAND if HAVE_SIM else None, cg_rtl=CG if HAVE_SIM else None,
             t_hold_ps=0.0, t_cqsu_ps=0.0, only=None)
    d.update(kw)
    return types.SimpleNamespace(**d)


def go(text, dl, plan=None, **kw):
    r = LC.run(text, args(**kw), dl, plan or {})
    assert len(r) == 1
    return r[0]


GOOD_DL = {"ld_x": {"tt": 1500, "ff": 1200}}
GOOD_PLAN = {"ld_x": {"K": 2, "age": 18}}


class T(unittest.TestCase):
    def test_parse(self):
        e, lands, icgs, st = LC.parse_netlist(netlist())
        self.assertEqual((lands[0]["n"], lands[0]["k"], lands[0]["kw"]), (30, 2, 3))
        self.assertEqual(len(st["x"]), 30)

    @unittest.skipUnless(HAVE_SIM, "needs iverilog + land RTL")
    def test_proven_even_and_odd(self):
        self.assertEqual(go(netlist(), GOOD_DL, GOOD_PLAN)["verdict"], "PROVEN")
        r = go(netlist(n=39, r_rs=85, g=84), GOOD_DL, {"ld_x": {"K": 2, "age": 23}})   # odd N: R0 = G + 1
        self.assertEqual(r["verdict"], "PROVEN", r["fails"] + r["unproven"])

    def test_missing_dl_is_not_proven(self):
        r = go(netlist(), {}, GOOD_PLAN)
        self.assertEqual(r["verdict"], "NOT PROVEN")
        self.assertTrue(any("dL" in u for u in r["unproven"]))

    def test_missing_plan_is_not_proven(self):
        self.assertEqual(go(netlist(), GOOD_DL, {}, land_rtl=None, cg_rtl=None)["verdict"], "NOT PROVEN")

    def test_k_wrong_by_exactly_8_refused(self):
        # long tile (D 8, 6-bit K): K 10 instead of 2 is the same slot arithmetic mod 2D=16? (mod 8 on the fault flag)
        # but the absolute window refuses it
        r = go(netlist(k=10, kw=6, long_=True), GOOD_DL, {"ld_x": {"K": 2, "age": 18}}, land_rtl=None, cg_rtl=None)
        self.assertEqual(r["verdict"], "FAIL")
        self.assertTrue(any(f.startswith("WIN") for f in r["fails"]), r["fails"])
        self.assertTrue(any(f.startswith("PLAN") for f in r["fails"]), r["fails"])
        r = go(netlist(k=2, kw=6, long_=True), {"ld_x": {"tt": 1500 + 8000, "ff": 1200 + 8000}}, GOOD_PLAN,
               land_rtl=None, cg_rtl=None)                                   # dL 8 T later with K left at 2
        self.assertEqual(r["verdict"], "FAIL")

    def test_calendar_off_by_one(self):
        r = go(netlist(r_rs=78), GOOD_DL, GOOD_PLAN, land_rtl=None, cg_rtl=None)
        self.assertEqual(r["verdict"], "FAIL")
        self.assertTrue(any(f.startswith("CAL") for f in r["fails"]))
        r = go(netlist(n=39, r_rs=84, g=84), GOOD_DL, GOOD_PLAN, land_rtl=None, cg_rtl=None)   # odd N needs +1
        self.assertTrue(any(f.startswith("CAL") for f in r["fails"]))

    def test_rl_added_to_r0(self):
        self.assertEqual(go(netlist(r_rs=75), GOOD_DL, GOOD_PLAN, rl=2, land_rtl=None, cg_rtl=None)["R0"], 77)

    def test_station_count_mismatch(self):
        t = netlist().replace("st_x_29 ", "st_x_zz ")
        r = go(t, GOOD_DL, GOOD_PLAN, land_rtl=None, cg_rtl=None)
        self.assertTrue(any(f.startswith("NETLIST") for f in r["fails"]))

    @unittest.skipUnless(HAVE_SIM, "needs iverilog + land RTL")
    def test_sim_catches_dl_outside_window_that_flag_misses(self):
        # lag 8 T later on the D8 tile at K 2: absolute window and the first-word / age tag both refuse
        r = go(netlist(kw=6, long_=True), {"ld_x": {"tt": 9500, "ff": 9200}}, GOOD_PLAN)
        self.assertEqual(r["verdict"], "FAIL")

    def test_exit_codes(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            nl = os.path.join(td, "n.v")
            open(nl, "w").write(netlist())
            self.assertEqual(LC.main([nl, "--period-ps", "1000"]), 2)          # no dL: NOT PROVEN
            dl = os.path.join(td, "dl.json")
            json.dump({"ld_x": {"tt": 5000, "ff": 4000}}, open(dl, "w"))
            self.assertEqual(LC.main([nl, "--period-ps", "1000", "--dl", dl]), 1)


if __name__ == "__main__":
    unittest.main()
