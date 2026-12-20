#!/usr/bin/env python3
"""select_coverage_census.py -- how much real test coverage ot-push-main's stem rule cannot select.

PUSH-SELECT-1 (12-16).  ot-push-main's select_tests() picks, for a changed source file, only
`test_<stem>*.py` in that file's OWN directory (plus its `tests/` subdirectory).  A module whose tests
live in a differently-named file is therefore selected by nothing, and ot-push-main is the only gate that
actually runs (GitHub Actions has been disabled repository-wide since 2026-09-30).

This is a census, not a fix: for every tracked module it asks what the stem rule selects and what actually
imports that module, and reports the modules where those two sets do not meet.  Discovery over the real
module set -- no hand-written list of known cases.

  python3 -I tools/fleet/select_coverage_census.py [--root tools] [--json OUT] [--limit N]
"""
import argparse
import ast
import collections
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys


def load_push_main(repo):
    """the REAL select_tests() out of ot-push-main, never a reimplementation of it"""
    path = os.path.join(repo, "tools", "fleet", "ot-push-main")
    spec = importlib.util.spec_from_loader("_opm", importlib.machinery.SourceFileLoader("_opm", path))
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


def tracked(repo, pats):
    r = subprocess.run(["git", "-C", repo, "ls-files", "-z", "--", *pats], capture_output=True, text=True, timeout=300)
    return [f for f in r.stdout.split("\0") if f] if r.returncode == 0 else []


def imported_names(src):
    """the bare module names a source file imports, from the AST.

    ast, not a regex: a regex over the text counts `import x` inside a docstring or a string literal, which
    would inflate the census.  ast.walk also catches FUNCTION-LOCAL imports, which these suites use
    constantly, and dotted/relative forms reduce to their first segment -- the name the sibling is known by,
    because every conftest puts its own directory on sys.path."""
    out = set()
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Import):
            out.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            out.add(node.module.split(".")[0])
    return out


def import_index(repo, test_files):
    """{(directory, stem): {test file}} -- which test files import each bare module name, PER DIRECTORY.

    Keyed by directory, not by bare stem alone: `import netpipe` in tools/netpipe/test_netpipe.py resolves to
    its own sibling tools/netpipe/netpipe.py, never to tools/autoloop/adapters/netpipe.py.  A stem-only index
    pairs every like-named module in the repository with that one test and invents coverage that does not
    exist -- it reported 579 blind modules where the honest figure is lower.  The directory is the resolution
    rule (each conftest puts its own directory on sys.path), so the index must carry it."""
    idx = collections.defaultdict(set)
    unparsed = []
    for t in test_files:
        try:
            with open(os.path.join(repo, t), encoding="utf-8", errors="replace") as fh:
                src = fh.read()
        except OSError as e:
            unparsed.append("%s: unreadable (%s)" % (t, e))
            continue
        try:
            names = imported_names(src)
        except SyntaxError as e:
            unparsed.append("%s:%s does not parse (%s)" % (t, e.lineno, e.msg))
            continue
        d = os.path.dirname(t)
        owner = os.path.dirname(d) if os.path.basename(d) == 'tests' else d
        for n in names:
            idx[(owner, n)].add(t)
    return idx, unparsed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--root", action="append", dest="roots")
    ap.add_argument("--json")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--stem-only", action="store_true", help="disable the import widening: measure the OLD rule")
    a = ap.parse_args(argv)
    roots = a.roots or ["tools"]

    opm = load_push_main(a.repo)
    if a.stem_only:
        opm.importers_of = lambda stem, directory: []      # the pre-widening selector, for the before/after
    all_py = tracked(a.repo, [f"{r}/*.py" for r in roots])
    tests = [f for f in all_py if os.path.basename(f).startswith("test_")]
    mods = [f for f in all_py if not os.path.basename(f).startswith("test_")]
    if not all_py:
        print("CENSUS FAIL: no tracked .py read under %s -- nothing to check, which is not the same as nothing wrong" % roots)
        return 1
    idx, unparsed = import_index(a.repo, tests)
    if unparsed:
        print('CENSUS: %d test file(s) could not be read or parsed; their imports are NOT in the index:' % len(unparsed))
        for u in unparsed[:10]:
            print('   ', u)

    cwd = os.getcwd()
    os.chdir(a.repo)
    try:
        rows = []
        for m in mods:
            stem = os.path.basename(m)[:-3]
            covering = idx.get((os.path.dirname(m), stem), set())
            if not covering:
                continue                      # no test imports it: not a selection hole, just untested
            selected = set(opm.select_tests([m]))
            missed = covering - selected
            rows.append({"module": m, "covering": sorted(covering), "selected": sorted(selected),
                         "missed": sorted(missed), "blind": not (covering & selected)})
    finally:
        os.chdir(cwd)

    blind = [r for r in rows if r["blind"]]
    partial = [r for r in rows if not r["blind"] and r["missed"]]
    out = {"roots": roots, "modules_scanned": len(mods), "test_files_scanned": len(tests),
           "modules_with_test_coverage": len(rows), "test_files_unparsed": len(unparsed),
           "blind_modules": len(blind), "partially_selected_modules": len(partial),
           "covering_files_never_selected": sum(len(r["missed"]) for r in rows),
           "blind": [{"module": r["module"], "covering": r["covering"]} for r in blind]}
    print("SELECT-CENSUS roots=%s scanned %d modules / %d test files; %d modules have a test that imports them" %
          (roots, len(mods), len(tests), len(rows)))
    print("  BLIND (covered by a test, selected by NONE of it): %d" % len(blind))
    print("  partially selected (some covering test not selected): %d" % len(partial))
    print("  covering (module, test) pairs the stem rule never selects: %d" % out["covering_files_never_selected"])
    for r in blind[:a.limit]:
        print("    %-52s <- %s" % (r["module"], ", ".join(os.path.basename(x) for x in r["covering"][:4])))
    if len(blind) > a.limit:
        print("    ... and %d more" % (len(blind) - a.limit))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
