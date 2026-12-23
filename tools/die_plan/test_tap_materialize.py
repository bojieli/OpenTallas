import copy, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tap_materialize as M

SITES = [("clk", 10.0, 10.0), ("clk_t1", 110.0, 10.0), ("clk_t2", 10.0, 110.0), ("clk_t3", 77.0, 55.0)]     # grid clk..clk_t2 then one added tap


def plan(mode="grid+explicit", outline=(200.0, 200.0), dx=0.0, dy=0.0, core=True):
    taps = [dict(name="clk", xy=[1.0 + dx, 2.0 + dy]), dict(name="clk_t1", xy=[3.0 + dx, 4.0 + dy])]
    if core: taps.append(dict(name="c0", kind="core", xy=[50.0 + dx, 60.0 + dy]))
    return {"partition_types": {"T": {"outline_um": list(outline), "clock": dict(tap_mode=mode, taps=taps, added_taps=[dict(name="clk_t3", xy=[77.0 + dx, 55.0 + dy])], tap_pitch_um=100.0)}}}


class Mat(unittest.TestCase):
    def run_(self, dx=100.0, dy=0.0, **kw):
        return M.materialize(plan(), plan(outline=(300.0, 200.0), dx=dx, dy=dy, **kw), "T", sites=SITES)

    def test_names_and_order_kept_and_sites_translated(self):
        g, rep = self.run_(); ck = g["partition_types"]["T"]["clock"]
        rows = [p for p in ck["taps"] if p.get("kind") != "core"]
        self.assertEqual([(p["name"], p["xy"]) for p in rows], [(n, [x + 100.0, y]) for n, x, y in SITES])
        self.assertEqual(ck["tap_mode"], "explicit"); self.assertNotIn("added_taps", ck)
        self.assertEqual(rep["shift"], [100.0, 0.0]); self.assertEqual(rep["added_dropped"], 1)

    def test_y_shift_is_applied(self):
        g, rep = M.materialize(plan(), plan(outline=(300.0, 250.0), dx=100.0, dy=50.0), "T", sites=SITES)
        rows = [p for p in g["partition_types"]["T"]["clock"]["taps"] if p.get("kind") != "core"]
        self.assertEqual([p["xy"] for p in rows], [[x + 100.0, y + 50.0] for _, x, y in SITES]); self.assertEqual(rep["shift"], [100.0, 50.0])

    def test_a_core_row_that_moved_differently_does_not_decide_the_translation(self):
        g = plan(outline=(300.0, 200.0), dx=100.0); g["partition_types"]["T"]["clock"]["taps"][2]["xy"][0] += 7.0
        out, rep = M.materialize(plan(), g, "T", sites=SITES); self.assertEqual(rep["shift"], [100.0, 0.0])
        core = [p for p in out["partition_types"]["T"]["clock"]["taps"] if p.get("kind") == "core"]; self.assertEqual(core[0]["xy"], [157.0, 60.0])

    def test_core_rows_stay_exactly_as_grow_left_them(self):
        g, _ = self.run_(); core = [p for p in g["partition_types"]["T"]["clock"]["taps"] if p.get("kind") == "core"]
        self.assertEqual(core, [dict(name="c0", kind="core", xy=[150.0, 60.0])])

    def test_input_not_modified(self):
        grown = plan(outline=(300.0, 200.0), dx=100.0); before = copy.deepcopy(grown)
        M.materialize(plan(), grown, "T", sites=SITES); self.assertEqual(grown, before)

    def test_refuses_non_grid_explicit_base_and_already_explicit_grown(self):
        with self.assertRaises(M.MaterializeError): M.materialize(plan("grid"), plan(outline=(300.0, 200.0), dx=100.0), "T", sites=SITES)
        with self.assertRaises(M.MaterializeError): M.materialize(plan(), plan("explicit", (300.0, 200.0), 100.0), "T", sites=SITES)

    def test_refuses_rows_that_are_not_one_translation(self):
        g = plan(outline=(300.0, 200.0), dx=100.0); g["partition_types"]["T"]["clock"]["added_taps"][0]["xy"][0] += 5.0
        with self.assertRaises(M.MaterializeError): M.materialize(plan(), g, "T", sites=SITES)

    def test_refuses_when_nothing_tells_the_translation(self):
        g = plan(outline=(300.0, 200.0), dx=100.0); g["partition_types"]["T"]["clock"]["added_taps"] = []; g["partition_types"]["T"]["clock"]["taps"] = []
        with self.assertRaises(M.MaterializeError): M.materialize(plan(), g, "T", sites=SITES)

    def test_refuses_a_site_outside_the_grown_outline_and_a_shrink(self):
        with self.assertRaises(M.MaterializeError): M.materialize(plan(), plan(outline=(300.0, 200.0), dx=250.0), "T", sites=SITES)
        with self.assertRaises(M.MaterializeError): M.materialize(plan(), plan(outline=(150.0, 200.0), dx=0.0), "T", sites=SITES)

    def test_refuses_sites_that_are_not_clk_clk_t1_dots(self):
        bad = [("clk", 10.0, 10.0), ("clk_t5", 110.0, 10.0)]
        with self.assertRaises(M.MaterializeError): M.materialize(plan(), plan(outline=(300.0, 200.0), dx=100.0), "T", sites=bad)


if __name__ == "__main__":
    unittest.main()
