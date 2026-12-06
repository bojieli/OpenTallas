"""Rebuild the exact measured v7 join LEF from the cited canonical M4/M5 form."""
import argparse
import hashlib
import json
from pathlib import Path


def build(source, destination):
    receipt_path = Path(__file__).with_name("v7_join_m45_qualified.json")
    receipt = json.loads(receipt_path.read_text())
    original = source.read_bytes()
    if hashlib.sha256(original).hexdigest() != receipt["original_failed_view_sha256"]:
        raise ValueError("the measured signed-source M4/M5 form is required")
    pins, obs = original.split(b"\n  OBS\n", 1)
    layer = b"LAYER M4 ;"
    if obs.count(layer) != 1:
        raise ValueError("expected one M4 obstruction group")
    for box in receipt["added_local_stock_m4_obstructions_nm"]:
        coords = " ".join(f"{coordinate / 1000:.3f}" for coordinate in box)
        rect = f"\n      RECT {coords} ;".encode("ascii")
        obs = obs.replace(layer, layer + rect, 1)
    view = pins + b"\n  OBS\n" + obs
    if hashlib.sha256(view).hexdigest() != receipt["out_sha256"]:
        raise ValueError("view differs from the standalone DRC-tested geometry")
    destination.write_bytes(view)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    build(args.source, args.destination)
