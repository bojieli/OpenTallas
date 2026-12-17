#!/usr/bin/env python3
"""pcclk_record: the writer of lanes/PCCLK-CHECK.tsv (the KV PC clock-pin verdict per routed database; the counter takes a KV PC
record only with a PASS row for its database, stage1_tally / count_inputs / routed_tier).  Until 12-17 the file had no writer and
its rows were appended by hand.  Reference implementation of the first version: KV-PV-REBUILD pcclk_append.py (sha256
8b0447ef9947c402...), which appended the first six rows (coord 6a7f8cf3e241); its log-binding gap is closed here.

  python3 -I pcclk_record.py MANIFEST.json [--dry-run] [--lock-timeout S]
  MANIFEST: {"log": "<pc_clk_check run log>",
             "rows": [{"db_sha256": "<64 hex>", "verdict": "PASS|OPEN|NOT-RUN", "note": "...",
                       "record_host": "<host>", "record_signoff": "<path of the record's stage1/signoff.json>"}, ...]}

Every row is re-verified before anything is written; any failure -> nothing written (no .bak either), exit 2:
  - db_sha256 is 64 hex, verdict is PASS / OPEN / NOT-RUN, the note is printable text without tabs;
  - the record (ssh <record_host> cat <record_signoff>) carries exactly one odb_sha256, and it equals db_sha256;
  - the run log holds exactly one verdict for db_sha256, from a PCCLK line that names the database it judged:
    tools/die_plan/pc_clk_check.py prints '"db_sha256": "<64 hex>"' in its PCCLK JSON (PCCLK-BIND 12-17).  Conflicting verdicts
    for one db in the log are refused.  A log of the older tool (no db_sha256 in the line) is accepted only through a header
    '== ... record odb <sha16> ... copy OK' or '... db <same sha16> MATCH' directly before the line; any other '==' line resets.
  - the file: a db already present may get a later NON-PASS row (a later OPEN removes the unit, routed_tier.pc_clock_passed);
    a PASS for a db already present, a row equal to the db's latest row, a db repeated in the manifest, and an empty manifest
    are refused.
The append runs under ~/coord/.coord.lock (the lock coord-commit.sh itself takes for the shared tree): the file's inode is checked
after locking, the present rows are read from the locked fd, then the .bak and the before sha are taken, the rows are written in
full (looped write, fsync), and the after sha and the diff are taken -- all under the lock.  Then coord-commit.sh commits.
A failed commit exits 1 and prints the exact command to commit the (already appended, uncommitted) rows: coord-commit.sh's
preserve_append_logs does not cover this file.  RE-RUN AFTER A FAILED COMMIT: when the file ends with exactly the manifest's rows
and git reports it modified (uncommitted), a re-run of the same manifest does not refuse and does not append again: it retries the
commit (and prints "COMMIT RETRY").

TRUST MODEL.  What a row binds: (1) the db sha the RECORD names (read live from the record host); (2) a verdict that the run log
attributes to that same full sha -- with the identity-printing pc_clk_check the attribution is the tool's own hash of the database it
read, so the log's wrapper lines (the '== ... record odb' headers are an unversioned wrapper's, no repo code emits them) are not
trusted for identity.  What it does NOT bind: the log file itself is not signed, so a hand-typed log with the right sha and verdict
passes; the pc_clk_check tool version is not in the line; the writer does not re-hash the database (it trusts the tool's hash).
Closing those needs a signed run receipt (tool sha + db sha + verdict) written by the run itself.
"""
import argparse
import difflib
import fcntl
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path

VERDICTS = ("PASS", "OPEN", "NOT-RUN")


def coord_dir():
    return Path(os.environ.get("COORD_DIR", str(Path.home() / "coord")))


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def record_sha(host, path):
    """every odb_sha256 in the record's signoff.json, read live from its host; [] when it cannot be read"""
    cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, "cat " + shlex.quote(path)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    if p.returncode != 0:
        return []
    return sorted(set(re.findall(r'"odb_sha256"\s*:\s*"([0-9a-f]{64})"', p.stdout)))


