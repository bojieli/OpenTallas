"""Stage a private parent abstract for one exact routed RF1 XRT child.

    python3 tools/die_plan/s81_xrt_m7_obs.py final.lef /new/private/directory

The 28 nm M7 phase error affects supplemental signal metal. Lower contacts
already align. Keep every rectangle, but obstruct those extensions instead
of advertising them as access points. OBS has no net field, so always keep
ownership.json with the view. Regenerate parent kits and repeat PINTRACK,
access, routing, DRC and timing checks. No default generator consumes this.

Only the two byte-exact inputs below are supported. Output and ledger hashes
pin the transformations independently checked by native OpenDB readback.
"""

import argparse
import hashlib
import json
from decimal import Decimal
from pathlib import Path
from typing import NamedTuple


class View(NamedTuple):
    master: str
    pins: int
    extensions: int
    owners: int
    output: str
    ledger: str


VIEWS = {
    "387a434856025c14f183c915890bc1449a0cb029dcce06657061421fefe3dd09": View(
        "ot_s81sl_xrt1",
        7563,
        139,
        139,
        "3ab9258e00f5b8a93abaaa39adbf7f5a2982d9f5a2d25a621c35c22e3acb7145",
        "37d3876cb6e96fee74ee7f23efcce5e92d71b8162bfde3256e110866b317e106",
    ),
    "565f8caaebb4ae61e470f2d4354394252f39456b1c008a7a3e42c09ec62a665e": View(
        "ot_s81sl_xrt3",
        9122,
        241,
        240,
        "060bd94d54586918631da509d62c9cf1310ffa03ec6840f4e4cc97d3b27c256c",
        "60f9c62874b5c58c1967d1eb1e9303e6301763bb9567df63b7e494a0d519f063",
    ),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _rewrite(data):
    """Use the fixed exporter grammar of these two inputs only."""
    front, obs = data.split(b"  OBS\n")
    header, *pins = front.decode("ascii").split("  PIN ")
    kept = [header]
    ledger = []
    for pin in pins:
        name = pin.split("\n", 1)[0]
        layer = None
        lower = []
        moved = []
        kept.append("  PIN ")
        for line in pin.splitlines(keepends=True):
            words = line.split()
            if words[0] == "LAYER":
                layer = words[1]
                if layer == "M7":
                    if (
                        not lower
                        or pin.count("    PORT\n") != 1
                        or "    USE SIGNAL ;\n" not in pin
                    ):
                        raise ValueError(
                            f"{name} has no primary signal access or ambiguous ports"
                        )
                    continue
            if words[0] == "RECT":
                box = [int(Decimal(v) * 1000) for v in words[1:5]]
                if layer == "M7":
                    moved.append(
                        dict(owner=name, port=1, rect=line.strip(), bbox_nm=box)
                    )
                    continue
                lower.append((layer, box))
            kept.append(line)
        for row in moved:
            x, y, u, v = row["bbox_nm"]
            if not any(
                metal == "M6" and max(a, x) < min(c, u) and max(b, y) < min(d, v)
                for metal, (a, b, c, d) in lower
            ):
                raise ValueError(f"{name} extension lacks same-pin M6 overlap")
        ledger.extend(moved)
    before, after = obs.split(b"    LAYER M7 ;\n")
    extra = "".join("      " + row["rect"] + "\n" for row in ledger)
    output = b"".join(
        (
            "".join(kept).encode(),
            b"  OBS\n",
            before,
            b"    LAYER M7 ;\n",
            extra.encode(),
            after,
        )
    )
    return output, ledger


def stage(source, out):
    data = source.read_bytes()
    key = digest(data)
    if key not in VIEWS:
        raise ValueError("unsupported XRT source SHA-256")
    view = VIEWS[key]
    result, rows = _rewrite(data)
    ledger = (json.dumps(rows, indent=1) + "\n").encode()
    if digest(result) != view.output or digest(ledger) != view.ledger:
        raise ValueError("XRT abstract or ownership SHA-256 mismatch")
    if len(rows) != view.extensions or len({r["owner"] for r in rows}) != view.owners:
        raise ValueError("unexpected XRT extension or owner count")
    receipt = dict(source=key, **view._asdict(), parent_access_qualified=False)
    out.mkdir()
    (out / "DO_NOT_COUNT").touch()
    (out / "ownership.json").write_bytes(ledger)
    (out / "obs-receipt.json").write_text(json.dumps(receipt, indent=1) + "\n")
    (out / (view.master + ".lef")).write_bytes(result)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("out", type=Path, help="new output directory")
    args = parser.parse_args()
    print(json.dumps(stage(args.source, args.out)))
