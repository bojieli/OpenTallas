#!/usr/bin/env python3
"""python_floor_check.py -- PY-FLOOR-1 (12-16): the repository's declared Python floor must be true.

Two checks, because the floor was false in main for close to a month and nothing noticed:

  pins     every `python-version:` in .github/workflows/*.yml agrees with pyproject's `requires-python` floor.
           A pin below the floor is how CI came to run an interpreter the code cannot use.
  parse    every tracked *.py under the named roots parses with the RUNNING interpreter.
           This is the check that gives the floor evidence instead of assertion: on 3.10 it fails and names
           the 10 files that need a >=3.12 parser (PEP 701 f-strings); on 3.12 it passes.

Both report the SIZE of what they examined and FAIL on zero or unreadable input, per input, not per run: a
check that cannot tell "nothing to check" from "the thing is missing" is a failing check, and a parse sweep
that silently found no files is indistinguishable from a clean one.

  python3 -I tools/python_floor_check.py [--root DIR ...] [--repo DIR] [--pins-only | --parse-only]

Exit 0 only when every requested check passed with a non-empty input.  The printed verdict and the exit code
come from one list of problems, so they cannot disagree.
"""
import argparse
import ast
import os
import re
import subprocess
import sys

DEFAULT_ROOTS = ("tools", "physical", "tests", "compiler", "runtime")
FLOOR_RE = re.compile(r'^\s*requires-python\s*=\s*"[>=~^]*\s*([0-9]+)\.([0-9]+)', re.M)
PIN_RE = re.compile(r"^\s*python-version:\s*['\"]?([0-9]+)\.([0-9]+)", re.M)


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def floor_of(repo):
    """(major, minor) from pyproject's requires-python, or None when it is absent/unparsed"""
    p = os.path.join(repo, "pyproject.toml")
    if not os.path.exists(p):
        return None
    m = FLOOR_RE.search(read(p))
    return (int(m.group(1)), int(m.group(2))) if m else None


def workflow_pins(repo):
    """[(file, line, (major, minor))] of every python-version pin in the workflow files"""
    d = os.path.join(repo, ".github", "workflows")
    out = []
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if not name.endswith((".yml", ".yaml")):
            continue
        text = read(os.path.join(d, name))
        for m in PIN_RE.finditer(text):
            out.append((name, text[:m.start()].count("\n") + 1, (int(m.group(1)), int(m.group(2)))))
    return out


def check_pins(repo):
    """-> (problems, sizes)"""
    bad, floor, pins = [], floor_of(repo), workflow_pins(repo)
    sizes = {"requires_python": "%d.%d" % floor if floor else None, "pins_read": len(pins)}
    if floor is None:
        bad.append("pyproject.toml has no readable requires-python: the floor every pin is judged against is missing")
    if not pins:
        bad.append("no python-version pin found in .github/workflows: nothing to check, which is not the same as "
                   "nothing wrong (a renamed key would read exactly like a clean run)")
    for name, line, pin in pins:
        if floor and pin != floor:
            bad.append("%s:%d pins python-version %d.%d but pyproject requires-python is >=%d.%d"
                       % (name, line, pin[0], pin[1], floor[0], floor[1]))
    return bad, sizes


def tracked_py(repo, roots):
    """tracked *.py under roots, from git when it is available, else the working tree"""
    try:
        r = subprocess.run(["git", "-C", repo, "ls-files", "-z", "--", *[f"{x}/*.py" for x in roots]],
                           capture_output=True, text=True, timeout=300)
        if r.returncode == 0:
            return [f for f in r.stdout.split("\0") if f]
    except (OSError, subprocess.SubprocessError):
        pass
    out = []
    for root in roots:
        for dirpath, _, names in os.walk(os.path.join(repo, root)):
            out += [os.path.relpath(os.path.join(dirpath, n), repo) for n in names if n.endswith(".py")]
    return sorted(out)


