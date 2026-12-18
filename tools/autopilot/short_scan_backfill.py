#!/usr/bin/env python3
"""short_scan_backfill.py -- plan and run the all-layer short-scan backfill of routed-but-unscanned records (TIER-ROUTED 12-06).

Writes lanes/SHORT-SCAN.tsv rows  <database sha256> <shorts> <source>  (read by routed_tier.load_sidecars: evidence of exactly that database),
lanes/SHORT-SCAN-WALL.tsv (measured wall seconds per scan) and, for any signed-off / counted record whose database has shorts > 0,
lanes/SHORT-SCAN-ALERT.tsv (a count-integrity finding: reported to COUNT-INTEG, counts are never changed here).

    short_scan_backfill.py --plan               print the queue (order s81, qwen_compute, s81_head, hbm, qwen_kvsys), sizes, no scan
    short_scan_backfill.py --run --jobs 2       scan the databases that exist on THIS host, in place, nice 15, N at a time

The exported databases live on rtx-pro (the localhost of the lane clone): they are scanned where they are, never copied.  The scan is
tools/die_plan/odb_short_scan.py --no-macro in the sign-off image, the same command signoff.run_short_scan uses."""
import argparse
import hashlib
import json
import os
import shlex
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hub_coord  # noqa: E402  (PUBLISH-PATH-TRUTH 12-16)
import routed_tier as T  # noqa: E402

ORDER = ("s81", "qwen_compute", "s81_head", "hbm", "qwen_kvsys")
IMAGE = "openroad/orfs:asap7lock"


def queue(items, rows_by_key, done=()):
    """unique databases of current-plan records that show routed evidence but no scan (basis UNVERIFIED), in ORDER; -> [dict(die, sha, path, size, records)]"""
    seen, out = {}, []
    for c in items:
        if c.get("plan") != "current" or not c.get("routed") or c.get("short_basis") != "UNVERIFIED" or c["odb_sha256"] in done:
            continue
        sha = c["odb_sha256"]
        if sha in seen:
            seen[sha]["records"].append((c["record"], c["signed_off"]))
            continue
        r = rows_by_key.get((c["record"], sha)) or {}
        seen[sha] = dict(die=c["die"], sha=sha, path=r.get("rtx_db") or r.get("db") or "", size=int(r["size"]) if str(r.get("size", "")).isdigit() else 0,
                         records=[(c["record"], c["signed_off"])])
        out.append(seen[sha])
    out.sort(key=lambda q: (ORDER.index(q["die"]) if q["die"] in ORDER else 99, q["size"]))
    return out


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def scan_one(q, coord, work):
    t0 = time.time()
    p = Path(q["path"])
    if not p.is_file() or p.suffix != ".odb":
        return q, None, "database not present as a plain .odb on this host", 0
    if sha_file(p) != q["sha"]:
        return q, None, "file sha256 differs from the INDEX row", 0
    od = Path(work) / q["sha"][:16]
    od.mkdir(parents=True, exist_ok=True)
    tool = HERE.parent / "die_plan" / "odb_short_scan.py"
    (od / tool.name).write_bytes(tool.read_bytes())
    cmd = (f"nice -n 15 docker run --rm --network none -v {shlex.quote(str(p))}:/input.odb:ro -v {shlex.quote(str(od))}:/out "
           f"-e OT_SHORT_SCAN_ARGS={shlex.quote('/input.odb --out /out/short_scan.json --no-macro --max-list 200')} {IMAGE} "
           f"openroad -no_init -python -exit /out/{tool.name}")
    rc = subprocess.call(cmd, shell=True, stdout=open(od / "scan.log", "w"), stderr=subprocess.STDOUT)
    try:
        rep = json.loads((od / "short_scan.json").read_text())
        n = rep["shorts"] if rc == 0 and isinstance(rep.get("shorts"), int) else None
    except (OSError, ValueError, KeyError):
        n = None
    return q, n, "" if n is not None else "scan did not complete (rc %s)" % rc, round(time.time() - t0, 1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    state = Path.home() / ".local/state/fleet-viz"
    ap.add_argument("--index", default=str(state / "agidock_archive_index.json"))
    ap.add_argument("--cache", default=str(state / "release_tree_plan_cache.json"))
    # PUBLISH-PATH-TRUTH 12-16: default=None so an unpassed flag never outranks $COUNT_COORD;
    # SHORT-SCAN.tsv is a count input, so this tool writes into the publish path too.
    ap.add_argument("--coord", default=None, help="coord tree (default: $%s, else the hub %s)" % (hub_coord.COORD_ENV, hub_coord.HUB_COORD))
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--work", default=str(Path.home() / ".local/state/short-scan-backfill"))
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args(argv)
    coord = hub_coord.resolve(a.coord)       # raises CoordError off the hub unless asked
    items = T.classify_all(a.index, coord, a.cache)
    idx = json.loads(Path(a.index).read_text())
    L = idx["agidock_index_tsv"].splitlines()
    head = L[0].split("\t")
    rows = {}
    for ln in L[1:]:
        r = dict(zip(head, ln.split("\t")))
        rows[(r["record"], r["sha256"])] = r
    scans, _ = T.load_sidecars(coord)
    q = queue(items, rows, done=scans)
    if a.limit:
        q = q[:a.limit]
    by = {}
    for x in q:
        d = by.setdefault(x["die"], [0, 0])
        d[0] += 1
        d[1] += x["size"]
    for d in ORDER:
        if d in by:
            print("%-14s %5d databases %8.1f GB" % (d, by[d][0], by[d][1] / 1e9))
    if not a.run:
        print("plan only: nothing launched")
        return 0
    lanes = hub_coord.lanes(coord)
    with ThreadPoolExecutor(a.jobs) as ex:
        for x, n, why, wall in ex.map(lambda x: scan_one(x, coord, a.work), q):
            if n is None:
                print("skip %s %s: %s" % (x["die"], x["sha"][:12], why), flush=True)
                continue
            with open(lanes / "SHORT-SCAN.tsv", "a") as f:
                f.write("%s\t%d\tbackfill odb_short_scan --no-macro %s\n" % (x["sha"], n, time.strftime("%F")))
            with open(lanes / "SHORT-SCAN-WALL.tsv", "a") as f:
                f.write("%s\t%s\t%d\t%s\n" % (x["sha"], x["die"], x["size"], wall))
            if n > 0:
                with open(lanes / "SHORT-SCAN-ALERT.tsv", "a") as f:
                    for rid, signed in x["records"]:
                        f.write("%s\t%s\t%s\tshorts=%d\tsigned_off=%s\n" % (x["die"], rid, x["sha"], n, signed))
            print("%s %s shorts=%d wall=%ss" % (x["die"], x["sha"][:12], n, wall), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
