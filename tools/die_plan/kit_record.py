#!/usr/bin/env python3
"""Write-once record of a built kit, kept OUTSIDE the kit directory.

Why: count_align_plan --start-solved believes a solved START leg list against the stages file the kit's own kit.json records
(die_cells_file).  A kit directory forged as a whole (own stages file, own kit.json, own sha) passes that check.  The build job writes this
record when the kit step ends, to a directory the kit's author does not control (the hub evidence folder); the consumer
(count_align_plan --start-solved-kit-record) compares the kit it is given with the record.

  kit_record.py write KITDIR --record-dir DIR   -> DIR/<sha256 of kit.json>.json, created with O_EXCL (write-once);
                                                   the same record again is fine, a different record for the same kit sha is an ERROR (rc 1), never overwritten
  kit_record.py check KITDIR RECORD             -> rc 0 when the kit matches the record, else rc 1 with every problem

record {schema ot_kit_record/1, kit_json_sha256, plan_sha256, die_cells: {status: NONE} | {name, sha256}} -- no path, no time: the same kit gives the same bytes.

REMAINING LIMIT (state it wherever a PASS is quoted): the record is only as good as the place it is written to.  Anyone who can write the record
directory can write a matching forged kit + record; and a kit that is forged BEFORE the build job's record step, on the build host, is recorded as it is.
This closes 'the kit directory forged on its own', not 'the evidence folder and the kit forged together'."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

SCHEMA = "ot_kit_record/1"


def _sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def record_of(kit_dir):
    """(record, problems) computed from the kit as it is on disk now"""
    kd = Path(kit_dir)
    problems = []
    try:
        raw = (kd / "kit.json").read_bytes()
        kit = json.loads(raw)
    except (OSError, ValueError) as e:
        return None, [f"{kd}: kit.json unreadable ({e})"]
    rec = dict(schema=SCHEMA, kit_json_sha256=hashlib.sha256(raw).hexdigest(), plan_sha256=kit.get("plan_sha256"))
    d = kit.get("die_cells_file")
    if isinstance(d, dict) and d.get("status") == "NONE":
        rec["die_cells"] = dict(status="NONE")
    elif isinstance(d, dict) and d.get("sha256") and d.get("name"):
        try:
            have = _sha_file(kd / d["name"])
        except OSError as e:
            have = None
            problems.append(f"{kd}: the recorded die_cells copy {d['name']} is unreadable ({e})")
        if have is not None and have != d["sha256"]:
            problems.append(f"{kd}: the die_cells copy {d['name']} is not the file kit.json records")
        rec["die_cells"] = dict(name=d["name"], sha256=d["sha256"])
    else:
        problems.append(f"{kd}: kit.json has no die_cells_file record (a kit built before the record, or hand-made)")
    if not rec["plan_sha256"]:
        problems.append(f"{kd}: kit.json has no plan_sha256")
    return rec, problems


def write(kit_dir, record_dir):
    """-> (path, created).  Raises ValueError on any problem or when a DIFFERENT record already holds this kit sha."""
    rec, problems = record_of(kit_dir)
    if problems:
        raise ValueError("; ".join(problems))
    rd = Path(record_dir)
    rd.mkdir(parents=True, exist_ok=True)
    path = rd / f"{rec['kit_json_sha256']}.json"
    body = (json.dumps(rec, indent=1, sort_keys=True) + "\n").encode()
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    except FileExistsError:
        if path.read_bytes() == body:
            return path, False
        raise ValueError(f"{path} already exists with different content: a record is never overwritten")
    with os.fdopen(fd, "wb") as f:
        f.write(body)
    return path, True


def check(kit_dir, record_path):
    """-> list of problems (empty = the kit on disk is the kit the record was written for)"""
    rec, problems = record_of(kit_dir)
    try:
        want = json.loads(Path(record_path).read_text())
    except (OSError, ValueError) as e:
        return problems + [f"kit record {record_path} unreadable ({e})"]
    if rec is None:
        return problems
    if not isinstance(want, dict) or want.get("schema") != SCHEMA:
        problems.append(f"kit record {record_path}: schema is not {SCHEMA}")
        return problems
    if Path(record_path).name != f"{want.get('kit_json_sha256')}.json":
        problems.append(f"kit record {record_path}: the file is not named by the kit.json sha it records")
    for k in ("kit_json_sha256", "plan_sha256", "die_cells"):
        if want.get(k) != rec.get(k):
            problems.append(f"kit record {record_path}: {k} differs from the kit ({str(want.get(k))[:70]} vs {str(rec.get(k))[:70]})")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write"); w.add_argument("kit"); w.add_argument("--record-dir", required=True)
    c = sub.add_parser("check"); c.add_argument("kit"); c.add_argument("record")
    a = ap.parse_args(argv)
    if a.cmd == "write":
        try:
            path, new = write(a.kit, a.record_dir)
        except ValueError as e:
            print(f"KIT_RECORD ERROR {e}", file=sys.stderr)
            return 1
        print(f"KIT_RECORD {'written' if new else 'unchanged'} {path} kit_json_sha256={path.stem}")
        return 0
    pr = check(a.kit, a.record)
    for p in pr:
        print("KIT_RECORD CHECK FAIL", p, file=sys.stderr)
    print("KIT_RECORD CHECK", "FAIL" if pr else "OK")
    return 1 if pr else 0


if __name__ == "__main__":
    sys.exit(main())
