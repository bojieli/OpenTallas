"""start_tap_anchor: a tap stored as distances to the anchored faces survives translation and growth of its type."""
import os, sys, tempfile, types, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import start_tap_anchor as A

W, H = 1000.0, 2000.0


class Geometry(unittest.TestCase):
    def test_round_trip_all_face_combinations(self):
        for xf in ("W", "E"):
            for yf in ("S", "N"):
                a, b, xf2, yf2, fb = A.to_anchored(123.456, 789.012, W, H, xf, yf)
                self.assertFalse(fb)
                self.assertEqual((xf2, yf2), (xf, yf))
                u, v = A.from_anchored(a, b, W, H, xf, yf)
                self.assertAlmostEqual(u, 123.456, 9)
                self.assertAlmostEqual(v, 789.012, 9)

    def test_growth_towards_the_free_face_keeps_the_anchored_distance(self):
        # anchored W: grow the type by 600 um in x, the cell keeps u
        a, b, *_ = A.to_anchored(100.0, 50.0, W, H, "W", "S")
        u, v = A.from_anchored(a, b, W + 600.0, H + 300.0, "W", "S")
        self.assertEqual((u, v), (100.0, 50.0))
        # anchored E / N: the cell keeps its distance to the right / top edge, so u and v move with the growth
        a, b, *_ = A.to_anchored(100.0, 50.0, W, H, "E", "N")
        u, v = A.from_anchored(a, b, W + 600.0, H + 300.0, "E", "N")
        self.assertAlmostEqual(u, 100.0 + 600.0, 9)
        self.assertAlmostEqual(v, 50.0 + 300.0, 9)

    def test_distance_is_measured_to_the_box_edge_not_its_origin(self):
        a, _, *_ = A.to_anchored(W - A.BODY[0] - 7.0, 0.0, W, H, "E", "S")
        self.assertAlmostEqual(a, 7.0, 9)
        _, b, *_ = A.to_anchored(0.0, H - A.BODY[1] - 3.0, W, H, "W", "N")
        self.assertAlmostEqual(b, 3.0, 9)

    def test_conflict_or_missing_face_falls_back_and_is_flagged(self):
        _, _, xf, yf, fb = A.to_anchored(1.0, 1.0, W, H, "CONFLICT", None)
        self.assertEqual((xf, yf, fb), ("W", "S", True))


class Reader(unittest.TestCase):
    def test_read_anchor_skips_the_comment_line(self):
        hdr = ["group", "type", "partition", "W", "H", "x_anchor_face_type", "y_anchor_face_type"]
        with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
            f.write("# ANCHOR plan=x\n" + "\t".join(hdr) + "\n" + "\t".join(["svc_lo", "t1", "svc_2", "1512.00", "2980.80", "W", "CONFLICT"]) + "\n")
        try:
            r = A.read_anchor(f.name)
        finally:
            os.unlink(f.name)
        self.assertEqual(r["t1"], dict(x="W", y="CONFLICT", W=1512.0, H=2980.8, part="svc_2"))


class FakeParts:
    """die = origin + type frame (R0)"""
    def __init__(self, origin): self.o = origin
    def to_die_ll(self, n, u, v): return (self.o[0] + u, self.o[1] + v)
    def to_type_ll(self, n, x, y): return (x - self.o[0], y - self.o[1])
    def at(self, x, y): return "p1" if self.o[0] <= x < self.o[0] + W and self.o[1] <= y < self.o[1] + H else None


def fake_plan(w, h):
    return types.SimpleNamespace(parts={"p1": {"type": "T"}}, types={"T": {"outline_um": [w, h]}})


