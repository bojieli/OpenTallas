"""B7 LAUNCH-PREFLIGHT (COORD 12-11): stage2_scan must not queue a kit of a unit that already signed off elsewhere."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage2_scan as S  # noqa: E402


class TestDecideUnchanged(unittest.TestCase):
    def test_existing_reasons_unchanged(self):
        self.assertEqual(S.decide("/x/kitA", True, False, None, False), (True, "routed, not signed off"))
        self.assertEqual(S.decide("/x/kitA", True, False, "SIGNED", False), (False, "newest sign-off is SIGNED"))
        self.assertEqual(S.decide("/x/kitA", False, False, None, False), (False, "no config.mk (not a kit)"))
        self.assertEqual(S.decide("/x/kitA", True, True, None, False), (False, "stage 2 already ran (s2close/S2CLOSE.json)"))
        self.assertEqual(S.decide("/x/kitA", True, False, None, True), (False, "stage 2 already queued or running"))


class TestSignedUnitsSkip(unittest.TestCase):
    def test_sibling_kit_of_a_signed_unit_is_skipped(self):
        ok, why = S.decide("/srv/scratch/claude/LANE/kitA", True, False, None, False, {"kitA"})
        self.assertFalse(ok)
        self.assertIn("STAGE1-TALLY", why)

    def test_unit_not_in_tally_is_unaffected(self):
        self.assertEqual(S.decide("/x/kitB", True, False, None, False, {"kitA"}), (True, "routed, not signed off"))

    def test_empty_or_none_signed_units_is_unaffected(self):
        self.assertEqual(S.decide("/x/kitA", True, False, None, False, None), (True, "routed, not signed off"))
        self.assertEqual(S.decide("/x/kitA", True, False, None, False, set()), (True, "routed, not signed off"))


class TestLoadSignedUnits(unittest.TestCase):
    def test_parses_signed_yes_rows_only(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "STAGE1-TALLY.tsv"
            p.write_text("die\tunit\tkind\tsigned\nS81\tu1\ttype\tyes\nS81\tu2\ttype\tno\nS81\tu3\ttype\tYES\n")
            self.assertEqual(S.load_signed_units(str(p)), {"u1", "u3"})

    def test_missing_file_fails_open(self):
        self.assertEqual(S.load_signed_units("/nowhere/does-not-exist.tsv"), set())

    def test_malformed_rows_are_skipped_not_raised(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "t.tsv"
            p.write_text("die\tunit\tsigned\nS81\tu1\tyes\nshort\trow\n")  # short row has fewer cols than header
            self.assertEqual(S.load_signed_units(str(p)), {"u1"})


if __name__ == "__main__":
    unittest.main()
