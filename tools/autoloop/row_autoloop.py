#!/usr/bin/env python3
"""AUTOLOOP row script for tools/die_plan/row_gate.py (`--row script:row_autoloop.py::{in} {out} {report} BUNDLE`, FIRST row).

Installs the generator outputs of a passed loop into the gate's forked die tree (each only over exactly the bytes the loop
started from: another change of the same file is a row conflict) and merges the loop's lag entries into
physical/die_plan/<die>/autoloop_lag.json.  The plan itself is passed through; the loop's plan delta is the following
`merge:` row.  Stdlib only.
"""
import hashlib
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutreq  # noqa: E402


def sha(p):
    try:
        with open(p, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return ""


def same(have, want):
    """sha fields of a cut_response may be abbreviated; "" = the file is absent"""
    return have == want if not want else len(want) >= 12 and have.startswith(want)


def tree_of(plan_in):
    i = os.path.abspath(plan_in).rfind("/physical/die_plan/")
    if i < 0:
        raise SystemExit("row_autoloop must be the first row: %s is not a plan inside a tree" % plan_in)
    return os.path.abspath(plan_in)[:i]


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".al_tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    if os.path.exists(path):
        shutil.copymode(path, tmp)
        os.chmod(tmp, os.stat(tmp).st_mode | 0o200)
    d = os.path.dirname(path)
    mode = os.stat(d).st_mode
    if not mode & 0o200:
        os.chmod(d, mode | 0o200)
    os.replace(tmp, path)               # new inode: a hardlinked source copy is never written through
    if not mode & 0o200:
        os.chmod(d, mode)


def apply(tree, bundle):
    """-> report dict; conflicts non-empty = nothing written"""
    man = json.loads(open(os.path.join(bundle, "manifest.json")).read())
    todo, done, conf = [], [], []
    for f in man["files"]:
        rel = os.path.normpath(f["path"])
        if os.path.isabs(rel) or rel.startswith(".."):
            conf.append("%s: not a tree-relative path" % f["path"])
            continue
        have = sha(os.path.join(tree, rel))
        if same(have, f["sha_after"]):
            done.append(rel)
        elif same(have, f["sha_before"]):
            todo.append(rel)
        else:
            conf.append("%s: tree has %s, loop started from %s" % (rel, have[:12] or "no file", f["sha_before"][:12] or "no file"))
    lag = cutreq.lag_path(tree, man["die"])
    table = cutreq.load_lag(lag, man["die"])
    merged, changed = cutreq.merge_lag(table, man["lag_entries"])
    if not conf:
        for rel in todo:
            with open(os.path.join(bundle, "files", rel), "rb") as fh:
                put(os.path.join(tree, rel), fh.read())
        if changed:
            os.makedirs(os.path.dirname(lag), exist_ok=True)
            cutreq.dump(merged, lag)
    return {"type": man["type"], "installed": todo if not conf else [], "already": done, "conflicts": conf, "lag_entries": len(man["lag_entries"])}


def main(argv):
    if len(argv) != 4:
        print("usage: row_autoloop.py IN OUT REPORT BUNDLE", file=sys.stderr)
        return 2
    plan_in, plan_out, report, bundle = argv
    r = apply(tree_of(plan_in), bundle)
    with open(report, "w") as f:
        json.dump(r, f, indent=1)
    if r["conflicts"]:
        print("row_autoloop conflict: %s" % "; ".join(r["conflicts"]), file=sys.stderr)
        return 1
    shutil.copyfile(plan_in, plan_out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
