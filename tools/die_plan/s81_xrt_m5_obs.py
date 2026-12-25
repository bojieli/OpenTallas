"""Stage private RF1 M5 pinband views from s81_xrt_m7_obs.py directories.

Use only at the listed poses and the stock partition M6 stripe phase.
Retain the original owner and obstruction ledgers with the updated views.
The caller must regenerate, check pin access and requalify each parent.
"""

import argparse
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path
from typing import NamedTuple

import pinband_site as pb
from s81_xrt_m7_obs import VIEWS, digest


class Variant(NamedTuple):
    output: str
    ledger: str
    extensions: int
    owners: int


VARIANTS = {
    "ot_s81sl_xrt1": Variant(
        "2911b22bf2f147efb10e8fb2bda1a3a1d78710c7a6a01b4728e85d209094237a",
        "8bd3427cdc970329dfb6e0fb78aa44af7424876251b4c05f1f47b6b6cf970fed",
        73,
        73,
    ),
    "ot_s81sl_xrt3": Variant(
        "fbdc380067a9390427e811bc492ee7481d68b518d50384f45e9c9e74fedc8627",
        "a9812851b5c8c1cc51e6de452679129149eda464c9fae8734a89807d6d2d4889",
        82,
        81,
    ),
}

# Y coordinates in micrometres, including the plan track offset. X does not
# enter this horizontal M6 stripe check. Keep the original exported geometry.
POSES = {
    "ot_s81sl_xrt1": {
        **{f"dsdv_slice_c1x_C__t{i}": ("R0", 69.276) for i in (1, 3, 5, 7, 8, 9)},
        **{f"dsdv_slice_c1x_C__t{i}": ("MX", 993.636) for i in (4, 6, 10)},
        "dsdv_slice_kv512_C__t1": ("MX", 1019.556),
        "dsdv_slice_lepe_mu_C__t1": ("MX", 993.636),
        "dsdv_slice_lepe_nh_mus_C__t1": ("R0", 69.276),
        "dsdv_slice_lepw_mu_C__t1": ("R0", 69.276),
        "dsdv_slice_lepw_mus_C__t1": ("R0", 69.276),
    },
    "ot_s81sl_xrt3": {
        "dsdv_slice_c3x_C__t1": ("MX", 984.996),
        "dsdv_slice_iq_C__t1": ("MX", 993.636),
    },
}
BANDS = [(6.144, 4.32, 0.672)]  # Core starts at 4.32, stripe lower edge 1.824.


def blocked(box, poses):
    row = (box[1] / 1000, box[3] / 1000, False)
    result = []
    for name, (orient, y) in sorted(poses.items()):
        lo, hi, _ = pb.abs_rows([row], 164.16, orient, y)[0]
        if pb.row_bad(lo, hi, BANDS):
            result.append(name)
    return result


def _rewrite(data, poses):
    """Transform the two fixed, digest-pinned exporter layouts only."""
    front, obs = data.split(b"  OBS\n")
    head, *pins = front.decode("ascii").split("  PIN ")
    kept = [head]
    rows = []
    for pin in pins:
        name = pin.split("\n", 1)[0]
        kept.append("  PIN ")
        geometry = []
        moved = []
        layer = None
        for line in pin.splitlines(keepends=True):
            words = line.split()
            if words[0] == "LAYER":
                layer = words[1]
            if words[0] == "RECT":
                box = [int(Decimal(v) * 1000) for v in words[1:5]]
                if layer == "M5" and name not in ("VDD", "VSS"):
                    parents = blocked(box, poses)
                    if parents:
                        if (
                            not geometry
                            or pin.count("    PORT\n") != 1
                            or "    USE SIGNAL ;\n" not in pin
                        ):
                            raise ValueError(
                                f"{name} has a blocked primary or ambiguous port"
                            )
                        moved.append(
                            dict(
                                owner=name,
                                port=1,
                                rect=line.strip(),
                                bbox_nm=box,
                                blocked_in=parents,
                            )
                        )
                        continue
                geometry.append((layer, *box))
            # Remove a layer declaration only if no rectangles remain in it.
            if words[0] in ("LAYER", "END") and kept[-1] == "      LAYER M5 ;\n":
                kept.pop()
            kept.append(line)
        for row in moved:
            x, y, u, v = row["bbox_nm"]
            overlap = {
                layer
                for layer, a, b, c, d in geometry
                if layer in ("M4", "M6")
                and min(u, c) > max(x, a)
                and min(v, d) > max(y, b)
            }
            if not overlap:
                raise ValueError(f"{name} lacks same-pin M4 or M6 overlap")
            row["retained_layers"] = sorted(overlap)
        rows.extend(moved)
    marker = b"    LAYER M5 ;\n"
    before, after = obs.split(marker)
    extra = "".join("      " + r["rect"] + "\n" for r in rows)
    return b"".join(
        ("".join(kept).encode(), b"  OBS\n", before, marker, extra.encode(), after)
    ), rows


def receipt(view, rows):
    variant = VARIANTS[view.master]
    counts = Counter(name for r in rows for name in r["blocked_in"])
    return dict(
        source=view.output,
        output=variant.output,
        ledger=variant.ledger,
        m5_count=variant.extensions,
        owner_count=variant.owners,
        pins=view.pins,
        counts=counts,
        bands=[list(x) for x in BANDS],
        parent_access_qualified=False,
    )


def stage(source, out):
    prior = (source / "obs-receipt.json").read_bytes()
    proof = json.loads(prior)
    key = proof["source"]
    view = VIEWS.get(key)
    ownership = (source / "ownership.json").read_bytes()
    if (
        not view
        or proof != dict(source=key, **view._asdict(), parent_access_qualified=False)
        or digest(ownership) != view.ledger
        or not (source / "DO_NOT_COUNT").is_file()
    ):
        raise ValueError("unexpected M7 provenance")
    name = view.master + ".lef"
    data = (source / name).read_bytes()
    if digest(data) != view.output:
        raise ValueError("unexpected M7 abstract")
    result, rows = _rewrite(data, POSES[view.master])
    ledger = (json.dumps(rows, indent=1) + "\n").encode()
    variant = VARIANTS[view.master]
    if digest(result) != variant.output or digest(ledger) != variant.ledger:
        raise ValueError("unexpected M5 abstract or ownership")
    if (
        len(rows) != variant.extensions
        or len({r["owner"] for r in rows}) != variant.owners
    ):
        raise ValueError("unexpected M5 owner count")
    info = receipt(view, rows)
    out.mkdir()
    (out / "DO_NOT_COUNT").touch()
    (out / "obs-receipt.json").write_bytes(prior)
    (out / "ownership.json").write_bytes(ownership)
    (out / "m5-receipt.json").write_text(json.dumps(info, indent=1) + "\n")
    (out / "m5-ownership.json").write_bytes(ledger)
    (out / name).write_bytes(result)
    return info


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="M7 staging directory for one master")
    parser.add_argument("out", type=Path, help="fresh output directory")
    args = parser.parse_args()
    print(json.dumps(stage(args.source, args.out)))
