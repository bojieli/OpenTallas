"""Bind an unmodified cross-host placed checkpoint to the first CTS step."""
import json
import sys
from pathlib import Path

kit = Path(sys.argv[1]).resolve()
source = str(Path("/srv/opentallas-scratch2/claude") / sys.argv[2])
sys.path.insert(0, str(kit))
import kit_resume as resume

record = resume.checkpoint(str(kit))
reused = ["synth", "floorplan", "place"]
assert record["upto"] == "place", record
assert all(record["steps"][step]["complete"] and record["steps"][step]["passed"] for step in reused), record
out = {
    "schema": resume.SCHEMA,
    "auto": False,
    "start": "cts",
    "reused_steps": reused,
    "source": {"host": "epyc10", "kit": source, "attempt_dir": source},
    "links": [],
    "ck_id": resume.ck_identity(str(kit), record),
    "why": "Unmodified source checkpoint and input digests verified after cross-host relay",
}
path = kit / "resume.json"
assert not path.exists(), path
path.write_text(json.dumps(out, indent=2) + "\n")
print("PLACED_CHECKPOINT_RESUME", out["ck_id"])
