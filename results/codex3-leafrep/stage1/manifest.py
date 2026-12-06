"""Record a native detailed-route handoff, independent of later sign-off stages."""
import hashlib
import json
import socket
import sys
from pathlib import Path

out = Path(sys.argv[1]).resolve(strict=True)
route = json.loads((out / "5_2_route.json").read_text())
files = {}
for path in sorted(out.iterdir()):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty stage-1 artifact: {path}")
    with path.open("rb") as handle:
        files[path.name] = {
            "sha256": hashlib.file_digest(handle, "sha256").hexdigest(),
            "bytes": path.stat().st_size,
        }
required = {"5_2_route.odb", "5_2_route.json", "routed.def", "routed.v", "reroute.otrun.log"}
if not required <= files.keys():
    raise ValueError(f"Missing stage-1 artifacts: {sorted(required - files.keys())}")
markers = route["detailedroute__route__drc_errors"]
manifest = {
    "schema": "opentallas.codex3_leafrep.route_export.v1",
    "host": socket.gethostname(),
    "arm": out.parent.name,
    "tier": "routed+DRC" if markers == 0 else "routed",
    "router_drc": markers,
    "antenna_violating_nets": route.get("detailedroute__antenna__violating__nets"),
    "contents": files,
}
tmp = out / ".manifest.tmp"
tmp.write_text(json.dumps(manifest, indent=2) + "\n")
tmp.rename(out / "manifest.json")
print(out / "manifest.json")
