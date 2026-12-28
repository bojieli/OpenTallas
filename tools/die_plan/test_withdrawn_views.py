import tempfile, unittest
from pathlib import Path

import core_view_db as C


class Withdrawn(unittest.TestCase):
    def kit(self, d, body):
        (Path(d) / "macros").mkdir()
        (Path(d) / "macros" / "x.lef").write_bytes(body)
        (Path(d) / "w.tsv").write_text("x.lef\t%s\tuse the other one\n" % C._sha(b"bad"))
        return Path(d) / "w.tsv"

    def test_a_listed_view_warns_and_another_does_not(self):
        for body, n in ((b"bad", 1), (b"good", 0)):
            with tempfile.TemporaryDirectory() as d:
                t = self.kit(d, body)
                got = C.warn_withdrawn(d, log=lambda s: None, path=t)
                self.assertEqual(len(got), n)

    def test_the_committed_list_reads(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "macros").mkdir()
            self.assertEqual(C.warn_withdrawn(d), [])


if __name__ == "__main__":
    unittest.main()
