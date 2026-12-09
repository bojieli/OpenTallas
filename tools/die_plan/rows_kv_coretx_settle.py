#!/usr/bin/env python3
"""rows_kv_coretx_settle.py PLAN_IN PLAN_OUT REPORT --repo-root DIR [--views DIR] [--pins FILE]   (KV-AREA-SYSIO 12-08)

Adopts the re-hardened qkd_hr_core_tx (option b: die settle flag) in the die plan: the hard core host__qkd_hr_core_tx of
kv3_hub_Wi takes the pins file with the one new input u_ctrl__settled[0] and the new LEF / LIB views of the routed core.
Needs, in the parent, the bind side of the same change: wrappers_sa + parent_stations_spec_c6_sa.json (kvhw_settle on
die_rst_n -> settled).  Refuses (exit 2) unless: the core slot exists once; the new pins file is the old one plus exactly
u_ctrl__settled[0] (name, M5, south face) with no other change; the new LEF holds that pin and no other new one; the outline
is unchanged.  Nothing else in the plan changes (no outline, origin, orientation, pin of any other core)."""
import argparse
import json
import re
import sys
from pathlib import Path

PLAN_DIR = "physical/die_plan/qwen_kvsys/plan_of_record"
NEW_PIN = "u_ctrl__settled[0]"
INST = "host__qkd_hr_core_tx"


def refuse(msg):
    print("CORETX-SETTLE REFUSED: " + msg, file=sys.stderr)
    raise SystemExit(2)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan_in", type=Path)
    ap.add_argument("plan_out", type=Path)
    ap.add_argument("report", type=Path)
    ap.add_argument("--repo-root", type=Path, required=True)
    ap.add_argument("--old-root", type=Path, help="tree holding the plan's CURRENT pins file (default: --repo-root)")
    ap.add_argument("--views", default="physical/die_plan/qwen_kvsys/kvd24_hr_views_1209/qkd_hr_core_tx")
    ap.add_argument("--pins", default=PLAN_DIR + "/pins/qkd_hr_core_tx_pins_sa.json")
    a = ap.parse_args(argv)
    raw = json.loads(a.plan_in.read_text())
    cores = [c for c in raw["partition_types"]["kv3_hub_Wi"]["hard_cores"] if c["inst"] == INST]
    if len(cores) != 1:
        refuse(f"{INST}: {len(cores)} slots in kv3_hub_Wi")
    core = cores[0]
    old_pins = json.loads(((a.old_root or a.repo_root) / PLAN_DIR / core["pins_file"]).read_text())["pins"]
    new_pins = json.loads((a.repo_root / a.pins).read_text())["pins"]
    old = {p["name"]: (p["layer"], p["x"], p["y"]) for p in old_pins}
    new = {p["name"]: (p["layer"], p["x"], p["y"]) for p in new_pins}
    if NEW_PIN in old:
        if core["pins_file"] != str(Path(a.pins).relative_to(PLAN_DIR)):
            refuse(f"{NEW_PIN} already in the plan pins file {core['pins_file']}")
        old = {k: v for k, v in old.items() if k != NEW_PIN}
    added = sorted(set(new) - set(old))
    if added != [NEW_PIN] or set(old) - set(new) or any(old[k] != new[k] for k in old):
        refuse(f"pins file is not old + exactly {NEW_PIN}: added {added[:4]} removed {sorted(set(old) - set(new))[:4]} "
               f"moved {[k for k in old if k in new and old[k] != new[k]][:4]}")
    layer, x, y = new[NEW_PIN]
    if layer != "M5" or y > 0.2:
        refuse(f"{NEW_PIN} must be an M5 south-face pin, got {layer} ({x}, {y})")
    lef = (a.repo_root / a.views / "qkd_hr_core_tx.lef").read_text()
    size = re.search(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", lef)
    if not size or [float(size.group(1)), float(size.group(2))] != core["outline_um"]:
        refuse(f"LEF size {size and size.groups()} differs from the plan outline {core['outline_um']}")
    lef_pins = set(re.findall(r"^\s*PIN\s+(\S+)", lef, re.M)) - {"VDD", "VSS"}
    if lef_pins != set(new):
        refuse(f"LEF pins differ from the pins file: only LEF {sorted(lef_pins - set(new))[:4]} only file {sorted(set(new) - lef_pins)[:4]}")
    before = dict(pins_file=core["pins_file"], lef=core["lef"], lib=core["lib"])
    core["pins_file"] = str(Path(a.pins).relative_to(PLAN_DIR))
    core["lef"] = f"{a.views}/qkd_hr_core_tx.lef"
    core["lib"] = f"{a.views}/qkd_hr_core_tx_tt.lib"
    core["note"] = (core.get("note", "") + " | KV-AREA-SYSIO 12-08: option b: + u_ctrl__settled[0] (die settle flag, "
                    "SETTLE_ACK=1, predecode packet _mu_sa); bind: wrappers_sa + parent_stations_spec_c6_sa.json").strip()
    a.plan_out.write_text(json.dumps(raw))
    a.report.write_text(json.dumps(dict(row="KV-CORETX-SETTLE", inst=INST, before=before, after=dict(
        pins_file=core["pins_file"], lef=core["lef"], lib=core["lib"]), pin=dict(name=NEW_PIN, layer=layer, x=x, y=y),
        pins=len(new)), indent=1) + "\n")
    print(f"KV_CORETX_SETTLE {INST}: pins {len(old)} -> {len(new)} (+{NEW_PIN} {layer} {x},{y}); views {a.views}")


if __name__ == "__main__":
    main()
