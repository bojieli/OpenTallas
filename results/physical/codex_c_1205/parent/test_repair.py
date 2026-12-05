"""Validate the measured full-parent guide edit against the recorded failed worker."""
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = json.loads((HERE / "inspection.json").read_text())
CHANGES = json.loads((HERE / "repairs.json").read_text())
WITNESS = CHANGES["witness"]

def intersects(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

class GuideGeometry(unittest.TestCase):
    def test_count_and_accounting(self):
        rows = CHANGES["nets"]
        self.assertEqual(len({r["net"] for r in rows}), CHANGES["total"])
        self.assertEqual(sum(r["changed"] for r in rows), CHANGES["guides"])
        self.assertEqual(sum(CHANGES["per_instance"].values()), len(rows))

    def test_original_worker(self):
        box = SOURCE["worker"]
        before = WITNESS["before"]
        after = WITNESS["after"]
        self.assertEqual(before, [b for layer, b in SOURCE["guides"]])
        self.assertEqual(sum(intersects(box, b) for b in before), 1)
        self.assertFalse(any(intersects(box, b) for b in after))
        self.assertTrue(all(b[0] < b[2] and b[1] < b[3] for b in after))
        for port in (WITNESS["pin"], WITNESS["peer"]):
            self.assertTrue(any(intersects(b, port) for b in after))

    def test_contact_preservation(self):
        before, after = WITNESS["before"], WITNESS["after"]
        self.assertEqual(len(before), len(after))
        for i in range(len(before)):
            for j in range(i):
                if intersects(before[i], before[j]):
                    self.assertTrue(intersects(after[i], after[j]), (i, j))

if __name__ == "__main__":
    unittest.main()
