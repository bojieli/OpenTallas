"""BAY-MAP gate: a wrong or missing free-bay map is an error in `die_trial.py kit --bay-maps` (DIE-HEAD 12-24)."""
import json
import sys
from pathlib import Path

import pytest

DP = Path(__file__).resolve().parent
sys.path.insert(0, str(DP))
import bay_map_gate as G  # noqa: E402

COUNTED = "330d23dd4a94" + "0" * 52
OLD = "1eb5e129" + "0" * 56


class M:
    def __init__(self, sha, warning=None):
        self.path = "m.json"
        self.d = {"source": {"sha256": sha}, "stats": ({"warning": warning} if warning else {})}


def test_a_map_from_the_counted_db_passes_with_a_full_sha_or_a_prefix():
    assert G.check({"hd_tile": M(COUNTED)}, {"hd_tile"}, {"hd_tile": COUNTED}) == (1, [])
    assert G.check({"hd_tile": M(COUNTED[:12])}, {"hd_tile"}, {"hd_tile": COUNTED}) == (1, [])


def test_a_map_built_from_another_db_is_refused():
    n, bad = G.check({"hd_tile": M(OLD)}, {"hd_tile"}, {"hd_tile": COUNTED})
    assert n == 1 and len(bad) == 1 and "1eb5e1290000" in bad[0] and "330d23dd4a94" in bad[0]
    assert G.check({"hd_tile": M("")}, {"hd_tile"}, {"hd_tile": COUNTED})[1]          # no source sha at all
    assert G.check({"hd_tile": M("330d")}, {"hd_tile"}, {"hd_tile": COUNTED})[1]       # a prefix shorter than 12 hex is no proof


def test_a_placed_counted_type_without_a_map_is_refused_unless_waived():
    n, bad = G.check({}, {"hd_lep0N"}, {"hd_lep0N": COUNTED})
    assert n == 1 and len(bad) == 1 and "no bay map" in bad[0]
    assert G.check({}, {"hd_lep0N"}, {"hd_lep0N": COUNTED}, waived={"hd_lep0N"}) == (1, [])


def test_types_the_tally_does_not_count_are_not_judged():
    assert G.check({}, {"other"}, {"hd_tile": COUNTED}) == (0, [])


def test_a_map_whose_obstructions_were_dropped_is_refused():
    w = "database holds 5751 obstructions, none on M2-M7 in the written DEF"
    n, bad = G.check({"hd_tile": M(COUNTED, w)}, {"hd_tile"}, {"hd_tile": COUNTED})
    assert len(bad) == 1 and "5751 obstructions" in bad[0]
    assert G.check({"hd_tile": M(COUNTED, "unrelated note")}, {"hd_tile"}, {"hd_tile": COUNTED})[1] == []


def _files(tmp_path, maps):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partitions": [{"name": "u1", "type": "hd_tile"}, {"name": "u2", "type": "hd_lep0N"}, {"name": "u3", "type": "free"}]}))
    tally = tmp_path / "t.tsv"
    tally.write_text("# STAGE1-TALLY\ndie\tunit\todb_sha256\nHEAD\thd_tile\t%s\nHEAD\thd_lep0N\t%s\nQC\tfree\t%s\n" % (COUNTED, COUNTED, COUNTED))
    return plan, tally


def test_gate_stops_the_kit_on_wrong_and_missing_maps_and_do_not_count_only_reports(tmp_path, capsys):
    plan, tally = _files(tmp_path, None)
    with pytest.raises(SystemExit):
        G.gate({"hd_tile": M(OLD)}, plan, tally, "HEAD")
    rec = G.gate({"hd_tile": M(OLD)}, plan, tally, "HEAD", do_not_count=True)
    assert rec["status"] == "FAIL" and len(rec["refused"]) == 2          # hd_tile wrong sha, hd_lep0N no map
    wf = tmp_path / "w.txt"
    wf.write_text("# no map for it\nhd_lep0N\n")
    rec = G.gate({"hd_tile": M(COUNTED)}, plan, tally, "HEAD", waiver_path=wf)
    assert rec["status"] == "PASS" and rec["judged"] == 2 and rec["waived"] == ["hd_lep0N"]
    with pytest.raises(SystemExit):
        G.gate({"hd_tile": M(COUNTED)}, plan, None, "HEAD")           # no tally: not silently unchecked
    assert G.gate({"hd_tile": M(COUNTED)}, plan, None, None, do_not_count=True)["status"] == "UNCHECKED"


def test_die_trial_kit_runs_the_gate_right_after_the_maps_are_loaded():
    src = (DP / "die_trial.py").read_text()
    i = src.index('globals()["BAY_MAPS"] = clock_free_bays.load_maps(a.bay_maps)')
    assert "import bay_map_gate" in src[i:i + 400]
    assert "bay_map_gate.gate(BAY_MAPS, a.plan, a.abstract_tally, a.abstract_die, a.bay_map_waiver, a.do_not_count)" in src[i:i + 400]
    assert 'meta["bay_map_gate"]' in src and '"--bay-map-waiver"' in src


def test_a_real_baymap_object_is_judged_by_its_header(tmp_path):
    import clock_free_bays as C
    d = {"schema": C.SCHEMA, "type": "hd_tile", "site_nm": 10, "body_nm": [1, 1], "outline_nm": [0, 0, 100, 100], "rows": [],
         "source": {"sha256": OLD, "path": "x.odb"}, "stats": {}}
    assert G.check({"hd_tile": C.BayMap(d, "m")}, {"hd_tile"}, {"hd_tile": COUNTED})[1]
    d["source"]["sha256"] = COUNTED
    assert G.check({"hd_tile": C.BayMap(d, "m")}, {"hd_tile"}, {"hd_tile": COUNTED}) == (1, [])
