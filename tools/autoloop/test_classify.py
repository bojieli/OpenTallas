import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import classify as K  # noqa: E402
import cutreq as C  # noqa: E402
import loopgraph as L  # noqa: E402
import measure as M  # noqa: E402

DFF, BUF, AND, LAT = "DFFHQNx1_ASAP7_75t_R", "BUFx2_ASAP7_75t_R", "AND2x2_ASAP7_75t_R", "DHLx1_ASAP7_75t_R"
RPT = """\
Startpoint: u_t0 (rising edge-triggered flip-flop clocked by clk)
Endpoint: u_y.o[0]$_DFF_P_
          (rising edge-triggered flip-flop clocked by clk)
Path Group: clk
Path Type: max

Fanout     Cap    Slew   Delay    Time   Description
-----------------------------------------------------------------------------
                          0.00    0.00   clock clk (rise edge)
                  0.15    0.05  100.00 ^ clk_tb/A (BUFx4_ASAP7_75t_R)
                  9.00    0.00  200.00 ^ u_t0/ck (core_a)
     1    0.77    9.67  600.00  800.00 ^ u_t0/xa[0] (core_a)
                                         n1 (net)
                 12.00  337.00 1137.00 ^ u_y.o[0]$_DFF_P_/D (DFFHQNx1_ASAP7_75t_R)
                               1137.00   data arrival time

                        988.00  988.00   library setup time
                                -149.70   slack (VIOLATED)
"""
EP = "endpoint\ttt_setup_slack_ps\nu_y.o[0]$_DFF_P_/D\t-149.70\nu_y.o[1]$_DFF_P_/D\t-120.00\nb$_DFF_P_/D\t-100.00\np$_DFF_P_/D\t-50.00\n" \
     "c$_DFF_PN0_/RESETN\t-1000.00\ne$_DFF_P_/D\t-200.00\ni$_DFF_P_/D\t-60.00\nok$_DFF_P_/D\t-41.00\n"

INSTS = {"u_t0": ("macro", "core_a"), "u_y.o[0]$_DFF_P_": ("flop", DFF), "u_y.o[1]$_DFF_P_": ("flop", DFF), "a$_DFF_P_": ("flop", DFF),
         "g1": ("comb", AND), "b$_DFF_P_": ("flop", DFF), "p$_DFF_P_": ("flop", DFF), "rst_q$_DFF_P_": ("flop", DFF), "c$_DFF_PN0_": ("flop", DFF),
         "d$_DFF_P_": ("flop", DFF), "bf": ("comb", BUF), "e$_DFF_P_": ("flop", DFF), "h$_DHL_P_": ("latch", LAT), "i$_DFF_P_": ("flop", DFF),
         "ok$_DFF_P_": ("flop", DFF)}
NETS = [([("u_t0", "xa[0]")], [("u_y.o[0]$_DFF_P_", "D")]), ([("u_t0", "xa[1]")], [("u_y.o[1]$_DFF_P_", "D")]),
        ([("a$_DFF_P_", "QN")], [("g1", "A")]), ([("g1", "Y")], [("b$_DFF_P_", "D")]), ([("", "in_d[3]")], [("p$_DFF_P_", "D")]),
        ([("rst_q$_DFF_P_", "QN")], [("c$_DFF_PN0_", "RESETN")]), ([("d$_DFF_P_", "QN")], [("bf", "A")]), ([("bf", "Y")], [("e$_DFF_P_", "D")]),
        ([("h$_DHL_P_", "Q")], [("i$_DFF_P_", "D")])]
MPINS = {"u_t0": [("xa[0]", True), ("xa[1]", True), ("ck", False)]}
XY = {"u_t0": (10, 10), "u_y.o[0]$_DFF_P_": (300, 10), "u_y.o[1]$_DFF_P_": (300, 12), "a$_DFF_P_": (0, 0), "b$_DFF_P_": (20, 0),
      "e$_DFF_P_": (10, 0), "d$_DFF_P_": (0, 0), "bf": (500, 0), "c$_DFF_PN0_": (500, 0)}


def pos(inst, pin):
    return XY.get(inst, (5.0, 0.0)) if inst else (0.0, 0.0)


def records():
    recs = M.parse_ep(EP)
    M.attach_paths(recs, M.parse_rpt(RPT))
    for r in recs:
        if r["end"].startswith("e$"):
            r.update(start="d$_DFF_P_/QN", role="setup", pts=[dict(pin="d$_DFF_P_/CLK", master=DFF, d=0, t=0), dict(pin="d$_DFF_P_/QN", master=DFF, d=50, t=50),
                                                              dict(pin="bf/A", master=BUF, d=400, t=450), dict(pin="bf/Y", master=BUF, d=30, t=480),
                                                              dict(pin="e$_DFF_P_/D", master=DFF, d=420, t=900)])
    return M.finish(recs)


def facts(recs, depth=None, extra_nets=()):
    return L.analyse(INSTS, NETS + list(extra_nets), MPINS, ["in_d[3]"], depth if depth is not None else {}, recs, pos)


