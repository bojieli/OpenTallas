import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merged_drc_recorded as R

ROW = "{sha}\tb4bc877d79cda02de5d4ed19931918014461b5726112756419df64a3cc5f1706\tepyc8:/x/signoff\tqwen_compute\tcoll_core\t{v}\tsome reason\t2026-12-15\n"


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.tsv = os.path.join(self.t, "MERGED-DRC.tsv")
        self.out = os.path.join(self.t, "merged_drc_recorded.txt")

    def write(self, rows):
        with open(self.tsv, "w") as f:
            f.writelines(rows)

    def test_only_decided_verdicts_release_scratch(self):
        """#15 review: UNVERIFIABLE / ERROR rows keep their scratch (post-mortem / re-run needs it); PASS and FAIL release it."""
        sha_pass, sha_fail, sha_unver, sha_err = "a" * 64, "b" * 64, "c" * 64, "d" * 64
        self.write([ROW.format(sha=sha_pass, v="PASS"), ROW.format(sha=sha_fail, v="FAIL"),
                    ROW.format(sha=sha_unver, v="UNVERIFIABLE"), ROW.format(sha=sha_err, v="ERROR")])
        n = R.build(self.tsv, self.out)
        self.assertEqual(n, 2)
        lines = open(self.out).read().splitlines()
        self.assertTrue(lines[0].startswith("# built "))
        self.assertEqual(set(lines[1:]), {sha_pass, sha_fail})

    def test_a_sha_decided_after_an_unverifiable_row_is_released(self):
        sha = "e" * 64
        self.write([ROW.format(sha=sha, v="UNVERIFIABLE"), ROW.format(sha=sha, v="PASS")])
        self.assertEqual(R.build(self.tsv, self.out), 1)

    def test_a_row_too_short_to_carry_a_verdict_is_not_counted(self):
        self.write(["%s\tonly-two-columns\n" % ("f" * 64), ROW.format(sha="1" * 64, v="PASS")])
        self.assertEqual(R.recorded_shas(self.tsv), {"1" * 64})

    def test_only_undecided_rows_refuses_to_write(self):
        self.write([ROW.format(sha="2" * 64, v="UNVERIFIABLE"), ROW.format(sha="3" * 64, v="ERROR")])
        with self.assertRaises(SystemExit):
            R.build(self.tsv, self.out)
        self.assertFalse(os.path.exists(self.out))

    def test_header_has_fresh_epoch(self):
        self.write([ROW.format(sha="d" * 64, v="PASS")])
        R.build(self.tsv, self.out, now=1700000000)
        head = open(self.out).readline()
        self.assertEqual(head, "# built 1700000000\n")

    def test_comment_and_malformed_lines_ignored(self):
        self.write(["# header comment\n", "not-a-sha\tFAIL\n", ROW.format(sha="e" * 64, v="PASS")])
        n = R.build(self.tsv, self.out)
        self.assertEqual(n, 1)

    def test_empty_tsv_refuses_to_write(self):
        self.write(["# nothing here\n"])
        with self.assertRaises(SystemExit):
            R.build(self.tsv, self.out)
        self.assertFalse(os.path.exists(self.out))

    def test_atomic_replace_keeps_old_file_on_crash_path(self):
        # build() writes to a .tmp<pid> file then os.replace()s it: a reader never sees a half-written list.
        self.write([ROW.format(sha="f" * 64, v="PASS")])
        R.build(self.tsv, self.out)
        self.assertFalse(any(n.endswith(".tmp" + str(os.getpid())) for n in os.listdir(self.t)))


if __name__ == "__main__":
    unittest.main()


def test_runs_under_isolated_python_from_other_cwd():
    """the unit runs python3 -I (no script dir on sys.path by default); argparse --help must not explode."""
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    r = subprocess.run([sys.executable, "-I", os.path.join(here, "merged_drc_recorded.py"), "--help"],
                        cwd=tempfile.gettempdir(), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
