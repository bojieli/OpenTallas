"""Verify a single routed ETILE database before recording closure."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
kit = root / "etile_fixed_tips_timing"
merge = root / "etile_fixed_tips_export/merged_gds_drc"
physical = root / "fixed_tips_physical_e13"
route = root / "etile_fixed_tips"

sys.path.insert(0, str(root / "source/tools/die_plan"))
import merged_gds_drc as checker


def sha(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def rows(path):
    with path.open() as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_json(path):
    return json.loads(path.read_text())


native = read_json(route/"5_2_route.json")
assert native["detailedroute__route__drc_errors"] == native["detailedroute__antenna__violating__nets"] == 0
signoff = read_json(kit/"signoff/signoff.json")
assert signoff["die_period_ps"] == 833.0
assert signoff["route"]["binding"]["state"] == "BOUND-IDENTICAL", signoff["route"]
odb_sha = sha(route/"5_2_route.odb")
assert signoff["inputs"]["odb_sha256"] == odb_sha == sha(signoff["inputs"]["odb"])
assert signoff["corners"]["tt"]["parasitics"] == signoff["corners"]["ff"]["parasitics"] == "spef"
assert signoff["corners"]["tt"]["std_wns_max"] >= -42.0
hold = signoff["internal_hold"]
assert hold["complete"] and hold["violators"] == 0 and hold["wns_ps"] >= 0.0, hold
independent = read_json(physical/"etile_fixed_tips/verify_shorts/short_scan.json")
receipt = (physical/"etile_fixed_tips/verify_shorts/inputs.sha256").read_text()
assert receipt.splitlines()[0].split()[0] == odb_sha
assert independent["shorts"] == independent["net_pairs"] == 0, independent
assert signoff["short_scan"]["verdict"] == "PASS", signoff["short_scan"]
assert signoff["short_scan"]["odb_sha256"] == odb_sha
fresh = (route/"verify_fresh/counts.txt").read_text()
assert fresh.startswith("TOTAL ")
assert (route/"verify_fresh/inputs.sha256").read_text().split()[0] == odb_sha
with (physical/"taps_fixed_tips/inputs.sha256").open() as f:
    odb_binding, declaration = [line.split()[0] for line in f]
assert odb_binding == odb_sha and declaration == sha(kit/"core_taps.txt")
keys = rows(physical/"taps_fixed_tips/tap_keys.tsv")
expected = {(r["physical_source_tap"], r["instance"]+"/"+r["clock_pin"]) for r in keys}
assert len(keys) == len(expected) == 12
for corner in ("tt", "ff"):
    folder = root/f"fixed_tips_paths_{corner}"
    recorded = (folder/"inputs.sha256").read_text().splitlines()
    assert recorded[0].split()[0] == odb_sha
    assert recorded[1].split()[0] == sha(signoff["inputs"]["spef"])
    arrivals = rows(folder/"tap_pin_arrivals.tsv")
    assert {(r["expected_tap"], r["endpoint"]) for r in arrivals} == expected and len(arrivals) == 12
    assert all(math.isfinite(float(r[k])) and abs(float(r[k])) < 100000.0
               for r in arrivals for k in ("min_rise_ps", "max_rise_ps", "min_fall_ps", "max_fall_ps"))
verdict = read_json(merge/"verdict.json")
assert verdict["verdict"] == "PASS" and verdict["nested_logic_checked"], verdict
assert all(verdict[k] == 0 for k in ("new_hardcore", "new_parent", "new_unchecked")), verdict
assert set(verdict["hard_cores"]) == {
    "dsfd_qbank_N", "dsfd_qbank_S", "ot_s81_cfg7_seq",
    "ot_v41_rom_elem_q_qxpq_w10_gb_he", "ot_v41_rom_elem_q_qxpq_w10_gb_hw",
}
assert set(verdict["empty_allowed"]) == {"ot_rom_4096x72_m8"}
assert {nested for entries in verdict["nested_empty_cells"].values() for nested in entries} == {"ot_rom_4096x274_m8"}
assert checker._binding_ok(verdict, checker.kit_plan(kit)), "The merged evidence is stale for the export kit."
print("ETILE_NATIVE_EXTRACTED_AND_MERGED_VERIFIED", odb_sha)
