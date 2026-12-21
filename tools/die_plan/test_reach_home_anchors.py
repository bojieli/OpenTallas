"""Regressions for the standalone R-REACH-2 anchor report."""
import copy
import hashlib
import json
from types import SimpleNamespace

import pytest

import reach_home_anchors as anchors
import reach_rules as reach


def fixture(face="E", direction="in", *, inset=12, along=200):
    def xy(distance, axis):
        return dict(E=[1000-distance, axis], W=[distance, axis],
                    N=[axis, 900-distance], S=[axis, distance])[face]

    inbound = direction == "in"
    p = xy(inset, along)
    reg = xy(300, 80)
    # The opposite endpoint is deliberately closer to the face.
    other = xy(1, 400)
    station = dict(conn="bus:ring", note="R-REACH-2 (RULEBOOK 11-13): route to reach_home router: 2 FIRM",
                   from_um=p if inbound else other, to_um=other if inbound else p,
                   regs_um=[reg, other] if inbound else [other, reg])
    station["launch" if inbound else "capture"] = "face:" + face
    return dict(outline_um=[1000, 900], buses=[dict(name="ring", dir=direction, face=face,
                                                      window_um=[150, 250], width=64)],
                reach_homes=[dict(name="router", rect_um=[400, 400, 600, 600], buses=["ring"])],
                internal_stations=[station])


@pytest.mark.parametrize("face", "NSEW")
@pytest.mark.parametrize("direction", ["in", "out"])
def test_direction_selects_station_endpoint_and_adjacent_register(face, direction):
    t = fixture(face, direction)
    before = copy.deepcopy(t)
    report = anchors.audit([("unit", t)])
    row, = report["rows"]
    assert not row["stale"] and row["window_gap_um"] == 0
    assert row["face_inset_um"] == 12 and row["extra_inset_um"] == 0
    assert row["min_to_window_um"] == 300 + 70
    assert row["planned_hop_um"] == 288 + 120
    assert not row["over_reach"] and t == before


@pytest.mark.parametrize("inset,extra", [(115.68, 103.68), (81.12, 69.12)])
def test_normal_drift_even_when_inside_window(inset, extra):
    row, = anchors.audit([("east", fixture(inset=inset))])["rows"]
    assert row["window_gap_um"] == 0 and row["stale"]
    assert row["extra_inset_um"] == row["normal_drift_um"] == extra


def test_t7_real_input_minimum_is_to_near_edge():
    t = fixture()
    t["outline_um"] = [1442.88, 1226.88]
    t["buses"][0]["window_um"] = [848.256, 1032.288]
    t["internal_stations"][0].update(from_um=[1430.88, 126.126], regs_um=[[1185.562, 126.126]])
    row, = anchors.audit([("t7", t)])["rows"]
    assert row["rebuilt_um"] == (1430.88, 940.272)
    assert row["window_gap_um"] == 722.13
    assert row["planned_hop_um"] == 245.318
    assert row["min_to_window_um"] == 979.448 and row["over_reach"]


def test_roundtrip_real_generator():
    t = fixture()
    t["reach_homes"][0].update(rect_um=[50, 100, 150, 300], buses=["*"])
    t["internal_stations"] = []
    t["contents"] = [dict(inst="u_mem", origin_um=[300, 100], outline_um=[450, 400])]
    plan = SimpleNamespace(types={"u": t}, parts={}, ports={})
    assert reach.fix_barrier(plan, t, "u")["added"]
    row, = anchors.audit(plan.types.items())["rows"]
    assert row["anchor_um"] == list(row["rebuilt_um"]) and not row["stale"]


def test_clearance_projection_is_not_stale():
    t = fixture()
    t["contents"] = [dict(inst="u_mem", origin_um=[985, 100], outline_um=[15, 200])]
    t["internal_stations"][0]["from_um"] = [980.68, 200]
    row, = anchors.audit([("u", t)])["rows"]
    assert row["normal_drift_um"] == 0 and not row["stale"]


def test_unrelated_chains_ignored_and_incomplete_rows_classified():
    t = fixture()
    base, = t["internal_stations"]
    t["internal_stations"] = [dict(base, note="generic"), dict(base, conn="reg:a|reg:b"),
                              dict(base, launch="face:W"), dict(base, regs_um=[]),
                              dict(base, conn="bus:missing"), dict(base, from_um=[0, float("nan")])]
    report = anchors.audit([("u", t)])
    assert report["counts"]["checked"] == 0
    assert [r["station_index"] for r in report["unassessed"]] == [2, 3, 4, 5]


@pytest.mark.parametrize("types,status", [({}, 2), ({"u": fixture()}, 0),
                                          ({"u": fixture(along=50)}, 1)])
