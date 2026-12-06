"""Render the existing type-wide clock budget with the pinned SDC generator."""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

root = Path.cwd()
kind = "svc_hi_dsdv_svc_rs__t4"
raw_kit = root / "inputs" / kind
plan_path = root / "inputs/candidate-plan.json"
record = json.loads((root / "gen-evidence.json").read_text())
plan = json.loads(plan_path.read_bytes())
knobs = json.loads((root / "generation-inputs.json").read_text())["gen_env"]
os.environ.update(knobs)
sys.path.insert(0, "/srv/opentallas-scratch2/claude/rt/193e964c8e2d/tools/die_plan")
import gen_phys as g
import schema

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

assert sha(plan_path) == record["plan_sha256"]
assert sha(raw_kit / "constraint.sdc") == record["sdc_sha256"]
pins = json.loads((raw_kit / "pins.json").read_text())
# Rendering timing does not need to re-solve the tap geometry. Reuse the exact
# frozen physical ports from the generated SDC. The equality check below proves
# that the pinned renderer has reconstructed the baseline before the change.
clock_names = re.search(
    r"^create_clock -name clk -period 833\.0000 \[get_ports \{([^}]*)\}\]$",
    (raw_kit / "constraint.sdc").read_text(), re.M).group(1).split()
assert len(clock_names) == 162
assert all(re.fullmatch(r"clk(?:_t[0-9]+)?", p) for p in clock_names)
physical_clock_pins = g.clock_pins
g.clock_pins = lambda _plan, name: [(port, 0, 0) for port in clock_names] if name == kind else physical_clock_pins(_plan, name)

original = schema.Plan(plan, plan_path)
before = g.sdc(original, kind, pins)
assert before == (raw_kit / "constraint.sdc").read_text(), "Pinned SDC replay differs"
before_cts = g.tap_window_tcl(original, kind)
native_cts = (raw_kit / "pre_cts.tcl").read_text()
assert native_cts.count(before_cts) == 1
old_width = g.tap_window_max_ps(original, kind)
assert old_width == 114
assert kind not in plan["clock"]["tap_offset"]["per_port_ps"]
type_width = plan["clock"]["tap_window"]["per_type_ps"][kind]
removed = plan["clock"]["tap_window"]["per_port_ps"].pop(kind)
flat = schema.Plan(plan, plan_path)
assert g.tap_window_ps(flat, kind) == type_width == 141
assert len(removed) == 162
out = root / "unkeyed"
out.mkdir(exist_ok=False)
sd = g.sdc(flat, kind, pins)
assert len(re.findall(r"^set_clock_latency -source -early -clock clk ", sd, re.M)) == 1
assert "create_clock -name clk -period 833.0000" in sd
(out / "constraint.sdc").write_text(sd)
(out / "pre_cts.tcl").write_text(native_cts.replace(before_cts, g.tap_window_tcl(flat, kind)))
cfg = (raw_kit / "config.mk").read_text()
cfg, edits = re.subn(r"(?m)^export OT_TAP_WINDOW = 114\.0000$", "export OT_TAP_WINDOW = 141.0000", cfg)
assert edits == 1
(out / "config.mk").write_text(cfg)
lctx = json.loads((raw_kit / "sdc_lint.json").read_text())
lctx.pop("tap_window_port_ps")
lctx.pop("tap_window_in_ps")
lctx["tap_window_ps"] = type_width
(out / "sdc_lint.json").write_text(json.dumps(lctx, indent=1) + "\n")
(out / "receipt.json").write_text(json.dumps({
    "method": "Pinned native generator replay, then type-wide window without inherited per-port rows",
    "width_ps": type_width,
    "removed_keyed_rows": len(removed),
    "original_plan_sha256": record["plan_sha256"],
    "original_sdc_sha256": record["sdc_sha256"],
    "files": {p.name: sha(p) for p in out.iterdir()},
}, indent=2) + "\n")
print(f"Replayed native SDC, then used unkeyed {type_width} ps window over {len(removed)} tap ports.")
