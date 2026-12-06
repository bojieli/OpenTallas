"""Scan exact native geometry in bounded-memory per-layer passes."""
import json
import os
import struct
import subprocess
import sys
from contextlib import ExitStack
from pathlib import Path

import short_scan_stream


def main():
    import odb

    output = Path(os.environ["SS_OUT"])
    source = os.environ["SS_DB"]
    work = output.parent
    db = odb.dbDatabase.create()
    odb.read_db(db, source)
    block = db.getChip().getBlock()
    dbu = int(block.getDbUnitsPerMicron())
    block.setDefUnits(dbu)
    def_path = work / "exact_scan.def"
    odb.write_def(block, str(def_path))
    print("PACKED_SCAN DEF exported", flush=True)

    encoder = struct.Struct("<iiiiI")
    files = {}
    with ExitStack() as stack:
        def record(layer, box, net):
            if layer not in files:
                path = work / ("shapes." + layer + ".bin")
                files[layer] = (path, stack.enter_context(path.open("wb", buffering=1 << 20)))
            files[layer][1].write(encoder.pack(*box, net))

        _, names = short_scan_stream.collect(block, odb, def_path, record)
    del block
    odb.dbDatabase.destroy(db)
    print(f"PACKED_SCAN collected {len(files)} layers from {len(names)} nets", flush=True)

    result = {"db": source, "shapes": 0, "shorts": 0, "by_layer": {}, "examples": []}
    all_pairs = set()
    for layer, (path, _) in sorted(files.items()):
        sweep = Path(os.environ["SS_SWEEP"])
        lines = subprocess.check_output([sweep, path], text=True).splitlines()
        result["shapes"] += int(lines[0])
        layer_pairs = len(lines) - 1
        if layer_pairs:
            result["by_layer"][layer] = layer_pairs
            result["shorts"] += layer_pairs
        for i, line in enumerate(lines[1:]):
            a, b, *box = map(int, line.split())
            all_pairs.add((a, b))
            if i < 1000:
                result["examples"].append({"layer": layer, "nets": [names[a], names[b]],
                                           "bbox_um": [round(v / dbu, 4) for v in box]})
        print(f"PACKED_SCAN {layer} shapes {lines[0]} pairs {layer_pairs}", flush=True)
    result["net_pairs"] = len(all_pairs)
    output.write_text(json.dumps(result, indent=1) + "\n")
    print(f"SHORT_SCAN shorts {result['shorts']} net_pairs {len(all_pairs)} shapes {result['shapes']}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
