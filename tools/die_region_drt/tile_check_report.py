#!/usr/bin/env python3
"""tile_check_report: the TILECHECK result line of tools/die_region_drt/tile_check.sh.

Reads the router report (tile_dir/drt_drc.rpt), the standalone check_drc report (out_dir/after.rpt), the short scan (out_dir/short.json) and,
when the standalone check has markers, the drc_truth result (out_dir/drc_truth.json, written by drc_truth.py --out).

Line (the leading router= standalone= shorts= tokens and the PASS/FAIL verdict are exactly as before; the standalone count is NOT replaced):
  TILECHECK <tile> router=R standalone=S shorts=H truth=<A> (<out_dir>)
  <A> = "n/a" (standalone 0: drc_truth not needed), "not-run" (standalone > 0 and no drc_truth.json),
        "classA=<n> classB=<n> classC=<n> classD=<n> classE=<n> real=<n>" (drc_truth numbers, counts of the standalone markers per class).
A line reading "truth=classA=1 ... real=0" next to standalone=1 means the one standalone marker is a class A via-pad artifact, not a bare FAIL.
Exit 2 (TILECHECK_ERROR) when a report cannot be read or the short scan coverage is incomplete (unchanged behaviour).
"""
import json
import sys
from pathlib import Path


def truth_text(standalone, out_dir):
    """-> the truth= value for the line"""
    if not standalone:
        return "n/a"
    p = Path(out_dir) / "drc_truth.json"
    try:
        d = json.loads(p.read_text())
        return "classA=%d classB=%d classC=%d classD=%d classE=%d real=%d" % (
            d["class_a"], d["class_b"], d["class_c"], d["class_d"], d["class_e"], d["real_candidates"])
    except (OSError, ValueError, KeyError, TypeError):
        return "not-run"


def report(tile, tile_dir, out_dir, scan_rc):
    """-> (exit code, [lines])"""
    output = Path(out_dir)
    try:
        router = (Path(tile_dir) / "drt_drc.rpt").read_bytes().count(b"violation type")
        standalone = (output / "after.rpt").read_bytes().count(b"violation type")
        scan = json.loads((output / "short.json").read_text())
        shorts = scan["shorts"]
        if scan["truncated"] or scan["shapes"] <= 0 or shorts < 0:
            raise ValueError("short scan coverage incomplete")
        if int(scan_rc) and not shorts:
            raise ValueError(f"short scan exit {scan_rc}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return 2, [f"TILECHECK_ERROR {tile}: {exc} ({output})"]
    verdict = "FAIL" if router or standalone or shorts else "PASS"
    return 0, [f"TILECHECK {tile} router={router} standalone={standalone} shorts={shorts} truth={truth_text(standalone, output)} ({output})",
               f"TILECHECK_{verdict} {tile}"]


def main(argv):
    tile, tile_dir, out_dir, scan_rc = argv[1:5]
    rc, lines = report(tile, tile_dir, out_dir, scan_rc)
    print("\n".join(lines))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
