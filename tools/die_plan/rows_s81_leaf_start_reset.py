#!/usr/bin/env python3
"""Keep the original START reset when a widened leaf invalidates a local copy."""
import argparse
import hashlib
import json
from pathlib import Path

LEAF = "ot_s81sl_leaf__t11"
COPY = "fstart_1"
CONSUMER = "u_cland_fstart_ft2_o"


def preserve_start_reset(plan, leaf=LEAF, consumer=CONSUMER, *, restore_all_copies=False):
    clock = plan["partition_types"][leaf]["clock"]
    rows = clock["landing_local_resets"]
    matching = [row for row in rows if row["name"] == COPY]
    if len(matching) != 1 or matching[0]["consumers"].count(consumer) != 1:
        raise ValueError(f"Expected one {COPY} reset copy for {consumer}")
    if restore_all_copies:
        restored = {row["name"]: row["consumers"] for row in rows}
        if len(restored) != len(rows):
            raise ValueError("Expected unique landing reset copy names")
        del clock["landing_local_resets"]
        return {"type": leaf, "restored_copies": restored}

    row = matching[0]
    row["consumers"].remove(consumer)
    if not row["consumers"]:
        rows.remove(row)
    if not rows:
        del clock["landing_local_resets"]
    return {"type": leaf, "reset_copy": COPY, "restored_consumer": consumer}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--leaf", default=LEAF)
    parser.add_argument("--consumer", default=CONSUMER)
    parser.add_argument("--restore-all-copies", action="store_true")
    args = parser.parse_args()
    source, destination, report = args.source, args.destination, args.report
    raw = source.read_bytes()
    plan = json.loads(raw)
    result = preserve_start_reset(
        plan, args.leaf, args.consumer, restore_all_copies=args.restore_all_copies,
    )
    candidate = (json.dumps(plan, separators=(",", ":")) + "\n").encode()
    result["input_sha256"] = hashlib.sha256(raw).hexdigest()
    result["output_sha256"] = hashlib.sha256(candidate).hexdigest()
    pending = destination.with_suffix(".pending.json")
    pending.write_bytes(candidate)
    pending.replace(destination)
    report.write_text(json.dumps(result, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

