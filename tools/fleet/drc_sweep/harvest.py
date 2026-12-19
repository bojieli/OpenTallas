#!/usr/bin/env python3
"""harvest.py: SIGNED-DRC-SWEEP2 marker harvest (repo copy of ~/sweep2/harvest.py, SIGN-QC-HEAD-R2 12-19).

For every OK results row with real > 0 that has not been harvested yet, fetch the sweep host's result.json + run.log,
check that the result names the row's database (odb_sha256), append one results_markers.tsv row and push the files to the
hub evidence dir (markers/<unit>/ = the newest harvested result of the unit, and markers/<unit>/<sha12>/ per database).

KEYED BY UNIT AND SHA (COORD 12-19): the ~/sweep2 copy kept its done-set by UNIT, so a unit swept again on a repaired
database (new sha) was never harvested again, and res/<unit>/result.json plus markers/<unit>/result.json kept the
PRE-REPAIR result (found on the 18 HEAD/QC units re-swept 12-18: e.g. cbf_q00__cl1b5a6458 held 61d58a295f71 while the
counted database is 2b1bd399b2b9).  Now a (unit, sha) pair is harvested once, and the newest pair of a unit replaces
markers/<unit>/.

    python3 -I harvest.py [--home ~/sweep2] [--once]
"""
import argparse
import json
import os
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
    """(unit, sha) pairs already in results_markers.tsv"""
    return {(r[0], r[1]) for r in results_rows(path) if len(r) > 1}


def one(m):
    if isinstance(m, dict):
        return "%s/%s/%s" % (m.get("rule", ""), m.get("layer", ""), m.get("bbox", m.get("box", "")))
    return str(m)


def fetch_scp(host, unit, dest):
    """copy result.json + run.log of a unit from its sweep host; True when both arrived"""
    return all(subprocess.call(["scp", "-q", f"{host}:{BASE}/{unit}/{f}", f"{dest}/{f}"]) == 0 for f in ("result.json", "run.log"))


def push_scp(unit, sha, src):
    for sub in (f"{unit}", f"{unit}/{sha[:12]}"):
        subprocess.call(["ssh", "-n", "intel2", f"mkdir -p {HUB}/markers/{sub}"])
        subprocess.call(["scp", "-q", f"{src}/result.json", f"{src}/run.log", f"intel2:{HUB}/markers/{sub}/"])


def harvest_once(home, fetch=fetch_scp, push=push_scp, log=print):
    """one pass; returns the (unit, sha) pairs harvested in it"""
    res_path, mk_path = f"{home}/results.tsv", f"{home}/results_markers.tsv"
    done = harvested(mk_path)
    rows = results_rows(res_path)
    newest = {}
    for r in rows:                                  # the last OK row of each (unit, sha) wins
        if len(r) >= 9 and r[2] == "OK" and r[3].isdigit() and r[3] != "0":
            newest[(r[0], r[1])] = r
    got = []
    for (u, sha), r in newest.items():
        if (u, sha) in done:
            continue
        host = r[10] if len(r) > 10 and r[10] else "epyc9"
        d = f"{home}/res/{u}/{sha[:12]}"
        os.makedirs(d, exist_ok=True)
        if not fetch(host, u, d):
            continue
        try:
            j = json.load(open(f"{d}/result.json"))
        except (OSError, ValueError):
            continue
        if j.get("odb_sha256") != sha:
            # the host dir now holds another database's result (re-staged since): never file it under this sha
            log(f"SHA MISMATCH {u}: row {sha[:12]} result {str(j.get('odb_sha256'))[:12]}")
            continue
        rf = j.get("real_first", [])
        summ = "; ".join(one(m) for m in rf[:6])
        with open(mk_path, "a") as f:
            f.write("\t".join([u, sha, r[3], r[4], r[5], json.dumps(j.get("by_rule", {}), separators=(",", ":")), summ]) + "\n")
        latest = f"{home}/res/{u}"
        for name in ("result.json", "run.log"):            # res/<unit>/ = the newest harvested result of the unit
            if os.path.exists(f"{d}/{name}"):
                with open(f"{d}/{name}", "rb") as a, open(f"{latest}/{name}", "wb") as b:
                    b.write(a.read())
        push(u, sha, d)
        got.append((u, sha))
    return got


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", default=os.path.expanduser("~/sweep2"))
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args(argv)
    while True:
        try:
            harvest_once(a.home)
            subprocess.call(["scp", "-q", f"{a.home}/results_markers.tsv", f"{a.home}/results.tsv", f"intel2:{HUB}/"])
        except Exception as e:  # noqa: BLE001  (a pass that fails is retried next pass)
            print("ERR", e, flush=True)
        if a.once:
            return 0
        time.sleep(120)


if __name__ == "__main__":
    sys.exit(main())
