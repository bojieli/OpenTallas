"""Record extracted timing after validating its routed pin and parasitic bindings."""
import json
import math
import re
import sys
from pathlib import Path

from clock_sites import digest


def timing_receipt(arm, clock):
    route = json.loads((arm / "stage1/manifest.json").read_text())
    kit = arm / "kit"
    if digest(kit / "plan_pins.json") != clock["freeze_sha256"]:
        raise ValueError("Clock audit used a different pin freeze")
    log = (arm / "timing.otrun.log").read_text()
    outputs = re.findall(r"^EVIDENCE_OUTPUT=(.+)$", log, re.M)
    if len(outputs) != 1 or not re.search(r"^ot-run: RAN on .*exit [01]$", log, re.M):
        raise ValueError("Timing unit did not complete with a usable verdict")
    stage = Path(outputs[0])
    record = json.loads((stage / "signoff.json").read_text())
    base = Path(record["inputs"]["base"])
    if not base.resolve().is_relative_to(kit / "run/results"):
        raise ValueError("Timing results are outside the lane kit")
    if digest(base / "5_2_route.odb") != route["contents"]["5_2_route.odb"]["sha256"]:
        raise ValueError("The stage-1 export used a different route seed")
    odb = base / "6_final.odb"
    spef = base / "6_final.spef"
    constraint = kit / "constraint.sdc"
    for key, path in {"odb": odb, "spef": spef, "sdc": constraint}.items():
        if not Path(record["inputs"][key]).samefile(path):
            raise ValueError(f"The timing record uses a different {key}")
    if digest(base / "6_final.def") != clock["def_sha256"]:
        raise ValueError("Clock audit used a different final DEF")
    policy = record["policy"]
    if (policy["period_ps"], policy["uncertainty_setup_ps"], policy["uncertainty_hold_ps"]) != (833, 0, 25):
        raise ValueError("Clock period or uncertainty differs from owner policy")
    pinned = {row["name"] for row in json.loads((kit / "plan_pins.json").read_text())["pins"]}
    aliases = {name: canonical for canonical, name in clock["aliases"].items()}
    measured = {}
    for corner in ("tt", "ff"):
        data = record["corners"][corner]
        session = (stage / corner / "session.tcl").read_text()
        result = (stage / corner / "sta.log").read_text()
        if not (
            data["done"] and data["rc"] == 0 and data["parasitics"] == "spef"
            and "read_spef" in session and "6_final.spef" in session
            and "set_propagated_clock" in session and "\nSO_CKP " in result
        ):
            raise ValueError(f"{corner} lacks propagated SPEF-based timing")
        rows = {}
        for reported_name, row in data["port_pinflops"].items():
            name = aliases.get(reported_name, reported_name)
            n, minimum, maximum = row["n"], row["min"], row["max"]
            if name not in pinned or name in rows or n <= 0 or not all(map(math.isfinite, (minimum, maximum))):
                raise ValueError(f"{corner} has an unbound or invalid tap row: {reported_name}")
            rows[name] = {"samples": n, "min_ps": minimum, "max_ps": maximum}
        if not rows:
            raise ValueError(f"{corner} lacks measured tap rows")
        measured[corner] = rows
    setup = record["checks"]["setup_tt"]["wns_ps"]
    hold = record["internal_hold"]
    if not hold["complete"] or not all(map(math.isfinite, (setup, hold["wns_ps"]))):
        raise ValueError("Missing constrained TT setup or complete internal FF hold")
    return {
        "measurement": "EXTRACTED",
        "period_ps": 833,
        "tt_setup_ps": setup,
        "ff_internal_hold_ps": hold["wns_ps"],
        "ff_internal_hold_violators": hold["violators"],
        "timing_pass": setup >= -42 and hold["wns_ps"] >= 0 and hold["violators"] == 0,
        "timing_units": re.findall(r"\(unit (oth-ubuntu-[\d-]+)\)", log),
        "router_drc": route["router_drc"],
        "clock_sites": clock,
        "corner_taps": measured,
        "odb_sha256": digest(odb),
        "spef_sha256": digest(spef),
        "sdc_sha256": digest(constraint),
        "signoff": str(stage / "signoff.json"),
    }


if __name__ == "__main__":
    arm = Path(sys.argv[1]).resolve(strict=True)
    clock_log = (arm / "clock_def.otrun.log").read_text()
    clock, _ = json.JSONDecoder().raw_decode(clock_log[clock_log.index("\n{") + 1:])
    if clock["missing"] or clock["mismatches"] or clock["matched_clock_ports"] != clock["frozen_clock_ports"]:
        raise SystemExit("Routed clock pins disagree with keyed pin freeze")
    print(json.dumps(timing_receipt(arm, clock), indent=2))
