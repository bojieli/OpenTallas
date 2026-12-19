#!/usr/bin/env python3
"""harvest.py: SIGNED-DRC-SWEEP2 result harvest (repo copy of ~/sweep2/harvest.py, SIGN-QC-HEAD-R2 12-19).

For every OK results row (real 0 included) whose (unit, sha) has not been harvested yet: fetch the sweep host's
result.json + run.log, check that the result names the row's database (odb_sha256), push it to the hub evidence dir, and
only then record it in results_markers.tsv.  Hub layout (read by credit_repair.evidence_for, #361):
    markers/<unit>/<sha12>/result.json   one per database, sha12 = the first 12 hex of the database sha256
    markers/<unit>/result.json           the unit's LATEST database = the pair whose last OK row is latest in results.tsv

KEYED BY UNIT AND SHA (COORD 12-19): the ~/sweep2 copy kept its done-set by UNIT and skipped real-0 rows, so a unit swept
again on a repaired database kept its PRE-REPAIR markers/<unit>/result.json, and a repaired database that swept clean -
the one credit needs - was never harvested at all (hub 12-19: 32 of 250 unit files named another database than the
unit's last OK row, 16 of them with a real-0 last row).
  * real-0 rows are harvested (credit needs exactly those), filed per sha and as the unit file when latest;
  * "latest" is the row order of results.tsv, not the processing order (rows A, B, A leave the unit file on A);
  * a repeated (unit, sha) keeps its LAST row;
  * push first, record after: a failed push (any ssh / scp rc != 0) is not recorded, is retried next pass, and makes a
    --once run exit 1.

    python3 -I harvest.py [--home ~/sweep2] [--once]
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time

BASE = "/srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2"
HUB = "coord/lanes/evidence/SIGNED-DRC-SWEEP2"


def results_rows(path):
    """complete rows only: a last line without its newline is a row cut mid-write (#343)"""
    try:
        text = open(path).read()
    except OSError:
        return []
    lines = text.splitlines()
    if text and not text.endswith("\n"):
        lines = lines[:-1]
    return [ln.split("\t") for ln in lines if ln]


def harvested(path):
    """(unit, sha) pairs already recorded in results_markers.tsv"""
    return {(r[0], r[1]) for r in results_rows(path) if len(r) > 1}


def one(m):
    if isinstance(m, dict):
        return "%s/%s/%s" % (m.get("rule", ""), m.get("layer", ""), m.get("bbox", m.get("box", "")))
    return str(m)


def fetch_scp(host, unit, dest):
    """copy result.json + run.log of a unit from its sweep host; True when both arrived"""
    return all(subprocess.call(["scp", "-q", f"{host}:{BASE}/{unit}/{f}", f"{dest}/{f}"]) == 0 for f in ("result.json", "run.log"))


def push_scp(unit, sha, src, unit_level):
    """push src/{result.json,run.log} to markers/<unit>/<sha12>/ and, when unit_level, to markers/<unit>/; True iff every
    ssh / scp call returned 0"""
    subs = [f"{unit}/{sha[:12]}"] + ([unit] if unit_level else [])
    for sub in subs:
        if subprocess.call(["ssh", "-n", "intel2", f"mkdir -p {HUB}/markers/{sub}"]) != 0:
            return False
        if subprocess.call(["scp", "-q", f"{src}/result.json", f"{src}/run.log", f"intel2:{HUB}/markers/{sub}/"]) != 0:
            return False
    return True


def _latest(home, unit):
    try:
        return json.load(open(f"{home}/res/{unit}/latest.json"))
    except (OSError, ValueError):
        return {"index": -1, "sha": None}


def harvest_once(home, fetch=fetch_scp, push=push_scp, log=print):
    """one pass -> (harvested pairs, failed pairs)"""
    res_path, mk_path = f"{home}/results.tsv", f"{home}/results_markers.tsv"
    done = harvested(mk_path)
    last = {}                                       # (unit, sha) -> (index of its LAST OK row, row)
    for i, r in enumerate(results_rows(res_path)):
        if len(r) >= 9 and r[2] == "OK" and r[3].isdigit():
            last[(r[0], r[1])] = (i, r)
    got, failed = [], []
    for (u, sha), (idx, r) in sorted(last.items(), key=lambda kv: kv[1][0]):     # in row order
        if (u, sha) in done:
            continue
        host = r[10] if len(r) > 10 and r[10] else "epyc9"
        d = f"{home}/res/{u}/{sha[:12]}"
        os.makedirs(d, exist_ok=True)
        if not fetch(host, u, d):
            failed.append((u, sha)); continue
        try:
            j = json.load(open(f"{d}/result.json"))
        except (OSError, ValueError):
            failed.append((u, sha)); continue
        if j.get("odb_sha256") != sha:
            # the host dir now holds another database's result (re-staged since): never file it under this sha
            log(f"SHA MISMATCH {u}: row {sha[:12]} result {str(j.get('odb_sha256'))[:12]}")
            failed.append((u, sha)); continue
        cur = _latest(home, u)
        unit_level = idx > cur["index"]
        if not push(u, sha, d, unit_level):          # push first ...
            log(f"PUSH FAILED {u} {sha[:12]}: not recorded, retried next pass")
            failed.append((u, sha)); continue
        rf = j.get("real_first", [])                 # ... record after
        with open(mk_path, "a") as f:
            f.write("\t".join([u, sha, r[3], r[4], r[5], json.dumps(j.get("by_rule", {}), separators=(",", ":")),
                               "; ".join(one(m) for m in rf[:6])]) + "\n")
        if unit_level:                               # res/<unit>/ mirrors the hub unit file: the latest database
            for name in ("result.json", "run.log"):
                if os.path.exists(f"{d}/{name}"):
                    shutil.copyfile(f"{d}/{name}", f"{home}/res/{u}/{name}")
            with open(f"{home}/res/{u}/latest.json", "w") as f:
                json.dump({"index": idx, "sha": sha}, f)
        got.append((u, sha))
    return got, failed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", default=os.path.expanduser("~/sweep2"))
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args(argv)
    while True:
        bad = False
        try:
            _, failed = harvest_once(a.home)
            bad = bool(failed)
            if subprocess.call(["scp", "-q", f"{a.home}/results_markers.tsv", f"{a.home}/results.tsv", f"intel2:{HUB}/"]) != 0:
                bad = True
        except Exception as e:  # noqa: BLE001  (a pass that fails is retried next pass)
            print("ERR", e, flush=True)
            bad = True
        if a.once:
            return 1 if bad else 0
        time.sleep(120)


if __name__ == "__main__":
    sys.exit(main())