def log_verdicts(log_text):
    """{db_sha256 (64 hex) or 'prefix:'+sha16 (old-tool header form): set of verdicts}"""
    out, cur = {}, None
    for ln in log_text.splitlines():
        if ln.startswith("=="):
            m = re.match(r"^== .*record odb ([0-9a-f]{16})\b(.*)$", ln)
            cur = None
            if m:
                tail = m.group(2)
                if re.search(r"\bcopy OK\s*$", tail) or re.search(r"\bdb " + m.group(1) + r" MATCH\s*$", tail):
                    cur = m.group(1)
            continue
        m = re.match(r"^PCCLK (\{[^}]*\})", ln)
        if not m:
            continue
        try:
            d = json.loads(m.group(1))
        except ValueError:
            cur = None
            continue
        v = d.get("verdict")
        if re.fullmatch(r"[0-9a-f]{64}", str(d.get("db_sha256", ""))):
            out.setdefault(d["db_sha256"], set()).add(v)
        elif cur:
            out.setdefault("prefix:" + cur, set()).add(v)
        cur = None
    return out


def verify(man, record_sha_fn=record_sha):
    """-> (rows as tsv lines, problems)"""
    logv = log_verdicts(Path(man["log"]).read_text())
    rows, problems = [], []
    if not man.get("rows"):
        problems.append("empty manifest")
    for r in man.get("rows", []):
        db, v, note = r.get("db_sha256", ""), r.get("verdict", ""), r.get("note", "")
        if not re.fullmatch(r"[0-9a-f]{64}", db):
            problems.append(f"{db[:16]}: not a 64-hex sha256")
        if v not in VERDICTS:
            problems.append(f"{db[:16]}: verdict {v!r} not in {VERDICTS}")
        if not note.isprintable() or "\t" in note or not db.isprintable():
            problems.append(f"{db[:16]}: note or sha holds a tab / control / line-break character")
        rs = record_sha_fn(r.get("record_host", ""), r.get("record_signoff", ""))
        if rs != [db]:
            problems.append(f"{db[:16]}: record {r.get('record_host')}:{r.get('record_signoff')} odb_sha256 "
                            f"{[s[:16] for s in rs]} is not exactly this db")
        got = logv.get(db) or logv.get("prefix:" + db[:16]) or set()
        if len(got) > 1:
            problems.append(f"{db[:16]}: run log has conflicting verdicts {sorted(got)}")
        elif got != {v}:
            problems.append(f"{db[:16]}: run log verdict {sorted(got) or None} != {v!r}")
        rows.append(f"{db}\t{v}\t{note}\n")
    keys = [r.split("\t", 1)[0] for r in rows]
    if len(set(keys)) != len(keys):
        problems.append("duplicate db_sha256 within the manifest")
    return rows, problems


def file_refusals(text, rows):
    """refusals against the rows already in the file: PASS for a present db, or a row equal to the db's latest row"""
    latest = {}
    for ln in text.splitlines():
        if ln and not ln.startswith("#"):
            f = ln.split("\t")
            if len(f) >= 2:
                latest[f[0]] = f[1]
    out = []
    for r in rows:
        db, v = r.split("\t")[:2]
        if db in latest and v == "PASS":
            out.append(f"{db[:16]}: PASS for a db already in the file (latest {latest[db]})")
        elif latest.get(db) == v:
            out.append(f"{db[:16]}: same verdict {v} as the db's latest row")
    return out


def write_all(fd, data):
    while data:
        n = os.write(fd, data)
        data = data[n:]


