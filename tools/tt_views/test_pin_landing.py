#!/usr/bin/env python3
"""pin_landing tests: the generated view offers only the legal landings, never hides real metal, and the check goes red when it does."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pin_landing as pl  # noqa: E402

RULE = {"pin": "ck", "layer": "M5", "cut_layer": "V4", "legal_um": [[0.0, 0.024], [0.096, 0.12]]}
LEF = """MACRO m1
  SIZE 1 BY 1 ;
  PIN ck
    DIRECTION INPUT ;
    PORT
      LAYER M5 ;
        RECT  0.000 14.892 0.120 15.372 ;
    END
  END ck
  PIN d
    PORT
      LAYER M5 ;
        RECT  1.000 1.000 1.024 2.000 ;
    END
  END d
  OBS
    LAYER M4 ;
      RECT  0.000 0.000 1.000 1.000 ;
  END
END m1
"""


class T(unittest.TestCase):
    def test_pieces_and_strip(self):
        new, rec = pl.apply_rule(LEF, "m1", RULE)
        self.assertEqual(pl.check_landing(LEF, new, "m1", RULE), [])
        self.assertIn("RECT  0.000 14.892 0.024 15.372 ;", new)
        self.assertIn("RECT  0.096 14.892 0.120 15.372 ;", new)
        self.assertNotIn("RECT  0.000 14.892 0.120 15.372 ;\n    END\n  END ck", new)
        self.assertEqual(rec["obs_strips"], [(24, 96)])
        # the strip is blocked on the pin layer AND on the cut layer
        obs = new.split("  OBS")[1]
        self.assertIn("LAYER M5 ;\n      RECT  0.024 14.892 0.096 15.372 ;", obs)
        self.assertIn("LAYER V4 ;\n      RECT  0.024 14.892 0.096 15.372 ;", obs)
        self.assertIn("RECT  1.000 1.000 1.024 2.000 ;", new)            # other pins untouched

    def test_check_goes_red_when_metal_is_hidden(self):
        new, _ = pl.apply_rule(LEF, "m1", RULE)
        hidden = new.replace("    LAYER M5 ;\n      RECT  0.024 14.892 0.096 15.372 ;\n", "")
        self.assertNotEqual(hidden, new)
        bad = pl.check_landing(LEF, hidden, "m1", RULE)
        self.assertTrue(any("hidden" in b for b in bad), bad)

    def test_check_goes_red_without_cut_obs(self):
        new, _ = pl.apply_rule(LEF, "m1", RULE)
        nocut = new.replace("    LAYER V4 ;\n      RECT  0.024 14.892 0.096 15.372 ;\n", "")
        self.assertNotEqual(nocut, new)
        bad = pl.check_landing(LEF, nocut, "m1", RULE)
        self.assertTrue(any("V4 OBS" in b for b in bad), bad)

    def test_check_goes_red_when_pin_keeps_the_centre(self):
        new, _ = pl.apply_rule(LEF, "m1", RULE)
        wide = new.replace("RECT  0.096 14.892 0.120 15.372 ;", "RECT  0.048 14.892 0.120 15.372 ;")
        bad = pl.check_landing(LEF, wide, "m1", RULE)
        self.assertTrue(any("pin pieces" in b for b in bad), bad)

    def test_refuses_what_it_does_not_understand(self):
        two = LEF.replace("RECT  0.000 14.892 0.120 15.372 ;", "RECT  0.000 14.892 0.060 15.372 ;\n        RECT  0.060 14.892 0.120 15.372 ;")
        with self.assertRaises(pl.LandingError):
            pl.apply_rule(two, "m1", RULE)
        with self.assertRaises(pl.LandingError):
            pl.apply_rule(LEF, "m1", dict(RULE, pin="nope"))
        with self.assertRaises(pl.LandingError):
            pl.apply_rule(LEF, "m1", dict(RULE, legal_um=[[0.0, 0.2]]))

    def test_other_macro_untouched_and_file_rewrite(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m1.lef"
            p.write_text(LEF)
            self.assertEqual(pl.apply_file(p, "m1", {}), [])
            self.assertEqual(p.read_text(), LEF)
            rec = pl.apply_file(p, "m1", {"m1": [RULE]})
            self.assertEqual(rec[0]["check"], "ok")
            self.assertNotEqual(p.read_text(), LEF)

    def test_rules_file_names_sstn_ck(self):
        r = pl.load_rules()["ot_s81_sstn_base566"][0]
        self.assertEqual((r["pin"], r["layer"], r["cut_layer"], r["legal_um"]), ("ck", "M5", "V4", [[0.0, 0.024], [0.096, 0.12]]))

    @unittest.skipUnless(os.environ.get("OT_SSTN_LEF"), "OT_SSTN_LEF=<abstract LEF of ot_s81_sstn_base566> runs the real view")
    def test_real_view(self):
        old = Path(os.environ["OT_SSTN_LEF"]).read_text()
        new, rec = pl.apply_rule(old, "ot_s81_sstn_base566", pl.load_rules()["ot_s81_sstn_base566"][0])
        self.assertEqual(pl.check_landing(old, new, "ot_s81_sstn_base566", pl.load_rules()["ot_s81_sstn_base566"][0]), [])


class Hook(unittest.TestCase):
    """view_export.apply_pin_landing: the export step that uses the rules file"""

    @classmethod
    def setUpClass(cls):
        import view_export as ve
        cls.ve = ve

    def lef(self, d, text):
        p = Path(d) / "ot_s81_sstn_base566.lef"
        p.write_text(text)
        return p

    def test_export_step_rewrites_the_sstn_view(self):
        with tempfile.TemporaryDirectory() as d:
            p = self.lef(d, LEF.replace("MACRO m1", "MACRO ot_s81_sstn_base566").replace("END m1", "END ot_s81_sstn_base566"))
            rec = self.ve.apply_pin_landing(Path(d), "ot_s81_sstn_base566")
            self.assertEqual(rec["applied"][0]["pieces"], [(0, 24), (96, 120)])
            self.assertIn("RECT  0.096 14.892 0.120 15.372 ;", p.read_text())

    def test_other_macro_has_no_rule(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "other.lef").write_text(LEF)
            self.assertIsNone(self.ve.apply_pin_landing(Path(d), "other"))

    def test_a_rule_that_does_not_fit_stops_the_export(self):
        with tempfile.TemporaryDirectory() as d:
            self.lef(d, LEF.replace("MACRO m1", "MACRO ot_s81_sstn_base566").replace("END m1", "END ot_s81_sstn_base566").replace(
                "RECT  0.000 14.892 0.120 15.372 ;", "RECT  0.000 14.892 0.100 15.372 ;"))
            rec = self.ve.apply_pin_landing(Path(d), "ot_s81_sstn_base566")
            self.assertIn("error", rec)

    def test_main_calls_the_step_and_fails_the_export_on_error(self):
        src = (HERE / "view_export.py").read_text()
        self.assertIn("pin_landing_rec = apply_pin_landing(out, a.name, ss=", src)
        self.assertIn('rec["ok"] = rec["ok"] and "error" not in (rec.get("pin_landing") or {})', src)

    def test_receipt_says_so_when_there_is_no_ss_corner(self):
        with tempfile.TemporaryDirectory() as d:
            rec = self.ve.apply_pin_landing(Path(d), "ot_s81_sstn_base566", ss=False)
            self.assertIn("skipped", rec)
            self.assertIn("not applied", rec["skipped"])
            self.assertIsNone(self.ve.apply_pin_landing(Path(d), "other", ss=False))     # no rule: nothing to say


class Refusals(unittest.TestCase):
    def test_two_rectangles_on_the_pin_layer(self):
        two = LEF.replace("RECT  0.000 14.892 0.120 15.372 ;", "RECT  0.000 14.892 0.060 15.372 ;\n        RECT  0.060 14.892 0.120 15.372 ;")
        with self.assertRaises(pl.LandingError) as cm:
            pl.apply_rule(two, "m1", RULE)
        self.assertIn("2 M5 rectangles", str(cm.exception))

    def test_overlapping_legal_ranges(self):
        with self.assertRaises(pl.LandingError) as cm:
            pl.apply_rule(LEF, "m1", dict(RULE, legal_um=[[0.0, 0.060], [0.048, 0.12]]))
        self.assertIn("do not fit", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
