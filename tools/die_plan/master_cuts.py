#!/usr/bin/env python3
"""Bring the via cut blockages of the proven core views into a kit that is past floorplan (COORD 12-25).

  master_cuts.py prep KIT [--views DIR]   KIT/core_master_cuts.txt from the proven views of the kit's cores (table lef_overrides/core_cuts.tsv + store;
                                          --views: a hand-out folder with manifest.tsv, columns folder name base_sha256 new_sha256 db_sha256)
  master_cuts.py hook KIT                 prep must have run: the kit does the step itself right before global route (core_master_cuts_pre.tcl, then the
                                          kit's own hook).  Only for a kit whose global route has not started
The layout step itself is master_cuts.tcl; master_cuts.sh runs it on a database.  Exit 0 done, 1 a listed core has a view that was never compared, 2 usage or missing input.
"""
import argparse
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_view_db as C  # noqa: E402

DATA, HOOK, MARK = "core_master_cuts.txt", "core_master_cuts_pre.tcl", "# core_master_cuts (TOOLFIX 12-25)"


def hand_out(d):
    """{(name, sha): (path, sha of the proven view)} of a hand-out folder, for the present and for the proven sha; two views of one base are left out"""
    out, twice = {}, set()
    for ln in (Path(d) / "manifest.tsv").read_text().splitlines()[1:]:
        t = ln.split("\t")
        if len(t) < 5:
            continue
        row = (Path(d) / t[0] / t[1], t[3])
        if out.get((t[1], t[2]), row) != row:
            twice.add((t[1], t[2]))
        out[(t[1], t[2])] = row
        out[(t[1], t[3])] = row
    return {k: v for k, v in out.items() if k not in twice}


def committed():
    import lef_override
    st = Path(lef_override.store_dir())
    return {k: (st / r["sha256"] / r["name"], r["sha256"]) for k, r in C.strict(C.table()).items()}


def lines(view):
    """master_cuts.tcl data of one parsed view (nm)"""
    yield "M %s %d %d" % ((view["macro"],) + tuple(view["size"]))
    for lay, rs in sorted(view["obs"].items()):
        for r in sorted(set(rs)):
            yield "O %s %d %d %d %d" % ((lay,) + tuple(r))
    for p, o in sorted(view["pins"].items()):
        for lay, r in sorted(set(o["shapes"])):
            yield "P %s %s %d %d %d %d" % ((p, lay) + tuple(r))


def prep(kit, views=None, log=print):
    kit = Path(kit)
    known = hand_out(views) if views else committed()
    names, out, unknown = {n for n, _s in known}, [], []
    for lef in sorted((kit / "macros").glob("*.lef")):
        sha = C._sha(lef.read_bytes())
        row = known.get((lef.name, sha))
        if row is None:
            (unknown if lef.name in names else []).append(lef.name)
            log(f"{'UNKNOWN VIEW' if lef.name in names else 'not listed  '} {lef.name} {sha[:12]}")
            continue
        path, want = row
        b = path.read_bytes()
        if C._sha(b) != want:
            raise ValueError(f"{path} does not have the listed sha256 {want}")
        out.append((lef.name, want, list(lines(C.parse_lef(b.decode(), path)))))
        log(f"proven view  {lef.name} {sha[:12]} -> {want[:12]}")
    if not out:
        raise ValueError(f"{kit}: no core with a proven view")
    tmp = kit / (DATA + ".tmp")
    tmp.write_text("".join(ln + "\n" for _n, _s, ls in out for ln in ls))
    os.replace(tmp, kit / DATA)
    return 1 if unknown else 0


def hook(kit, log=print):
    kit = Path(kit)
    if not (kit / DATA).is_file():
        raise ValueError(f"{kit}/{DATA} is missing: run prep first")
    cfg = kit / "config.mk"
    text = cfg.read_text()
    if MARK in text:
        log("hook is already there")
        return 0
    old = re.findall(r"(?m)^\s*(?:override\s+)?(?:export\s+)?PRE_GLOBAL_ROUTE_TCL\s*[:?]?=\s*(\S+)", text)
    st = cfg.stat()
    shutil.copyfile(Path(__file__).with_name("master_cuts.tcl"), kit / "master_cuts.tcl")
    (kit / HOOK).write_text(f"set ::env(OT_MC_DATA) /work/{DATA}\nsource /work/master_cuts.tcl\n" + (f"source {old[-1]}\n" if old else ""))
    cfg.write_text(text.rstrip("\n") + f"\n{MARK}\noverride export PRE_GLOBAL_ROUTE_TCL = /work/{HOOK}\n")
    os.utime(cfg, ns=(st.st_atime_ns, st.st_mtime_ns))         # a newer config.mk must not make the flow repeat finished stages
    log(f"hook installed before {old[-1] if old else 'global route'}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("cmd", choices=("prep", "hook"))
    ap.add_argument("kit")
    ap.add_argument("--views")
    a = ap.parse_args(argv)
    try:
        return prep(a.kit, a.views) if a.cmd == "prep" else hook(a.kit)
    except (OSError, ValueError) as e:
        print(f"MASTER_CUTS ERROR {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
