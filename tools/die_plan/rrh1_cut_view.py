"""Stage the signed RR H1 routing view in a private directory for review.

Use abstract_exact.py's AE_CUTS_ODB export on the decompressed 016f78086baf
database. Supply the resulting JSON and the previous b287f4d58fb3 LEF.
The store layout is <private root>/<sha256>/<module>.lef. Never replaces
a directory or publishes to a fleet store.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinned_v4_view import stage_v4

NAME = "dsdv_eng_rr_h1.lef"
PREVIOUS = "b287f4d58fb32d0b82f814896107221a90c46488c284c990c2db6420ac700223"
CUTS = "8275b880fabbfb9d7f3aac99252306dcbf42ea45a79fcdb1d039b056ad77ed99"
EXPECTED = "c46d9fddaa1ac88852f7c27f5e7993e5b48803e02dc9de8e760c1c476864e66c"


def stage(previous, cuts_file, dest):
    """Add only the selected V4 OBS and require byte equality to the fresh export."""
    return stage_v4(previous, cuts_file, dest, name=NAME, source_sha=PREVIOUS,
                    cuts_sha=CUTS, view_sha=EXPECTED, count=663)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("previous", "cuts", "dest"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    print(stage(args.previous, args.cuts, args.dest))
