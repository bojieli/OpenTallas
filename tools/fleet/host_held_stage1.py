#!/usr/bin/env python3
"""host_held_stage1: a finished stage-1 route whose export the archive cannot take yet counts ROUTED, never signed (COORD 26 Dec 2026; export never
blocks the count, and nothing is drained to the archive).  Ledger lanes/HOST-HELD-STAGE1.tsv, append-only, the newest row of a (die, unit) decides:

  die unit record_sha256 db_sha256 def_sha256 sdc_sha256 host1 record_path1 db_path1 def_path1 sdc_path1 host2 record_path2 db_path2 def_path2 sdc_path2 added_utc reason

Nothing in a row is believed: the counter reads each of the four files (sign-off record, database, DEF, SDC) on both hosts itself.  A row holds only when
every file is there with its full sha256, the four files of a copy are four different files (their usual suffixes), the two hosts are two machines, and
the record names the database.  The record then passes the same ROUTED gates
as an archive INDEX row (finished detailed route, short scan 0, powered) in routed_tier.  A sha is computed again when the size or time of a file changes or
the last read is older than 72 h; a host that does not answer is covered by the counter's own last read for 72 h.  A file seen gone leaves the cache."""
import hashlib
import json
import os
import re
import shlex
import socket
import subprocess
import time
from pathlib import Path

KINDS = ("record", "db", "def", "sdc")
COLUMNS = (("die", "unit") + tuple("%s_sha256" % k for k in KINDS) + ("host1",) + tuple("%s_path1" % k for k in KINDS)
           + ("host2",) + tuple("%s_path2" % k for k in KINDS) + ("added_utc", "reason"))
HEX64 = re.compile(r"[0-9a-f]{64}")
PATH = re.compile(r"/[^\t\n]+")
MAX_AGE_S = 72 * 3600
HUB = {"intel2": "tolerant-swine"}          # the counter runs on the hub: its own alias is read in place
SUFFIX = {"record": ".json", "db": ".odb", "def": ".def", "sdc": ".sdc"}
LABEL = "ARCHIVE-PENDING hosts %s + %s (stage-1 routed only, host-held, archive owed)"

# runs on the holding host; stdin = {"files": {path: [size, mtime_ns, sha, read_time] | null}, "text": [path], "max_age": s}
HOST_PY = r"""
import hashlib, json, os, stat, sys, time
q = json.load(sys.stdin)
try:
    machine = open('/etc/machine-id').read().strip()
except OSError:
    machine = ''
out = {'machine': machine, 'files': {}, 'text': {}}
for p, old in q['files'].items():
    try:
        s = os.stat(p)
        if not stat.S_ISREG(s.st_mode):
            raise OSError('not a file')
        if old and old[0] == s.st_size and old[1] == s.st_mtime_ns and time.time() - old[3] < q['max_age']:
            out['files'][p] = old
            continue
        h = hashlib.sha256()
        with open(p, 'rb') as f:
            for b in iter(lambda: f.read(1 << 22), b''):
                h.update(b)
        out['files'][p] = [s.st_size, s.st_mtime_ns, h.hexdigest(), time.time()]
    except OSError:
        out['files'][p] = None
for p in q['text']:
    try:
        if os.path.getsize(p) < (1 << 23):
            out['text'][p] = open(p).read()
    except (OSError, UnicodeDecodeError):
        pass
print(json.dumps(out))
"""


def read_rows(path):
    """-> [row dict] in file order; a missing file = no row"""
    try:
        text = open(path).read()
    except OSError:
        return []
    rows = []
    for ln in text.split("\n"):
        f = ln.split("\t")
        if ln.strip() and not ln.startswith("#") and f[0] != "die":
            rows.append(dict(zip(COLUMNS, f)) | {"_cells": len(f)})
    return rows


def shape_error(r):
    if r.get("_cells") != len(COLUMNS):
        return "row has %s fields, not %d" % (r.get("_cells"), len(COLUMNS))
    for k in KINDS:
        if not HEX64.fullmatch(r["%s_sha256" % k]):
            return "%s_sha256 is not 64 lowercase hex" % k
        for n in "12":
            if not PATH.fullmatch(r["%s_path%s" % (k, n)]):
                return "%s_path%s is not an absolute path" % (k, n)
    if len({r["%s_sha256" % k] for k in KINDS}) != len(KINDS):
        return "record, db, DEF and SDC must be four different files (two have one sha256)"
    for n in "12":
        if len({os.path.normpath(r["%s_path%s" % (k, n)]) for k in KINDS}) != len(KINDS):
            return "record, db, DEF and SDC must be four different files (copy %s names one path twice)" % n
        for k in KINDS:
            if not r["%s_path%s" % (k, n)].endswith(SUFFIX[k]):
                return "%s_path%s does not end in %s" % (k, n, SUFFIX[k])
    h1, h2 = r["host1"].strip().lower(), r["host2"].strip().lower()
    if not h1 or not h2 or h1 == h2 or h1.startswith("-") or h2.startswith("-"):
        return "the two hosts are empty or the same host"
    return None


