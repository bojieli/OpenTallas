"""Reproduce a signed selector companion view in a new private directory.

Supply the current mapped LEF and the JSON exported by abstract_exact.py
with AE_CUTS_ODB set to the corresponding decompressed child database.
The ODB digest identifies that export source. This helper checks the exported
bytes directly and never opens the ODB or changes the active mapping.
"""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinned_v4_view import stage_v4

SOURCES = {
    "dsdv_bk_g": {
        "odb": "449a377934ec1686db79b558db313f37814d356408b9e1b3787fe5b536296bea",
        "source_sha": "7f2292640e6f312a3467fe6461eadebe5fddb1db51deeba2401d00fcf6bab72b",
        "cuts_sha": "d44ea1ed27255879fbb65c7e6f632e50bda6323965848de0b016b1a6f044137e",
        "view_sha": "433fd3bbf497520125cef4ca6a8c50455182c9a1cc349196605a12f9e7584ac5",
        "count": 797
    },
    "dsdv_idx_tx_n32": {
        "odb": "5cf8b78f6ea476b00d8589ca31ef2979e4a801d4b3e4bcb3219bd7612ddbb2b4",
        "source_sha": "396516f68b693d09f354377fb551bfdc49d213aebdecf716498713d35cdeb3c4",
        "cuts_sha": "75a5047e78de090474a2c175b829f0b8253a312e4a742d243619ce010f191d11",
        "view_sha": "171c210542597a3115c9595f516ab51797fee25a3813c1b2ebfc2c468a105973",
        "count": 437
    }
}


def stage(master, previous, cuts_file, dest):
    spec = SOURCES[master]
    return stage_v4(previous, cuts_file, dest, name=master + ".lef", source_sha=spec["source_sha"],
                    cuts_sha=spec["cuts_sha"], view_sha=spec["view_sha"], count=spec["count"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("master", choices=sorted(SOURCES))
    for arg in ("previous", "cuts", "dest"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    print(stage(args.master, args.previous, args.cuts, args.dest))
