#!/usr/bin/env python3
"""batch.py (AUTOLOOP/CORE): classify every SETUP row of TYPE-STATUS.tsv (read-only on the kits; no apply, no rebuild).
One ot-run job per type, on the kit's host.  Runs on the hub.

    batch.py [--status ~/coord/lanes/TYPE-STATUS.tsv] [--out ~/coord/lanes/handoff/AUTOLOOP/requests] [--die S81,KV,QC]
             [--types REGEX] [--parallel 12] [--per-host 3] [--redo]

Writes <out>/<die>/<type>/{cut_request.json,summary.tsv,records.json} and <out>/REQUESTS.tsv (rewritten after every job).
Every attempt keeps its own job directory under <driver>/batch/ ; a type with a request is skipped unless --redo.
"""
import argparse
import collections
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import autoloop as A  # noqa: E402
import classify as K  # noqa: E402
import cutreq as C  # noqa: E402

HEAD = K.SUMMARY_HEAD + "\tstatus\tkit_host\ttime"


def setup_rows(path, dies, types):
    rows = []
    for ln in Path(path).read_text().splitlines():
        f = ln.split("\t")
        if len(f) > 10 and f[0] in dies and f[7] == "SETUP" and re.search(types, f[1]):
            rows.append(dict(die=f[0], type=f[1], host=f[9], kit=f[10]))
    return rows


def write_table(out, rows, notes):
    lines = [HEAD]
    for r in rows:
        d = out / r["die"] / r["type"]
        note = notes.get((r["die"], r["type"]), "")
        try:
            req = C.load_request(str(d / "cut_request.json"))
            body, status = K.summary_line(req), "STALE-PATHS" if req.get("x_stale_paths") else note or "OK"
        except C.CutError:
            body, status = "\t".join([r["die"], r["type"], "-", "-", "-", "-", "-", "-"]), note or "PENDING"
        lines.append("%s\t%s\t%s\t%s" % (body, status, r["host"], time.strftime("%m-%d %H:%M")))
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "REQUESTS.tsv.tmp"
    tmp.write_text("\n".join(lines) + "\n")
    os.replace(tmp, out / "REQUESTS.tsv")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", default=str(A.HOME / "coord/lanes/TYPE-STATUS.tsv"))
    ap.add_argument("--out", default=str(A.HOME / "coord/lanes/handoff/AUTOLOOP/requests"))
    ap.add_argument("--die", default="S81,KV,QC")
    ap.add_argument("--types", default=".")
    ap.add_argument("--parallel", type=int, default=12)
    ap.add_argument("--per-host", type=int, default=3)
    ap.add_argument("--first", default="", help="comma separated type ids started first")
    ap.add_argument("--redo", action="store_true")
    a = ap.parse_args(argv)
    out = Path(a.out)
    rows = setup_rows(a.status, a.die.split(","), a.types)
    allrows = setup_rows(a.status, ["S81", "KV", "QC", "HEAD"], ".")
    first = [x for x in a.first.split(",") if x]
    rows.sort(key=lambda r: first.index(r["type"]) if r["type"] in first else len(first))
    todo = [r for r in rows if a.redo or not (out / r["die"] / r["type"] / "cut_request.json").is_file()]
    notes, lock = {}, threading.Lock()
    hosts = collections.defaultdict(lambda: threading.Semaphore(a.per_host))
    stamp = time.strftime("%m%d%H%M%S")

    def one(r):
        key = (r["die"], r["type"])
        jd = A.DRIVER / "batch" / stamp / r["die"] / r["type"] / "measure1"
        jd.mkdir(parents=True)
        st = {"die": r["die"], "type": r["type"], "iter": 0, "kit": {"host": r["host"], "dir": r["kit"].rstrip("/")}}
        (jd / "cmd.sh").write_text(A.measure_script(st, jd))
        with hosts[r["host"]]:
            with open(jd / "log", "w") as log:
                rc = subprocess.run(["bash", str(jd / "cmd.sh")], stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
        (jd / "rc").write_text("%d\n" % rc)
        with lock:
            d = out / r["die"] / r["type"]
            if rc == 0 and (jd / "cut_request.json").is_file():
                d.mkdir(parents=True, exist_ok=True)
                for f in ("cut_request.json", "summary.tsv", "records.json"):
                    if (jd / f).is_file():
                        shutil.copy(jd / f, d / f)
                notes[key] = "OK"
            else:
                text = (jd / "log").read_text(errors="replace")
                why = [ln for ln in text.splitlines() if re.search(r"CLASSIFY FAIL|NOT RUN|Error|error", ln)]
                notes[key] = "FAIL rc=%d %s (%s)" % (rc, (why[-1] if why else "")[:200].replace("\t", " "), jd / "log")
            write_table(out, allrows, notes)
            print("%s %s %s %s" % (time.strftime("%H:%M:%S"), r["die"], r["type"], notes[key]), flush=True)

    write_table(out, allrows, notes)
    print("batch: %d types (%d already have a request)" % (len(todo), len(rows) - len(todo)), flush=True)
    with concurrent.futures.ThreadPoolExecutor(a.parallel) as ex:
        list(ex.map(one, todo))
    print("BATCH DONE ok=%d fail=%d" % (sum(v == "OK" for v in notes.values()), sum(v != "OK" for v in notes.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
