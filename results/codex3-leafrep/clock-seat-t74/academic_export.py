"""Package an exact t74 checkpoint under the owner's academic closure criteria."""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

from clock_sites import digest


def read(path):
    return json.loads(path.read_text())


def output(arm, role, exit_codes):
    path = arm / f"{role}.otrun.log"
    log = path.read_text()
    destinations = re.findall(r"^EVIDENCE_OUTPUT=(.+)$", log, re.M)
    ended = re.findall(r"^ot-run: RAN on .*exit (\d+)$", log, re.M)
    if len(destinations) != 1 or len(ended) != 1 or int(ended[0]) not in exit_codes:
        raise ValueError(f"{role} has no complete usable report")
    dest = Path(destinations[0]).resolve(strict=True)
    if not dest.is_relative_to(arm):
        raise ValueError(f"{role} report is outside the arm")
    return dest


def main():
    arm = Path(sys.argv[1]).resolve(strict=True)
    kit = arm / "kit"
    base = Path("asap7/dp_ot_s81sl_leaf__t74/base")
    results = kit / "run/results" / base
    metrics = kit / "run/logs" / base / "5_2_route.json"
    stage = arm / "stage2.otrun.log"
    finish = stage.read_text()
    if not re.search(r"^ot-run: RAN on .*exit 0$", finish, re.M):
        raise ValueError("Missing successful extracted timing provenance")
    qualification, _ = json.JSONDecoder().raw_decode(finish[finish.index("\n{") + 1:])
    if qualification["measurement"] != "EXTRACTED" or not qualification["timing_pass"]:
        raise ValueError("Extracted timing misses the academic thresholds")
    if (qualification["period_ps"] != 833 or qualification["tt_setup_ps"] < -42
            or qualification["ff_internal_hold_ps"] < 0 or qualification["ff_internal_hold_violators"] != 0):
        raise ValueError("Extracted setup or internal hold limits did not pass")

    timing = output(arm, "timing", (0, 1))
    short = output(arm, "short", (0,))
    merged = output(arm, "merged", (0,))
    final_odb = results / "6_final.odb"
    final_def = results / "6_final.def"
    sha_odb = digest(final_odb)
    sha_def = digest(final_def)
    router = read(metrics)
    scan = read(short / "short_scan.json")
    owner = read(merged / "owner_status.json")
    merged_record = read(merged / "merged/verdict.json")
    clocks = qualification["clock_sites"]
    if not (
        qualification["odb_sha256"] == sha_odb == (short / "sha256").read_text().split()[0]
        and qualification["spef_sha256"] == digest(results / "6_final.spef")
        and Path(qualification["signoff"]).samefile(timing / "signoff.json")
        and qualification["router_drc"] == router["detailedroute__route__drc_errors"] == 0
        and scan["shapes"] > 0 and scan["shorts"] == scan["net_pairs"] == 0
        and merged_record["verdict"] == owner["merged_status"] == "PASS"
        and merged_record["parent_def_sha256"] == clocks["def_sha256"] == sha_def
        and not owner["streamed_empty_inventory"]["unmodelled_nonmemory"]
    ):
        raise ValueError("Exact detailed routing, shorts, or filled merged verification did not pass")

    files = {
        "6_final.odb": final_odb, "6_final.def": final_def, "6_final.v": results / "6_final.v",
        "6_final.sdc": results / "6_final.sdc", "6_final.spef": results / "6_final.spef",
        "5_2_route.json": metrics, "clock_def.otrun.log": arm / "clock_def.otrun.log",
        "stage2.otrun.log": stage, "standard_signoff.json": timing / "signoff.json",
        "short_scan.json": short / "short_scan.json", "merged.gds": merged / "merged/merged.gds",
        "merged_verdict.json": merged / "merged/verdict.json", "merged_owner.json": merged / "owner_status.json",
        "native_route_manifest.json": arm / "stage1/manifest.json",
    }
    if any(not path.is_file() for path in files.values()):
        raise ValueError("Missing exact routed export payload")
    advisory = None
    try:
        fresh = output(arm, "fresh", (0,)) / "counts.json"
        data = read(fresh)
        if data["odb_sha256"] == sha_odb and data["router_metrics_sha256"] == digest(metrics):
            advisory = data["fresh_total"]
            files["fresh_counts.json"] = fresh
    except (OSError, ValueError, KeyError, TypeError):
        pass

    out = Path(tempfile.mkdtemp(prefix="academic-signed.", dir=arm))
    for filename, path in files.items():
        os.link(path, out / filename)
    receipt = {
        "verdict": "SIGNED", "criteria": "OWNER-RULES-1206", "equivalence": "PENDING",
        "timing": qualification, "router_drc": 0, "short_shapes": scan["shapes"], "all_layer_short_pairs": 0,
        "merged_drc": "PASS", "fresh_drc_advisory": advisory,
        "contents": {name: {"size": path.stat().st_size, "sha256": digest(path)} for name, path in files.items()},
    }
    (out / "manifest.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(f"SIGNED_EXPORT_MANIFEST={out}/manifest.json")


if __name__ == "__main__":
    main()