class EncodeDecode(unittest.TestCase):
    def test_translation_and_growth_move_the_tap_with_its_anchored_face(self):
        anchor = {"T": dict(x="E", y="S")}
        P0, parts0 = fake_plan(W, H), FakeParts((5000.0, 3000.0))
        rows = A.encode(P0, parts0, anchor, [dict(site_xy_um=[5000.0 + 900.0, 3000.0 + 40.0], edges=[["a", "b"]])])
        self.assertEqual(rows[0]["type"], "T")
        # identity on the same plan
        same = A.decode(P0, parts0, anchor, rows)[0]
        self.assertEqual(same["status"], "OK"); self.assertEqual(same["shift_um"], [0.0, 0.0])
        # new plan: partition translated by (+200, -100) and the type grown by 600 in x (anchored E: grows to the west of the right face)
        P1, parts1 = fake_plan(W + 600.0, H), FakeParts((5200.0, 2900.0))
        new = A.decode(P1, parts1, anchor, rows)[0]
        self.assertEqual(new["status"], "OK")
        # right edge of the cell keeps its distance to the right face: u grows by 600, die x = origin + u
        self.assertAlmostEqual(new["new_die_xy"][0], 5200.0 + 900.0 + 600.0, 6)
        self.assertAlmostEqual(new["new_die_xy"][1], 2900.0 + 40.0, 6)

    def test_outside_outline_and_missing_type_are_reported_not_hidden(self):
        anchor = {"T": dict(x="W", y="S")}
        P0, parts0 = fake_plan(W, H), FakeParts((0.0, 0.0))
        rows = A.encode(P0, parts0, anchor, [dict(site_xy_um=[900.0, 40.0], edges=[])])
        small = A.decode(fake_plan(500.0, H), FakeParts((0.0, 0.0)), anchor, rows)[0]
        self.assertEqual(small["status"], "OUTSIDE_OUTLINE")
        gone = A.decode(types.SimpleNamespace(parts={}, types={}), FakeParts((0.0, 0.0)), anchor, rows)[0]
        self.assertEqual(gone["status"], "TYPE_NOT_IN_PLAN")
        gap = A.encode(P0, parts0, anchor, [dict(site_xy_um=[-50.0, -50.0], edges=[])])[0]
        self.assertEqual(gap["note"], "no partition")


