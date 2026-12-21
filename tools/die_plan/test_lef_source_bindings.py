"""S81 33aebeb712b4. Keep the signed kit identity separate from the override map.

A module name does not identify an implementation. The QRX and A3PT C
exports even share the same LEF digest. Reconcile changes to this fixture
with the plan kit, signed run, signoff receipt and native cut export.
"""
import csv
import json
import re
from pathlib import Path

import pytest

import lef_override as L


KITS = json.loads(Path(__file__).with_name("s81_signed_sources.json").read_text())


def check_source(kit, row, manifest):
    name = Path(kit["plan"]).stem
    assert row["base_sha256"] == kit["base"]
    assert manifest["type"] == name
    assert manifest["base_view_sha256"] == kit["base"]
    assert manifest["source_db_sha256"] == kit["odb"], kit["signed_run"]
    assert manifest["md5"] == row["md5"]
    assert manifest["view_sha256"] == row["sha256"]
    source = row["source"]
    assert re.findall(r"counted ODB (\w+) for (\w+)", source) == [(kit["odb"][:12], name)]
    # G and TX had metal-only views before the separate cut update.
    if "view" in kit:
        assert row["sha256"] == kit["view"]
    if row["sha256"] != kit.get("metal_only_view"):
        assert re.findall(r"cuts SHA256 (\w+)", source) == [kit["cuts"]]


def test_plan_views_use_their_signed_implementation():
    assert set(KITS) == {
        "dsdv_bk_g", "dsdv_idx_tx_n32", "dsdv_bksel_c", "dsdv_bksel_q", "dsdv_gunit_l1f_bf",
        "dsfd_coll_lane_e_safe8_ntf", "dsfd_coll_lane_w_safe8_ntf",
    }
    rows = json.loads((L.DIR / "map.json").read_text())
    with (L.DIR / "EXTERNAL-VIEWS.tsv").open() as f:
        manifest = list(csv.DictReader(f, delimiter="\t"))
    for name, kit in KITS.items():
        row = rows[name + ".lef"]
        matches = [entry for entry in manifest if entry["view_sha256"] == row["sha256"]]
        assert len(matches) == 1, name
        check_source(kit, row, matches[0])


def test_reject_november_4_c_on_qrx_base():
    kit = KITS["dsdv_bksel_c"]
    stale = "11f32154a3702de62b26f106d0d699aa23f926ba256e0c77d618653047684c89"
    row = dict(base_sha256=kit["base"], sha256=kit["view"], md5="b" * 32,
               source=f"counted ODB {kit['odb'][:12]} for dsdv_bksel_c cuts SHA256 {kit['cuts']}")
    entry = dict(type="dsdv_bksel_c", base_view_sha256=kit["base"], view_sha256=row["sha256"],
                 md5=row["md5"], source_db_sha256=kit["odb"])
    check_source(kit, row, entry)
    with pytest.raises(AssertionError):
        check_source(kit, row, dict(entry, source_db_sha256=stale))
    old_cuts = "7861ad2354753dcd71395fd18f7d36be20f307efd8017a5fdad9917afd71b817"
    with pytest.raises(AssertionError):
        check_source(kit, dict(row, source=row["source"].replace(kit["cuts"], old_cuts)), entry)
