"""Compare the seam results before and after restoring the routed clock aliases."""
import csv
from hashlib import file_digest
import json
from pathlib import Path
import sys


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def timing_rows(path, check):
    result = {}
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row["check"] == check:
                pin = row["group"], row["src_pin"], row["dst_pin"]
                if pin in result:
                    raise ValueError(f"Duplicate timing row {pin}")
                result[pin] = (float(row["slack_ps"]), row["leaf"])
    return result


def compare(before_dir, after_dir):
    out = {"scope": "ESTIMATE — propagated static ILM parent with modeled die wires and unrouted ECO cells",
           "period_ps": 833.0, "setup_uncertainty_ps": 0.0, "hold_uncertainty_ps": 25.0,
           "corners": {}}
    native = json.loads((after_dir / "die_sta.json").read_text())
    out["native_verdict"] = native.get("verdict")
    for corner, check, threshold in (("TT", "max", -42), ("FF", "min", 0)):
        baseline = before_dir / corner / "bits.tsv"
        candidate = after_dir / f"sta_ilm_{corner}_bits.tsv"
        old = timing_rows(baseline, check)
        new = timing_rows(candidate, check)
        if old.keys() != new.keys():
            raise ValueError(f"{corner}: old/new keys differ, {len(old)} and {len(new)} rows")
        weakest = min(new, key=lambda k: new[k][0])
        deltas = {k: new[k][0] - old[k][0] for k in new}
        most_changed = max(deltas, key=lambda k: abs(deltas[k]))
        warnings = [line for line in (after_dir / f"sta_ilm_{corner}.log").read_text().splitlines()
                    if line.startswith("Warning 1648:")]
        out["corners"][corner] = {
            "groups": len({k[0] for k in new}),
            "bits": len(new),
            "slack_threshold_ps": threshold,
            "below_gate": sum(v[0] < threshold for v in new.values()),
            "worst_slack_ps": new[weakest][0],
            "worst_connection": weakest,
            "changed_slacks": sum(v != 0 for v in deltas.values()),
            "signed_most_changed_ps": deltas[most_changed],
            "most_changed_connection": most_changed,
            "changed_leaves": sum(new[k][1] != old[k][1] for k in new),
            "spef_1648_warnings": warnings,
            "sha256": digest(candidate),
        }
    return out


if __name__ == "__main__":
    before, after = map(Path, sys.argv[1:3])
    print(json.dumps(compare(before, after), indent=2))
