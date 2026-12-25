import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import band_wire_combine as C  # noqa: E402


# ---- synthetic 3-band case: 1 row x 4 tile columns, xs=[0,10,20,30,40] ys=[0,10] (die units; dbu irrelevant here)
XS = [0, 10, 20, 30, 40]
YS = [0, 10]
BANDS = {
    "band_A": {"tiles": ["t0_0", "t1_0"], "xs": XS, "ys": YS, "dbu": 1000, "ckpt": "ckpt.odb"},
    "band_B": {"tiles": ["t2_0"], "xs": XS, "ys": YS, "dbu": 1000, "ckpt": "ckpt.odb"},
    "band_C": {"tiles": ["t3_0"], "xs": XS, "ys": YS, "dbu": 1000, "ckpt": "ckpt.odb"},
}
SEAMS = [
    ["net_internal", 0, 10, "M9", 5],   # t0_0 | t1_0, both band_A -> internal
    ["net_bridge_ab", 0, 20, "M9", 5],  # t1_0 (A) | t2_0 (B) -> bridge
    ["net_bridge_bc", 0, 30, "M9", 5],  # t2_0 (B) | t3_0 (C) -> bridge
    ["net_skip", 0, 40, "M9", 5],       # t3_0 (C) | t4_0 (not in any band) -> skip
]


class TileBandMap(unittest.TestCase):
    def test_disjoint(self):
        owner, dups = C.tile_band_map(BANDS)
        self.assertEqual(owner["t0_0"], "band_A")
        self.assertEqual(owner["t2_0"], "band_B")
        self.assertEqual(dups, {})

    def test_duplicate_tile_claim_detected(self):
        bad = dict(BANDS, band_D={"tiles": ["t0_0"], "xs": XS, "ys": YS, "dbu": 1000, "ckpt": "ckpt.odb"})
        owner, dups = C.tile_band_map(bad)
        self.assertIn("t0_0", dups)
        self.assertEqual(sorted(dups["t0_0"]), ["band_A", "band_D"])


class SeamTilePair(unittest.TestCase):
    def test_matches_tile_naming(self):
        self.assertEqual(C.seam_tile_pair(0, 10, 5, XS, YS), ("t0_0", "t1_0"))
        self.assertEqual(C.seam_tile_pair(0, 20, 5, XS, YS), ("t1_0", "t2_0"))


class SeamPlan(unittest.TestCase):
    def setUp(self):
        self.owner, _ = C.tile_band_map(BANDS)
        self.classified = C.seam_plan(SEAMS, XS, YS, self.owner)

    def test_classification(self):
        kinds = {r["net"]: r["kind"] for r in self.classified}
        self.assertEqual(kinds["net_internal"], "internal")
        self.assertEqual(kinds["net_bridge_ab"], "bridge")
        self.assertEqual(kinds["net_bridge_bc"], "bridge")
        self.assertEqual(kinds["net_skip"], "skip")

    def test_summary_counts(self):
        self.assertEqual(C.plan_summary(self.classified), {"internal": 1, "bridge": 2, "skip": 1})

    def test_bridge_edges(self):
        edges = C.bridge_edges(self.classified)
        self.assertEqual(edges, {("band_A", "band_B"): 1, ("band_B", "band_C"): 1})
        # the 6 uncovered edges QC-CL622B reported on 7 bands are exactly this shape: one bridge_edges() entry
        # per adjacent-band pair, which is what this tool adds that no single band's own merge ever could.


class DuplicateInstances(unittest.TestCase):
    def test_no_conflict_disjoint_bands(self):
        moves = {"band_A": [("u_a", 1, 1, "R0")], "band_B": [("u_b", 2, 2, "R0")]}
        conflicts, harmless = C.duplicate_instances(moves)
        self.assertEqual(conflicts, {})
        self.assertEqual(harmless, [])

    def test_harmless_duplicate_same_value(self):
        moves = {"band_A": [("u_x", 1, 1, "R0")], "band_B": [("u_x", 1, 1, "R0")]}
        conflicts, harmless = C.duplicate_instances(moves)
        self.assertEqual(conflicts, {})
        self.assertEqual(harmless, ["u_x"])

    def test_real_conflict_different_value(self):
        moves = {"band_A": [("u_y", 1, 1, "R0")], "band_B": [("u_y", 9, 9, "R0")]}
        conflicts, harmless = C.duplicate_instances(moves)
        self.assertIn("u_y", conflicts)
        self.assertEqual(conflicts["u_y"], {"band_A": (1, 1, "R0"), "band_B": (9, 9, "R0")})
        self.assertEqual(harmless, [])


class ReconcileNetCounts(unittest.TestCase):
    def test_arithmetic(self):
        r = C.reconcile_net_counts({"band_A": 50, "band_B": 30, "band_C": 20}, combined_nets_written=95,
                                    open_before=401, open_after=12)
        self.assertEqual(r["sum_band_nets_written"], 100)
        self.assertEqual(r["combined_nets_written"], 95)
        self.assertEqual(r["open_nets_closed"], 389)