KIT = {"host": "h", "dir": "/k", "stage": "route", "db": "/k/x.odb", "db_sha": "", "rt": ""}


class Test(unittest.TestCase):
    def test_fold(self):
        self.assertEqual(L.fold("u_y.o[3]$_DFF_P_"), "u_y.o")
        self.assertEqual(L.fold("g[2].u.r[7]$_DFFE_PP_"), "g.u.r")
        self.assertEqual(L.fold("c$_DFF_PN0_"), "c")
        self.assertEqual(L.fold("\\q[1]$_DLATCH_N_"), "q")
        self.assertEqual(L.fold("_123_"), "_anon_")

    def test_report_parsers(self):
        p = M.parse_rpt(RPT)
        self.assertEqual((p[0]["start"], p[0]["end"], p[0]["slack"], len(p[0]["pts"])), ("u_t0/xa[0]", "u_y.o[0]$_DFF_P_/D", -149.7, 3))
        recs = records()
        self.assertEqual(len(recs), 7)      # -41 is not failing
        tsv = "#tt_path_dump v1 endpoints 2 n 500\nE\tx/D\t-50.0\t1\t1\t1\t900\t300\t600\t4\ty/QN\tsetup\t1\nE\tz/D\t3.0\t1\t1\t1\t900\t300\t600\t4\ty/QN\tsetup\t1\n"
        r, n, capped = M.parse_tsv(tsv)
        self.assertEqual((len(r), n, capped, r[0]["start"]), (1, 500, False, "y/QN"))

    def test_families_and_bundles(self):
        recs = records()
        g = facts(recs)
        req = K.build_request("S81", "t", recs, dict(g, widths=dict(g["widths"], **{"u_t0.xa": 283})), KIT, "plan", 0, {"reports": ["x"]})
        self.assertEqual(req["summary"]["by_family"], {"FF": 2, "PORT": 1, "MACRO": 2, "LOOP": 0, "RESET": 1, "RESEAT": 1})
        by = {q["bundle"]["name"]: q for q in req["requests"]}
        xa = by["u_t0.xa"]
        self.assertEqual((xa["family"], xa["bundle"]["bits"], xa["evidence"]["n_endpoints"], xa["ask"]), ("MACRO", 283, 2, {"stages": 1}))
        self.assertEqual(xa["bundle"]["from"], {"inst": "u_t0", "module": "core_a", "pin_or_port": "xa"})
        self.assertEqual(xa["evidence"]["x_macro_clkq_ps"], 600.0)
        self.assertEqual(xa["evidence"]["x_n_start_derived"], 1)      # u_y.o[1] came from the netlist cone
        self.assertEqual(by["in_d"]["ask"], {"stages": 1, "side": "in"})
        self.assertEqual((by["rst_q"]["family"], by["rst_q"]["ask"], by["rst_q"]["evidence"]["need_cycles"]), ("RESET", {"reset_stages": 2}, 3))
        self.assertEqual((by["e"]["family"], by["e"]["construct"]), ("RESEAT", "reseat"))
        self.assertTrue(by["i"]["evidence"]["x_latch"])
        self.assertEqual((by["i"]["family"], by["b"]["family"], by["b"]["evidence"]["x_start_derived"]), ("FF", "FF", True))
        self.assertEqual(req["requests"][0]["id"], "r001")
        self.assertEqual(C.check_request(req), [])
        again = K.build_request("S81", "t", records(), dict(g, widths=dict(g["widths"], **{"u_t0.xa": 283})), KIT, "plan", 0, {"reports": ["x"]})
        self.assertEqual(C.canonical(req), C.canonical(again))      # same input, same bytes

    def test_unknown_loop_is_fixed(self):
        recs = records()
        mp = dict(MPINS, u_t0=MPINS["u_t0"] + [("xai[0]", False)])
        g = L.analyse(INSTS, NETS + [([("u_y.o[0]$_DFF_P_", "QN")], [("u_t0", "xai[0]")])], mp, [], {}, recs, pos)
        req = K.build_request("QC", "t", recs, g, KIT)
        q = next(q for q in req["requests"] if q["evidence"]["loop_true"] == "unknown")
        self.assertEqual((q["construct"], q["ask"]["x_outside_loop"], q["evidence"]["x_loop_fixed"]), ("stage", True, True))
        self.assertEqual([a["construct"] for a in q["alternatives"]][:2], ["multicycle", "rate"])
        self.assertEqual(C.check_request(req), [])

    def test_detoured_endpoint_joins_its_bundle(self):
        rows = [dict(fam=f, m=dict(start=dict(inst="u_t0", pin="xa[%d]" % i), end=dict(inst="u_y.o[%d]" % i, pin="D"), sk="macro", ek="flop"))
                for i, f in enumerate(["RESEAT", "MACRO", "MACRO"])]
        K.absorb_reseat(rows)
        self.assertEqual([r["fam"] for r in rows], ["MACRO"] * 3)

    def test_request_slack_keeps_cycle_boundary_precision(self):
        for slack, cycles in ((-42.004, 2), (-875.004, 3)):
            with self.subTest(slack=slack):
                rec = dict(records()[0], slack=slack)
                graph = L.analyse(INSTS, NETS, MPINS, [], {}, [rec], pos)
                req = K.build_request("KV", "t", [rec], graph, KIT)
                evidence = req["requests"][0]["evidence"]
                self.assertEqual(evidence["wns_ps"], slack)
                self.assertEqual(evidence["need_cycles"], cycles)

    def test_cycles(self):
        recs = records()
        back = [([("u_y.o[0]$_DFF_P_", "QN")], [("u_t0", "xai[0]")])]
        mp = dict(MPINS, u_t0=MPINS["u_t0"] + [("xai[0]", False)])
        pid = recs[1]["pid"] if recs[1]["end"] == "u_y.o[0]$_DFF_P_/D" else next(r["pid"] for r in recs if r["end"] == "u_y.o[0]$_DFF_P_/D")
        for depth, lt, k in (({"core_a": {("xai", "xa"): 4}}, True, 5), ({}, "unknown", None), ({"core_a": {}}, False, None)):
            f = L.analyse(INSTS, NETS + back, mp, [], depth, recs, pos)["facts"][pid]
            self.assertEqual((f["lt"], f["k"]), (lt, k), depth)
        req = K.build_request("QC", "t", recs, L.analyse(INSTS, NETS + back, mp, [], {"core_a": {("xai", "xa"): 4}}, recs, pos), KIT)
        q = next(q for q in req["requests"] if q["family"] == "LOOP")
        self.assertEqual((q["evidence"]["loop_k"], q["alternatives"][0]), (5, {"construct": "rate", "ask": {"rate": 2}}))

    def test_sources_prefer_furthest_report(self):
        with tempfile.TemporaryDirectory() as d:
            k = Path(d) / "kit"
            base = k / "run/results/asap7/x/base"
            base.mkdir(parents=True)
            (base / "3_place.odb").write_text("p")
            (k / "place_setup_stop.json").write_text(json.dumps({"wns": 5.0}))
            doc = M.collect(k, Path(d) / "out")
            self.assertEqual((doc["meta"]["stage"], doc["records"]), ("place", []))
            (base / "4_cts.odb").write_text("c")
            (k / "tt_paths_cts.tsv").write_text("#tt_path_dump v1 endpoints 1 n 2000\nE\tx/D\t-50.0\t1\t1\t1\t900\t300\t600\t4\ty/QN\tsetup\t1\n")
            doc = M.collect(k, Path(d) / "out")
            self.assertEqual((doc["meta"]["stage"], len(doc["records"])), ("cts", 1))

    def test_rejected_repair_dump_is_not_classified(self):
        tsv = "#tt_path_dump v1 endpoints 1 n 2000\nE\tx/D\t-50.0\t1\t1\t1\t900\t300\t600\t4\ty/QN\tsetup\t1\n"
        line = "OT_TT_SETUP_REPAIR %s TT setup wns %s tns %s\n"
        for after, stale in ((("-180.5", "-2720.0"), True), (("-47.0", "-776.0"), False)):
            with tempfile.TemporaryDirectory() as d:
                k, out = Path(d) / "kit", Path(d) / "out"
                base = k / "run/results/asap7/x/base"
                base.mkdir(parents=True)
                (base / "4_cts.odb").write_text("c")
                (k / "tt_paths_cts.tsv").write_text(tsv)
                (k / "tt_setup_repair.log").write_text(line % ("before", "-154.06", "-4523.0"))
                (k / "tt_setup_measure.log").write_text(line % (("measure",) + after))
                doc = M.collect(k, out)
                self.assertEqual((bool(doc["meta"].get("stale_paths")), len(doc["records"])), (stale, 0 if stale else 1))
                if stale:
                    a = type("A", (), dict(kit="", host="h", rt="", die="KV", type="t", plan="", iter=0))()
                    self.assertEqual(K.do_build(a, out), 0)
                    req = C.load_request(str(out / "cut_request.json"))
                    self.assertEqual((req["requests"], req["summary"]["wns_ps"], req["x_stale_paths"]["repaired_wns_ps"]), ([], -154.06, -180.5))

    def test_every_failing_latch_is_named(self):
        recs = [dict(pid=str(i), end="b$_DFF_P_/D", slack=-50.0 - i, start="u_fl_%d/q$_DLATCH_N_/Q" % i) for i in range(45)]
        facts = {r["pid"]: dict(start=dict(port=False, inst="u_fl_%s/q$_DLATCH_N_" % r["pid"], pin="Q", master=LAT, kind="latch", x=0, y=0),
                                end=dict(port=False, inst="b$_DFF_P_", pin="D", master=DFF, kind="flop", x=1, y=1), derived=False) for r in recs}
        req = K.build_request("KV", "t", recs, {"facts": facts}, KIT)
        self.assertEqual(len(req["requests"]), 1)
        self.assertEqual(len(req["requests"][0]["evidence"]["x_latches"]), 45)

    def test_empty_is_valid(self):
        self.assertEqual(K.build_request("KV", "t", [], {}, KIT)["requests"], [])


if __name__ == "__main__":
    unittest.main()