class Guards(unittest.TestCase):
    def _rows(self, face):
        P0, parts0 = fake_plan(W, H), FakeParts((0.0, 0.0))
        return A.encode(P0, parts0, {"T": dict(x=face, y="S")}, [dict(site_xy_um=[900.0, 40.0], edges=[])])

    def test_changed_anchor_face_gives_no_position(self):
        rows = self._rows("E")
        P1, parts1 = fake_plan(W + 600.0, H), FakeParts((0.0, 0.0))
        res = A.decode(P1, parts1, {"T": dict(x="W", y="S")}, rows)[0]      # table now says W: a silent shift of a type width otherwise
        self.assertEqual(res["status"], "FACE_CHANGED")
        self.assertNotIn("new_die_xy", res)
        self.assertEqual(res["encoded_faces"], ["E", "S"]); self.assertEqual(res["new_faces"], ["W", "S"])
        same = A.decode(P1, parts1, {"T": dict(x="E", y="S")}, rows)[0]
        self.assertEqual(same["status"], "OK")

    def test_conflict_axis_keeps_the_encoded_face_and_is_listed(self):
        # both faces of the x axis are now fixed (CONFLICT): the type cannot grow in x, the stored distance to E still means the same place
        rows = self._rows("E")
        res = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {"T": dict(x="CONFLICT", y="S")}, rows)[0]
        self.assertEqual(res["status"], "OK"); self.assertEqual(res["conflict_axes"], ["x"])
        self.assertEqual(res["shift_um"], [0.0, 0.0])
        both = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {"T": dict(x="CONFLICT", y="none")}, rows)[0]
        self.assertEqual(both["conflict_axes"], ["x", "y"])
        none = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {"T": dict(x="E", y="S")}, rows)[0]
        self.assertEqual(none["conflict_axes"], [])

    def test_type_missing_from_the_table_is_not_a_conflict(self):
        e = self._rows("E")
        res = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {}, e)[0]        # encoded E tap, type absent from the new table
        self.assertEqual(res["status"], "FACE_CHANGED"); self.assertTrue(res["not_in_table"])
        self.assertNotIn("conflict_axes", res); self.assertNotIn("new_die_xy", res); self.assertNotIn("axis_uv", res)
        w = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {}, self._rows("W"))[0]   # W/S as encoded: stays, flagged
        self.assertEqual(w["status"], "OK"); self.assertTrue(w["not_in_table"]); self.assertNotIn("conflict_axes", w)

    def test_empty_entry_is_a_conflict_but_absent_type_is_not(self):
        e = self._rows("E")
        empty = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {"T": {}}, e)[0]      # type present, no faces known
        self.assertEqual(empty["conflict_axes"], ["x", "y"]); self.assertNotIn("not_in_table", empty)
        absent = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {}, e)[0]
        self.assertTrue(absent["not_in_table"]); self.assertNotIn("conflict_axes", absent)

    def test_y_conflict_axis_keeps_the_encoded_face(self):
        P0, parts0 = fake_plan(W, H), FakeParts((0.0, 0.0))
        rows = A.encode(P0, parts0, {"T": dict(x="W", y="N")}, [dict(site_xy_um=[900.0, 40.0], edges=[])])   # encoded W/N
        res = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {"T": dict(x="W", y="CONFLICT")}, rows)[0]
        self.assertEqual(res["status"], "OK"); self.assertEqual(res["conflict_axes"], ["y"]); self.assertEqual(res["shift_um"], [0.0, 0.0])
        mix = A.decode(fake_plan(W + 300.0, H), FakeParts((0.0, 0.0)), {"T": dict(x="E", y="CONFLICT")}, rows)[0]
        self.assertEqual(mix["status"], "FACE_CHANGED_AXIS"); self.assertEqual(list(mix["axis_uv"]), ["y"])
        self.assertAlmostEqual(mix["axis_uv"]["y"], rows[0]["uv"][1], 6)         # y stays at the encoded N-anchored place
        self.assertNotIn("new_die_xy", mix)

    def test_real_axis_change_with_conflict_axis_gives_position_on_the_conflict_axis_only(self):
        rows = self._rows("W")                                   # encoded W/S, tap at u=900, v=40
        res = A.decode(fake_plan(W, H + 300.0), FakeParts((0.0, 0.0)), {"T": dict(x="CONFLICT", y="N")}, rows)[0]
        self.assertEqual(res["status"], "FACE_CHANGED_AXIS")
        self.assertEqual(res["changed_axes"], ["y"]); self.assertEqual(res["conflict_axes"], ["x"])
        self.assertEqual(list(res["axis_uv"]), ["x"]); self.assertAlmostEqual(res["axis_uv"]["x"], 900.0, 6)
        for k in ("new_die_xy", "new_uv", "shift_um"):
            self.assertNotIn(k, res)                              # a real axis must never get a position
        self.assertEqual((res["encoded_faces"], res["new_faces"]), (["W", "S"], ["W", "N"]))

    def test_both_axes_real_and_changed_keeps_no_position(self):
        rows = self._rows("W")
        res = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {"T": dict(x="E", y="N")}, rows)[0]
        self.assertEqual(res["status"], "FACE_CHANGED"); self.assertEqual(res["changed_axes"], ["x", "y"])
        self.assertNotIn("axis_uv", res); self.assertNotIn("new_die_xy", res)
        one_real = A.decode(fake_plan(W, H), FakeParts((0.0, 0.0)), {"T": dict(x="E", y="S")}, rows)[0]      # real change, no conflict axis
        self.assertEqual(one_real["status"], "FACE_CHANGED"); self.assertNotIn("axis_uv", one_real)

    def test_missing_partition_is_flagged_never_silently_the_first_instance(self):
        rows = self._rows("W")
        two = types.SimpleNamespace(parts={"q1": {"type": "T"}, "q2": {"type": "T"}}, types={"T": {"outline_um": [W, H]}})
        amb = A.decode(two, FakeParts((0.0, 0.0)), {"T": dict(x="W", y="S")}, rows)[0]
        self.assertEqual(amb["status"], "PART_AMBIGUOUS"); self.assertEqual(amb["candidates"], ["q1", "q2"])
        self.assertNotIn("new_die_xy", amb)
        one = types.SimpleNamespace(parts={"q1": {"type": "T"}}, types={"T": {"outline_um": [W, H]}})
        ren = A.decode(one, FakeParts((0.0, 0.0)), {"T": dict(x="W", y="S")}, rows)[0]
        self.assertEqual(ren["status"], "PART_RENAMED"); self.assertEqual(ren["new_part"], "q1")

    def test_body_is_the_clock_bay_legal_body(self):
        try:
            import clock_bay_legal as BL
        except ImportError:
            self.skipTest("clock_bay_legal needs the plan tools")
        self.assertEqual(A.BODY, BL.BODY)


if __name__ == "__main__":
    unittest.main()