def run_host(host, payload):
    """-> HOST_PY's answer, or None when the host does not answer"""
    local = socket.gethostname() in (host, HUB.get(host))
    cmd = "python3 -I -c %s" % shlex.quote(HOST_PY)
    argv = ["bash", "-c", cmd] if local else ["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, cmd]
    try:
        r = subprocess.run(argv, input=json.dumps(payload), capture_output=True, text=True, timeout=600)
        return json.loads(r.stdout) if r.returncode == 0 else None
    except (subprocess.TimeoutExpired, OSError, ValueError):
        return None


def default_cache():
    return Path(os.environ.get("OT_HOSTHELD_CACHE") or Path.home() / ".local/state/ot-count/host-held-stage1.json")


def verify(rows, cache_path=None, run=None, now=None):
    """-> (held, refused): held {(die, unit): {"record": sha, "db": sha, "hosts": (h1, h2), "rec": record dict}}, refused {(die, unit): why}"""
    run, now = run or run_host, now or time.time()
    cache_path = Path(cache_path or default_cache())
    try:
        cache = json.loads(cache_path.read_text())
    except (OSError, ValueError):
        cache = {}
    newest = {(r.get("die"), r.get("unit")): r for r in rows}
    held, refused, good, ask = {}, {}, [], {}
    for key, r in newest.items():
        why = shape_error(r)
        if why:
            refused[key] = why
            continue
        good.append((key, r))
        for n in "12":
            q = ask.setdefault(r["host" + n], {"files": {}, "text": [], "max_age": MAX_AGE_S})
            for k in KINDS:
                p = r["%s_path%s" % (k, n)]
                q["files"][p] = (cache.get(r["host" + n]) or {}).get("files", {}).get(p)
            q["text"].append(r["record_path" + n])
    seen = {}
    for host, q in ask.items():
        a = run(host, q)
        if a is None:                       # no answer: only the counter's own reads of the last 72 h stand
            old = cache.get(host) or {}
            files = {p: v for p, v in q["files"].items() if v and now - v[3] < MAX_AGE_S}
            a = {"machine": old.get("machine"), "files": files, "text": old.get("text", {})}
        seen[host] = a
    for key, r in good:
        h1, h2 = r["host1"], r["host2"]
        why = None
        for n, h in (("1", h1), ("2", h2)):
            for k in KINDS:
                p = r["%s_path%s" % (k, n)]
                got = seen[h]["files"].get(p)
                if not got:
                    why = why or "%s copy %s is not there (%s:%s)" % (k, n, h, p)
                elif got[2] != r["%s_sha256" % k]:
                    why = why or "%s copy %s has another sha256 (%s:%s)" % (k, n, h, p)
        m1, m2 = seen[h1].get("machine"), seen[h2].get("machine")
        if not why and (not m1 or not m2 or m1 == m2):
            why = "the two copies are not shown to be on two machines"
        rec = None
        if not why:
            text = seen[h1]["text"].get(r["record_path1"]) or seen[h2]["text"].get(r["record_path2"])
            if text is None or hashlib.sha256(text.encode()).hexdigest() != r["record_sha256"]:
                why = "the sign-off record could not be read with its sha256"
            else:
                try:
                    rec = json.loads(text)
                    if (rec.get("inputs") or {}).get("odb_sha256") != r["db_sha256"]:
                        why = "the record is not of this database"
                except (ValueError, AttributeError):
                    why = "the sign-off record is not JSON"
        if why:
            refused[key] = why
        else:
            held[key] = {"record": r["record_sha256"], "db": r["db_sha256"], "hosts": (h1, h2), "rec": rec}
    for host, a in seen.items():
        e = cache.setdefault(host, {})
        e["machine"] = a.get("machine")
        files = e.setdefault("files", {})
        for p, v in a["files"].items():
            if v:
                files[p] = v
            else:
                files.pop(p, None)       # seen gone: the old read must not come back when the host is silent
        e.setdefault("text", {}).update(a.get("text") or {})
    if seen:
        try:
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            tmp = cache_path.with_suffix(".tmp%d" % os.getpid())
            tmp.write_text(json.dumps(cache))
            os.replace(tmp, cache_path)
        except OSError:
            pass                            # no cache = every file is read again next time
    return held, refused
