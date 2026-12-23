#!/usr/bin/env python3
"""dump_marks.py ODB OUT.json WORKDIR [--threads N] [--mem GB]: run the drc_truth check on one database and write the marker list it classified (the `marks` of
drc_truth.classify) to OUT.json, then print the usual DRC_TRUTH line.  ONE shared copy (COORD 12-22: four lanes lost a run to private copies whose spy(marks, need)
did not accept the load_box keyword drc_truth.run passes).  The wrapper takes (marks, need=..., **kw) and hands EVERY keyword on, so a keyword added to classify()
later cannot break it again.  drc_truth is imported from this file's own directory (the pinned rt version that holds it), never from a hard-coded rt path."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


def install(T, out):
    """wrap T.classify so that the marks it receives are written to `out`; -> the original classify (restore with T.classify = it)"""
    orig = T.classify

    def spy(marks, *args, **kw):
        with open(out, "w") as f:
            json.dump(marks, f)
        return orig(marks, *args, **kw)
    T.classify = spy
    return orig


def main(argv=None):
    import argparse
    import drc_truth as T
    ap = argparse.ArgumentParser()
    ap.add_argument("odb")
    ap.add_argument("out")
    ap.add_argument("work")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--mem", type=int, default=48)
    a = ap.parse_args(argv)
    install(T, a.out)
    r = T.run(a.odb, threads=a.threads, mem=a.mem, work=a.work)
    print("DRC_TRUTH", r["report_markers"], r["class_a"], r["real_candidates"], r["odb_sha256"][:12])
    return 0


if __name__ == "__main__":
    sys.exit(main())
