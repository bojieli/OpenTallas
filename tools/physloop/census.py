#!/usr/bin/env python3
"""census.py -- classify every OVERFLOW / DRC / DRT-STAGE-FAIL row of TYPE-STATUS.tsv (HBM excluded; read-only on the kits).

    census.py --status ~/coord/lanes/TYPE-STATUS.tsv --work DIR --out CLASS-CENSUS.tsv [--verdicts TSV...] [--jobs 6]
"""
import argparse
import collections
import concurrent.futures as CF
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import physio as P  # noqa: E402
import phys_classify as C  # noqa: E402
import registry as R  # noqa: E402

DRT_RE = re.compile(r"\bDRT-\d{4}|OT_DRT")


def rows_of(text):
    lines = [x.split("\t") for x in text.splitlines() if x.strip() and not x.startswith("#")]
    return [dict(zip(lines[0], x)) for x in lines[1:]] if lines else []


def physical(row):
    """is this row the physical loop's? OVERFLOW, DRC, or a STAGE-FAIL whose cause is a router error"""
    if row.get("die") == "HBM":
        return False
    c = row.get("cause_class")
    return c in ("OVERFLOW", "DRC") or (c == "STAGE-FAIL" and bool(DRT_RE.search(row.get("cause", ""))))


def run_dirs(row):
    """(host, dir) to try: the verdict's kit, then the newest run when it names a directory"""
    out = [(row["host"], row["kit_dir"])]
    m = re.match(r"(\w+):(/\S+)", row.get("newest_run", ""))
    if m:
        out.append((m.group(1), m.group(2)))
    return out


def classify_row(row, work, verdicts):
    out = os.path.join(work, row["die"], row["type"])
    err = ""
    # the verdict's kit; the newest run of the type only when that kit's reports are gone
    for host, kit in run_dirs(row):
        cmd = ["python3", "-B", os.path.join(HERE, "phys_classify.py"), "run", "--die", row["die"], "--type", row["type"], "--kit", kit,
               "--host", host, "--out", out, "--plan", row.get("plan", "")]
        if verdicts:
            cmd += ["--verdicts"] + verdicts
        r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1200)
        if r.returncode == 0:
            row = dict(row, host=host, kit_dir=kit)
            return row, P.load_request(os.path.join(out, P.REQUEST_FILE)), ""
        err = (r.stderr or r.stdout).strip().splitlines()[-1][-300:] if (r.stderr or r.stdout).strip() else "rc %d" % r.returncode
    return row, None, err


def region_text(q):
    b = q["region"].get("bbox_um") or []
    e = q["evidence"]
    n = e.get("overflow", e.get("count", ""))
    at = "(%.0f-%.0f,%.0f-%.0f)" % (b[0], b[2], b[1], b[3]) if len(b) == 4 else ""
    w = q["region"].get("width_um")
    v = (e.get("congarch") or {}).get("verdict", "")
    return "%s%s%s%s%s" % (q["class"], at, ":%s" % n if n != "" else "", ":gap%sum" % w if w else "", ":" + v if v else "")


def census_row(row, req, err):
    base = {"die": row["die"], "type": row["type"], "cause_class": row["cause_class"], "kit": "%s:%s" % (row["host"], row["kit_dir"]),
            "sensor": "", "overflow": "", "markers": "", "classes": "", "regions": "", "first_rung": "", "unclassified": "",
            "held": "yes" if R.held(row["die"], row["type"]) else ""}
    if req is None:
        base["unclassified"] = "NO-DATA: " + err
        return base
    s = req["sensor"]
    qs = req["requests"]
    c = collections.Counter(q["class"] for q in qs)
    base.update(sensor=s["kind"], overflow=s["overflow_total"], markers=s["markers_total"],
                classes=",".join("%s=%d" % kv for kv in c.most_common()),
                regions=" ".join(region_text(q) for q in qs[:12]) + (" ..." if len(qs) > 12 else ""))
    rungs = []
    for q in qs:
        r = R.first_rung(q, row["type"])
        if r and r not in rungs:
            rungs.append(r)
    base["first_rung"] = ",".join(rungs)
    why = [q["evidence"].get("why", "") for q in qs if q["class"] == P.UNCLASSIFIED]
    if not qs:
        why = ["no request: measured overflow %s <= %d / no violations in this kit's reports (verdict text: %s)" % (
            s["overflow_total"], C.GRT_PASS, row.get("cause", "")[:100])]
    if row["cause_class"] != "OVERFLOW" and s["kind"] == "grt":
        why.append("NO-ROUTE-EVIDENCE: the directory classified no longer holds the failing route's log or report (verdict text: %s)"
                   % row.get("cause", "")[:100])
    base["unclassified"] = "; ".join(sorted(set(w for w in why if w)))[:600]
    return base


def owners(path):
    """CLASS-OWNERS.tsv -> {(die, type): (owner_lane, second_lane_seen)}"""
    try:
        return {(r["die"], r["type"]): (r.get("owner_lane", ""), r.get("second_lane_seen", "")) for r in rows_of(open(path).read())}
    except (OSError, KeyError):
        return {}


COLS = ("die", "type", "owner_lane", "second_lane", "cause_class", "held", "sensor", "overflow", "markers", "classes", "first_rung", "regions", "unclassified", "kit")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--status", default=os.path.expanduser("~/coord/lanes/TYPE-STATUS.tsv"))
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--verdicts", nargs="*", default=[])
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--owners", default=os.path.expanduser("~/coord/lanes/CLASS-OWNERS.tsv"))
    a = ap.parse_args(argv)
    rows = [r for r in rows_of(open(a.status).read()) if physical(r)]
    with CF.ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda r: classify_row(r, a.work, a.verdicts), rows))
    table = [census_row(*x) for x in res]
    own = owners(a.owners)
    for t in table:
        o, second = own.get((t["die"], t["type"]), ("", ""))
        t.update(owner_lane=o, second_lane="" if second in ("", "-") else second)
    with open(a.out, "w") as f:
        f.write("\t".join(COLS) + "\n")
        for t in sorted(table, key=lambda t: (t["die"], t["type"])):
            f.write("\t".join(str(t[k]).replace("\t", " ").replace("\n", " ") for k in COLS) + "\n")
    types, regions = collections.Counter(), collections.Counter()
    for _, req, _ in res:
        if req:
            for k in {q["class"] for q in req["requests"]}:
                types[k] += 1
            regions.update(q["class"] for q in req["requests"])
    print("rows %d; classified %d; no request %d; no data %d" % (
        len(table), sum(1 for _, q, _ in res if q and q["requests"]), sum(1 for _, q, _ in res if q and not q["requests"]),
        sum(1 for _, q, _ in res if q is None)))
    print("types per class: " + ", ".join("%s=%d" % kv for kv in types.most_common()))
    print("regions per class: " + ", ".join("%s=%d" % kv for kv in regions.most_common()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
