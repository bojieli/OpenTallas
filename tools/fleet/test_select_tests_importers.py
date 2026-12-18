#!/usr/bin/env python3
"""tests for ot-push-main's select_tests() import widening (PUSH-SELECT-1 12-16).

ot-push-main is the only gate that actually runs -- GitHub Actions has been disabled repository-wide since
2026-09-30 -- so a covering test it cannot select is a live hole.  These tests therefore judge the REAL
select_tests() over the REAL repository, discovered rather than enumerated: twice today a hand-written list
of known sites turned out not to be the list that mattered.
"""
import ast
import importlib.machinery
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]


def push_main():
    spec = importlib.util.spec_from_loader("_opm", importlib.machinery.SourceFileLoader("_opm", str(HERE / "ot-push-main")))
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


OPM = push_main()


def imported_names(path):
    """bare module names a file imports, from its AST (function-local imports included)"""
    try:
        tree = ast.parse(Path(path).read_text(encoding="utf-8", errors="replace"))
    except (OSError, SyntaxError):
        return set()
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            out.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            out.add(node.module.split(".")[0])
    return out


class Unit(unittest.TestCase):
    """behaviour, on repositories the test builds itself"""

    def _repo(self, tmp, files):
        r = Path(tmp)
        for rel, body in files.items():
            p = r / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(body)
        return r

    def test_a_test_that_imports_the_module_is_selected_even_with_an_unrelated_name(self):
        """the whole point: the covering test shares no stem with the module"""
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/widget.py": "x = 1\n", "d/test_completely_other.py": "import widget\n"})
            got = OPM.select_tests(["d/widget.py"], root=str(r))
            self.assertEqual([Path(g).name for g in got], ["test_completely_other.py"])

    def test_the_stem_rule_still_applies(self):
        """widening may never select FEWER tests than before"""
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/widget.py": "x = 1\n", "d/test_widget.py": "pass\n",
                               "d/test_widget_extra.py": "pass\n"})
            got = {Path(g).name for g in OPM.select_tests(["d/widget.py"], root=str(r))}
            self.assertEqual(got, {"test_widget.py", "test_widget_extra.py"})

    def test_an_import_inside_a_docstring_or_string_does_not_select(self):
        """the AST decides, not the text: a word-match would have selected this"""
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/widget.py": "x = 1\n",
                               "d/test_prose.py": '"""run `import widget` by hand to reproduce."""\nS = "import widget"\n'})
            self.assertEqual(OPM.select_tests(["d/widget.py"], root=str(r)), [])

    def test_a_function_local_import_does_select(self):
        """these suites import inside the test body constantly, so a top-level-only rule would miss them"""
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/widget.py": "x = 1\n",
                               "d/test_local.py": "def test_x():\n    import widget\n    assert widget\n"})
            self.assertEqual([Path(g).name for g in OPM.select_tests(["d/widget.py"], root=str(r))], ["test_local.py"])

    def test_from_module_import_selects_but_a_relative_import_does_not(self):
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/widget.py": "x = 1\n", "d/test_from.py": "from widget import x\n",
                               "d/test_rel.py": "from . import widget\n"})
            got = {Path(g).name for g in OPM.select_tests(["d/widget.py"], root=str(r))}
            self.assertEqual(got, {"test_from.py"})

    def test_a_tests_subdirectory_is_searched_too(self):
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/widget.py": "x = 1\n", "d/tests/test_sub.py": "import widget\n"})
            self.assertEqual([Path(g).name for g in OPM.select_tests(["d/widget.py"], root=str(r))], ["test_sub.py"])

    def test_an_unparseable_test_is_skipped_not_guessed_at(self):
        """a file that will not parse must not crash the selector nor be selected on a text match"""
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/widget.py": "x = 1\n", "d/test_broken.py": "import widget\ndef (\n",
                               "d/test_ok.py": "import widget\n"})
            got = {Path(g).name for g in OPM.select_tests(["d/widget.py"], root=str(r))}
            self.assertEqual(got, {"test_ok.py"})

    def test_a_non_python_source_keeps_the_stem_rule_only(self):
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/ot-thing": "#!/bin/sh\n", "d/test_ot_thing.py": "pass\n",
                               "d/test_other.py": "import ot_thing\n"})
            got = {Path(g).name for g in OPM.select_tests(["d/ot-thing"], root=str(r))}
            self.assertEqual(got, {"test_ot_thing.py"})

    def test_one_directory_pass_serves_every_stem_in_it(self):
        """the index is cached by DIRECTORY, so a push touching several files there costs one pass"""
        with tempfile.TemporaryDirectory() as t:
            r = self._repo(t, {"d/a.py": "x = 1\n", "d/b.py": "x = 1\n",
                               "d/test_one.py": "import a\n", "d/test_two.py": "import b\n"})
            got = {Path(g).name for g in OPM.select_tests(["d/a.py", "d/b.py"], root=str(r))}
            self.assertEqual(got, {"test_one.py", "test_two.py"})


