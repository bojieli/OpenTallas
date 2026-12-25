import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgi_reset_landing as H
import pg_access as PG
import die_trial
import gen_phys


def fixture():
    raw = dict(die=dict(name="die", outline_um=[8000, 1600], reach_um=405),
               ports=[], lanes=[], partition_types={}, partitions=[])
    for i, name in enumerate(H.TYPES):
        pin = dict(name=H.PORT, kind="ctl", dir="out", layer="M7", xy_um=[271.648, 326.430])
        raw["partition_types"][name] = dict(module=name, buses=[], outline_um=[1494.72, 1520.64],
                                            clock=dict(landing_contract=dict(pins=[pin])))
        raw["partitions"].append(dict(name="p"+str(i), type=name, origin_um=[i*1494.72, 0],
                                      orient=["R0", "MX", "MY", "R180", "R0"][i]))
    return raw


def pins(raw, name):
    return raw["partition_types"][name]["clock"]["landing_contract"]["pins"]


@pytest.mark.parametrize("name", H.TYPES)
def test_paired(name):
    raw = fixture()
    old = copy.deepcopy(raw)
    out, report = H.prepare(raw)
    assert old == raw and out != raw
    assert report["m6_um"] == [326.624, 326.688, 326.752, 326.816, 326.880, 326.944]
    assert pins(out, name)[0]["xy_um"] == [271.648, 326.784]
    assert H.prepare(out)[0] == out
    plan = H.schema.Plan(out)
    lef, _ = die_trial.abstract_lef(plan, name, landing_infra=True)
    landing = lef.split(f"  PIN {H.PORT}\n")[1].split(f"  END {H.PORT}\n")[0]
    assert "LAYER M7 ;" in landing
    assert "RECT 271.6080 326.5680 271.6880 327.0000 ;" in landing
    records = gen_phys.plan_pin_records(plan, name, gen_phys.type_pins(plan, name))
    assert [p for p in records if p["name"] == H.PORT] == [
        dict(name=H.PORT, x=271.648, y=326.784, layer="M7")]
    for t in H.TYPES:
        pins(old, t)[0]["xy_um"][1] = 326.784
    assert out == old
    part = raw["partitions"][H.TYPES.index(name)]
    orient = part["orient"]
    x = 1494.72-271.648 if orient in ("R180", "MY") else 271.648
    y = 1520.64-326.784 if orient in ("R180", "MX") else 326.784
    assert report["parent_um"][name][part["name"]] == pytest.approx([x+part["origin_um"][0], y])


def test_full_enclosure_and_spacing():
    assert PG.down_access("M7", 271.648, 326.430, .432)
    assert .016 < 326.646-326.624 < .027
    assert not H.access(271.648, 326.430)
    assert not H.access(271.648, 326.720)  # M6 first track 326.560 is only 48 nm from VDD
    assert not H.access(271.648, 326.752)  # 24 nm at the ends
    assert not H.access(271.649, 326.784)  # off-grid
    assert H.access(4.768, 326.784)  # M7 at 72 nm clearance
    assert not H.access(4.704, 326.784)
    assert H.access(271.648, 326.784)


def test_sibling_and_macro():
    raw = fixture()
    pins(raw, H.TYPES[0]).append(dict(name="peer", dir="in", kind="ctl", layer="M7",
                                      xy_um=[271.648, 327.04]))
    out, report = H.prepare(raw)
    y = report["after_um"][1]
    assert abs(y-327.04) >= .504
    assert all(pins(out, t)[0]["xy_um"][1] == y for t in H.TYPES)
    raw["partition_types"][H.TYPES[-1]]["hard_cores"] = [
        dict(origin_um=[271, 320], outline_um=[1, 12])]
    with pytest.raises(ValueError, match="no common"):
        H.prepare(raw)


@pytest.mark.parametrize("patch", [dict(layer="M6"), dict(dir="in"), dict(xy_um=[271.648, 326.431])])
def test_mismatch(patch):
    raw = fixture()
    pins(raw, H.TYPES[2])[0].update(patch)
    with pytest.raises(ValueError):
        H.prepare(raw)


def test_bad_parent(monkeypatch):
    monkeypatch.setattr(H, "pin_rect", lambda *args: [0]*4)
    with pytest.raises(ValueError, match="parent pin mismatch"):
        H.prepare(fixture())


def test_never_overwrite(monkeypatch, tmp_path):
    plan = tmp_path / "input.json"
    data = json.dumps(fixture())
    plan.write_text(data)
    monkeypatch.setattr(sys, "argv", ["test", str(plan), str(plan)])
    with pytest.raises(FileExistsError):
        H.main()
    assert plan.read_text() == data
