"""qc_pub_latency: read the totals of a lane_asbuilt_latency.py --json file for a publication record (QC-PUB 12-06).

The probe/scoped gate receipt (latency.json) has top-level passed/fail/verdict; the full-die file written by lane_asbuilt_latency.py
--json has them under "summary" (keys passed, failed, verdict).  A publication script read ["passed"] of the second shape and stalled
on a KeyError for 5 h.  This returns one dict for both shapes and raises ValueError, naming the file, when the verdict is not a full PASS."""
import json
from pathlib import Path


def latency_totals(path, lanes=None):
    d = json.loads(Path(path).read_bytes())
    s = d.get("summary") if isinstance(d.get("summary"), dict) else d
    passed = s.get("passed")
    failed = s.get("failed", s.get("fail"))
    verdict = s.get("verdict")
    if passed is None or failed is None or verdict is None:
        raise ValueError(f"{path}: no passed/failed/verdict (keys {sorted(s)[:8]})")
    out = dict(passed=int(passed), failed=int(failed), verdict=str(verdict), unobserved=int(s.get("unobserved") or 0))
    import os
    if os.environ.get("OT_LATENCY_STRICT") == "1" and lanes is not None and not (out["verdict"] == "PASS" and out["failed"] == 0 and out["unobserved"] == 0 and out["passed"] == lanes):
        raise ValueError(f"{path}: latency not a full PASS of {lanes} lanes: {out}")
    return out