def append(coord, rows, lock_timeout=600):
    """-> (result dict, refusal or None).  Everything from the duplicate check to the diff runs under ~/coord/.coord.lock."""
    tsv = coord / "lanes" / "PCCLK-CHECK.tsv"
    lk = os.open(coord / ".coord.lock", os.O_RDWR | os.O_CREAT, 0o664)
    try:
        t0 = time.time()
        while True:
            try:
                fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.time() - t0 > lock_timeout:
                    return None, f"lock busy: {coord / '.coord.lock'} not acquired in {lock_timeout} s"
                time.sleep(0.5)
        fd = os.open(tsv, os.O_RDWR | os.O_APPEND)
        try:
            if os.fstat(fd).st_ino != os.stat(tsv).st_ino:
                return None, "PCCLK-CHECK.tsv was replaced while locking (inode changed)"
            size = os.fstat(fd).st_size
            before = os.pread(fd, size, 0)
            ref = file_refusals(before.decode(), rows)
            if ref:
                return None, "; ".join(ref)
            bak = tsv.with_name(tsv.name + ".bak-pcclk-" + time.strftime("%Y%m%d%H%M%S", time.gmtime()) + f"-{os.getpid()}")
            bak.write_bytes(before)
            data = "".join(rows).encode()
            if size and before[-1:] != b"\n":
                data = b"\n" + data
            write_all(fd, data)
            os.fsync(fd)
            after = os.pread(fd, os.fstat(fd).st_size, 0)
        finally:
            os.close(fd)
    finally:
        fcntl.flock(lk, fcntl.LOCK_UN)
        os.close(lk)
    diff = "".join(difflib.unified_diff(before.decode().splitlines(True), after.decode().splitlines(True), str(bak), str(tsv)))
    return dict(bak=bak, before=sha_bytes(before), after=sha_bytes(after), diff=diff), None


def uncommitted(coord):
    """True when git reports lanes/PCCLK-CHECK.tsv modified in the coord tree (not committed)"""
    p = subprocess.run(["git", "-C", str(coord), "status", "--porcelain", "--", "lanes/PCCLK-CHECK.tsv"],
                       capture_output=True, text=True)
    return p.returncode == 0 and bool(p.stdout.strip())


def pending_tail(coord, rows):
    """the file already ENDS with exactly these rows (a previous run appended them) and they are uncommitted"""
    text = (coord / "lanes" / "PCCLK-CHECK.tsv").read_text()
    return text.endswith("".join(rows)) and uncommitted(coord)


def commit(coord, nrows):
    msg = f"PCCLK-CHECK: {nrows} row(s) by pcclk_record.py"
    c = subprocess.run([str(coord / "bin" / "coord-commit.sh"), msg, "lanes/PCCLK-CHECK.tsv"], capture_output=True, text=True)
    print(((c.stdout or "").strip().splitlines() or [c.stderr.strip()[-300:]])[-1])
    if c.returncode != 0:
        print(f"COMMIT FAILED: the {nrows} row(s) are appended but NOT committed (preserve_append_logs does not cover this "
              f"file).  Re-run the same manifest to retry the commit, or: {coord / 'bin' / 'coord-commit.sh'} "
              f"{shlex.quote(msg)} lanes/PCCLK-CHECK.tsv")
        return 1
    return 0


def main(argv=None, record_sha_fn=record_sha):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("manifest")
    ap.add_argument("--dry-run", action="store_true", help="verify only; write nothing")
    ap.add_argument("--lock-timeout", type=float, default=600)
    a = ap.parse_args(argv)
    man = json.loads(Path(a.manifest).read_text())
    rows, problems = verify(man, record_sha_fn)
    if problems:
        print("REFUSED (nothing written):\n  " + "\n  ".join(problems))
        return 2
    if a.dry_run:
        print(f"DRY-RUN OK: {len(rows)} row(s) verified")
        return 0
    coord = coord_dir()
    if pending_tail(coord, rows):
        print(f"COMMIT RETRY: the file already ends with these {len(rows)} row(s), uncommitted; committing, not appending again")
        return commit(coord, len(rows))
    res, refusal = append(coord, rows, a.lock_timeout)
    if refusal:
        print(f"REFUSED (nothing written): {refusal}")
        return 2
    sys.stdout.write(res["diff"])
    print(f"PCCLK-CHECK.tsv sha256 before {res['before']} after {res['after']}; backup {res['bak']}; appended {len(rows)} row(s)")
    return commit(coord, len(rows))


if __name__ == "__main__":
    sys.exit(main())
