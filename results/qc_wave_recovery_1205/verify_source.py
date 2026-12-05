"""Verify the exact routed inputs and the pin table used for the QC view re-export."""
import base64
import gzip
import hashlib
import json
import sys
from pathlib import Path


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(root, archive):
    with gzip.open(archive) as stream:
        record = json.load(stream)
    module = record["rows"][0]["key"]
    kit = root / module
    raw = (kit / "signoff.json").read_bytes()
    if raw != gzip.decompress(base64.b64decode(record["signoff_json"])):
        raise ValueError(f"{module} differs from archived signoff.json")
    signoff = json.loads(raw)
    if signoff["verdict"] != "SIGNED":
        raise ValueError(f"{module} lacks a signed record")
    macros = [Path(p).name for corner in ("tt", "ff")
              for p in signoff["corners"][corner]["macro_libs"]]
    files = [kit / name for name in ("6_final.odb", "6_final.spef", "6_final.sdc")]
    for name in macros:
        files.append(root / "physical/asap7_memory_macros_v2" / name.rsplit("_", 1)[0] / name)
    hashes = {}
    for path in files:
        expected = {sha for key, _, sha in record["files"] if Path(key).name == path.name}
        actual = digest(path)
        if expected != {actual}:
            raise ValueError(f"{path} differs from signed record {record['id']}")
        hashes[path.name] = actual
    pins = json.loads((kit / "pins.json").read_bytes())
    coords = {}
    for pin in pins["pins"] if isinstance(pins, dict) else pins:
        name = pin.get("name")
        if name is None:
            name = pin["bus"] if pin["bit"] is None else f"{pin['bus']}[{pin['bit']}]"
        if name in coords:
            raise ValueError(f"duplicate pin {name}")
        coords[name] = [pin["layer"], round(pin["x"] * 1000), round(pin["y"] * 1000)]
    if coords != record["pins"]["rows"]:
        raise ValueError(f"{module} pin table differs from signed geometry")
    return {"module": module, "record": record["id"], "verified_pins": len(coords),
            "outline_nm": record["pins"]["outline_nm"], "hashes": hashes}


if __name__ == "__main__":
    print(json.dumps(verify(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))
