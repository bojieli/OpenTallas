#!/usr/bin/env python3
"""Shared core-GDS pack for the merged-layout DRC (COREGDS-R2).  One entry per bound exact-abstract VIEW, keyed by the view LEF bytes:

  <pack>/<master>__<sha256(view LEF)[:12]>.gds  (+ .gds.json with db, db_sha256, view_lef_sha256, empty_cells)

merged_gds_drc.core_gds_of() finds an entry for every kit LEF that has no <lef>.gds beside it, so a kit needs no GDS copy and a stale
view (other LEF bytes) never matches.  Commands (all one line per core):

  core_gds_pack.py make  --db CORE.odb|.def --view-lef VIEW.lef [--pack DIR] [--host H] [--mem-gb N]   extract on H through ot-run
  core_gds_pack.py adopt --gds X.gds --view-lef VIEW.lef [--pack DIR]                                  file an existing core GDS
  core_gds_pack.py odb    --master M --db CORE.odb                                     file a signed core ODB by content (<pack>/odb) for the witness
  core_gds_pack.py status KIT_OR_MACROS_DIR...                                                         per bound view: pack / beside / MISSING
  core_gds_pack.py sync  --hosts h1,h2,...                                                             rsync the pack to other hosts (scratch2)
"""
import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import merged_gds_drc as M  # noqa: E402

DEFAULT_PACK = "/srv/opentallas-scratch2/claude/COREGDS-PACK"


def key_of(lef):
    return "%s__%s" % (M.macro_name(lef), M.sha256_file(lef)[:12])


def pack_dir(a):
    d = Path(a.pack or os.environ.get("OT_CORE_GDS_PACK", DEFAULT_PACK).split(":")[0])
    d.mkdir(parents=True, exist_ok=True)
    return d


def file_odb(pack, master, db):
    """file the signed core ODB by content in <pack>/odb, so the same-pin witness finds it on every synced host -> (path, sha256)"""
    sha = M.sha256_file(db)
    dst = pack / "odb" / ("%s__%s.odb" % (master, sha[:12]))
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.is_file():
        tmp = dst.with_suffix(".tmp")
        shutil.copyfile(db, tmp)
        os.replace(tmp, dst)
    return dst, sha


def odb(a):
    dst, sha = file_odb(pack_dir(a), a.master, a.db)
    print("PACK-ODB", dst, sha)
    return 0


def adopt(a):
    d, k = pack_dir(a), key_of(a.view_lef)
    meta = {}
    src_meta = Path(str(a.gds) + ".json")
    if src_meta.is_file():
        meta = json.loads(src_meta.read_text())
    meta.update(master=M.macro_name(a.view_lef), view_lef=os.path.realpath(a.view_lef), view_lef_sha256=M.sha256_file(a.view_lef),
                gds_sha256=M.sha256_file(a.gds))
    if str(meta.get("db", "")).endswith(".odb") and os.path.isfile(meta["db"]):
        dst, meta["db_sha256"] = file_odb(d, meta["master"], meta["db"])
        meta["db"] = str(dst)
    tmp = d / (k + ".gds.tmp")
    shutil.copyfile(a.gds, tmp)
    os.replace(tmp, d / (k + ".gds"))
    (d / (k + ".gds.json")).write_text(json.dumps(meta, indent=1))
    print("PACK", d / (k + ".gds"))
    return 0


def make(a):
    d, k = pack_dir(a), key_of(a.view_lef)
    master = M.macro_name(a.view_lef)
    work = d / "work" / k
    work.mkdir(parents=True, exist_ok=True)
    out = work / (k + ".gds")
    cmd = [sys.executable, "-I", str(HERE / "merged_gds_drc.py"), "core-gds", "--db", a.db, "--master", master, "--out", str(out),
           "--view-lef", a.view_lef, "--mem-gb", str(a.mem_gb)]
    for l in a.lef:
        cmd += ["--lef", l]
    if a.local:
        rc = subprocess.call(cmd)
    else:
        rc = subprocess.call(["ot-run", "--mem", str(a.mem_gb + 8), "--threads", "2"] + (["--hosts", a.host] if a.host else []) +
                             ["--dir", str(work), "--"] + cmd)
    if rc or not out.is_file():
        print("CORE-GDS-PACK-FAIL", k, rc)
        return 2
    os.replace(out, d / (k + ".gds"))
    os.replace(str(out) + ".json", d / (k + ".gds.json"))
    if str(a.db).endswith(".odb"):
        meta = json.loads((d / (k + ".gds.json")).read_text())
        dst, meta["db_sha256"] = file_odb(d, master, a.db)
        meta["db"] = str(dst)
        (d / (k + ".gds.json")).write_text(json.dumps(meta, indent=1))
    shutil.rmtree(work / (k + ".gds.work"), ignore_errors=True)
    print("PACK", d / (k + ".gds"))
    return 0


def status(a):
    bad = 0
    for p in a.paths:
        p = Path(p)
        mac = p / "macros" if (p / "macros").is_dir() else p
        for l in sorted(mac.glob("*.lef")):
            try:
                gated = M.needs_gate(str(l))
            except Exception:  # noqa: BLE001
                gated = True
            g = M.core_gds_of(str(l))
            where = "-" if g is None else ("beside" if g.parent == l.parent else "pack")
            if gated and g is None:
                bad += 1
            print("%s\t%s\t%s\t%s\t%s" % (p.name, M.macro_name(str(l)), M.sha256_file(str(l))[:12], "GATED" if gated else "plain", where if g or not gated else "MISSING"))
    return 1 if bad else 0


def sync(a):
    d = pack_dir(a)
    for h in a.hosts.split(","):
        r = subprocess.call(["rsync", "-a", "--exclude", "work/", "-e", "ssh -o BatchMode=yes -o ControlPath=none", "%s/" % d,
                             "%s:%s/" % (h, d)])
        print("SYNC", h, r)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("make", "adopt"):
        c = sub.add_parser(n)
        c.add_argument("--view-lef", required=True)
        c.add_argument("--pack")
        if n == "make":
            c.add_argument("--db", required=True)
            c.add_argument("--lef", action="append", default=[])
            c.add_argument("--host")
            c.add_argument("--mem-gb", type=int, default=24)
            c.add_argument("--local", action="store_true")
        else:
            c.add_argument("--gds", required=True)
    o = sub.add_parser("odb")
    o.add_argument("--master", required=True)
    o.add_argument("--db", required=True)
    o.add_argument("--pack")
    s = sub.add_parser("status")
    s.add_argument("paths", nargs="+")
    y = sub.add_parser("sync")
    y.add_argument("--hosts", required=True)
    y.add_argument("--pack")
    a = ap.parse_args(argv)
    return {"make": make, "adopt": adopt, "odb": odb, "status": status, "sync": sync}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
