#!/usr/bin/env python3
"""chain_lint.py CHAIN_SCRIPT...            (prototype KV-AREA-HUB 12-11, moved to tools/die_plan by STACK-TOOLS at COORD's direction)
chain_lint.py --report BIND_REPORT.json...

(a) script mode: fails (rc 1) when a chain script (exchain_tpl.py or a derived exchain_x.py) lacks the parent guard: every line that runs
    `tools/die_plan/bind.py bind` must carry *parent_args() (-> --parent-plan-sha256 / --expect-parent-sha256), and parent_args must be defined.
(b) report mode: fails (rc 1) when a bind_report.json has no parent_plan_sha256 stamp (the bind ran without --parent-plan-sha256: varP6, varF2 and varF3
    binds did), or the stamp is not >= 12 hex.  Run it on the report of every bind a chain relies on."""
import json, re, sys
from pathlib import Path


def lint_script(text):
    defined = "def parent_args" in text
    calls = [(i + 1, ln) for i, ln in enumerate(text.split("\n")) if 'bind.py", "bind"' in ln]
    bad = [i for i, ln in calls if "parent_args()" not in ln]
    return bool(defined and calls and not bad), defined, len(calls), bad


def lint_report(obj):
    sha = str(obj.get("parent_plan_sha256") or "") if isinstance(obj, dict) else ""
    return bool(re.fullmatch(r"[0-9a-fA-F]{12,64}", sha)), sha


def main(argv):
    rc = 0
    if argv and argv[0] == "--report":
        for f in argv[1:]:
            ok, sha = lint_report(json.loads(Path(f).read_text()))
            print("%s %s: parent_plan_sha256=%s" % ("PASS" if ok else "FAIL", f, sha[:12] or "ABSENT"))
            rc |= 0 if ok else 1
        return rc if argv[1:] else 1
    for f in argv:
        ok, defined, n, bad = lint_script(Path(f).read_text())
        print("%s %s: parent_args defined=%s, bind commands=%d, without guard=%s" % ("PASS" if ok else "FAIL", f, defined, n, bad))
        rc |= 0 if ok else 1
    return rc if argv else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
