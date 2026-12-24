#!/usr/bin/env python3
"""cland_band_gate.py: refuse a kit BEFORE placement when a landing ring band has less free row area than the cells it must hold (12-24 COORD, from
CLOSURE-SVC-LO's bandprobe).

The placer finds this only at 3_3_place_gp ("OT_CLAND BAND FAIL ... reserve need N um2, band area M um2", t6 wide: 15 min lost, svc_lo t3 / t6 would lose hours).
Right after floorplan (3_2_place_iop.odb, else 2_4_floorplan_pdn.odb) this reads each ring:* band of the kit's landing_placement.tcl and measures, in about two minutes,
the FREE row area (rows minus macros, placed cells, blockages) against the kit's own demand (cland_band_need, same formula, computed by cland_band_gate.tcl).

  FAIL  free < need            (the placer will die: refused)
  WARN  free < 1.3 x need      (tight: grows may not close it)
  ok    otherwise
A band with no cells (need 0) is not judged.  Exit 0 = no FAIL, 1 = FAIL, 2 = could not measure (never read as pass).

  cland_band_gate.py KITGEN_UNIT_DIR [--odb ODB] [--image IMG] [--docker docker] [--out OUT.tsv]   (runs the Tcl in the image; wrap in ot-run)
  cland_band_gate.py --tsv OUT.tsv                                                                  (judge an existing measurement)
"""
import argparse
import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FAIL_BELOW = 1.0
WARN_BELOW = 1.3
OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
COLS = ("prefix", "tag", "x0", "y0", "x1", "y1", "band_um2", "row_sites_um2", "covered_by_macro_um2", "covered_by_other_um2", "free_um2", "cells", "need_um2")


def read_tsv(path):
    rows = list(csv.reader(Path(path).read_text().splitlines(), delimiter="\t"))
    if not rows or tuple(rows[0]) != COLS:
        raise ValueError(f"{path}: header is not the cland_band_gate columns")
    out = []
    for r in rows[1:]:
        if len(r) != len(COLS):
            raise ValueError(f"{path}: row with {len(r)} columns: {r[:2]}")
        d = dict(zip(COLS, r))
        for k in COLS[6:]:
            d[k] = float(d[k])
        out.append(d)
    return out


def judge(rows, fail_below=FAIL_BELOW, warn_below=WARN_BELOW):
    """-> [(verdict, line)] per band, verdict FAIL / WARN / ok / SKIP"""
    out = []
    for r in rows:
        need, free = r["need_um2"], r["free_um2"]
        what = (f"{r['prefix']} ({r['tag']}): {int(r['cells'])} cells, need {need:.1f} um2, free {free:.1f} um2 of band {r['band_um2']:.1f} "
                f"(rows {r['row_sites_um2']:.1f}, macro {r['covered_by_macro_um2']:.1f}, other {r['covered_by_other_um2']:.1f})")
        if need <= 0:
            out.append(("SKIP", what + ": no cells to place"))
        elif free < need * fail_below:
            out.append(("FAIL", what + f": free/need {free / need:.2f} < {fail_below:g}: the placer dies here (OT_CLAND no legal nonoverlapping row/site in reserved band)"))
        elif free < need * warn_below:
            out.append(("WARN", what + f": free/need {free / need:.2f} < {warn_below:g}"))
        else:
            out.append(("ok", what + f": free/need {free / need:.2f}"))
    return out


def summary(verdicts):
    f = sum(1 for v, _ in verdicts if v == "FAIL")
    w = sum(1 for v, _ in verdicts if v == "WARN")
    return ("BANDGATE FAIL %d band(s)" % f) if f else ("BANDGATE PASS (%d warn)" % w)


def find_odb(unit):
    for pat in ("run/results/asap7/*/base/3_2_place_iop.odb", "run/results/asap7/*/base/2_4_floorplan_pdn.odb"):
        hit = sorted(Path(unit).glob(pat))
        if hit:
            return hit[0]
    return None


def measure(unit, odb, out, image="openroad/orfs:asap7lock", docker=("docker",)):
    unit = Path(unit).resolve()
    odb = Path(odb).resolve()
    out = Path(out).resolve()
    lp = unit / "landing_placement.tcl"
    if not lp.is_file():
        raise ValueError(f"{unit}: no landing_placement.tcl")
    if unit not in odb.parents:
        raise ValueError(f"{odb} is not inside {unit}")
    out.unlink(missing_ok=True)
    cmd = list(docker) + ["run", "--rm", "-v", f"{unit}:/work:ro", "-v", f"{out.parent}:/probe", "-v", f"{HERE / 'cland_band_gate.tcl'}:/gate.tcl:ro",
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
                raise ValueError(f"{a.unit}: no 3_2_place_iop.odb / 2_4_floorplan_pdn.odb (floorplan not done)")
            tsv = measure(a.unit, odb, a.out or (Path(a.unit) / "cland_band_gate.tsv"), a.image, tuple(a.docker.split()))
        verdicts = judge(read_tsv(tsv))
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        print(f"BANDGATE UNMEASURED {type(e).__name__}: {str(e)[:200]}")
        return 2
    for v, line in verdicts:
        if v != "ok" or "-v" in sys.argv:
            print(f"BANDGATE {v} {line}")
    print(summary(verdicts))
    return 1 if any(v == "FAIL" for v, _ in verdicts) else 0


if __name__ == "__main__":
    sys.exit(main())
