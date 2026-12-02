"""S81-LINKCLK 12-02: core bumps reassigned from a fitted VDDPHY domain's freed band (die_trial.band_core_bumps / bump_grid)
and the phy_ir single-supply vehicle plan (no foreign-frame domains)."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as D


def plan(domains):
    return SimpleNamespace(W=3000.0, H=3000.0, die=dict(pg=dict(domains=domains, bumps={"pitch_um": 150.0}), io=[], channels=[]))


DOM = dict(name="phy_t", nets=["VDDPHY", "VSS"], rect_um=[0, 0, 100, 100], io=["w"], bumps=dict(rect_um=[0, 0, 100, 100], pitch_um=45.0),
           core_band_bumps=dict(origin_um=[10.0, 205.0], counts=[3, 3], pitch_um=45.0, first_net="VDD",
                                rects_um=[[0, 200, 120, 300]]))


def test_band_bumps_parity_and_rect():
    out = D.band_core_bumps(plan([DOM]))
    assert sorted(out) == sorted([("VDD", 10.0, 205.0), ("VSS", 10.0, 250.0), ("VDD", 10.0, 295.0),
                                  ("VSS", 55.0, 205.0), ("VDD", 55.0, 250.0), ("VSS", 55.0, 295.0),
                                  ("VDD", 100.0, 205.0), ("VSS", 100.0, 250.0), ("VDD", 100.0, 295.0)])


def test_band_bumps_exclude_and_rect_filter():
    d = json.loads(json.dumps(DOM))
    d["core_band_bumps"]["rects_um"] = [[0, 200, 60, 260]]
    d["core_band_bumps"]["exclude_um"] = [[0, 200, 20, 215]]
    out = D.band_core_bumps(plan([d]))
    assert ("VDD", 10.0, 205.0) not in out and ("VSS", 10.0, 250.0) in out and all(x <= 60 and y <= 260 for _, x, y in out)


def test_no_key_no_change_and_bump_grid_includes_band():
    base = D.bump_grid(plan([dict(DOM, core_band_bumps=None)]), [])
    assert D.band_core_bumps(plan([dict(DOM, core_band_bumps=None)])) == []
    with_band = D.bump_grid(plan([DOM]), [])
    assert set(with_band) - set(base) == set(D.band_core_bumps(plan([DOM])))   # band sites survive an IO window over them
    io = [dict(rect_um=[0, 190, 130, 310])]
    assert set(D.band_core_bumps(plan([DOM]))) <= set(D.bump_grid(plan([DOM]), io))


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
    print("ok")
