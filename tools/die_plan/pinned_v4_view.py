"""Reproduce a single digest-pinned V4 repair in a new private directory."""
import hashlib
import json
import tempfile
from pathlib import Path

import abstract_exact as ae


def checked_bytes(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"unexpected SHA-256 for {path}")
    return data


def stage_v4(previous, cuts_file, dest, *, name, source_sha, cuts_sha, view_sha, count):
    """Add only the selected V4 OBS and require byte equality to the fresh export."""
    if Path(name).name != name or not name.endswith(".lef") or count <= 0:
        raise ValueError("invalid pinned view name or count")
    source = checked_bytes(previous, source_sha)
    cuts = json.loads(checked_bytes(cuts_file, cuts_sha))
    with tempfile.TemporaryDirectory() as work:
        old = Path(work) / "previous.lef"
        old.write_bytes(source)
        staged = Path(work) / name
        if ae.add_cut_obs(old, staged, cuts) != {"V4": count}:
            raise ValueError(f"expected {count} added V4 cut obstructions")
        data = checked_bytes(staged, view_sha)
        if ae.cut_lint(staged, cuts):
            raise ValueError("missing selected cut layer")
    marker = b"    LAYER V4 ;\n"
    head, _, tail = data.partition(marker)
    if not tail or head + tail.split(b"\n", count)[-1] != source:
        raise ValueError("view is not a cut-only repair")
    dest.mkdir(exist_ok=False)
    result = dest / view_sha / name
    result.parent.mkdir()
    with result.open("xb") as view:
        view.write(data)
    return result
