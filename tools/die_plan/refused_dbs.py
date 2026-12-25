#!/usr/bin/env python3
"""REFUSED-DBS (COORD 2026-12-25): a counting die assembly stops when it places a counted database that no longer fits the plan.

Why: seven counted S81 blocks contain registers that are not in the RTL; from plan T28 on the die would connect them with wrong cycle counts,
and no other gate sees it (outline, pins and database sha all agree).  The list is refused_dbs_<die>.json next to this file:
  entries  [{type, db_sha256 (64 hex), reason}]   keyed by the DATABASE, so a successor database of the same type passes
The databases come from the kit's own inputs (die_trial.kvhalo_built: view LEF header and block-metal map), never from the plan or a tally.
A listed type in the plan whose database the kit cannot name is a refusal too.  do_not_count=True (trials) prints the same lines and continues.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "opentallas.refused_dbs.v1"
SHA = re.compile(r"[0-9a-f]{64}")


def load(path):
    d = json.loads(Path(path).read_text())
    if d.get("schema") != SCHEMA or not d.get("entries"):
        raise SystemExit(f"refused-dbs: {path} is not a {SCHEMA} list with entries")
    for e in d["entries"]:
        if not (e.get("type") and e.get("reason") and SHA.fullmatch(str(e.get("db_sha256")))):
            raise SystemExit(f"refused-dbs: {path}: entry needs type, reason and a full db_sha256: {e}")
    return d


def find(types, here=HERE):
    """the lists of this folder that name a type of the plan (the plan's own types decide, not a die name somebody has to pass)"""
    return [d for d in (load(f) for f in sorted(Path(here).glob("refused_dbs_*.json"))) if {e["type"] for e in d["entries"]} & set(types)]


def check(d, types, built, why=None):
    """-> [finding].  built {type: db sha256 placed by the kit}, why {type: reason there is none}"""
    bad, types = [], set(types)
    for e in d["entries"]:
        for tn, sha in sorted(built.items()):          # the database is refused under any type name
            if tn in types and sha == e["db_sha256"]:
                bad.append(f"{tn}: database {sha} is refused: {e['reason']}")
    for tn in sorted({e["type"] for e in d["entries"]} & types):
        if not SHA.fullmatch(str(built.get(tn) or "")):
            bad.append(f"{tn}: a refused database exists for this type and the kit cannot name the one it places ({(why or {}).get(tn, 'no database sha')})")
    return bad


def gate(types, built, why=None, do_not_count=False, here=HERE):
    """SystemExit on any finding of a counting kit; -> record for kit.json"""
    lists = find(types, here)
    if not lists:
        return {"status": "NOT-APPLICABLE", "refused": []}
    bad = [b for d in lists for b in check(d, types, built, why)]
    if bad:
        print(f"REFUSED-DBS {'WARNING (DO_NOT_COUNT trial)' if do_not_count else 'FAIL'}: {len(bad)}\n  " + "\n  ".join(bad), flush=True)
        if not do_not_count:
            raise SystemExit(f"refused-dbs: {len(bad)} finding(s): place a successor database (use --do-not-count for a trial)")
    else:
        print(f"REFUSED-DBS PASS: {sum(len(d['entries']) for d in lists)} listed database(s), none placed", flush=True)
    return {"status": "FAIL" if bad else "PASS", "refused": bad, "do_not_count": bool(do_not_count)}
