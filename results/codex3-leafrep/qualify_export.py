"""Validate closure evidence before giving a routed handoff a signed label."""
import argparse
import json
import math
import re
from pathlib import Path

from clock_sites import digest


def record(path):
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", type=Path)
    args = parser.parse_args()
    lane = args.lane.resolve(strict=True)
    kit = lane / "kit"
    base = Path("asap7/dp_ot_s81sl_leaf__t74/base")
    routed = kit / "run/results" / base
    router_json = kit / "run/logs" / base / "5_2_route.json"
    router = record(router_json)
    paths = {}
    for stage in ("timing", "fresh", "short", "abstract", "merged"):
        log = (lane / f"{stage}.otrun.log").read_text()
        outputs = re.findall(r"^EVIDENCE_OUTPUT=(.+)$", log, re.M)
        allowed_exit = "[01]" if stage == "timing" else "0"
        if len(outputs) != 1 or not re.search(rf"^ot-run: RAN on .*exit {allowed_exit}$", log, re.M):
            raise SystemExit(f"{stage} did not complete successfully")
        paths[stage] = Path(outputs[0])
    clock_log = (lane / "clock_def.otrun.log").read_text()
    clock, _ = json.JSONDecoder().raw_decode(clock_log[clock_log.index("\n{") + 1:])
    timing = record(paths["timing"] / "signoff.json")
    short = record(paths["short"] / "short_scan.json")
    fresh = record(paths["fresh"] / "counts.json")
    merged = record(paths["merged"] / "owner_status.json")
    merged_verdict = record(paths["merged"] / "merged/verdict.json")
    tt = timing["checks"]["setup_tt"]
    ff = timing["internal_hold"]
    odb_sha = digest(routed / "6_final.odb")
    def_sha = digest(routed / "6_final.def")
    if not (
        timing["policy"]["period_ps"] == 833
        and timing["policy"]["uncertainty_setup_ps"] == 0
        and timing["policy"]["uncertainty_hold_ps"] == 25
        and tt["wns_ps"] >= -42
        and ff["complete"] and ff["wns_ps"] >= 0 and ff["violators"] == 0
        and router["detailedroute__route__drc_errors"] == 0
        and router["detailedroute__antenna__violating__nets"] == 0
        and short["shapes"] > 0 and short["shorts"] == 0 and short["net_pairs"] == 0
        and merged["merged_status"] == merged_verdict["verdict"] == "PASS"
        and merged_verdict["parent_def_sha256"] == def_sha
        and fresh["router_metrics_sha256"] == digest(router_json)
        and not merged["streamed_empty_inventory"]["unmodelled_nonmemory"]
        and clock["matched_clock_ports"] == clock["frozen_clock_ports"]
        and clock["def_sha256"] == def_sha
        and clock["freeze_sha256"] == digest(kit / "plan_pins.json")
        and odb_sha == fresh["odb_sha256"] == (paths["short"] / "sha256").read_text().split()[0]
    ):
        raise SystemExit("Route, extraction, or audited geometry falls outside the race criteria")
    if not Path(timing["inputs"]["odb"]).samefile(routed / "6_final.odb"):
        raise SystemExit("The timing report targets another database")
    plan_pins = record(kit / "plan_pins.json")
    frozen = {pin["name"] for pin in plan_pins["pins"]}
    tap_rows = {}
    for corner in ("tt", "ff"):
        row = timing["corners"][corner]
        session = (paths["timing"] / corner / "session.tcl").read_text()
        log = (paths["timing"] / corner / "sta.log").read_text()
        if not row["done"] or row["parasitics"] not in ("spef", "rcx") or "read_spef" not in session or "set_propagated_clock" not in session:
            raise SystemExit(f"{corner} has no propagated extracted timing")
        measured = row.get("port_pinflops") or {}
        ports = {
            port: {"count": item["n"], "min_ps": item["min"], "max_ps": item["max"]}
            for port, item in measured.items()
            if port in frozen and item["n"] > 0 and math.isfinite(item["min"]) and math.isfinite(item["max"])
        }
        if not ports or not any(line.startswith("SO_CKP ") for line in log.splitlines()):
            raise SystemExit(f"{corner} has no extracted tap rows keyed to frozen pin names")
        tap_rows[corner] = ports
    print(json.dumps(dict(period_ps=833, tt_setup_ps=tt["wns_ps"], ff_internal_hold_ps=ff["wns_ps"],
        router_drc=0, fresh_drc=fresh["fresh_total"], all_layer_short_pairs=0,
        merged_drc=merged["merged_status"], odb_sha256=odb_sha, tap_sites=clock,
        measured_tap_rows=tap_rows,
        evidence={key: str(value) for key, value in paths.items()}, equivalence="PENDING"), indent=2))


if __name__ == "__main__":
    main()
