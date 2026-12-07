#!/usr/bin/env python3
"""Remove a stale local START reset copy from the widened t11 row."""
import hashlib
import json
from pathlib import Path
import sys

LEAF = "ot_s81sl_leaf__t11"
COPY = "fstart_1"
CONSUMER = "u_cland_fstart_ft2_o"


def preserve_start_reset(plan):
    clock = plan["partition_types"][LEAF]["clock"]
    rows = clock["landing_local_resets"]
    matching = [row for row in rows if row["name"] == COPY]
    if len(matching) != 1 or matching[0]["consumers"].count(CONSUMER) != 1:
        raise ValueError(f"Expected one {COPY} reset copy for {CONSUMER}")
    row = matching[0]
    row["consumers"].remove(CONSUMER)
    if not row["consumers"]:
        rows.remove(row)
    if not rows:
        del clock["landing_local_resets"]
    return {"type": LEAF, "reset_copy": COPY, "restored_consumer": CONSUMER}


def main():
    source, destination, report = map(Path, sys.argv[1:])
    raw = source.read_bytes()
    plan = json.loads(raw)
    result = preserve_start_reset(plan)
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

