"""Check the immutable dependencies of a staged private t74 audit."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

def digest(path):
    with path.open("rb") as f:
        h = hashlib.sha256()
        for part in iter(lambda:f.read(4 << 20), b""):
            h.update(part)
    return h.hexdigest()

here = Path(__file__).resolve().parent
kit = Path(sys.argv[1]).resolve(strict=True)
pins = json.loads((here / "sources.json").read_text())
files = {kit / name: value for name,value in pins["kit_files"].items()}
files[here / "short_scan.py"] = pins["short_scan"]["sha256"]
files[here / "footprints/child_boxes/nested.json"] = pins["nested_source_odb_receipt_sha256"]
files[here.parent / "core-pack/core_map.json"] = pins["packed_logic"]["core_map_sha256"]
files[here.parent / "core-pack/core_receipts.json"] = pins["packed_logic"]["receipts_sha256"]
errors = [str(path) for path,value in files.items() if not path.is_file() or digest(path)!=value]
found = subprocess.check_output(["docker","image","inspect","--format","{{.Id}}",pins["image_tag"]],text=True).strip()
if found != pins["image_id"]:
    errors.append("Docker image " + found)
if errors:
    sys.exit("Audit source mismatch: " + ", ".join(errors))
print(f"Verified {len(files)} inputs and {found}")
