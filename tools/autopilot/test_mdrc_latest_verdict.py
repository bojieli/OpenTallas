"""COREGDS-R2 (COORD 12-01): the ledger takes the LATEST decisive verdict per ODB; a newer PASS supersedes an older FAIL (and its merged-DRC HOLD)."""
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
import merged_drc_gate as G  # noqa: E402


def row(odb, verdict, where="-", die="d", el="e", tool=""):
    return "\t".join([odb, "rec" + odb, where, die, el, verdict, "x", "2026-12-01"] + ([tool] if tool else [])) + "\n"


def ledger(*rows):
    d = Path(tempfile.mkdtemp())
    (d / "MERGED-DRC.tsv").write_text("# hdr\n" + "".join(rows))
    return d / "MERGED-DRC.tsv"


class Latest(unittest.TestCase):
    def test_new_pass_supersedes_old_fail(self):
        p = ledger(row("a1", "FAIL"), row("a1", "PASS", tool="3904d9581550"))
        self.assertIn("a1", G.load_passed(p))

    def test_new_fail_supersedes_old_pass(self):
        p = ledger(row("a1", "PASS"), row("a1", "FAIL"))
        self.assertNotIn("a1", G.load_passed(p))

    def test_unverifiable_and_error_decide_nothing(self):
        self.assertIn("a1", G.load_passed(ledger(row("a1", "PASS"), row("a1", "UNVERIFIABLE"), row("a1", "ERROR"))))
        self.assertNotIn("a1", G.load_passed(ledger(row("a1", "FAIL"), row("a1", "ERROR"))))

    def test_other_odb_fail_does_not_block_pass(self):
        self.assertIn("a2", G.load_passed(ledger(row("a1", "FAIL"), row("a2", "PASS"))))

    def test_host_dir_identity_kept(self):
        p = ledger(row("a1", "PASS", where="h:/x/sign"))
        self.assertIn("h:/x/sign/", G.load_passed(p))


class Holds(unittest.TestCase):
    def test_hold_superseded_only_when_all_odbs_pass(self):
        key = "INDEX:d/e/"
        self.assertEqual(G.superseded_holds(ledger(row("a1", "FAIL"), row("a1", "PASS"))), {key})
        self.assertEqual(G.superseded_holds(ledger(row("a1", "FAIL"), row("a1", "PASS"), row("a2", "FAIL"))), set())

    def test_release_tree_dnc_rows_clear_superseded(self):
        import release_tree_plan as R
        d = Path(tempfile.mkdtemp())
        (d / "MERGED-DRC.tsv").write_text(row("a1", "FAIL") + row("a1", "PASS"))
        (d / "COUNT-DO-NOT-COUNT.tsv").write_text("INDEX:d/e/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: e: fails\t2026-12-01\n"
                                                  "h:/other/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: o: fails\t2026-12-01\n")
        got = {r["dir"]: r["state"] for r in R.dnc_rows(d / "COUNT-DO-NOT-COUNT.tsv")}
        self.assertEqual(got["/e/"] if "/e/" in got else got.get("d/e/"), "CLEARED-SUPERSEDED")
        self.assertEqual(got["/other/"], "HOLD")


if __name__ == "__main__":
    unittest.main()
