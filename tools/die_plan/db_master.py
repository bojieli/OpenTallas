#!/usr/bin/env python3
"""db_master.py: does a kit's DATABASE hold the macro masters that its macros/*.lef show?

Synthesis writes every macro master into 1_synth.odb and each later stage copies it on.  A LEF that changes afterwards (view swap, capset) never reaches
them, and a check that reads files passes (c1x t10, 12-26: 198 of 292 supply pins of capc5r unconnected at PDN).

  db_master.py check KIT [ODB ...]     compare; ODB = stage names (1_synth 2_4_floorplan_pdn ...), default 1_synth and the last stage database
  db_master.py fix KIT ODB             swap every differing master of one database to the kit's LEF (instances keep place, orientation, nets)
Exit: 0 same (or fixed), 1 differ, 2 could not check.  Needs docker (the kit's ORFS image).  fix keeps the old file as <ODB>.odb.oldmaster and the file times."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"


def parse_lef(path):
    """-> (master, (w, h), {(kind, pin, layer, x1, y1, x2, y2)}) in microns; ValueError for a shape this reader cannot compare"""
    master = size = pin = layer = None
    inobs, shapes = False, set()
    for line in open(path, errors="replace"):
        t = [x for x in line.split() if x != ";"]
        if not t:
            continue
        if t[0] == "MACRO":
            master = t[1]
        elif t[0] == "SIZE":
            size = (float(t[1]), float(t[3]))
        elif t[0] in ("ORIGIN", "FOREIGN") and any(float(x) for x in t[-2:]):
            raise ValueError(f"{t[0]} is not 0 0")
        elif t[0] == "PIN":
            pin = t[1]
        elif t[0] == "END" and pin and len(t) > 1 and t[1] == pin:
            pin = None
        elif t[0] == "OBS":
            inobs = True
        elif t[0] == "END" and inobs and len(t) == 1:
            inobs = False
        elif t[0] == "LAYER":
            if len(t) != 2:
                raise ValueError("LAYER with options")
            layer = t[1]
        elif t[0] in ("POLYGON", "VIA", "PATH"):
            raise ValueError(f"{t[0]} shape")
        elif t[0] == "RECT" and (inobs or pin):
            if len(t) != 5:
                raise ValueError("RECT with options")
            shapes.add(("O" if inobs else "P", "-" if inobs else pin, layer) + tuple(float(x) for x in t[1:5]))
    if not master or not size:
        raise ValueError("no MACRO or SIZE")
    return master, size, shapes


def parse_dump(text):
    """-> {master: dict(u, size, n, shapes)} of db_master.tcl; ValueError without the END line"""
    lines = text.split("\n")
    if "END" not in lines:
        raise ValueError("the dump has no END line")
    out, cur = {}, None
    for line in lines[:lines.index("END")]:
        t = line.split()
        if t[0] == "M":
            cur = out[t[1]] = dict(u=int(t[2]), size=(int(t[3]), int(t[4])), n=int(t[5]), shapes=set())
        else:
            cur["shapes"].add((t[0], t[1], t[2]) + tuple(int(x) for x in t[3:7]))
    return out


def differs(lef, db):
    """number of shapes that are in only one of the two (+1 for another size)"""
    u = db["u"]
    _m, size, shapes = lef
    want = {s[:3] + tuple(round(v * u) for v in s[3:]) for s in shapes}
    return len(want ^ db["shapes"]) + (tuple(round(v * u) for v in size) != db["size"])


def kit_lefs(kit):
    """{master: (LEF path, parsed or None, why not)}"""
    out = {}
    for f in sorted((Path(kit) / "macros").glob("*.lef")):
        try:
            p = parse_lef(f)
            out[p[0]] = (f, p, "")
        except (ValueError, IndexError) as e:
            out[f.stem] = (f, None, str(e))
    return out


def base_dir(kit):
    got = sorted(Path(kit).glob("run/results/asap7/*/base"))
    return got[0] if got else None


def default_odbs(base):
    names = sorted(f.name[:-4] for f in base.glob("[1-6]_*.odb")) if base else []
    return sorted({n for n in names if n == "1_synth"} | set(names[-1:]))


def image(kit):
    for f in (Path(kit) / "orfs_image", Path(kit).parent / "orfs_image"):
        if f.is_file():
            return f.read_text().split()[0]
    raise ValueError("no orfs_image file beside the kit")


def openroad(img, mounts, env, script, log):
    cmd = ["docker", "run", "--rm", "--network", "none", "--user", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp"]
    for k, v in env.items():
        cmd += ["-e", f"{k}={v}"]
    for host, inside in mounts:
        cmd += ["-v", f"{host}:{inside}"]
    with open(log, "w") as w:
        return subprocess.run(cmd + [img, OPENROAD, "-exit", script], stdout=w, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode


def dump(kit, odb, names, work, run=openroad):
    base = base_dir(kit)
    shutil.copy(HERE / "db_master.tcl", work / "db_master.tcl")
    (work / "names.txt").write_text("".join(n + "\n" for n in names))
    rc = run(image(kit), [(base, "/b:ro"), (work, "/o")], dict(DBM_IN=f"/b/{odb}.odb", DBM_LIST="/o/names.txt", DBM_OUT="/o/dump.txt"),
             "/o/db_master.tcl", work / "dump.log")
    if rc or not (work / "dump.txt").is_file():
        raise ValueError(f"openroad could not read {odb}.odb (rc {rc}): " + (work / "dump.log").read_text()[-300:])
    return parse_dump((work / "dump.txt").read_text())


def check(kit, odbs=None, run=openroad, log=print):
    """-> (rc, {odb: [masters that differ]})"""
    kit = Path(kit).resolve()
    base, lefs = base_dir(kit), kit_lefs(kit)
    odbs = odbs or default_odbs(base)
    bad, dark = {}, 0
    if not odbs:
        log("OT_DB_MASTER no database yet")
        return 0, bad
    for odb in odbs:
        with tempfile.TemporaryDirectory(prefix="dbm-", dir=kit) as d:
            try:
                got = dump(kit, odb, list(lefs), Path(d), run)
            except (OSError, ValueError) as e:
                log(f"OT_DB_MASTER NOT CHECKED {odb}: {e}")
                dark += 1
                continue
        for master, (f, lef, why) in lefs.items():
            if master not in got:
                continue
            if lef is None:
                log(f"OT_DB_MASTER NOT CHECKED {odb} {master}: {why}")
                continue
            n = differs(lef, got[master])
            if n:
                bad.setdefault(odb, []).append(master)
                log(f"OT_DB_MASTER STALE {odb} {master}: {n} shape(s) differ from macros/{f.name}, {got[master]['n']} instance(s).  Fix: db_master.py fix {kit} {odb}, then rerun the stages after {odb}")
        log(f"OT_DB_MASTER {odb}: {len(got)} macro master(s), {len(bad.get(odb, []))} stale")
    return (1 if bad else 2 if dark else 0), bad


def _write(path, master, size, shapes):
    path.write_text(f"M {master}\nS {size[0]:.6f} {size[1]:.6f}\n" + "".join(
        f"{k} {p} {ly} " + " ".join(f"{v:.6f}" for v in box) + "\n" for k, p, ly, *box in sorted(shapes)))


def prepare(work, lefs, got, masters):
    """the files of db_master_swap.tcl: <n>.old = the database master (its control), <n>.new/.tmp.lef/.fin.lef = the kit LEF"""
    listed = []
    for master in masters:
        f, lef, _why = lefs[master]
        n, db = f.name, got[master]
        u = db["u"]
        _write(work / f"{n}.old", master, [v / u for v in db["size"]], {s[:3] + tuple(v / u for v in s[3:]) for s in db["shapes"]})
        _write(work / f"{n}.new", *lef)
        text = f.read_text()
        renamed, k = re.subn(r"(?m)^(\s*MACRO\s+|\s*END\s+)" + re.escape(master) + r"(?=\s*$)", r"\g<1>" + master + "__vswtmp", text)
        if k != 2:
            raise ValueError(f"{n}: MACRO/END {master} found {k} times")
        (work / f"{n}.fin.lef").write_text(text)
        (work / f"{n}.tmp.lef").write_text(renamed)
        listed.append(f"{master} {n}\n")
    (work / "list.txt").write_text("".join(listed))


def fix(kit, odb, run=openroad, log=print):
    kit = Path(kit).resolve()
    base, lefs = base_dir(kit), kit_lefs(kit)
    if not base or not (base / f"{odb}.odb").is_file():
        log(f"OT_DB_MASTER NO {odb}.odb")
        return 2
    work = Path(tempfile.mkdtemp(prefix="dbmfix-", dir=kit))
    got = dump(kit, odb, list(lefs), work, run)
    masters = [m for m, (_f, lef, _w) in lefs.items() if m in got and lef is not None and differs(lef, got[m])]
    if not masters:
        log(f"OT_DB_MASTER {odb}: nothing to fix")
        return 0
    prepare(work, lefs, got, masters)
    shutil.copy(HERE / "db_master_swap.tcl", work / "swap.tcl")
    rc = run(image(kit), [(base, "/b:ro"), (work, "/o")], dict(IN=f"/b/{odb}.odb", OUT="/o/new.odb"), "/o/swap.tcl", work / "swap.log")
    text = (work / "swap.log").read_text()
    log("\n".join(l[:220] for l in text.split("\n") if l.startswith("VSW")))
    if rc or "VSW RESULT OK" not in text or not (work / "new.odb").is_file():
        log(f"OT_DB_MASTER SWAP FAILED, database untouched; see {work}/swap.log")
        return 2
    old, st = base / f"{odb}.odb", os.stat(base / f"{odb}.odb")
    keep = base / f"{odb}.odb.oldmaster"
    if not keep.exists():
        os.link(old, keep)
    os.utime(work / "new.odb", (st.st_atime, st.st_mtime))
    os.replace(work / "new.odb", old)
    (kit / f"DB_MASTER_SWAP_{odb}.json").write_text(json.dumps(dict(odb=odb, masters=masters, log=str(work / "swap.log")), indent=1) + "\n")
    log(f"OT_DB_MASTER FIXED {odb}: {' '.join(masters)}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "check":
        sys.exit(check(a[1], a[2:] or None)[0])
    if len(a) == 3 and a[0] == "fix":
        sys.exit(fix(a[1], a[2]))
    print(__doc__, file=sys.stderr)
    sys.exit(2)
