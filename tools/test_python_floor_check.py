#!/usr/bin/env python3
"""tests for tools/python_floor_check.py (PY-FLOOR-1 12-16).

A guard assertion is not verified until it has been SEEN TO FAIL, so every check here drives the real
script over a real repository it builds on disk -- never a hand-written expectation of its output -- and
each of the two checks is exercised on both sides of its verdict.
"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import python_floor_check as P

GOOD = "x = 1\n"
# PEP 701: a nested same-quote f-string.  Legal from Python 3.12, a SyntaxError on 3.10 and 3.11.
PEP701 = 'v = f"{d["k"]}"\n'


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, check=True)


def mkrepo(tmp, floor=">=3.12", pins=("3.12",), files=((("tools", "a.py"), GOOD),), commit=True):
    """a real git repository with a pyproject, workflow files and tracked python sources"""
    r = Path(tmp)
    (r / "pyproject.toml").write_text('[project]\nname = "x"\nrequires-python = "%s"\n' % floor)
    wf = r / ".github" / "workflows"
    wf.mkdir(parents=True)
    for i, pin in enumerate(pins):
        (wf / ("w%d.yml" % i)).write_text("jobs:\n  j:\n    steps:\n      - uses: actions/setup-python@v5\n"
                                          "        with:\n          python-version: '%s'\n" % pin)
    for parts, body in files:
        p = r.joinpath(*parts)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
    if commit:
        git(r, "init", "-q")
        git(r, "config", "user.email", "t@t")
        git(r, "config", "user.name", "t")
        git(r, "add", "-A")
        git(r, "commit", "-qm", "x")
    return r


def run(repo, *extra):
    """the real CLI: -> (exit code, stdout)"""
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = P.main(["--repo", str(repo), *extra])
    return rc, buf.getvalue()


class Pins(unittest.TestCase):
    def test_agreeing_pins_pass_and_a_single_disagreeing_pin_fails(self):
        """the mutation: move ONE pin off the floor and the check must go red"""
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, floor=">=3.12", pins=("3.12", "3.12", "3.12"))
            rc, out = run(r, "--pins-only")
            self.assertEqual(rc, 0, out)
            self.assertIn("PASS", out)
            self.assertIn("'pins_read': 3", out)                      # the size of what it examined
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, floor=">=3.12", pins=("3.12", "3.10", "3.12"))
            rc, out = run(r, "--pins-only")
            self.assertEqual(rc, 1, out)
            self.assertIn("FAIL", out)
            self.assertIn("pins python-version 3.10", out)
            self.assertIn("requires-python is >=3.12", out)

    def test_no_pin_at_all_fails_rather_than_passing_vacuously(self):
        """nothing to check must not read as nothing wrong: a renamed key would otherwise look clean"""
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, pins=())
            rc, out = run(r, "--pins-only")
            self.assertEqual(rc, 1, out)
            self.assertIn("not the same as nothing wrong", out)

    def test_missing_requires_python_fails(self):
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t)
            (Path(r) / "pyproject.toml").write_text('[project]\nname = "x"\n')
            rc, out = run(r, "--pins-only")
            self.assertEqual(rc, 1, out)
            self.assertIn("no readable requires-python", out)

    def test_the_label_and_the_exit_code_cannot_disagree(self):
        """both come from one problem list; check it end to end on either side of the verdict"""
        for pins, want in ((("3.12",), 0), (("3.10",), 1)):
            with tempfile.TemporaryDirectory() as t:
                rc, out = run(mkrepo(t, pins=pins), "--pins-only")
                self.assertEqual(("FAIL" in out, "PASS" in out), (rc == 1, rc == 0), out)
                self.assertEqual(rc, want, out)


class Parse(unittest.TestCase):
    def test_a_file_the_running_interpreter_cannot_parse_fails_and_is_named(self):
        """the mutation for the parse check, written against the RUNNING interpreter rather than a version string"""
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, files=((("tools", "a.py"), GOOD), (("tools", "b.py"), "def (\n")))
            rc, out = run(r, "--parse-only", "--root", "tools")
            self.assertEqual(rc, 1, out)
            self.assertIn("tools/b.py", out)
            self.assertIn("does not parse on Python %d.%d" % sys.version_info[:2], out)

    def test_pep701_nested_quotes_decide_the_floor(self):
        """this is the evidence behind requires-python: the same bytes are a SyntaxError below 3.12 and fine at/above it"""
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, files=((("tools", "a.py"), PEP701),))
            rc, out = run(r, "--parse-only", "--root", "tools")
            if sys.version_info >= (3, 12):
                self.assertEqual(rc, 0, out)
            else:
                self.assertEqual(rc, 1, out)
                self.assertIn("tools/a.py", out)

    def test_an_empty_sweep_fails_instead_of_passing(self):
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, files=((("tools", "keep.txt"), "x"),))
            rc, out = run(r, "--parse-only", "--root", "tools")
            self.assertEqual(rc, 1, out)
            self.assertIn("not the same as nothing wrong", out)

    def test_a_requested_root_that_is_absent_is_reported_not_dropped(self):
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t)
            rc, out = run(r, "--parse-only", "--root", "tools", "--root", "nope")
            self.assertEqual(rc, 0, out)
            self.assertIn("'roots_missing': ['nope']", out)

    def test_tracked_files_not_in_a_sparse_checkout_are_read_from_head_not_called_unreadable(self):
        """the documented way to run these suites is a sparse checkout, where git ls-files lists files that are
        not on disk.  They must still be parsed, and counted as what they are."""
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, files=((("tools", "a.py"), GOOD), (("tools", "gone.py"), GOOD)))
            os.remove(Path(r) / "tools" / "gone.py")                  # tracked in HEAD, absent from the tree
            rc, out = run(r, "--parse-only", "--root", "tools")
            self.assertEqual(rc, 0, out)
            self.assertIn("'from_head_not_checked_out': 1", out)
            self.assertIn("'from_working_tree': 1", out)
            self.assertIn("'files_unreadable': 0", out)

    def test_a_bad_file_only_present_in_head_is_still_caught(self):
        """the sparse-checkout fallback must not become a hole in the sweep"""
        with tempfile.TemporaryDirectory() as t:
            r = mkrepo(t, files=((("tools", "a.py"), GOOD), (("tools", "bad.py"), "def (\n")))
            os.remove(Path(r) / "tools" / "bad.py")
            rc, out = run(r, "--parse-only", "--root", "tools")
            self.assertEqual(rc, 1, out)
            self.assertIn("tools/bad.py", out)


class ThisRepo(unittest.TestCase):
    def test_this_repository_passes_both_checks_on_the_pinned_interpreter(self):
        """the check the CI step runs.  On the pinned interpreter (>=3.12) the repository must pass outright.

        Below the floor it must NOT assert that the repository still contains 3.12-only files: that would be a
        snapshot of today's content, and the test would go red the moment someone fixed them.  The contract that
        holds on every interpreter is that the guard examined a non-empty sweep and that its verdict agrees with
        its own problem list.  The evidence for the floor itself lives in
        test_pep701_nested_quotes_decide_the_floor, which judges bytes rather than this repository."""
        repo = str(Path(__file__).resolve().parents[1])
        rc, out = run(repo)
        self.assertIn("'pins_read'", out)
        self.assertEqual(("FAIL" in out, "PASS" in out), (rc == 1, rc == 0), out)
        import re as _re
        m = _re.search(r"'files_parsed': (\d+)", out)
        self.assertIsNotNone(m, out)
        self.assertGreater(int(m.group(1)), 0, out)          # the sweep read something
        if sys.version_info >= (3, 12):
            self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main()
