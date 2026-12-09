"""COREGDS-R2: UNVERIFIABLE rows retry when a core candidate appears; core GDS pack is found by exact view bytes."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "die_plan", HERE.parent / "fleet"):
    sys.path.insert(0, str(p))
import merged_drc_queue as Q  # noqa: E402
import merged_gds_drc as M  # noqa: E402


def unit(tmp, element="qkd_ahub", sha="a" * 64):
    d = Path(tmp) / element
    d.mkdir(parents=True, exist_ok=True)
    rec = {"generated": "2026-12-01T00:00:00", "corners": {"tt": {"macro_libs": ["ot_core_x_tt.lib"]}}}
    return dict(die="d", element=element, odb_sha=sha, record="r" * 64, dir=str(d), where="-", signoff=rec)


class Retry(unittest.TestCase):
    def test_unverifiable_retries_only_with_new_candidate(self):
        with tempfile.TemporaryDirectory() as t:
            Q.STATE = Path(t) / "state"
            Q.CORE_STORE = Path(t) / "store"
            u = unit(t)
            # A retryable export already has its parent layout; only the child is missing.
            (Path(u["dir"]) / "6_final.def").write_text("VERSION 5.8 ;\nDESIGN qkd_ahub ;\nEND DESIGN\n")
            row = [u["odb_sha"], u["record"], "-", "d", "qkd_ahub", "UNVERIFIABLE", "no matching core layout for ot_core_x: regenerate", "2026-12-01"]
            self.assertEqual(Q.pending([u], [row]), [])                       # no candidate yet
            core = Q.CORE_STORE / "ot_core_x__12345678"
            core.mkdir(parents=True)
            (core / "6_final.odb").write_text("x")
            self.assertEqual(Q.pending([u], [row]), [u])                      # candidate appeared
            Q.note_tried(u, [u])
            self.assertEqual(Q.pending([u], [row]), [])                       # same candidate set: no loop
            (Q.CORE_STORE / "ot_core_x__87654321").mkdir()
            (Q.CORE_STORE / "ot_core_x__87654321" / "6_final.odb").write_text("y")
            self.assertEqual(Q.pending([u], [row]), [u])                      # new one

    def test_pass_and_fail_rows_still_final(self):
        with tempfile.TemporaryDirectory() as t:
            u = unit(t)
            for v in ("PASS", "FAIL"):
                row = [u["odb_sha"], u["record"], "-", "d", "e", v, "", "2026-12-01"]
                self.assertEqual(Q.pending([u], [row]), [])


class Pack(unittest.TestCase):
    def test_exact_view_bytes(self):
        with tempfile.TemporaryDirectory() as t:
            lef = Path(t) / "k" / "macros" / "core_a.lef"
            lef.parent.mkdir(parents=True)
            lef.write_text("MACRO core_a\nEND core_a\n")
            pack = Path(t) / "pack"
            pack.mkdir()
            os.environ["OT_CORE_GDS_PACK"] = str(pack)
            try:
                self.assertIsNone(M.core_gds_of(str(lef)))
                (pack / ("core_a__%s.gds" % M.sha256_file(str(lef))[:12])).write_text("g")
                self.assertEqual(M.core_gds_of(str(lef)).parent, pack)
                lef.write_text("MACRO core_a\n  SIZE 1 BY 1 ;\nEND core_a\n")   # other view bytes: no match
                self.assertIsNone(M.core_gds_of(str(lef)))
                (lef.parent / "core_a.gds").write_text("beside")                 # beside the LEF wins
                self.assertEqual(M.core_gds_of(str(lef)), lef.with_suffix(".gds"))
            finally:
                del os.environ["OT_CORE_GDS_PACK"]


if __name__ == "__main__":
    unittest.main()
