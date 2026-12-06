"""Reapply the already-bound service-arrival correction in the private row gate."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

base, output, report, workspace = map(Path, sys.argv[1:])
workspace = workspace.resolve()
evidence = json.loads((workspace/"gen-evidence.json").read_text())
candidate = workspace/"inputs/candidate-plan.json"
assert hashlib.sha256(candidate.read_bytes()).hexdigest() == evidence["plan_sha256"]
tree = workspace/"row-gate/tree"
assert output.resolve().is_relative_to((workspace / "row-gate/work").resolve())
src = Path(evidence["bind_dir"]).parent/"headers"
bind = json.loads((Path(evidence["bind_dir"])/"bind_svc_arrival.json").read_text())
header_dir = tree/"rtl/dsrom_sys/s81_dv/svc_rs"
assert header_dir.resolve().is_relative_to(tree.resolve())
expected_headers = {Path(name).name: digest for name,digest in bind["rom_sha256"].items()}
headers = {}
for native in sorted(src.glob("*.svh")):
    payload = native.read_bytes()
    checksum = hashlib.sha256(payload).hexdigest()
    if native.name in expected_headers:
        assert checksum == expected_headers[native.name]
    dst = header_dir/native.name
    temporary = dst.with_suffix(".svcrt-tmp")
    temporary.write_bytes(payload)
    temporary.replace(dst)
    headers[native.name] = checksum
assert len(headers) == 3 and set(expected_headers) <= set(headers)
shutil.copyfile(candidate, output)
report.write_text(json.dumps({"candidate_plan_sha256": evidence["plan_sha256"],
                              "headers_sha256": headers}, indent=2)+"\n")
