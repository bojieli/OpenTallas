#!/usr/bin/env python3
"""COUNT 12-25: for every counted unit, the index row export_restore.plan()/resolve() takes (first row whose record starts with the counted record id) and whether its
db path is in the archive listing.  Reads only.  usage: restore_lookup.py [INDEX.json] [STAGE1-TALLY.tsv] > table"""
import json, collections, sys, os
J = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/.local/state/fleet-viz/agidock_archive_index.json")
T = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/coord/lanes/STAGE1-TALLY.tsv")
d = json.load(open(J)); L = [l.split("\t") for l in d["agidock_index_tsv"].split("\n") if l.count("\t") > 8]
first = {}
for r in L[1:]:
    if r[3]: first.setdefault(r[3][:12], r)
F = {e["path"].rstrip("/") + "/" + f for e in d["agidock"] for f in e["files"]}
c = collections.Counter(); print("die\tunit\tsigned\trecord\tcounted_db_sha256\tclass\trow_db_sha256\trow_db\trow_rtx_db")
for l in open(T):
    t = l.rstrip("\n").split("\t")
    if len(t) < 9 or t[3] != "yes" or t[0] not in ("S81", "HEAD", "QC", "KV"): continue
    r = first.get(t[7][:12]); p = r and r[4]
    k = ("no row for the counted record" if not r else "db column empty" if not p else "first row names another database" if r[7] != t[8] else
         "by-sha path" if "/by-sha/" in p else "found" if p in F else "only .zst in listing" if p + ".zst" in F else "path not in listing")
    c[k] += 1; print("\t".join([t[0], t[1], t[5], t[7], t[8], k] + ([r[7], r[4], r[5]] if r else ["", "", ""])))
print(sum(c.values()), dict(c), file=sys.stderr)
