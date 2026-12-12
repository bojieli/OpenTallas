#!/usr/bin/env python3
"""Swap a repaired routed tile into a tile directory without ever opening an existing (possibly hardlinked) file for writing.

A tile directory's files may share inodes with other directories (band merges, *_pre_old links, exports made with hardlinks).
Opening such a name for writing (cp -f, >) changes every directory that links it.  Every write here goes to a new temp file in the
same directory and is renamed over the name (os.replace), so the old inode survives only under its other names.

  tile_swap.py swap TILE_DIR NEW_ROUTED_ODB NEW_REPORT EXPECTED_SHA256 LEDGER [--suffix old] [--note TEXT]
"""
import argparse
import hashlib
import os
import shutil
import sys
import time


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def replace_via_temp(src, dst):
    """copy src to a NEW inode next to dst, then rename over dst (dst's old inode is never opened for writing)"""
    tmp = "%s.new.%d" % (dst, os.getpid())
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)


def swap(tile_dir, new_odb, new_report, expected, ledger, suffix="old", note="repaired tile swapped in"):
    tile = os.path.basename(os.path.normpath(tile_dir))
    got = sha256(new_odb)
    if got != expected:
        raise SystemExit("SWAP_ABORT %s sha %s != %s" % (tile, got, expected))
    keep = os.path.join(tile_dir, "routed_pre_%s.odb" % suffix)
    if os.path.exists(keep):
        raise SystemExit("SWAP_ABORT %s %s exists" % (tile, os.path.basename(keep)))
    old = sha256(os.path.join(tile_dir, "routed.odb"))
    for name, kept in (("routed.odb", "routed_pre_%s.odb"), ("drt_drc.rpt", "drt_drc_pre_%s.rpt"), ("drt.log", "drt_pre_%s.log")):
        src = os.path.join(tile_dir, name)
        if os.path.exists(src):
            os.link(src, os.path.join(tile_dir, kept % suffix))            # a new NAME for the old inode: nothing is written
    replace_via_temp(new_odb, os.path.join(tile_dir, "routed.odb"))
    replace_via_temp(new_report, os.path.join(tile_dir, "drt_drc.rpt"))
    new_file = not os.path.exists(ledger)
    with open(ledger, "a") as f:
        if new_file:
            f.write("tile\told_sha256\tnew_sha256\tdate_utc\tnote\n")
        f.write("%s\t%s\t%s\t%s\t%s\n" % (tile, old, got, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), note))
    return old, got


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("swap")
    p.add_argument("tile_dir"); p.add_argument("new_odb"); p.add_argument("new_report"); p.add_argument("expected"); p.add_argument("ledger")
    p.add_argument("--suffix", default="old"); p.add_argument("--note", default="repaired tile swapped in")
    a = ap.parse_args(argv)
    old, new = swap(a.tile_dir, a.new_odb, a.new_report, a.expected, a.ledger, a.suffix, a.note)
    print("SWAPPED %s old=%s new=%s" % (os.path.basename(os.path.normpath(a.tile_dir)), old, new))


if __name__ == "__main__":
    sys.exit(main())
