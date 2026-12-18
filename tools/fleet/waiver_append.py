#!/usr/bin/env python3
"""Guarded appender for the SDC provenance waiver ledger (hub lanes/SDC-PROVENANCE-WAIVER.tsv).

Owner 12-12 answer 3: "yes: re-sign a wire-only repaired unit under its archived/post-route SDC when the control run on the original is
within ~5 ps".  A sign-off lane that has measured such a unit appends its row itself with this tool; the reader is
tools/die_plan/signoff.py (sdc_waiver_rows / sdc_provenance_waiver), which matches a row by unit + odb_sha256 + the sha256 of the kit constraint.sdc.

    waiver_append.py ROWS_TSV [--ledger L] [--truth-dir D ...]            dry run: validate, print the unified diff, write nothing
    waiver_append.py ROWS_TSV --write [--commit] [--coord DIR]            guarded append + verify (+ coord-commit.sh only with --commit)

drc_truth id: the 16 hex of drc_truth_sha256 are the first 16 hex of the sha256 of <run dir>/pa1/ver/truth/result.json (seen on epyc14 under
QC-DRC-REPAIR2/<unit>/); --truth-dir must name that truth directory, on the host that holds it (a file there matches by name prefix or content sha).

ROWS_TSV: one full row per line, 10 tab-separated columns in the ledger header's order.  Refused (nothing written, exit 2) when:
header differs from the 10-column schema; a cell has surrounding whitespace or is empty; odb_sha256 / sdc_sha256 are not 64 lowercase hex;
sdc_path is not an absolute existing file whose sha256 equals sdc_sha256; an overlay or control value is not a finite number;
|control_delta_ps| > 5.0 (owner 12-12); drc_truth_sha256 is not 16 hex or names no file (see find_truth); the date is not YYYY-MM-DD;
(unit, odb_sha256) already is in the ledger or twice in the batch.
Append-only: the ledger's old bytes are never changed; a .bak copy is made first; the new file is written to a temp file, fsynced and renamed over (never appended in place); the whole thing runs under flock; afterwards the file is
verified (old bytes unchanged, new bytes exactly the rows, `diff .bak live` equal to the dry-run diff, the reader parses the rows) and on a
failed verification the ledger is put back from the .bak.  Never touches the hub ledger unless --ledger / the default points at it and --write is given."""
import argparse
import datetime
import difflib
import fcntl
import hashlib
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

COLS = ("unit", "odb_sha256", "sdc_path", "sdc_sha256", "overlay_in_min_ps", "overlay_out_min_ps", "control_delta_ps",
        "drc_truth_sha256", "owner_quote", "date")
HEADER = "\t".join(COLS)
MAX_CONTROL_DELTA_PS = 5.0          # owner 12-12 answer 3: control run on the original within ~5 ps
DEFAULT_LEDGER = "~/coord/lanes/SDC-PROVENANCE-WAIVER.tsv"
HEX64 = re.compile(r"[0-9a-f]{64}")
HEX16 = re.compile(r"[0-9a-f]{16}")
UNIT = re.compile(r"[A-Za-z0-9_.\-]+")


class Refused(Exception):
    pass


class CommitFailed(Exception):
    """the rows are appended and verified, coord-commit.sh failed"""


NUM = re.compile(r"-?[0-9]+(\.[0-9]+)?")      # plain decimals only: no '0_5', 'nan', 'inf', exponent, unicode digits
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def read_ledger(path):
    """-> bytes of the ledger; a missing / unreadable / non-UTF-8 / CRLF ledger or one not ending in a newline is a Refused, never a traceback"""
    try:
        b = Path(path).read_bytes()
        b.decode("utf-8")
    except OSError as e:
        raise Refused("ledger %s unreadable: %s" % (path, e.strerror or type(e).__name__))
    except UnicodeDecodeError:
        raise Refused("ledger %s is not UTF-8" % path)
    if b"\r" in b:
        raise Refused("ledger %s has CR / CRLF line ends" % path)
    if b and not b.endswith(b"\n"):
        raise Refused("ledger %s does not end with a newline (a half row?); repair by hand, the tool will not guess" % path)
    return b


