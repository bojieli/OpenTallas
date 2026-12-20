"""Offline replay of the reviewed HEAD sender strap row."""
import json
from pathlib import Path

import pytest

import head_tile_straps as straps


ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "physical/die_plan/s81_head/die_plan.json"
CLOCKS = ROOT / "tools/die_plan/die_spots/s81_head/hd_tile.tsv"


@pytest.fixture(autouse=True)
def use_repo_spots(monkeypatch):
    monkeypatch.delenv("OT_GEN_DIE_BAYS", raising=False)
    monkeypatch.delenv("OT_DIE_SPOTS_DIR", raising=False)


def test_real_plan_replay(tmp_path):
    old = PLAN.read_bytes()
    out = tmp_path / "copy.json"
    moves = straps.repair(PLAN, out)
    assert PLAN.read_bytes() == old
    assert [name for name, _, _ in moves] == [f"strap_row0[{i}]" for i in range(12, 17)] + ["strap_ten[0]"]
    expected = json.loads(old)
    row, ten = expected["partition_types"]["hd_tile"]["id_straps"]
    row["sites_um"][12:] = [[x, 4.32] for x in (564.512, 566.688, 571.040, 573.216, 575.392)]
    ten["sites_um"] = [[577.568, 4.32]]
    assert json.loads(out.read_bytes()) == expected
    spots = [[round(float(v) * 1000) for v in line.split()] for line in CLOCKS.read_text().splitlines()[1:]]
    assert len(spots) == 3756
    for x, y in row["sites_um"] + ten["sites_um"]:
        center = round(1000 * x)
        assert (center - 536224) % 2176 == 0
        for left, bottom, right, top in spots:
            assert right <= center - 1016 or left >= center + 1016 or bottom >= 5704 or top <= 2936


def test_clearance_exact_touch_and_one_nm_overlap():
    assert straps.clear(562336, 4320, [(563352, 4000, 563400, 4600)])
    assert not straps.clear(562336, 4320, [(563351, 4000, 563400, 4600)])
    assert straps.clear(562336, 4320, [(562336, 5704, 563400, 5800)])
    assert not straps.clear(562336, 4320, [(562336, 5703, 563400, 5800)])
    with pytest.raises(ValueError, match="no free position"):
        straps.shift([{"name": "strap", "sites_um": [[562.336, 4.32]]}], [(0, 0, 600000, 6000)])


def test_changed_plan_or_spots_rejected(tmp_path, monkeypatch):
    out = tmp_path / "out.json"
    stale = tmp_path / "old.json"
    stale.write_bytes(PLAN.read_bytes().replace(b"562.336", b"562.337"))
    with pytest.raises(ValueError, match="HEAD plan"):
        straps.repair(stale, out)
    monkeypatch.setenv("OT_DIE_SPOTS_DIR", str(tmp_path))
    with pytest.raises(ValueError, match="disabled or missing"):
        straps.repair(PLAN, out)
    spot_file = tmp_path / "s81_head/hd_tile.tsv"
    spot_file.parent.mkdir()
    spot_file.write_bytes(CLOCKS.read_bytes().split(b"\n", 2)[-1])
    with pytest.raises(ValueError, match="clock reservations"):
        straps.repair(PLAN, out)
    assert not out.exists()


def test_changed_output_rejected(tmp_path, monkeypatch):
    out = tmp_path / "copy.json"

    original = straps.io_bytes

    def drift(doc, path):
        data = original(doc, path)
        return data.replace(b"577.5680 4.3200", b"577.5690 4.3200")

    monkeypatch.setattr(straps, "io_bytes", drift)
    with pytest.raises(ValueError, match="repaired io.tcl"):
        straps.repair(PLAN, out)
    assert not out.exists()


def test_existing_target_rejected(tmp_path):
    out = tmp_path / "copy.json"
    out.write_bytes(b"preserve")
    with pytest.raises(FileExistsError):
        straps.repair(PLAN, out)
    assert out.read_bytes() == b"preserve"
