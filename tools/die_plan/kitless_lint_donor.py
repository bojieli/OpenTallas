#!/usr/bin/env python3
"""Regenerate a missing sdc_lint.json donor for an archived partition before kitless.py.

Use the exact plan tree (including the referenced sink bins and die hold demand).
The archived output minimum alone cannot distinguish the seam contract from its tap
window. Regenerate both from the plan and require an exact reproduction of the
golden SDC and pins before offering a donor. No database, route count or verdict
is exported. Point kitless.py --donor at the printed directory for this seed.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys
import kitless
import schema
import sdc_lint


def require(ok, label):
    if not ok:
        raise ValueError("missing or mismatched " + label)


def checked(path, sha):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == sha, path.name)
    return data


def validate(rec, ctx, module):
    require(rec["verdict"] == "SIGNED" and rec["sdc_lint"]["verdict"] == "PASS", "signed context")
    p = rec["policy"]
    for key, source in (("period_ps", "period_ps"), ("unc_hold_ps", "uncertainty_hold_ps"),
                        ("unc_setup_ps", "uncertainty_setup_ps")):
        require(ctx[key] == p[source], key)
    for key, source in (("insertion_ps", "tt"), ("insertion_ff_ps", "ff"), ("insertion_tol_ps", "tol")):
        require(ctx[key] == p["insertion_bound"][source], key)
    for corner in ("tt", "ff"):
        c = rec["corners"][corner]
        require(c["design"] == module, corner + " module")
        # Signoff records the applied output delay, including the tap-window shift.
        want = (ctx["hold_in_min_ps"], ctx["hold_out_min_ps"] + ctx["tap_window_ps"])
        require(re.fullmatch(r"applied vclk in_min -?[0-9.]+ out_min -?[0-9.]+", c["overlay"]), corner + " overlay")
        got = kitless.record_hold_overlay({"corners": {corner: c}})
        require(got == want, corner + " overlay")


def generate(archive, unit, sha, manifest_sha256, plan, plan_sha256, out):
    m = json.loads(checked(archive / "MANIFEST.json", manifest_sha256))
    require(m["schema"] == "opentallas.auto_export.manifest.v1", "manifest schema")
    require(re.fullmatch(r"[a-f0-9]{64}", sha) and m["odb_sha256"] == m["files"]["6_final.odb"] == sha, "ODB")
    name = unit + "__ax_" + sha[:10]
    require(re.fullmatch(r"[\w.-]+", unit) and m["element"] == unit and m["unit"] == name, "unit")
    require(m["record"] == m["files"]["signoff.json"], "record")
    rec = json.loads(checked(archive / "signoff.json", m["record"]))
    require(rec["inputs"].get("odb_sha256", sha) == sha, "record ODB")
    golden = checked(archive / "constraint.sdc", m["files"]["constraint.sdc"])
    edge = checked(archive / "display/pins.json", m["display"]["pins.json"])
    planned = json.loads(checked(archive / "display/plan_pins.json", m["display"]["plan_pins.json"]))
    raw = json.loads(checked(plan, plan_sha256))
    row = raw["partition_types"][unit]
    # Keep kitless plan paths within the supplied tree. Never fall back to the tool checkout.
    folder = plan.resolve().parent
    sources = [(t.get("clock") or {}, "sink_bins_file") for t in raw["partition_types"].values()]
    sources.append((raw["clock"].get("hold_demand") or {}, "file"))
    for source, key in sources:
        if source.get(key):
            rel = Path(source[key])
            require(not rel.is_absolute() and ".." not in rel.parts, key + " path")
            path = (folder / rel).resolve()
            require(path.is_relative_to(folder), key)
            source[key] = str(path)
    p = schema.Plan(raw, path=plan)
    require(planned["schema"] == "opentallas.die_plan.partition_plan_pins.v1", "plan pin schema")
    require(p.name == m["die"] == planned["die"] and planned["type"] == unit, "die or type")
    pins = gen_phys.type_pins(p, unit)
    expected = [dict(bus=b, bit=i, layer=layer, x=x, y=y, face=f) for b, i, layer, x, y, f in pins]
    require(expected and (json.dumps(expected) + "\n").encode() == edge, "edge pins")
    require(json.dumps(gen_phys.plan_pin_records(p, unit, pins)) == json.dumps(planned["pins"]), "plan pins")
    require(gen_phys.sdc(p, unit, pins).encode() == golden, "golden SDC")
    ctx = sdc_lint.kit_context(p, unit)
    validate(rec, ctx, row["module"])
    errors = sdc_lint.lint(golden.decode(), **ctx)
    require(not errors, "SDC lint " + str(errors[:3]))
    body = (json.dumps(ctx, indent=1, allow_nan=False) + "\n").encode()
    receipt = dict(unit=unit, odb_sha256=sha, manifest_sha256=manifest_sha256, plan_sha256=plan_sha256,
                   record=m["record"], constraint_sha256=m["files"]["constraint.sdc"],
                   lint_sha256=hashlib.sha256(body).hexdigest())
    donor = out / name
    donor.mkdir(parents=True, exist_ok=False)
    (donor / "constraint.sdc").write_bytes(golden)
    (donor / "lint_source.json").write_text(json.dumps(receipt, indent=1) + "\n")
    (donor / "sdc_lint.json").write_bytes(body)
    return donor


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("archive", "plan", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    for key in ("unit", "sha", "manifest-sha256", "plan-sha256"):
        parser.add_argument("--" + key, required=True)
    args = parser.parse_args()
    try:
        print(generate(**vars(args)))
    except (OSError, KeyError, ValueError, TypeError, kitless.KitlessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
