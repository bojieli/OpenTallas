#!/usr/bin/env python3
"""Write or refresh one die's entry in adopted_plans.json at ADOPT (KV-BAND-CENSUS 12-16).

    adopted_plans_record.py --die qwen_compute --plan /srv/.../plan_roll_qwen_compute_r002t.json \
                            --host epyc8 --host outgoing-giraffe [--host ...] [--committed physical/...json.gz]
                            [--note "..."] [--file path/to/adopted_plans.json] [--print]

It reads the plan once, records the sha256 of its uncompressed bytes and the canonical (sorted/compact) sha that
type_overlay.base_plan_sha256 is compared against, keeps the die keys sorted, and REFUSES to write anything its own
validator rejects -- notably an entry with no --host, because an entry no host can verify skips everywhere, which is how
all four pointers went stale unnoticed (COORD-RULE-VACUOUS-CHECK-1216).

Record a plan that exists on no host with --lost --sha256-prefix <hex> and no --host.  Pass every host you have actually
checked, not every host you expect: the gate FAILS where the record claims a host and the file is not there.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import adopted_plans as AP  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--die", required=True)
    ap.add_argument("--plan", help="absolute path of the plan of record; omit only with --lost")
    ap.add_argument("--host", action="append", default=[], help="a host you have CHECKED holds it; repeatable")
    ap.add_argument("--committed", help="repo-relative .json/.json.gz holding the same content")
    ap.add_argument("--note", default="")
    ap.add_argument("--lost", action="store_true", help="the file exists on no host and git cannot restore it")
    ap.add_argument("--sha256-prefix", help="with --lost: the known sha prefix, when nobody can hash the file")
    ap.add_argument("--file", default=str(AP.JSON_PATH))
    ap.add_argument("--print", action="store_true", help="print the entry instead of writing it")
    a = ap.parse_args(argv)

    entry = {"path": a.plan or "", "hosts": list(dict.fromkeys(a.host)),
             "adopted": datetime.date.today().isoformat()}
    if a.lost:
        entry["lost"] = True
        if a.sha256_prefix:
            entry["sha256_prefix"] = a.sha256_prefix
    else:
        if not a.plan:
            sys.exit("--plan is required unless --lost")
        p = Path(a.plan)
        if not p.is_file():
            sys.exit(f"{p} is not a file on this host: record it from a host that holds it, or use --lost")
        raw, sha = AP.read_plan(p)
        entry["sha256"] = sha
        entry["canonical_sha256"] = AP.canonical_sha(raw)
    if a.committed:
        entry["committed"] = a.committed
    if a.note:
        entry["note"] = a.note

    errs = AP.check_record(a.die, entry)
    if errs:
        sys.exit("refusing to write an entry that the gate would reject:\n  " + "\n  ".join(errs))

    if a.print:
        print(json.dumps({a.die: entry}, indent=1, sort_keys=False))
        return 0

    path = Path(a.file)
    doc = json.loads(path.read_text()) if path.is_file() else {}
    kept = {k: v for k, v in doc.items() if k.startswith("_")}
    dies = {k: v for k, v in doc.items() if not k.startswith("_")}
    old = dies.get(a.die)
    if isinstance(old, dict):      # keep a note the caller did not restate
        for k in ("note", "committed"):
            if k not in entry and k in old:
                entry[k] = old[k]
    dies[a.die] = entry
    path.write_text(json.dumps({**kept, **{k: dies[k] for k in sorted(dies)}}, indent=1) + "\n")
    print(f"{a.die}: recorded in {path}"
          + (f" (lost)" if a.lost else f" sha256 {entry['sha256'][:16]} canonical {entry['canonical_sha256'][:16]} "
                                       f"hosts {','.join(entry['hosts'])}"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