class Discovery(unittest.TestCase):
    """the real repository, discovered -- no list of known cases"""

    @staticmethod
    def _modules_with_importing_tests(root):
        """[(module, [covering test])] over everything git tracks under `root`, by AST import"""
        r = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z", "--", "%s/*.py" % root],
                           capture_output=True, text=True, timeout=300)
        files = [f for f in r.stdout.split("\0") if f] if r.returncode == 0 else []
        tests = [f for f in files if os.path.basename(f).startswith("test_")]
        mods = [f for f in files if not os.path.basename(f).startswith("test_")]
        by_dir = {}
        for t in tests:
            by_dir.setdefault(os.path.dirname(t), []).append(t)
        out = []
        for mdl in mods:
            stem = os.path.basename(mdl)[:-3]
            covering = [t for t in by_dir.get(os.path.dirname(mdl), []) if stem in imported_names(REPO / t)]
            if covering:
                out.append((mdl, covering))
        return files, mods, tests, out

    def test_every_module_with_an_importing_test_now_selects_at_least_one_of_them(self):
        """DISCOVERY, not enumeration.  Before the widening this failed for 579 modules in tools/."""
        root = "tools/fleet"           # one directory, so the test stays quick; see the census for all of tools/
        files, mods, tests, pairs = self._modules_with_importing_tests(root)
        self.assertTrue(files, "no tracked .py under %s: nothing to check, which is not nothing wrong" % root)
        self.assertTrue(pairs, "no module under %s has a test importing it -- the discovery found nothing to "
                               "judge, which is not the same as finding nothing wrong" % root)
        cwd = os.getcwd()
        os.chdir(REPO)
        try:
            blind = []
            for mdl, covering in pairs:
                selected = set(OPM.select_tests([mdl]))
                if not selected.intersection(covering):
                    blind.append((mdl, covering))
        finally:
            os.chdir(cwd)
        self.assertEqual(blind, [], "%d module(s) of the %d with an importing test under %s are selected by "
                                    "none of their coverage: %s" % (len(blind), len(pairs), root, blind[:8]))

    def test_the_discovery_itself_can_fail(self):
        """the mutation: with the import widening removed, the same discovery must go RED.
        A green discovery test proves nothing unless it has been seen to fail."""
        root = "tools/fleet"
        _, _, _, pairs = self._modules_with_importing_tests(root)
        cwd = os.getcwd()
        os.chdir(REPO)
        try:
            saved = OPM.importers_of
            OPM.importers_of = lambda stem, directory: []        # the pre-widening selector
            try:
                blind = [m for m, cov in pairs if not set(OPM.select_tests([m])).intersection(cov)]
            finally:
                OPM.importers_of = saved
        finally:
            os.chdir(cwd)
        self.assertTrue(blind, "with importers_of() disabled the discovery found no blind module, so it would "
                               "not have caught the defect it exists for")


if __name__ == "__main__":
    unittest.main()
