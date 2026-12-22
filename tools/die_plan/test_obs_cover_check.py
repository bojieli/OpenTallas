import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import obs_cover_check as O

LEF = """MACRO tt_part
  SIZE 100 BY 100 ;
  PIN a
    PORT
      LAYER M8 ;
        RECT 1 1 2 2 ;
    END
  END a
  OBS
    LAYER M8 ;
      RECT 0 0 100 50 ;
    LAYER M9 ;
      RECT 0 0 100 100 ;
  END
END tt_part
"""


def kit(td, lef=LEF, wires=("S\tM8\t10000\t10000\t20000\t10200\tn\tSIGNAL\n", "P\tM9\t0\t0\t100000\t400\n")):
    os.makedirs(td + "/kit/abstracts")
    os.makedirs(td + "/w/tt")
    if lef is not None:
        open(td + "/kit/abstracts/tt_part.lef", "w").write(lef)
    open(td + "/w/tt/wires.tsv", "w").write("#DBU 1000\n" + "".join(wires))
    return td + "/kit", td + "/w"


class T(unittest.TestCase):
    def run_(self, **kw):
        with tempfile.TemporaryDirectory() as td:
            k, w = kit(td, **kw)
            return O.check(k, w, full=True), O.main(["--kit", k, "--wires", w, "--full"])

    def test_covered_passes(self):
        res, rc = self.run_()
        self.assertEqual(rc, 0)
        self.assertEqual(res["tt"]["M8"]["uncovered"], 0)

    def test_planted_wire_without_obs_is_red(self):
        # M8 wire at y 70 um: the OBS only reaches y 50
        res, rc = self.run_(wires=("S\tM8\t10000\t70000\t20000\t70200\tn\tSIGNAL\n",))
        self.assertEqual(rc, 1)
        self.assertEqual(res["tt"]["M8"]["uncovered"], 1)

    def test_layer_without_any_obs_is_red(self):
        res, rc = self.run_(wires=("S\tM10\t10000\t10000\t20000\t10200\tn\tSIGNAL\n",))
        self.assertEqual(rc, 1)

    def test_missing_lef_is_failure_not_skip(self):
        with tempfile.TemporaryDirectory() as td:
            k, w = kit(td, lef=None)
            self.assertEqual(O.main(["--kit", k, "--wires", w]), 1)

    def test_sampling_is_named_and_full_tests_all(self):
        wires = tuple("S\tM8\t%d\t70000\t%d\t70200\tn\tSIGNAL\n" % (i * 100, i * 100 + 50) for i in range(50))
        with tempfile.TemporaryDirectory() as td:
            k, w = kit(td, wires=wires)
            r = O.check(k, w, sample=5)
            self.assertEqual(r["tt"]["M8"]["tested"], 5)
            self.assertEqual(O.check(k, w, full=True)["tt"]["M8"]["tested"], 50)


if __name__ == "__main__":
    unittest.main()