def atomic_write(path, data, like):
    """write data to a temp file in path's directory (mode of `like`), fsync, rename over path; the temp file never survives a failure"""
    path = str(path)
    tmp = "%s.tmp.%d" % (path, os.getpid())
    try:
        with open(tmp, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        shutil.copymode(like, tmp)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def number(s):
    return float(s) if NUM.fullmatch(s) else None


def find_truth(sha16, dirs):
    """a drc_truth record file for sha16: in one of dirs (not recursive) a regular file whose name starts with sha16, or whose sha256 starts with it"""
    for d in dirs:
        d = Path(d)
        if not d.is_dir():
            continue
        for p in sorted(d.iterdir()):
            if p.is_file() and (p.name.startswith(sha16) or sha256_file(p).startswith(sha16)):
                return p
    return None


def check_row(line, truth_dirs):
    """-> list of problems of one row line (empty = acceptable)"""
    f = line.split("\t")
    if len(f) != len(COLS):
        return ["%d columns, the schema has %d" % (len(f), len(COLS))]
    r = dict(zip(COLS, f))
    bad = []
    for c in COLS:
        if not r[c] or r[c] != r[c].strip():
            bad.append("%s empty or has surrounding whitespace" % c)
    if bad:
        return bad
    if not UNIT.fullmatch(r["unit"]):
        bad.append("unit %r is not a unit name" % r["unit"])
    for c in ("odb_sha256", "sdc_sha256"):
        if not HEX64.fullmatch(r[c]):
            bad.append("%s is not 64 lowercase hex" % c)
    p = r["sdc_path"]
    if not os.path.isabs(p) or not os.path.isfile(p):
        bad.append("sdc_path %s is not an absolute existing file" % p)
    elif HEX64.fullmatch(r["sdc_sha256"]) and sha256_file(p) != r["sdc_sha256"]:
        bad.append("sdc_path sha256 %s does not equal sdc_sha256 %s" % (sha256_file(p)[:12], r["sdc_sha256"][:12]))
    for c in ("overlay_in_min_ps", "overlay_out_min_ps", "control_delta_ps"):
        if number(r[c]) is None:
            bad.append("%s %r is not a finite number" % (c, r[c]))
    d = number(r["control_delta_ps"])
    if d is not None and abs(d) > MAX_CONTROL_DELTA_PS:
        bad.append("control_delta_ps %s exceeds %.1f ps (owner 12-12)" % (r["control_delta_ps"], MAX_CONTROL_DELTA_PS))
    if not HEX16.fullmatch(r["drc_truth_sha256"]):
        bad.append("drc_truth_sha256 is not 16 lowercase hex")
    elif find_truth(r["drc_truth_sha256"], truth_dirs) is None:
        bad.append("drc_truth %s names no file in %s" % (r["drc_truth_sha256"], [str(x) for x in truth_dirs] or "(no --truth-dir)"))
    try:
        if not DATE.fullmatch(r["date"]):
            raise ValueError
        datetime.date.fromisoformat(r["date"])
    except ValueError:
        bad.append("date %r is not YYYY-MM-DD" % r["date"])
    return bad


def ledger_keys(text):
    """-> (header line or None, {(unit, odb_sha256)}) of a ledger text"""
    hdr, keys = None, set()
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        if hdr is None:
            hdr = ln
            continue
        f = ln.split("\t")
        if len(f) > 1:
            keys.add((f[0].strip(), f[1].strip()))
    return hdr, keys


def validate(before, rows, truth_dirs):
    """raise Refused with every problem when the batch cannot be appended to the ledger text `before`"""
    hdr, have = ledger_keys(before)
    errs = []
    if hdr != HEADER:
        errs.append("ledger header is not the 10-column schema: %r" % (hdr,))
    if not rows:
        errs.append("no rows")
    seen = set()
    for i, ln in enumerate(rows, 1):
        for e in check_row(ln, truth_dirs):
            errs.append("row %d: %s" % (i, e))
        f = ln.split("\t")
        k = (f[0], f[1] if len(f) > 1 else "")
        if k in have:
            errs.append("row %d: (%s, %s) already in the ledger" % (i, k[0], k[1][:12]))
        if k in seen:
            errs.append("row %d: (%s, %s) twice in the batch" % (i, k[0], k[1][:12]))
        seen.add(k)
    if errs:
        raise Refused("\n".join(errs))


def addition(before, rows):
    """the bytes appended to `before` (which ends with a newline, read_ledger checked): the rows"""
    return "".join(r + "\n" for r in rows).encode()


def unified(old, new, name):
    return "".join(difflib.unified_diff(old.decode().splitlines(True), new.decode().splitlines(True),
                                        "a/" + name, "b/" + name, n=3))


def read_rows(path):
    out = []
    try:
        text = Path(path).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise Refused("rows file %s unreadable: %s" % (path, type(e).__name__))
    if "\r" in text:
        raise Refused("rows file %s has CR / CRLF line ends" % path)
    for ln in text.split("\n"):
        if not ln.strip() or ln == HEADER:
            continue
        out.append(ln)
    return out


def append(ledger, rows, truth_dirs, write=False, commit=False, coord=None, out=print):
    """dry run (write False): validate + print the diff, touch nothing.  write: under flock re-validate, .bak, atomic replace, verify.  -> the diff text
    Any failure or crash after the .bak is made (verify refusing, a full disk, an exception) puts the old ledger back atomically from the .bak."""
    ledger = Path(ledger)
    name = ledger.name
    if not write:
        before = read_ledger(ledger)
        validate(before.decode(), rows, truth_dirs)
        diff = unified(before, before + addition(before, rows), name)
        out(diff)
        return diff
    with open(str(ledger) + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        before = read_ledger(ledger)
        out("LEDGER %s sha256 %s (%d bytes) before the append" % (ledger.resolve(), sha256_bytes(before), len(before)))
        validate(before.decode(), rows, truth_dirs)
        add = addition(before, rows)
        want = before + add
        dry = unified(before, want, name)
        bak = "%s.bak-waiver-%s-%d" % (ledger, time.strftime("%m%d%H%M%S"), os.getpid())
        shutil.copy2(ledger, bak)
        if Path(bak).read_bytes() != before:
            raise Refused(".bak differs from the ledger read under the lock; nothing appended")
        try:
            atomic_write(ledger, want, like=bak)
            verify(before, ledger.read_bytes(), add, Path(bak).read_bytes(), dry, name, rows)
        except BaseException:
            atomic_write(ledger, before, like=bak)             # ANY failure: the old ledger comes back (a failure here is loud, the .bak remains)
            raise
        out(dry)
        out("APPENDED %d row(s); backup %s" % (len(rows), bak))
    if commit:
        coord = Path(coord) if coord else ledger.parent.parent
        rel = os.path.relpath(ledger, coord)
        msg = "SDC-PROVENANCE-WAIVER: %d row(s) (%s)" % (len(rows), ", ".join(sorted({r.split("\t")[0] for r in rows})))
        r = subprocess.run(["bash", str(coord / "bin/coord-commit.sh"), msg, rel], capture_output=True, text=True, timeout=600)
        out((r.stdout or r.stderr).strip().splitlines()[-1:] or ["coord-commit: no output"])
        if r.returncode != 0:
            raise CommitFailed("coord-commit.sh failed rc=%d" % r.returncode)
    return dry


def verify(before, live, add, bak, dry, name, rows):
    if bak != before:
        raise Refused("verify: .bak is not the old ledger")
    if not live.startswith(before):
        raise Refused("verify: the old ledger bytes changed")
    if live[len(before):] != add:
        raise Refused("verify: appended bytes are not exactly the rows")
    if unified(bak, live, name) != dry:
        raise Refused("verify: diff .bak live differs from the dry-run diff")
    hdr, keys = ledger_keys(live.decode())
    if hdr != HEADER or not {(r.split("\t")[0], r.split("\t")[1]) for r in rows} <= keys:
        raise Refused("verify: the rows are not readable from the ledger")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("rows")
    ap.add_argument("--ledger", help="the ledger (default for a dry run: %s; --write needs it spelled out)" % DEFAULT_LEDGER)
    ap.add_argument("--truth-dir", action="append", default=[], help="directory holding the drc_truth result.json (repeatable); see the module doc")
    ap.add_argument("--write", action="store_true", help="append for real (default: dry run, prints the diff)")
    ap.add_argument("--commit", action="store_true", help="after a verified --write, commit through <coord>/bin/coord-commit.sh")
    ap.add_argument("--coord", help="coord checkout (default: the ledger's grandparent)")
    ap.add_argument("--i-mean-it", action="store_true", help="allow --write on a ledger outside ~/coord/lanes")
    a = ap.parse_args(argv)
    if a.commit and not a.write:
        ap.error("--commit needs --write")
    if a.write and not a.ledger:
        ap.error("--write needs an explicit --ledger PATH")
    ledger = os.path.realpath(os.path.expanduser(a.ledger or DEFAULT_LEDGER))
    lanes = os.path.realpath(os.path.expanduser("~/coord/lanes"))
    if a.write and os.path.dirname(ledger) != lanes and not a.i_mean_it:
        ap.error("--write refused: %s is outside %s (add --i-mean-it only for a test copy)" % (ledger, lanes))
    print("LEDGER %s" % ledger, file=sys.stderr)
    try:
        append(ledger, read_rows(a.rows), a.truth_dir, a.write, a.commit, a.coord)
    except Refused as e:
        print("REFUSED, nothing appended:\n" + str(e), file=sys.stderr)
        return 2
    except CommitFailed as e:
        print("ROWS APPENDED AND VERIFIED, but the commit FAILED: %s (the ledger holds the rows, uncommitted)" % e, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
