#!/usr/bin/env python3
"""ENV-EARLY 12-25: which files of a tools tree COULD write OT_* key K into a kit config.mk although no generator holds the literal text `export K` (env_effect.known_keys).

env_effect.unreached() asks after generation whether K is in config.mk.  Before generation K is certain to be missing only when nothing in the tree that generates the
kit can put it there.  gen_phys.gen_knobs exports every ::env(OT_X) a flow Tcl reads, and several generators write `export {k} = ...` from a table, so a key counts as
possibly written when it is named in
  - any .tcl / .tmpl / .sh / .mk file,
  - a string constant of a .py file (comments and docstrings do not count) that builds config lines (`export {x}`, `export %s`, 'export ' + x) or reads ::env(K),
  - a .py constant NAME = "K" whose NAME a config-writing .py file uses.
A file that cannot be parsed counts as a writer, a tree that cannot be read decides nothing: the answer is then "decided after generation", never a refusal.

  python3 -I knob_writers.py --root DIR [--root DIR ...] [--plan FILE] KEY [KEY ...]     -> one line: KNOB_WRITERS {"scanned": [...], "writers": {KEY: file}}
Self-contained (kit_wave sends it to the generation host)."""
import ast
import json
import os
import re
import subprocess
import sys

SCRIPT = (".tcl", ".tmpl", ".sh", ".mk")
WRITES = re.compile(r"""(?m)(?:["'}]|\\n|override |^[ \t]*)export (?:\{|%s|\\?["'] ?[+%])""")        # not "... view export {path}" inside a message

# knob_consumers.py holds declarations.  kit_wave.py names many keys but writes only OT_CLK_LEAF_* into a config.mk (leafslew_patch_cmd), all read by clk_leaf_repeat.tcl
NOT_WRITERS = ("tools/autopilot/knob_consumers.py", "tools/autopilot/kit_wave.py")


def _files(root, words):
    """files under tools/ and physical/ of root that contain one of the words"""
    tops = [d for d in ("tools", "physical") if os.path.isdir(os.path.join(root, d))]
    if "tools" not in tops:
        return None
    cmd = ["grep", "-rlwFI"] + [f"--include=*{e}" for e in SCRIPT + (".py",)] + ["--exclude=test_*", "--exclude-dir=results", "--exclude-dir=__pycache__", "--exclude-dir=.git"]
    for w in words:
        cmd += ["-e", w]
    try:
        p = subprocess.run(cmd + ["--"] + tops, cwd=root, capture_output=True, text=True, timeout=90)
    except (OSError, subprocess.SubprocessError):
        return None
    return sorted(p.stdout.split("\n")[:-1]) if p.returncode in (0, 1) else None


def _strings(text):
    """string constants of a python source (f-string parts included, docstrings not)"""
    tree = ast.parse(text)
    doc = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)}
    return [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in doc]


def writers(root, keys):
    """-> {key: 'file'} of the keys that something in root may write, or None when root cannot be searched"""
    keys = sorted(set(keys))
    hits = _files(root, keys) if keys else []
    if hits is None:
        return None
    out, names = {}, {}
    word = {k: re.compile(r"(?<!\w)" + re.escape(k) + r"(?!\w)") for k in keys}
    for f in hits:
        if f in NOT_WRITERS:
            continue
        try:
            text = open(os.path.join(root, f), errors="replace").read()
        except OSError:
            return None
        try:
            strings = _strings(text) if f.endswith(".py") else None
        except (SyntaxError, ValueError, RecursionError):
            strings = None                                   # not parsed: every key it names counts
        for k in keys:
            if not word[k].search(text):
                continue
            if strings is None:
                out.setdefault(k, f)
                continue
            named = [s for s in strings if word[k].search(s)]
            if named and (WRITES.search(text) or any(f"env({k})" in s or "export" in s for s in named)):
                out.setdefault(k, f)
            for m in re.finditer(r"(?m)^\s*(\w+)\s*=\s*[\"']" + re.escape(k) + r"[\"']", text):
                names.setdefault(m.group(1), set()).add(k)
    names = {n: ks - set(out) for n, ks in names.items() if ks - set(out)}
    if names:
        users = _files(root, names)
        if users is None:
            return None
        for f in users:
            try:
                text = open(os.path.join(root, f), errors="replace").read()
            except OSError:
                return None
            if f.endswith(".py") and WRITES.search(text):
                for n, ks in names.items():
                    if re.search(r"\b" + re.escape(n) + r"\b", text):
                        for k in ks:
                            out.setdefault(k, f"{f} (through {n})")
    return out


def in_file(path, keys):
    """-> {key: path} of the keys the (large) file names, or None when it cannot be read"""
    out = {}
    for k in keys:
        try:
            rc = subprocess.run(["grep", "-qwF", "-e", k, "--", path], capture_output=True, timeout=90).returncode
        except (OSError, subprocess.SubprocessError):
            return None
        if rc == 0:
            out[k] = path
        elif rc != 1:
            return None
    return out


def scan(roots, keys, plan=None):
    res = dict(scanned=[], writers={})
    for r in roots:
        w = writers(r, keys) if os.path.isdir(r) else None
        if w is not None:
            res["scanned"].append(r)
            for k, f in w.items():
                res["writers"].setdefault(k, f"{r}/{f}")
    if plan:
        w = in_file(plan, keys)
        if w is not None:
            res["scanned"].append(plan)
            for k, f in w.items():
                res["writers"].setdefault(k, f)
    return res


def main(argv):
    roots, keys, plan, it = [], [], None, iter(argv)
    for a in it:
        if a == "--root":
            roots.append(next(it))
        elif a == "--plan":
            plan = next(it)
        else:
            keys.append(a)
    if not roots or not keys:
        print(__doc__)
        return 2
    print("KNOB_WRITERS " + json.dumps(scan(roots, keys, plan)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
