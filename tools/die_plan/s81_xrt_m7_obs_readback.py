"""Independently check both staged XRT abstracts inside pinned OpenROAD OT6.

Set XRT_SOURCE and XRT_STAGED to directories with 1/ and 3/ subdirectories,
each containing ot_s81sl_xrt{1,3}.lef respectively. Staged subdirectories
must each also contain the utility's ownership ledger, marker and receipt.
Use openroad -threads 1 -no_init -exit -python s81_xrt_m7_obs_readback.py.
Comparisons are per port, with multiplicity, in native database units.
For the M5 follow-on, set XRT_PINBAND=1 and supply the final staging
directory with the original pre-M7 source LEFs.
"""

from collections import Counter
import json
import os
from pathlib import Path
import sys

import odb

sys.path.insert(0, str(Path(__file__).resolve().parent))
from s81_xrt_m7_obs import VIEWS, digest  # noqa: E402

TECH = Path("/OpenROAD-flow-scripts/flow/platforms/asap7/lef/asap7_tech_1x_201209.lef")


def shape(box):
    return (
        box.getTechLayer().getName(),
        box.xMin(),
        box.yMin(),
        box.xMax(),
        box.yMax(),
    )


def read(path, sha, name):
    if digest(path.read_bytes()) != sha:
        raise ValueError(f"unexpected hash for {path}")
    db = odb.dbDatabase.create()
    try:
        odb.read_lef(db, str(TECH))
        if db.getTech().getDbUnitsPerMicron() != 1000:
            raise ValueError("expected 1 nm database units")
        odb.read_lef(db, str(path))
        master = db.findMaster(name)
        pins = {}
        for term in master.getMTerms():
            ports = [
                tuple(sorted(map(shape, p.getGeometry()))) for p in term.getMPins()
            ]
            if not ports or not all(ports):
                raise ValueError(f"empty pin or port on {term.getName()}")
            pins[term.getName()] = term.getIoType(), term.getSigType(), sorted(ports)
        return pins, Counter(map(shape, master.getObstructions()))
    finally:
        odb.dbDatabase.destroy(db)


def check(key, view):
    i = view.master[-1]
    name = view.master + ".lef"
    src = Path(os.environ["XRT_SOURCE"]) / i
    out = Path(os.environ["XRT_STAGED"]) / i
    ledger = (out / "ownership.json").read_bytes()
    receipt = dict(source=key, **view._asdict(), parent_access_qualified=False)
    if (
        digest(ledger) != view.ledger
        or not (out / "DO_NOT_COUNT").is_file()
        or json.loads((out / "obs-receipt.json").read_text()) != receipt
    ):
        raise ValueError("unexpected XRT provenance")
    owners = Counter(
        (r["owner"], r["port"], ("M7", *r["bbox_nm"])) for r in json.loads(ledger)
    )
    expected, count = view.output, view.extensions
    mode = os.environ.get("XRT_PINBAND", "0")
    if mode == "1":
        from s81_xrt_m5_obs import VARIANTS, receipt as m5_receipt

        variant = VARIANTS[view.master]
        m5 = (out / "m5-ownership.json").read_bytes()
        if digest(m5) != variant.ledger or json.loads(
            (out / "m5-receipt.json").read_text()
        ) != m5_receipt(view, json.loads(m5)):
            raise ValueError("unexpected M5 provenance")
        owners.update(
            (r["owner"], r["port"], ("M5", *r["bbox_nm"])) for r in json.loads(m5)
        )
        expected = variant.output
        count += variant.extensions
    elif mode != "0":
        raise ValueError("expected XRT_PINBAND=0 or 1")
    old, obs = read(src / name, key, view.master)
    new, target = read(out / name, expected, view.master)
    moved = Counter()
    for pin, (direction, use, ports) in old.items():
        if pin in {"VDD", "VSS"}:
            continue
        if len(ports) != 1:
            raise ValueError(f"expected one port on {pin}")
        before = Counter(ports[0])
        after = Counter(new[pin][2][0])
        if not after or after - before:
            raise ValueError(f"missing access or new metal on {pin}")
        moved.update((pin, 1, b) for b in (before - after).elements())
        old[pin] = direction, use, [tuple(sorted(after.elements()))]
    if len(old) != view.pins + 2 or old != new:
        raise ValueError("native signal or PG port change")
    if owners != moved or sum(moved.values()) != count:
        raise ValueError("native extension owner mismatch")
    obs.update(box for _, _, box in moved.elements())
    if target != obs:
        raise ValueError("native obstruction mismatch")
    print(
        "PASS",
        view.master,
        key,
        expected,
        view.pins,
        count,
        sum(target.values()),
        flush=True,
    )


if __name__ == "__main__":
    if (
        digest(TECH.read_bytes())
        != "7694bf4f8ef2f9745e4579f454788a0cf048e8605320f32d1d83ec540ed4ca41"
    ):
        raise ValueError("unexpected technology LEF")
    for key, view in VIEWS.items():
        check(key, view)
