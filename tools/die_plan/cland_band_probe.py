#!/usr/bin/env python3
"""cland_band_probe.py: the MEASUREMENT of the landing ring bands on the kit's real floorplan, before placement (COORD 12-24, from CLOSURE-SVC-LO's bandprobe).
cland_band_gate.py (plan row, arithmetic) owns the limits; this imports them so the two can never disagree:

  FAIL  free < 0.95 x band area        (cland_band_gate.MIN_OF_BAND; a band without rows has free 0 and fails here)
  FAIL  free < 1.0 x need              (cland_band_gate.MIN_OF_NEED; need = the kit's own cland_band_need on this database)
  WARN  free < 1.3 x need              (cland_band_gate.WARN_OF_NEED)
free = row sites in the band minus macros WITH their halo and blockages (union per row).  Standard cells are movable and never count.
Reads ONLY 2_4_floorplan_pdn.odb (a 3_x database carries cells at seed positions: refused, exit 2).  Exit 0 = no FAIL, 1 = FAIL,
2 = unmeasured (no database, a 3_x database, no band found, empty or unreadable table: never read as a pass).

  cland_band_probe.py KITGEN_UNIT_DIR [--odb ODB] [--image IMG] [--docker docker] [--out OUT.tsv]   (runs the Tcl in the image; wrap in ot-run)
  cland_band_probe.py --tsv OUT.tsv                                                                  (judge an existing measurement)
"""
import argparse
import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cland_band_gate as GATE  # noqa: E402   the limits live in one place
OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
COLS = ("prefix", "tag", "x0", "y0", "x1", "y1", "band_um2", "row_sites_um2", "covered_by_macro_um2", "covered_by_other_um2", "free_um2", "cells", "need_um2")


def read_tsv(path):
    rows = list(csv.reader(Path(path).read_text().splitlines(), delimiter="\t"))
    if not rows or tuple(rows[0]) != COLS:
        raise ValueError(f"{path}: header is not the cland_band_probe columns")
    out = []
    for r in rows[1:]:
        if len(r) != len(COLS):
            raise ValueError(f"{path}: row with {len(r)} columns: {r[:2]}")
        d = dict(zip(COLS, r))
        for k in COLS[6:]:
            d[k] = float(d[k])
        out.append(d)
    return out


def judge(rows, min_of_band=None, min_of_need=None, warn_of_need=None):
    """-> [(verdict, line)] per band, verdict FAIL / WARN / ok"""
    mb = GATE.MIN_OF_BAND if min_of_band is None else min_of_band
    mn = GATE.MIN_OF_NEED if min_of_need is None else min_of_need
    wn = GATE.WARN_OF_NEED if warn_of_need is None else warn_of_need
    out = []
    for r in rows:
        need, free, band = r["need_um2"], r["free_um2"], r["band_um2"]
        what = (f"{r['prefix']} ({r['tag']}): {int(r['cells'])} cells, need {need:.1f} um2, free {free:.1f} um2 of band {band:.1f} "
                f"(rows {r['row_sites_um2']:.1f}, macro+halo {r['covered_by_macro_um2']:.1f})")
        why = []
        if r["row_sites_um2"] <= 0:
            why.append("the band has no rows")
        if free < band * mb:
            why.append(f"free/band {free / band if band else 0:.2f} < {mb:g}")
        if need > 0 and free < need * mn:
            why.append(f"free/need {free / need:.2f} < {mn:g}")
        if why:
            out.append(("FAIL", what + ": " + "; ".join(why) + ": the placer dies here (OT_CLAND no legal nonoverlapping row/site in reserved band)"))
        elif need > 0 and free < need * wn:
            out.append(("WARN", what + f": free/need {free / need:.2f} < {wn:g}"))
        else:
            out.append(("ok", what))
    return out


def summary(verdicts):
    f = sum(1 for v, _ in verdicts if v == "FAIL")
    w = sum(1 for v, _ in verdicts if v == "WARN")
    return ("BANDPROBE FAIL %d band(s)" % f) if f else ("BANDPROBE PASS (%d warn)" % w)


def find_odb(unit):
    """the floorplan database only: 3_x carries cells at seed positions"""
    hit = sorted(Path(unit).glob("run/results/asap7/*/base/2_4_floorplan_pdn.odb"))
    return hit[0] if hit else None


def measure(unit, odb, out, image="openroad/orfs:asap7lock", docker=("docker",)):
    unit = Path(unit).resolve()
    odb = Path(odb).resolve()
    if odb.name != "2_4_floorplan_pdn.odb":
        raise ValueError(f"{odb.name}: the probe reads 2_4_floorplan_pdn.odb only (a 3_x database holds cells at seed positions)")
    out = Path(out).resolve()
    lp = unit / "landing_placement.tcl"
    if not lp.is_file():
        raise ValueError(f"{unit}: no landing_placement.tcl")
    if unit not in odb.parents:
        raise ValueError(f"{odb} is not inside {unit}")
    out.unlink(missing_ok=True)
    cmd = list(docker) + ["run", "--rm", "-v", f"{unit}:/work:ro", "-v", f"{out.parent}:/probe", "-v", f"{HERE / 'cland_band_probe.tcl'}:/gate.tcl:ro",
                          "-e", f"PROBE_ODB=/work/{odb.relative_to(unit)}", "-e", "PROBE_TCL=/work/landing_placement.tcl", "-e", f"PROBE_OUT=/probe/{out.name}",
                          image, OR, "-no_init", "-exit", "/gate.tcl"]
    subprocess.check_call(cmd, stdout=subprocess.DEVNULL)
    if not out.is_file():
        raise ValueError("the measurement wrote no result")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("unit", nargs="?")
    ap.add_argument("--odb")
    ap.add_argument("--image", default="openroad/orfs:asap7lock")
    ap.add_argument("--docker", default="docker")
    ap.add_argument("--out")
    ap.add_argument("--tsv")
    a = ap.parse_args(argv)
    try:
        if a.tsv:
            tsv = a.tsv
        else:
            if not a.unit:
                ap.error("a KITGEN_UNIT_DIR or --tsv")
            odb = a.odb or find_odb(a.unit)
            if not odb:
                raise ValueError(f"{a.unit}: no 2_4_floorplan_pdn.odb (floorplan not done)")
            tsv = measure(a.unit, odb, a.out or (Path(a.unit) / "cland_band_probe.tsv"), a.image, tuple(a.docker.split()))
        rows = read_tsv(tsv)
        if not rows:
            raise ValueError("no ring band found: an empty table is not a pass")
        verdicts = judge(rows)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        print(f"BANDPROBE UNMEASURED {type(e).__name__}: {str(e)[:200]}")
        return 2
    for v, line in verdicts:
        if v != "ok" or "-v" in sys.argv:
            print(f"BANDPROBE {v} {line}")
    print(summary(verdicts))
    return 1 if any(v == "FAIL" for v, _ in verdicts) else 0


if __name__ == "__main__":
    sys.exit(main())