class NetClass(unittest.TestCase):
    def test_buckets(self):
        self.assertEqual(C.net_class("ck_n1234"), "ck_n")
        self.assertEqual(C.net_class("ck_rst_sync"), "ck_other")
        self.assertEqual(C.net_class("clk_div2"), "ck_other")
        self.assertEqual(C.net_class("landing_pst_x"), "landing")
        self.assertEqual(C.net_class("u_core_data[3]"), "signal")


class Geometry(unittest.TestCase):
    def test_box_gap_overlap_and_touch(self):
        self.assertEqual(C.box_gap((0, 0, 10, 10), (5, 5, 15, 15)), 0.0)
        self.assertEqual(C.box_gap((0, 0, 10, 10), (10, 0, 20, 10)), 0.0)   # touching = 0
        self.assertAlmostEqual(C.box_gap((0, 0, 10, 10), (20, 0, 30, 10)), 10.0)

    def test_components_connected_single_shape(self):
        shapes = [("M2", (0, 0, 10, 10), None)]
        terminals = [[("M2", (0, 0, 2, 2))], [("M2", (8, 8, 10, 10))]]
        self.assertEqual(C.components(shapes, terminals), 1)

    def test_components_open_no_shapes(self):
        terminals = [[("M2", (0, 0, 2, 2))], [("M2", (100, 100, 102, 102))]]
        self.assertEqual(C.components([], terminals), 2)

    def test_components_bridged_by_seam_wire_shape(self):
        # two tile-local shapes that don't touch, plus the seam_wire bridging rectangle: now one component.
        shapes = [("M9", (0, 0, 5, 2), None), ("M9", (18, 0, 23, 2), None), ("M9", (4, 0, 19, 2), None)]
        terminals = [[("M9", (0, 0, 1, 1))], [("M9", (22, 0, 23, 1))]]
        self.assertEqual(C.components(shapes, terminals), 1)

    def test_short_pairs_overlap_only(self):
        shapes = [("M5", (0, 0, 10, 10), "net_a"), ("M5", (5, 5, 15, 15), "net_b"),   # overlap -> short
                  ("M5", (100, 0, 110, 10), "net_c"), ("M5", (110, 0, 120, 10), "net_d")]  # touch -> short too
        shorts = C.short_pairs(shapes)
        pairs = {tuple(sorted((s[2], s[3]))) for s in shorts}
        self.assertIn(("net_a", "net_b"), pairs)
        self.assertIn(("net_c", "net_d"), pairs)

    def test_short_pairs_clear_shapes_no_short(self):
        shapes = [("M5", (0, 0, 10, 10), "net_a"), ("M5", (50, 0, 60, 10), "net_b")]
        self.assertEqual(C.short_pairs(shapes), [])


class SeamWireGeometry(unittest.TestCase):
    def test_seam_wire_ops_shape(self):
        ops = C.seam_wire("M9", True, 20, 5, 2)
        self.assertEqual(ops[0], ('path', 'M9', 'ROUTED', None))
        self.assertEqual(ops[2], ('pt', 18, 5, -1))
        self.assertEqual(ops[3], ('pt', 22, 5, -2))

    def test_terminal_length(self):
        self.assertEqual(C.terminal_length(100, 1000), 400)      # 4*width dominates
        self.assertEqual(C.terminal_length(1, 1000), 200)        # 0.2*dbu dominates


# ---- report path: stage partials, final summary, JSON round trip (the class of bug that crashed the last step twice)
import json  # noqa: E402
import tempfile  # noqa: E402


class Report(unittest.TestCase):
    def test_json_safe_tuple_keys(self):
        self.assertEqual(C.json_safe({("a", "b"): 1, "c": {("x", "y"): (1, 2)}}), {"a|b": 1, "c": {"x|y": [1, 2]}})
        json.dumps(C.json_safe({("a", "b"): {1, 2}}))

    def test_partial_survives_and_merges(self):
        with tempfile.TemporaryDirectory() as d:
            C.write_partial(d, "combine", dict(bridges_added=659, edges_closed={("a", "b"): 3}))
            r = C.write_partial(d, "opens", dict(open_nets=5))
            self.assertEqual(r["bridges_added"], 659)
            self.assertEqual(r["edges_closed"], {"a|b": 3})
            self.assertEqual(r["stages_done"], ["combine", "opens"])

    def test_corrupt_partial_is_replaced(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, C.REPORT).write_text('{"edges_closed": {\n  ')     # what a crashed json.dump left behind
            r = C.write_partial(d, "opens", dict(open_nets=1))
            self.assertEqual(r["open_nets"], 1)

    def test_finalize_report_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            C.write_partial(d, "combine", dict(band_nets_written={"band_A": 5, "band_B": 4}, nets_written=8))
            opens = [dict(net="ck_n1", cls="ck_n", parts=2, tiles=["t0_0"])]
            viol = [("M12", 260.0, "ck_n1", "ck_n2", (0, 0, 1, 1), (2, 2, 3, 3))]
            shorts = [("M5", 0.0, "a", "b", (0, 0, 5, 5), (3, 3, 8, 8))]
            res = C.finalize_report(d, opens, viol, shorts, 1000, open_before=401)
            back = json.loads(Path(d, C.REPORT).read_text())
            self.assertEqual(back, res)
            self.assertEqual((back["open_nets"], back["seam_spacing_violations"], back["shorts"]), (1, 1, 1))
            self.assertEqual(back["open_classes"], {"ck_n": 1})
            self.assertEqual(back["net_counts"]["sum_band_nets_written"], 9)
            self.assertEqual(back["net_counts"]["open_nets_closed"], 400)
            self.assertIn("final", back["stages_done"])


