import tempfile, unittest
from pathlib import Path

import core_view_db as C
import core_build_match as B

N = "ot_s81sl_capc5r.lef"


class RecordOnly(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.k = Path(self.tmp.name)
        (self.k / "macros").mkdir()
        self.view = b"proven"
        self.rows = {(N, C._sha(self.view)): dict(name=N, base_sha256=C._sha(self.view), sha256=C._sha(self.view), db_sha256="4" * 64, note="RECORD-ONLY: x")}

    def stage(self, body):
        (self.k / "macros" / N).write_bytes(body)
        return C.stage_kit(self.k, rows=self.rows, store=self.k, log=lambda s: None, accept="", wrong={})

    def test_the_listed_view_gets_its_database(self):
        self.assertEqual(self.stage(self.view)[0]["status"], "proven")
        self.assertTrue((self.k / "macros" / "ot_s81sl_capc5r.odb.sha").read_text().startswith("4" * 64))

    def test_another_view_of_the_core_is_not_stopped(self):
        self.assertFalse(self.stage(b"other view"))

    def test_a_kit_naming_another_database_is_not_stopped(self):
        (self.k / "macros" / "ot_s81sl_capc5r.odb.sha").write_text("5" * 64 + "\n")
        self.assertFalse(self.stage(self.view))

    def test_the_committed_rows_match_view_database_and_libraries(self):
        rows = {k: r for k, r in C.table().items() if k[0] == N}
        self.assertTrue(rows)
        self.assertFalse(C.strict(rows))
        db = next(iter(rows.values()))["db_sha256"]
        self.assertEqual(sum(db in dbs for (core, _c, _s), dbs in B.libs_table().items() if core == N[:-4]), 2)


if __name__ == "__main__":
    unittest.main()
