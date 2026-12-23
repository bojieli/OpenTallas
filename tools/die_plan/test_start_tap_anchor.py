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


if __name__ == "__main__":
    unittest.main()
