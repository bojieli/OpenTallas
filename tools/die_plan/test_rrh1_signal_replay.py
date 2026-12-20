"""Small positive and drift controls for the isolated rr_h1 replay."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rrh1_signal_replay as rr  # noqa: E402


class Replay(unittest.TestCase):
    def test_wrong_input_does_not_publish(self):
        with tempfile.TemporaryDirectory() as td:
            source, out = Path(td) / "source", Path(td) / "new"
            source.write_bytes(b"other database")
            with self.assertRaisesRegex(ValueError, "wrong original"):
                rr.replay(source, out)
            self.assertFalse(out.exists())
            self.assertEqual(source.read_bytes(), b"other database")

    def test_absent_or_unreviewed_wire(self):
        with self.assertRaisesRegex(ValueError, "preimage"):
            rr.edits({rr.LANDING: []})

    def test_rectangles(self):
        for spec in rr.CAPS.values():
            layer, x, y, old, new = spec
            cap = [("path", layer, "ROUTED", None), ("pt", x, y, 4), ("rect", *old)]
            via = [("path", layer, "ROUTED", None), ("pt", x, y, 9), ("via", "VIA23", True, 10)]
            expected = [] if new is None else cap[:2] + [("rect", *new)]
            self.assertEqual(rr.capped(cap + via, spec), expected + via)
            for bad in (cap * 2, via, cap + via[2:], cap[:2] + [("rect", 0, 0, 1, 1)]):
                with self.assertRaises(ValueError):
                    rr.capped(bad, spec)

    def test_whole_landing_moves_together(self):
        ops = []
        for i, (layer, x) in enumerate([("M3", 138069), ("M2", 137673), ("M2", 138069),
                                        ("M2", 138069), ("M1", 137673)]):
            ops.extend([("path", layer, "ROUTED", None), ("pt", x, 184257, i)])
        moved = rr.moved(ops)
        self.assertEqual(moved[::2], ops[::2])
        for a, b in zip(ops[1::2], moved[1::2]):
            self.assertEqual(b, ("pt", a[1], a[2]+36, a[3]))
        with self.assertRaises(ValueError):
            rr.moved(ops[:-2])


if __name__ == "__main__":
    unittest.main()
