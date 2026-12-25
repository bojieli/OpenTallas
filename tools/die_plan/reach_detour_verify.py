#!/usr/bin/env python3
"""replay the calls recorded with OT_REACH_DETOUR_RECORD=<dir> through reach_detour_legacy and compare with the recorded
(new) route: reach_detour_verify.py DIR [--n N] [--workers W] [--seed S]; the sample takes every call with margin > 600 and
every failed call (route null) first, then random calls up to N; exit 1 on any difference"""
import argparse
import json
import os
import pickle
import random
import sys
import time
from multiprocessing import get_context
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT  # noqa: E402

SITES = {}


class _Unpickler(pickle.Unpickler):
    def find_class(self, module, name):         # a kit runs die_trial.py as __main__: its classes are pickled as __main__.X
        if module == "__main__" and hasattr(DT, name):
            return getattr(DT, name)
        return super().find_class(module, name)


def one(row):
    t = time.time()
    if row.get("kind") == "legal":
        old = DT.legal_detour_astar_legacy(SITES[row["site"]], tuple(row["a"]), tuple(row["b"]), step=row["step"],
                                           margin=row["margin"], turn_um=row["turn_um"])
    else:
        old = DT.reach_detour_legacy(SITES[row["site"]], tuple(row["a"]), tuple(row["b"]), row["reach"], row["step"],
                                     row["margin"], row["turn_um"], row["max_expand"])
    new = row["route"]
    new = None if new is None else [tuple(q) for q in new]
    return old == new, old is None, round(time.time() - t, 2), row["sec"], row["margin"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rows = [json.loads(l) for l in open(os.path.join(a.dir, "calls.jsonl"))]
    rows = [r for r in rows if r.get("site") is not None]       # bay sites are not recorded
    for k in sorted({r["site"] for r in rows}):
        with open(os.path.join(a.dir, f"site{k}.pkl"), "rb") as fh:
            SITES[k] = _Unpickler(fh).load()
    pri = [r for r in rows if r["margin"] > 600.0 or r["route"] is None]
    rest = [r for r in rows if r["margin"] <= 600.0 and r["route"] is not None]
    random.Random(a.seed).shuffle(rest)
    sample = (pri + rest)[:max(a.n, len(pri))] if len(pri) < 4 * a.n else pri[:a.n]
    print(f"{len(rows)} recorded calls; {len(pri)} failed or margin>600; replaying {len(sample)} with the legacy function")
    with get_context("fork").Pool(a.workers) as pool:
        res = pool.map(one, sample, chunksize=1)
    bad = [r for r in res if not r[0]]
    print(f"identical {len(res) - len(bad)}/{len(res)}; legacy-None {sum(r[1] for r in res)}; margin>600 "
          f"{sum(r[4] > 600 for r in res)}; legacy {sum(r[2] for r in res):.0f} s vs new {sum(r[3] for r in res):.1f} s")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