# ---- run_checks end to end on a stub odb / region_drt (no OpenROAD needed)
class _L:
    def __init__(self, n): self.n = n
    def getName(self): return self.n
    def getType(self): return "ROUTING"
    def getSpacing(self): return 100


class _Box:
    def __init__(self, lay, b): self.lay, self.b = lay, b
    def getTechLayer(self): return _L(self.lay)
    def xMin(self): return self.b[0]
    def yMin(self): return self.b[1]
    def xMax(self): return self.b[2]
    def yMax(self): return self.b[3]


class _BPin:
    def __init__(self, bx): self.bx = bx
    def getBoxes(self): return [self.bx]


class _BTerm:
    def __init__(self, lay, b): self.bp = _BPin(_Box(lay, b))
    def getBPins(self): return [self.bp]


class _Net:
    def __init__(self, name, terms, shapes):
        self.name, self.terms, self.shapes = name, terms, shapes
    def getName(self): return self.name
    def isSpecial(self): return False
    def getSigType(self): return "SIGNAL"
    def getITerms(self): return []
    def getBTerms(self): return [_BTerm(*t) for t in self.terms]
    def isConnectedByAbutment(self): return False
    def getNonDefaultRule(self): return None


class _Tech:
    def getLayers(self): return [_L("M%d" % i) for i in range(1, 6)]
    def findLayer(self, n): return _L(n)


class _Block:
    def __init__(self, nets): self.nets = nets
    def getNets(self): return self.nets


class _Db:
    def __init__(self, nets): self.b = _Block(nets)
    def getChip(self): return self
    def getBlock(self): return self.b
    def getTech(self): return _Tech()


class _R:
    @staticmethod
    def top_layer(layers): return "M5"
    @staticmethod
    def wire_shapes(odb, net, layers):
        for lay, box in net.shapes:
            yield lay, box, "seg", False


class RunChecksStub(unittest.TestCase):
    def test_counts_and_report_on_stub_db(self):
        # seam at x=10000 (inner), dbu 1000.  A: connected across the seam.  B: open (no wire).  C/D: overlap = short.
        xs, ys = [0, 10000, 20000], [0, 10000]
        a = _Net("netA", [("M2", (1000, 4000, 1200, 4200)), ("M2", (18000, 4000, 18200, 4200))], [("M2", (1000, 4000, 18200, 4200))])
        b = _Net("netB", [("M2", (1000, 6000, 1200, 6200)), ("M2", (18000, 6000, 18200, 6200))], [])
        c = _Net("ck_n7", [("M2", (1000, 8000, 1200, 8200)), ("M2", (2000, 8000, 2200, 8200))], [("M3", (9000, 8000, 11000, 8100)), ("M2", (1000, 8000, 2200, 8200))])
        d = _Net("netD", [("M2", (1000, 9000, 1200, 9200)), ("M2", (2000, 9000, 2200, 9200))], [("M3", (9500, 8050, 10500, 8150)), ("M2", (1000, 9000, 2200, 9200))])
        done = {"t0_0", "t1_0"}
        with tempfile.TemporaryDirectory() as d_:
            C.write_partial(d_, "combine", dict(band_nets_written={"x": 4}, nets_written=4))
            res = C.run_checks(None, _R, _Db([a, b, c, d]), done, xs, ys, 1000, d_, {'netB': 2})
            full = json.loads(Path(d_, 'opens_full.json').read_text())
            sfull = json.loads(Path(d_, 'seam_spacing_full.json').read_text())
            back = json.loads(Path(d_, C.REPORT).read_text())
        self.assertEqual(res, back)
        self.assertEqual(back["open_nets"], 1)          # only B (no wire) is open; A, C, D are wired
        self.assertIn("netB", [o["net"] for o in back["opens_detail"]])
        self.assertNotIn("netA", [o["net"] for o in back["opens_detail"]])
        self.assertEqual(back["shorts"], 1)             # C and D M3 wires overlap near the seam
        self.assertGreaterEqual(back["seam_spacing_violations"], 1)
        self.assertEqual(back["stages_done"][-1], "final")
        self.assertEqual([(o["net"], o["bridge_seams"]) for o in full], [("netB", 2)])
        self.assertEqual(back["open_with_bridge"], 1)
        self.assertEqual(len(sfull), back["seam_spacing_violations"])
        self.assertTrue(all(r["need_um"] > r["gap_um"] for r in sfull))


if __name__ == "__main__":
    unittest.main()
