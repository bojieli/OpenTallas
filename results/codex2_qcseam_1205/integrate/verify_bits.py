"""Verify per-bit timing against the original routed-child parent connectivity."""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path


def digest(path):
    with path.open("rb") as data:
        return hashlib.file_digest(data, "sha256").hexdigest()


def pins(path):
    result = set()
    for row in json.loads(path.read_text())["seams"]:
        group = f'{row["src"]}->{row["dst"]}/{row["dst_bus"]}'
        result.add((group, row["dst"] + "/" + row["dst_pin"], row["src"] + "/" + row["src_pin"]))
    return result


def audit(run, reference):
    expected = pins(reference)
    if pins(run/"seams.json") != expected:
        raise ValueError("candidate seam connectivity differs from reference")
    groups = {g for g, _, _ in expected}
    report = {"groups": len(groups), "bits": len(expected), "reference_sha256": digest(reference), "corners": {}}
    j = json.loads((run/"die_sta.json").read_text())
    assert (j["spine"], j["spine_tree"]["spef"], j["period_ps"], j["unc_setup_ps"], j["unc_hold_ps"]) == ("tree", True, 833, 0, 25)
    for corner, check, limit in (("TT","max",-42), ("FF","min",0)):
        result = j["corners"][corner]
        if result["exit"]:
            raise ValueError(f"{corner} STA failed")
        coverage = result["clock_endpoint_coverage"]
        tsv = run/f"sta_ilm_{corner}_bits.tsv"
        observed = set()
        worst = {}
        negative = Counter()
        with tsv.open() as source:
            for row in csv.DictReader(source, delimiter="\t"):
                if row["check"] != check:
                    continue
                group, dst, src = key = (row["group"], row["dst_pin"], row["src_pin"])
                value = float(row["slack_ps"])
                if key in observed or not math.isfinite(value):
                    raise ValueError(f"invalid {corner} result {key}")
                if "leaf" in row and not row["leaf"].startswith(dst.split("/")[0]+"/"):
                    raise ValueError(f"unexpected capture leaf {key}: {row['leaf']}")
                observed.add(key)
                if group not in worst or value < worst[group][0]:
                    worst[group] = (value, dst, src)
                negative[group] += int(value < limit)
        if observed != expected:
            raise ValueError(f"{corner}: {len(expected-observed)} missing and {len(observed-expected)} extra bits")
        for group, (value, _, _) in worst.items():
            if abs(value-result["seams"][group][check]["worst"]) > 0.000501:
                raise ValueError(f"{corner} group WNS differs from per-bit minimum: {group}")
        group = min(worst, key=worst.get)
        report["corners"][corner] = {"sha256":digest(tsv), "worst_ps":worst[group][0],
            "whole_model_clock_endpoint_status":coverage["status"], "whole_model_clock_endpoint_verdict":coverage["verdict"],
            "worst_group":group, "worst_capture_port":worst[group][1], "worst_source_port":worst[group][2],
            "groups_outside_gate":sum(n>0 for n in negative.values()), "bits_outside_gate":sum(negative.values()),
            "failing_groups":{g:n for g,n in negative.items() if n}}
    report["all_pass"] = all(not x["bits_outside_gate"] for x in report["corners"].values())
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("run","reference","output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    report = audit(args.run, args.reference)
    with args.output.open("x") as out:
        json.dump(report, out, indent=2)
        out.write("\n")
    print(json.dumps(report))
