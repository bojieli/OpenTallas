#!/usr/bin/env python3
"""PV C6: re-seat over-reach soft landing bands by their actual data-face ports."""
import argparse
import json
import math
from pathlib import Path
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("plan", type=Path)
p.add_argument("output", type=Path)
p.add_argument("report", type=Path)
p.add_argument("--tools", required=True)
p.add_argument("--type", default="kv3_pv_v12e")
p.add_argument("--sidecar", type=Path)
a = p.parse_args()
sys.path.insert(0, a.tools)
import cland_band_fit as fit
import schema

raw = json.loads(a.plan.read_text())
plan = schema.Plan(raw, a.plan)
sidecar = json.loads(a.sidecar.read_text()) if a.sidecar else None
typ = raw["partition_types"][a.type]
clock = typ["clock"]
contract = clock["landing_contract"]
sources = {s["name"]: s for s in contract["collector_local_sources"]}
width, height = typ["outline_um"]
candidates, moved, blocked = [], [], []
for name, band in contract["bands"].items():
    if band.get("hard_core") or band.get("rects_um") or not band.get("rect_um"):
        continue
    source = sources.get(name)
    xy = (source or {}).get("pin_xy_um") or fit.pin_xy(typ, contract, name)
    if xy is None:
        continue
    if fit.hop(band["rect_um"], xy) > fit.REACH:
        candidates.append((name, band, source, xy))
candidates.sort(key=lambda x: -fit.area(x[1]["rect_um"]))
for name, band, source, xy in candidates:
    old = band["rect_um"]
    previous_hop = fit.hop(old, xy)
    obs = fit.obstacles(typ, a.type, plan, sidecar, contract, name)
    new = fit.resite(old, fit.area(old), width, height, obs, xy)
    if new is None and band.get("area_reserve_um2"):
        spread = max(1.25, float(band.get("band_spread_target") or 0))
        area_target = fit.ROW * fit.SITE * math.ceil(spread * band["area_reserve_um2"] / (fit.ROW * fit.SITE))
        # Repack surplus width into rows near the input, preserving its storage area policy.
        for h in (old[3] - old[1], 34.56, 51.84, 69.12, 86.4, 103.68, 120.96):
            w = fit.SITE * math.ceil(area_target / h / fit.SITE)
            if w + h >= fit.REACH:
                continue
            seed = [old[0], old[1], old[0] + w, old[1] + h]
            new = fit.resite(seed, area_target, width, height, obs, xy)
            if new is not None:
                break
    if new is None:
        blocked.append({"bus": name, "pin_um": xy, "rect_um": old, "hop_um": previous_hop})
        continue
    band["resited_from_um"] = old
    band["rect_um"] = new
    band["max_pin_to_band_hop_um"] = round(fit.hop(new, xy), 3)
    band["resite"] = "C6: moved the soft ring alongside its own data input"
    clock["keepouts_um"] = [new if r == old else r for r in clock.get("keepouts_um", [])]
    if source is not None:
        source["band"] = dict(band)
    moved.append({"bus": name, "pin_um": xy, "old_um": old, "new_um": new,
                  "old_hop_um": round(previous_hop, 3), "hop_um": band["max_pin_to_band_hop_um"]})
a.output.write_text(json.dumps(raw, separators=(",", ":")) + "\n")
a.report.write_text(json.dumps({"type": a.type, "moved": moved, "blocked": blocked}, indent=1) + "\n")
print(f"{a.type}: over reach {len(candidates)}, reseated {len(moved)}, no legal rect {len(blocked)}")
if moved:
    print("worst hop on moved bands",
          round(max(row["old_hop_um"] for row in moved), 3), "->", max(row["hop_um"] for row in moved))
