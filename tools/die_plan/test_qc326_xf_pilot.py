"""Small host-only tests for the private QC326 replay."""

from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import qc326_xf_pilot as pilot
else:
    import qc326_xf_pilot as pilot


class XFTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.parent = self.root / "parent.odb"
        self.parent.write_bytes(b"fixture")
        self.out = self.root / "private"

    def test_wrong_parent(self):
        with patch.object(pilot, "run_stage") as runner:
            with self.assertRaisesRegex(ValueError, "digest"):
                pilot.replay(self.parent, self.out)
            runner.assert_not_called()
        self.assertFalse(self.out.exists())

    def test_changed_route(self):
        plan = pilot.bundle(pilot.HERE)
        data = self.root / "qc326_xf"
        data.mkdir()
        for name, raw in plan.items():
            ((self.root if name == "clk_freeze.tcl" else data) / name).write_bytes(raw)
        (data / "ops.txt").write_text("wrong")
        with self.assertRaisesRegex(ValueError, "bundle"):
            pilot.bundle(self.root)

    def test_layout_and_fanout(self):
        files = pilot.bundle(pilot.HERE)

        def tiles(name):
            result = Counter()
            for row in files[name].decode().splitlines():
                _, master, x, y, right, top, orientation = row.split()
                self.assertEqual(int(top) - int(y), 270)
                self.assertEqual((int(right) - int(x)) % 54, 0)
                for site in range(int(x), int(right), 54):
                    result[site, y, orientation, master.split("_")[-1]] += 1
            return result

        before = tiles("erase.tsv")
        self.assertEqual(len(before), 51)
        self.assertEqual(set(before.values()), {1})
        self.assertEqual(before, tiles("install.tsv"))
        pins = {}
        for line in files["conns.tsv"].decode().splitlines():
            net, inst, _, pin = line.split()
            self.assertNotIn((inst, pin), pins)
            pins[inst, pin] = net
        self.assertEqual(Counter(pins.values()),
                         {"net164548": 7, "net164727": 2, "net164728": 3, "_001622_": 3})
        self.assertEqual(pins["_137787_", "B"], pins["place164729", "Y"])
        self.assertEqual(pins["_120415_", "A"], pins["_137787_", "Y"])
        self.assertEqual([line.split()[0] for line in files["ops.txt"].splitlines()],
                         sorted(set(k.encode() for k in pins.values())))

    def test_stage_guards(self):
        expected = pilot.digest(self.parent)
        terms = [str(i) for i in range(15)]

        def run(parent, out, stage):
            self.assertTrue((out / "DO_NOT_COUNT").is_file())
            apply = stage == "apply"
            (out / ("placed.odb" if apply else "6_final.odb")).write_bytes(parent.read_bytes())
            (out / ("candidate.logic" if apply else "final.logic")).write_bytes(parent.read_bytes())
            path = out / ("terminals.tsv" if apply else "final_terms.tsv")
            path.write_text("\n".join(terms if apply else reversed(terms)))

        with patch.multiple(pilot, PARENT=expected, LOGIC=expected,
                            PLACED=expected, ROUTED=expected, run_stage=run):
            pilot.replay(self.parent, self.out)
            self.assertFalse(json.loads((self.out / "replay.json").read_text())["signoff"])
            with self.assertRaises(FileExistsError):
                pilot.replay(self.parent, self.out)
            terms.pop()
            with self.assertRaisesRegex(ValueError, "terminal"):
                pilot.replay(self.parent, self.root / "short")
            self.assertFalse((self.root / "short/replay.json").exists())
            with patch.object(pilot, "ROUTED", "wrong"):
                terms.append("14")
                with self.assertRaisesRegex(ValueError, "digest"):
                    pilot.replay(self.parent, self.root / "bad")
                self.assertFalse((self.root / "bad/replay.json").exists())


if __name__ == "__main__":
    unittest.main()
