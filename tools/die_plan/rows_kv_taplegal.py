#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_taplegal.py IN OUT REPORT [--types REGEX]   (KV-AREA-C1; cwd = launch tree; run AFTER rows_kv_rebin, BEFORE settle)
The rebinned register inventory re-solves the density base taps, which can leave an ADDED tap illegal (outline / halo / spacing).  Move
only those to the nearest legal site (kvc1_taps.legalize, the kit's own legality test); rebuilt types only; names / count unchanged."""
import argparse, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kvc1_taps  # noqa: E402

REBUILT = r"^kv3_(hg($|_)|pv|hub_(C|Wo|Eo|Wi|Ei)$|sys_c$|io_ft)"

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--types", default=REBUILT)
    a = ap.parse_args()
    raw = json.loads(Path(a.plan_in).read_text())
    tns = [t for t in raw["partition_types"] if re.match(a.types, t)]
    moved = kvc1_taps.legalize(raw, tns, Path(a.plan_in).resolve())
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(dict(moved=moved, violations=[], tap_types=sorted(moved), intended_drops=[]), indent=1) + "\n")
    print("KV_TAPLEGAL types", len(moved), "taps", sum(map(len, moved.values())), "max move um", max([m["move_um"] for v in moved.values() for m in v] or [0]))
