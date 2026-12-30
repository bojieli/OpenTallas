"""GEOM-STATION-IN-CORE judges every bit site, not only the stage's group point (12-30, svc_lo rs t7 ft2 reg 9: 10 of 277 bit sites in a core)."""
import json

import plan_gate_pre as G


def plan(tmp_path, sites, name="p.json", kind="ft_slots", exc=None, face=False):
    row = {"name": "ft2", "conn": "c1", "regs_um": [[5.0, 5.0]]}              # the group point is well outside the core
    row["face_bit_sites_um" if face else "bit_sites_um"] = sites if face else [sites]
    t = {"outline_um": [100, 100], kind: [row], "hard_cores": [{"inst": "u", "origin_um": [20, 20], "outline_um": [10, 10]}]}
    if exc:
        t["station_in_core_exceptions"] = exc
    f = tmp_path / name
    f.write_text(json.dumps({"partition_types": {"ty": t}}))
    return f


def fails(*a, **k):
    return [x for x in G.check_geom(*a, **k) if x.startswith("FAIL GEOM-STATION-IN-CORE")]


def test_one_bit_in_the_core_is_refused(tmp_path):
    got = fails(plan(tmp_path, [[5, 5], [25, 25], [40, 40]]))
    assert len(got) == 1 and "ft_slots[0:ft2].bit_sites_um[0]: 1 of 3 bit sites inside hard core u" in got[0]


def test_the_cell_counts_not_its_corner(tmp_path):
    assert fails(plan(tmp_path, [[19.0, 25]]))                                  # corner outside, the 1.404 um cell reaches in
    assert fails(plan(tmp_path, [[18.5, 25], [30.0, 25], [25, 19.73]])) == []   # clear of it, or only touching


def test_internal_station_and_face_bank(tmp_path):
    assert fails(plan(tmp_path, [[25, 25]], kind="internal_stations"))
    assert "internal_stations[0:c1].face_bit_sites_um:" in fails(plan(tmp_path, [[25, 25]], kind="internal_stations", face=True))[0]


def test_baseline_tolerates_the_same_bits_only(tmp_path):
    base = plan(tmp_path, [[25, 25], [5, 5]], name="base.json")
    assert fails(base, baseline=base) == []
    assert fails(plan(tmp_path, [[25, 25], [26, 25]]), baseline=base)
    assert fails(base, baseline=base, strict_cores=True)


def test_exception_and_scope(tmp_path):
    p = plan(tmp_path, [[25, 25]], exc=[{"site": "ft_slots[0:ft2].bit_sites_um[0]", "core": "u", "reason": "seen in the counted db"}])
    out = G.check_geom(p)
    assert not [x for x in out if x.startswith("FAIL")] and not [x for x in out if "UNUSED" in x]
    q = plan(tmp_path, [[25, 25]], name="q.json")
    assert fails(q, scope={"other"}) == []
