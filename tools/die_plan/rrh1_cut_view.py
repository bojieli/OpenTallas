"""Stage the signed RR H1 routing view in a private directory for review.

Use abstract_exact.py's AE_CUTS_ODB export on the decompressed 016f78086baf
database. Supply the resulting JSON and the previous b287f4d58fb3 LEF.
The store layout is <private root>/<sha256>/<module>.lef. Never replaces
a directory or publishes to a fleet store.
"""
import argparse
import hashlib
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_exact as ae

NAME = "dsdv_eng_rr_h1.lef"
PREVIOUS = "b287f4d58fb32d0b82f814896107221a90c46488c284c990c2db6420ac700223"
CUTS = "8275b880fabbfb9d7f3aac99252306dcbf42ea45a79fcdb1d039b056ad77ed99"
EXPECTED = "c46d9fddaa1ac88852f7c27f5e7993e5b48803e02dc9de8e760c1c476864e66c"


def checked_bytes(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"unexpected SHA-256 for {path}")
    return data


def stage(previous, cuts_file, dest):
    """Add only the selected V4 OBS and require byte equality to the fresh export."""
    source = checked_bytes(previous, PREVIOUS)
    cuts = json.loads(checked_bytes(cuts_file, CUTS))
    with tempfile.TemporaryDirectory() as work:
        old = Path(work) / "previous.lef"
        old.write_bytes(source)
        staged = Path(work) / NAME
        if ae.add_cut_obs(old, staged, cuts) != {"V4": 663}:
            raise ValueError("expected 663 added V4 cut obstructions")
        data = checked_bytes(staged, EXPECTED)
        if ae.cut_lint(staged, cuts):
            raise ValueError("missing selected cut layer")
    marker = b"    LAYER V4 ;\n"
    head, _, tail = data.partition(marker)
    if not tail or head + tail.split(b"\n", 663)[-1] != source:
        raise ValueError("view is not a cut-only repair")
    dest.mkdir(exist_ok=False)
    result = dest / EXPECTED / NAME
    result.parent.mkdir()
    with result.open("xb") as view:
        view.write(data)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("previous", "cuts", "dest"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    print(stage(args.previous, args.cuts, args.dest))
