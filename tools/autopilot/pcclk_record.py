#!/usr/bin/env python3
"""pcclk_record: the writer of lanes/PCCLK-CHECK.tsv (the KV PC clock-pin verdict per routed database; the counter takes a KV PC
record only with a PASS row for its database, stage1_tally / count_inputs).  Until 12-17 the file had no writer and its rows were
appended by hand; this replaces that.  Reference implementation: KV-PV-REBUILD pcclk_append.py (sha256 8b0447ef9947c402...),
which appended the first six rows this way (coord commit 6a7f8cf3e241).

  python3 -I pcclk_record.py MANIFEST.json [--dry-run]
  MANIFEST: {"log": "<pc_clk_check run log>",
             "rows": [{"db_sha256": "<64 hex>", "verdict": "PASS|OPEN|NOT-RUN", "note": "...",
                       "record_host": "<host>", "record_signoff": "<path of the record's stage1/signoff.json>"}, ...]}

Every row is re-verified before anything is written:
  - db_sha256 is 64 hex, verdict is one of PASS / OPEN / NOT-RUN, no field holds a tab or newline;
  - db_sha256 equals the odb_sha256 of the record (read live: ssh <record_host> cat <record_signoff>; exactly one odb_sha256);
  - the verdict equals the verbatim PCCLK line of the run log for that database (the line after the run's
    '== ... record odb <sha16>' header: tools/die_plan/pc_clk_check.py prints 'PCCLK {... "verdict": "X"}').
Then: a .bak of the file; under flock, refuse a db_sha256 already in the file (any verdict) or repeated in the manifest;
append all rows in one O_APPEND write; commit with bin/coord-commit.sh; print the diff against the .bak and the sha before/after.
Any refusal -> nothing written, exit 2.  Commit failure -> exit 1 (the rows stay appended; coord-commit preserves append logs).
"""
import argparse
import difflib
import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

VERDICTS = ("PASS", "OPEN", "NOT-RUN")


def coord_dir():
    return Path(os.environ.get("COORD_DIR", str(Path.home() / "coord")))


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def record_sha(host, path):
    """every odb_sha256 in the record's signoff.json, read live from its host"""
    cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, "cat " + path]
    txt = subprocess.run(cmd, capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL).stdout
    return sorted(set(re.findall(r'"odb_sha256"\s*:\s*"([0-9a-f]{64})"', txt)))


def log_verdicts(log_text):
    """{sha16: verdict}: a '== ... record odb <sha16> ...' header, then its 'PCCLK {... "verdict": "X"} ...' line"""
    out, cur = {}, None
    for ln in log_text.splitlines():
        m = re.match(r"^== .*record odb ([0-9a-f]{16})", ln)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r'^PCCLK \{.*"verdict": "([A-Z-]+)"\}', ln)
        if m and cur:
            out[cur] = m.group(1)
            cur = None
    return out


def verify(man, record_sha_fn=record_sha):
    """-> (rows as tsv lines, problems)"""
    logv = log_verdicts(Path(man["log"]).read_text())
    rows, problems = [], []
    for r in man["rows"]:
        db, v, note = r.get("db_sha256", ""), r.get("verdict", ""), r.get("note", "")
        if not re.fullmatch(r"[0-9a-f]{64}", db):
            problems.append(f"{db[:16]}: not a 64-hex sha256")
        if v not in VERDICTS:
            problems.append(f"{db[:16]}: verdict {v!r} not in {VERDICTS}")
        if any(c in f"{db}{v}{note}" for c in "\t\n\r"):
            problems.append(f"{db[:16]}: tab or newline in a field")
        rs = record_sha_fn(r.get("record_host", ""), r.get("record_signoff", ""))
        if rs != [db]:
            problems.append(f"{db[:16]}: record {r.get('record_host')}:{r.get('record_signoff')} odb_sha256 "
                            f"{[s[:16] for s in rs]} != db")
        if logv.get(db[:16]) != v:
            problems.append(f"{db[:16]}: run log verdict {logv.get(db[:16])!r} != {v!r}")
        rows.append(f"{db}\t{v}\t{note}\n")
    return rows, problems


def append(tsv, rows):
    """under flock: refuse duplicates (file or manifest), else one O_APPEND write -> (backup path, refusal or None)"""
    keys = [r.split("\t", 1)[0] for r in rows]
    if len(set(keys)) != len(keys):
        return None, "duplicate db_sha256 within the manifest"
    bak = tsv.with_name(tsv.name + ".bak-pcclk-" + time.strftime("%Y%m%d%H%M%S", time.gmtime()))
    shutil.copy2(tsv, bak)
    fd = os.open(tsv, os.O_RDWR | os.O_APPEND)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        have = {ln.split("\t", 1)[0] for ln in Path(tsv).read_text().splitlines() if ln and not ln.startswith("#")}
        dup = [k[:16] for k in keys if k in have]
        if dup:
            return bak, f"duplicate db_sha256 already in {tsv.name}: {dup}"
        data = "".join(rows).encode()
        size = os.fstat(fd).st_size
        if size and os.pread(fd, 1, size - 1) != b"\n":
            data = b"\n" + data
        os.write(fd, data)
        os.fsync(fd)
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)
    return bak, None


def main(argv=None, record_sha_fn=record_sha):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("manifest")
    ap.add_argument("--dry-run", action="store_true", help="verify only; write nothing")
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
    tsv = coord / "lanes" / "PCCLK-CHECK.tsv"
    before = sha_file(tsv)
    bak, refusal = append(tsv, rows)
    if refusal:
        print(f"REFUSED (nothing written): {refusal}")
        return 2
    after = sha_file(tsv)
    sys.stdout.writelines(difflib.unified_diff(bak.read_text().splitlines(True), tsv.read_text().splitlines(True),
                                               str(bak), str(tsv)))
    print(f"PCCLK-CHECK.tsv sha256 before {before} after {after}; backup {bak}; appended {len(rows)} row(s)")
    c = subprocess.run([str(coord / "bin" / "coord-commit.sh"), f"PCCLK-CHECK: {len(rows)} row(s) by pcclk_record.py",
                        "lanes/PCCLK-CHECK.tsv"], capture_output=True, text=True)
    print(((c.stdout or "").strip().splitlines() or [c.stderr.strip()[-300:]])[-1])
    return 0 if c.returncode == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