def from_index(repo, paths):
    """{path: source} for tracked paths the WORKING TREE does not hold.

    git ls-files reads the index, so in a sparse checkout (the documented way to run these suites: `sparse-checkout
    set --cone tools physical rtl`) thousands of tracked files are absent from disk.  Reporting those as unreadable
    would be a false alarm, and dropping them would silently shrink the sweep -- either way the count would stop
    meaning what it says.  So read them from HEAD instead, in ONE `git cat-file --batch`, and parse them too."""
    if not paths:
        return {}
    # bytes throughout: cat-file's header gives a BYTE count, so the stream can only be split on bytes.
    try:
        r = subprocess.run(["git", "-C", repo, "cat-file", "--batch"],
                           input=b"".join(b"HEAD:" + p.encode() + b"\n" for p in paths),
                           capture_output=True, timeout=600)
        if r.returncode != 0:
            return {}
    except (OSError, subprocess.SubprocessError):
        return {}
    out, buf, i = {}, r.stdout, 0
    for p in paths:
        nl = buf.find(b"\n", i)
        if nl < 0:
            break
        head = buf[i:nl].split()
        if len(head) != 3 or head[1] != b"blob":       # "<name> missing" / anything unexpected: leave it out
            i = nl + 1
            continue
        n = int(head[2])
        out[p] = buf[nl + 1:nl + 1 + n].decode("utf-8", "replace")
        i = nl + 1 + n + 1                             # the blob, then the newline cat-file appends
    return out


def check_parse(repo, roots):
    """-> (problems, sizes).  Absent roots are reported, not silently dropped."""
    present = [r for r in roots if os.path.isdir(os.path.join(repo, r))]
    missing = [r for r in roots if r not in present]
    files = tracked_py(repo, present) if present else []
    absent = [f for f in files if not os.path.exists(os.path.join(repo, f))]
    indexed = from_index(repo, absent)
    bad, unreadable, from_tree = [], 0, 0
    for f in files:
        if f in indexed:
            src = indexed[f]
        elif f in set(absent):
            unreadable += 1
            bad.append("%s: tracked but readable from neither the working tree nor HEAD" % f)
            continue
        else:
            try:
                src = read(os.path.join(repo, f))
                from_tree += 1
            except OSError as e:
                unreadable += 1
                bad.append("%s: unreadable (%s)" % (f, e))
                continue
        try:
            ast.parse(src, filename=f)
        except SyntaxError as e:
            bad.append("%s:%s does not parse on Python %d.%d: %s"
                       % (f, e.lineno, sys.version_info[0], sys.version_info[1], e.msg))
    sizes = {"roots_present": present, "roots_missing": missing, "files_parsed": from_tree + len(indexed),
             "from_working_tree": from_tree, "from_head_not_checked_out": len(indexed),
             "files_unreadable": unreadable, "interpreter": "%d.%d.%d" % sys.version_info[:3]}
    if not files:
        bad.append("no tracked .py file read under %s: nothing to check, which is not the same as nothing wrong"
                   % (present or "any requested root"))
    return bad, sizes


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--root", action="append", dest="roots")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--pins-only", action="store_true")
    g.add_argument("--parse-only", action="store_true")
    a = ap.parse_args(argv)
    roots = a.roots or list(DEFAULT_ROOTS)

    bad, sizes = [], {}
    if not a.parse_only:
        b, s = check_pins(a.repo)
        bad += b
        sizes.update(s)
    if not a.pins_only:
        b, s = check_parse(a.repo, roots)
        bad += b
        sizes.update(s)
    # one list decides both the printed verdict and the exit code
    print("PYTHON_FLOOR_CHECK %s%s read %s" % ("FAIL" if bad else "PASS",
                                               (" [%d problem(s)]" % len(bad)) if bad else "", sizes))
    for p in bad[:40]:
        print("  ", p)
    if len(bad) > 40:
        print("   ... and %d more" % (len(bad) - 40))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
