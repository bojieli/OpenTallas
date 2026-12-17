#!/usr/bin/env python3
"""Sweep the LOW-STACK-SIGNOFF rows that could not reach the hub into the hub list.

stage2_close keeps a row beside the fork (<gen>__s2aff/LOW-STACK-SIGNOFF.tsv) when the host cannot reach the hub (epyc14, intel3).  Run this ON THE HUB (a coord with
bin/post.sh): for each named host it reads those files over a READ-ONLY ssh (find + cat, nothing written, nothing removed on the remote), and appends every row that is not
yet in lanes/LOW-STACK-SIGNOFF.tsv through the hub's own writer (the local file, then one post.sh line).  Idempotent by row: a row already in the hub list (exact line) is not
appended again, whether it came from an earlier sweep, from the host itself, or from another host's copy.  A host that cannot be read is reported and does not stop the others.
    python3 low_stack_signoff_sweep.py --hosts epyc14,intel3 [--roots /srv/opentallas-scratch2/claude,...] [--dry-run]"""
import argparse
import os
import shlex
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import low_stack_signoff as LSS  # noqa: E402

DEFAULT_ROOTS = ("/srv/opentallas-scratch2/claude", "/srv/opentallas-scratch3/claude", "/srv/opentallas-scratch/claude")
MAX_DEPTH = 5                            # <root>/<die>/<type>/<gen>__s2aff/LOW-STACK-SIGNOFF.tsv sits at depth 3-4; a deeper find timed out on epyc8
CONNECT_TIMEOUT = 90                     # fleet guidance
HOST_TIMEOUT = 180                       # seconds for one host (find + cat), then the host is reported unreadable
HEADER = "\t".join(LSS.COLS)


def remote_command(roots, depth=MAX_DEPTH):
    """the read-only remote command: find the fork-side files and print them"""
    return ("for r in %s; do [ -d \"$r\" ] && find \"$r\" -maxdepth %d -type f -name LOW-STACK-SIGNOFF.tsv -path '*__s2aff/*' 2>/dev/null; done"
            " | while IFS= read -r f; do cat \"$f\" 2>/dev/null; done; true" % (" ".join(shlex.quote(r) for r in roots), depth))


def parse_rows(text):
    """-> the well formed rows of a ledger text: 6 tab-separated cells, not the header, no blank line, no NUL, a unit and a kit named"""
    rows = []
    for ln in (text or "").splitlines():
        ln = ln.rstrip("\r")
        if not ln.strip() or ln == HEADER or "\0" in ln:
            continue
        cells = ln.split("\t")
        if len(cells) == len(LSS.COLS) and cells[1].strip() and cells[2].strip():          # a row names its unit and its kit; an all-empty row names nothing
            rows.append(ln)
    return rows


def fetch(host, roots, run=subprocess.run, timeout=HOST_TIMEOUT):
    """-> the rows read from the host, or None when the host could not be read (down, ssh failure, timeout).  The output is read as BYTES and decoded with errors='replace',
    so a stray non-UTF-8 byte in one file costs that character, not the host's rows (a row with a replaced character is a different, stable text: idempotent as any other)"""
    try:
        r = run(["ssh", "-n", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=%d" % CONNECT_TIMEOUT, host, remote_command(roots)],
                capture_output=True, timeout=timeout)
        out = r.stdout if isinstance(r.stdout, str) else (r.stdout or b"").decode("utf-8", "replace")
    except Exception:
        return None
    return parse_rows(out) if r.returncode == 0 else None


def sweep(hosts, roots=DEFAULT_ROOTS, coord=None, run=subprocess.run, dry_run=False, timeout=HOST_TIMEOUT):
    """-> {"hosts": {host: rows read or None}, "appended": [rows], "error": str}.  Appends through this host's coord only when it is the hub (bin/post.sh present), under the
    list's flock, re-reading the list under the lock right before the append: a row any writer put there meanwhile is not appended again"""
    coord = coord or os.environ.get("COORD_DIR") or os.path.expanduser("~/coord")
    post = os.path.join(coord, "bin", "post.sh")
    res = {"hosts": {}, "appended": [], "error": ""}
    if not (os.path.isdir(os.path.join(coord, "lanes")) and os.path.isfile(post)):
        res["error"] = "%s is not the hub (no lanes/ or bin/post.sh): nothing swept" % coord
        return res
    path = os.path.join(coord, LSS.LEDGER)
    rows = []
    for h in hosts:
        got = fetch(h, roots, run, timeout)
        res["hosts"][h] = None if got is None else len(got)
        rows.extend(got or ())
    try:
        if dry_run:
            try:
                with open(path, "rb") as fh:
                    have = set(fh.read().decode("utf-8", "replace").splitlines())
            except OSError:
                have = set()
            res["appended"] = list(dict.fromkeys(r for r in rows if r not in have))
            return res
        res["appended"] = LSS.append_rows_locked(path, rows, HEADER, dedupe=True) if rows else []
        if res["appended"]:
            run(["bash", post, "LOW-STACK-SIGNOFF", "LOW-STACK-SIGNOFF sweep: %d row(s) from %s" % (len(res["appended"]), ",".join(h for h, n in res["hosts"].items() if n)), LSS.LEDGER],
                capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError) as e:
        res["error"] = "could not write the hub list: %s" % e
        res["appended"] = []
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hosts", required=True, help="comma separated hosts whose fork-side rows are collected")
    ap.add_argument("--roots", default=",".join(DEFAULT_ROOTS))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--timeout", type=int, default=HOST_TIMEOUT, help="seconds allowed per host")
    a = ap.parse_args(argv)
    r = sweep([h for h in a.hosts.split(",") if h], [x for x in a.roots.split(",") if x], dry_run=a.dry_run, timeout=a.timeout)
    for h, n in r["hosts"].items():
        print("%s: %s" % (h, "UNREADABLE" if n is None else "%d row(s) read" % n))
    print("appended %d row(s)%s" % (len(r["appended"]), " (dry run)" if a.dry_run else ""))
    if r["error"]:
        print("ERROR " + r["error"])
    return 1 if r["error"] or any(n is None for n in r["hosts"].values()) else 0


if __name__ == "__main__":
    sys.exit(main())