def test_cli_reports_coverage_and_hash(tmp_path, capsys, types, status):
    p = tmp_path / "plan.json"
    data = json.dumps(dict(partition_types=types)).encode()
    p.write_bytes(data)
    assert anchors.main([str(p)]) == status
    summary = json.loads(capsys.readouterr().out)
    assert summary["plan_sha256"] == hashlib.sha256(data).hexdigest()
    assert p.read_bytes() == data


def test_inside_window_mismatch_is_distinct_from_offset_and_reach():
    summary = anchors.audit([("west", fixture("W", along=192))])
    row, = summary["rows"]
    assert row["stale"] and row["drift"] == ["within_window_only"]
    assert not row["over_reach"]
    assert summary["counts"]["normal"] == summary["counts"]["outside_window"] == 0


def test_narrow_corner_window_clamps_both_axes():
    t = fixture("N", along=12)
    t["buses"][0]["window_um"] = [0, 10]
    row, = anchors.audit([("corner", t)])["rows"]
    assert row["window_gap_um"] == 2
    assert row["rebuilt_um"] == (12, 888)
    assert not row["stale"] and not row["drift"]


def test_ambiguous_bus_and_wrong_home_are_unassessed():
    t, u = fixture(), fixture()
    t["buses"].append(dict(t["buses"][0], face="W"))
    u["reach_homes"][0]["name"] = "other"
    report = anchors.audit([("a", t), ("b", u)])
    assert report["counts"]["unassessed"] == 2 and not report["rows"]


def test_truncated_cli_never_reports_a_partial_census(tmp_path, capsys):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(dict(partition_types={"u": fixture()}))[:-1])
    with pytest.raises(SystemExit) as error:
        anchors.main([str(p)])
    assert error.value.code == 2 and not capsys.readouterr().out


def test_baseline_recovers_rewritten_note_but_not_generic_buses(tmp_path, capsys):
    import gzip
    old = tmp_path / "old.json"
    new = tmp_path / "new.json.gz"
    t = fixture()
    old.write_text(json.dumps(dict(partition_types={"u": t})))
    chain, = t["internal_stations"]
    chain.pop("note")
    chain["regs_um"][0] = [300, 200]
    t["internal_stations"].insert(0, dict(chain, conn="bus:generic"))
    new.write_bytes(gzip.compress(json.dumps(dict(partition_types={"u": t, "v": fixture()})).encode()))
    assert anchors.main([str(new), "--baseline", str(old)]) == 1
    summary = json.loads(capsys.readouterr().out)
    assert summary["required_chains"] == 1
    assert summary["recovered_without_tag"] == [dict(type="u", bus="ring", station_index=1)]
    assert summary["counts"]["checked"] == 2 and summary["counts"]["over_reach"] == 1
    assert summary["plan_sha256"] == hashlib.sha256(new.read_bytes()).hexdigest()
    assert summary["baseline_sha256"] == hashlib.sha256(old.read_bytes()).hexdigest()


@pytest.mark.parametrize("copies", [0, 2])
def test_baseline_requires_unique_matching_chain_even_with_new_tags(tmp_path, capsys, copies):
    old, new = tmp_path / "old.json", tmp_path / "new.json"
    t = fixture()
    old.write_text(json.dumps(dict(partition_types={"u": t})))
    t["internal_stations"] *= copies
    new.write_text(json.dumps(dict(partition_types={"u": t, "added": fixture()})))
    assert anchors.main([str(new), "--baseline", str(old)]) == 2
    missing, = json.loads(capsys.readouterr().out)["unassessed"]
    assert missing["type"] == "u" and missing["bus"] == "ring"


@pytest.mark.parametrize("mode", ["empty", "ambiguous", "unmeasurable", "truncated"])
def test_bad_baseline_is_never_a_pass(tmp_path, capsys, mode):
    import gzip
    old, new = tmp_path / "old.json.gz", tmp_path / "new.json"
    t = fixture()
    new.write_text(json.dumps(dict(partition_types={"u": t})))
    if mode == "empty":
        t["internal_stations"] = []
    elif mode == "ambiguous":
        t["internal_stations"] *= 2
    elif mode == "unmeasurable":
        t["internal_stations"][0]["regs_um"] = []
    data = gzip.compress(json.dumps(dict(partition_types={"u": t})).encode())
    old.write_bytes(data[:-5] if mode == "truncated" else data)
    with pytest.raises(SystemExit) as error:
        anchors.main([str(new), "--baseline", str(old)])
    assert error.value.code == 2 and not capsys.readouterr().out


def test_changed_plan_cannot_get_a_receipt(tmp_path, capsys, monkeypatch):
    path = tmp_path / "plan.json"
    path.write_text(json.dumps(dict(partition_types={"u": fixture()})))
    read = anchors.types_in

    def changed(p):
        yield from read(p)
        p.write_text("{}")

    monkeypatch.setattr(anchors, "types_in", changed)
    with pytest.raises(SystemExit) as error:
        anchors.main([str(path)])
    assert error.value.code == 2 and not capsys.readouterr().out
