"""abstract_detail pinsliver (WING-NM 12-05): a disconnected sub-minimum-length fragment of a signal pin becomes OBS.
Case = S81 bfwing, ot_v41_bf_col3_c pin h_x_a[118]: a 2 nm x 24 nm M4 fragment on the track next to pin h_w_a[118]'s line end
(the one Lef58EolKeepOut marker the parent router could never clear)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_detail as A

LEF = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 100 BY 100 ;
  PIN h_w_a[118]
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 65.76 0.084 65.784 ;
        RECT  0.084 65.76 0.131 65.784 ;
    END
  END h_w_a[118]
  PIN h_x_a[118]
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 65.952 0.084 65.976 ;
        RECT  0.084 65.952 0.132 65.976 ;
        RECT  0.13 65.808 0.132 65.832 ;
    END
  END h_x_a[118]
  PIN lone
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 10 0.02 10.024 ;
    END
  END lone
  PIN two
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 20 0.084 20.024 ;
      LAYER M5 ;
        RECT  0.03 20 0.054 20.3 ;
    END
  END two
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M4 ;
        RECT  0 30 5 30.024 ;
        RECT  7 30 7.002 30.024 ;
    END
  END VDD
  OBS
      LAYER M3 ;
        RECT  0 0 100 100 ;
      LAYER M4 ;
        RECT  0.132 65.808 2.873 65.832 ;
      LAYER M4 ;
        RECT  5 5 6 5.024 ;
  END
END core
END LIBRARY
"""


class T(unittest.TestCase):
    def setUp(self):
        self.lines = LEF.splitlines(keepends=True)

    def test_fragment_moves_to_obs(self):
        new, rep = A.demote_pin_slivers(self.lines)
        self.assertEqual(rep["demoted_rects"], 1)
        self.assertEqual(rep["pins"], {"h_x_a[118]": [["M4", 130, 65808, 132, 65832]]})
        txt = "".join(new)
        head, body, _ = A._split(new)
        self.assertNotIn("0.13 65.808 0.132 65.832", "".join(head))                # left the PIN
        self.assertIn("RECT  0.13 65.808 0.132 65.832 ;", "".join(body))            # same metal, now OBS M4
        self.assertEqual(txt.count("RECT  0.13 65.808 0.132 65.832"), 1)
        self.assertEqual(len(new), len(self.lines))                                # one line moved, nothing else

    def test_everything_else_is_byte_identical(self):
        new, _ = A.demote_pin_slivers(self.lines)
        gone = "        RECT  0.13 65.808 0.132 65.832 ;\n"
        added = "     RECT  0.13 65.808 0.132 65.832 ;\n"
        want = [ln for ln in self.lines if ln != gone]
        got = list(new)
        got.remove(added)
        self.assertEqual(got, want)
        i = new.index(added)
        self.assertEqual(new[i - 1].strip(), "LAYER M4 ;")                         # under the first M4 OBS group

    def test_untouched_pins(self):
        _, rep = A.demote_pin_slivers(self.lines)
        for p in ("lone", "two", "VDD", "h_w_a[118]"):      # only shape / cross-layer stack with a real group / PG / connected rects
            self.assertNotIn(p, rep["pins"])

    def test_largest_group_is_never_demoted(self):
        lef = LEF.replace("        RECT  0 65.952 0.084 65.976 ;\n        RECT  0.084 65.952 0.132 65.976 ;\n", "        RECT  0 65.952 0.03 65.976 ;\n")
        new, rep = A.demote_pin_slivers(lef.splitlines(keepends=True))
        self.assertEqual(rep["pins"], {"h_x_a[118]": [["M4", 130, 65808, 132, 65832]]})
        self.assertIn("RECT  0 65.952 0.03 65.976", "".join(A._split(new)[0]))

    def test_layer_filter_and_idempotent(self):
        new, rep = A.demote_pin_slivers(self.lines, {"M5"})
        self.assertEqual((rep["demoted_rects"], new), (0, self.lines))
        once, _ = A.demote_pin_slivers(self.lines)
        twice, rep2 = A.demote_pin_slivers(once)
        self.assertEqual((rep2["demoted_rects"], twice), (0, once))

    def test_no_obs_section(self):
        lef = LEF[:LEF.index("  OBS")] + "END core\nEND LIBRARY\n"
        new, rep = A.demote_pin_slivers(lef.splitlines(keepends=True))
        self.assertEqual(rep["demoted_rects"], 0)


if __name__ == "__main__":
    unittest.main()
