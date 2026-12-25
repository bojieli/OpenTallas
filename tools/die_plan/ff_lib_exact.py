#!/usr/bin/env python3
"""FF-LIB-EXACT (FUNC-DEFECTS 11-30): swap a superseded hard-core FF Liberty in a kit for the exact FF extraction.

The pre-11-25 view exports wrote no real FF model: the _ff.lib carried clk->q arcs 40..60 ps under TT instead of
~140 ps, so a parent timed against it passes FF hold that the child silicon does not have.  The exact regens
(results/ff_lib_regen_1124) reached some view paths only; pinned plan trees keep binding the old bytes.  The swap
is by content, so the path a plan binds does not matter.

usage: ff_lib_exact.py KIT [--dry-run] [--json OUT]
table ff_exact/SUPERSEDED.tsv (module, old_ff_sha256, tt_sha256, new_ff_sha256), libs ff_exact/<new sha12>.lib.gz.
For every KIT/macros/<module>_ff.lib:
  sha == a new sha                          -> EXACT (left alone)
  sha == an old sha and sibling TT matches  -> SWAPPED (new file renamed over it: a new inode, hard links untouched)
  sha == an old sha, other TT / no row      -> STALE_NO_EXACT (reported, never guessed)
Modules not in the table are not listed.  Exit 0 always unless a table lib is missing or corrupt."""
import argparse, gzip, hashlib, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "ff_exact"


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha(p):
    return sha_bytes(Path(p).read_bytes())


def load_table(d=HERE):
    rows = []
    for line in (Path(d) / "SUPERSEDED.tsv").read_text().splitlines():
        if line and not line.startswith("#"):
            m, old, tt, new = line.split("\t")
            rows.append(dict(module=m, old=old, tt=tt, new=new))
    return rows


def apply(kit, table=None, libdir=HERE, dry=False):
    table = load_table(libdir) if table is None else table
    by_mod = {}
    for r in table:
        by_mod.setdefault(r["module"], []).append(r)
    out = []
    for dst in sorted(Path(kit, "macros").glob("*_ff.lib")):
        m = dst.name[:-len("_ff.lib")]
        rows = by_mod.get(m)
        if not rows or not dst.is_file():
            continue
        have = sha(dst)
        if any(r["new"] == have for r in rows):
            out.append(dict(module=m, state="EXACT", ff=have))
            continue
        old = [r for r in rows if r["old"] == have]
        if not old:
            continue                                      # another view version: not judged here
        tt = dst.with_name(m + "_tt.lib")
        tt_sha = sha(tt) if tt.is_file() else ""
        hit = next((r for r in old if r["new"] != "-" and r["tt"] == tt_sha), None)
        if hit is None:
            out.append(dict(module=m, state="STALE_NO_EXACT", ff=have, tt=tt_sha))
            continue
        data = gzip.decompress((Path(libdir) / (hit["new"][:12] + ".lib.gz")).read_bytes())
        if sha_bytes(data) != hit["new"]:
            raise SystemExit(f"FF_LIB_EXACT corrupt table lib for {m}: {hit['new'][:12]}")
        if not dry:
            mode = dst.stat().st_mode & 0o777
            tmp = dst.with_name(dst.name + ".ffexact.tmp")
            if tmp.exists() or tmp.is_symlink():
                tmp.unlink()
            tmp.write_bytes(data)
            os.chmod(tmp, mode)
            os.replace(tmp, dst)
        out.append(dict(module=m, state="SWAPPED", ff=hit["new"], was=have))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    rows = apply(a.kit, dry=a.dry_run)
    for r in rows:
        print(f"FF_LIB_EXACT {r['state']} {r['module']} {r.get('was', r['ff'])[:12]}"
              + (f" -> {r['ff'][:12]}" if r["state"] == "SWAPPED" else "") + (" dry_run" if a.dry_run else ""))
    n = {s: sum(r["state"] == s for r in rows) for s in ("EXACT", "SWAPPED", "STALE_NO_EXACT")}
    print("FF_LIB_EXACT TOTAL " + " ".join(f"{k}={v}" for k, v in n.items()))
    if a.json and not a.dry_run:
        Path(a.json).write_text(json.dumps(rows, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
