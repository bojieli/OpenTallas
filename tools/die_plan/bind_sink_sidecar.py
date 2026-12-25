"""Full sink evidence is unavailable in a placement-only scoped bind."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_files as BF  # noqa: E402  (asbuilt.json / bind_sinks.json: plain, .zst or .gz)


SINK_SIDECAR = "bind_sinks.json"


def reject_placement_probe(directory):
    directory = Path(directory)
    marker = directory / "BIND_PROBE_ONLY.json"
    if marker.exists():
        scope = json.loads(marker.read_text())
    else:
        report = directory / "bind_report.json"
        scope = json.loads(report.read_text()).get("probe_only") if report.exists() else None
    if SINK_SIDECAR in (scope or {}).get("omitted_sidecars", ()):
        raise ValueError(f"{directory}: placement-only bind omits full sink evidence; rebind without --omit-sink-sidecar")


def required_sink_sidecar(directory):
    reject_placement_probe(directory)
    path = Path(directory) / SINK_SIDECAR
    if not BF.exists(path):
        raise FileNotFoundError(f"full bind sink evidence is required: {path} (neither plain nor .zst / .gz)")
    return BF.plain(path)             # the callers map or stream a real file: a packed one is unpacked to a temporary copy
