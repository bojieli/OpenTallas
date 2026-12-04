"""SIGNOFF-INTEG 12-03: a merged-DRC HOLD keyed INDEX:<die>/<element>/ (an export without a host directory) was matched by
nothing, so records whose latest merged DRC is FAIL stayed in the counts.  It holds exactly the records whose own latest
verdict is FAIL; another build of the element with a PASS stays counted."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import count_hourly as C  # noqa: E402
import release_tree_plan as R  # noqa: E402
import type_status as T  # noqa: E402

BAD, GOOD = "a" * 64, "b" * 64
RBAD, RGOOD = "c" * 64, "d" * 64


def coord(tmp_path, extra=""):
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    row = lambda o, r, v: "\t".join([o, r, "-", "s81_head", "hd_host_e", v, "585 new markers", "2026-12-01"]) + "\n"
    (lanes / "MERGED-DRC.tsv").write_text(row(BAD, RBAD, "FAIL") + row(GOOD, RGOOD, "PASS") + extra)
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "INDEX:s81_head/hd_host_e/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: hd_host_e: fails\t2026-12-01\n")
    return tmp_path


def index_lines():
    line = lambda r, o: "\t".join(["s81_head", "hd_host_e", "d", r, "/a", "/home/x/s81_head/hd_host_e__%s/6_final.odb" % o[:4], "1", o,
                                   "", "", "ARCHIVED-BOTH", "explorer"])
    return [line(RBAD, BAD), line(RGOOD, GOOD)]


def test_any_plan_count_holds_only_the_failing_record(tmp_path):
    assert C.dnc_held_units(coord(tmp_path), index_lines(), ledger=tmp_path / "none") == {RBAD}


def test_a_newer_pass_releases_it(tmp_path):
    c = coord(tmp_path, "\t".join([BAD, RBAD, "-", "s81_head", "hd_host_e", "PASS", "", "2026-12-02"]) + "\n")
    assert C.dnc_held_units(c, index_lines(), ledger=tmp_path / "none") == set()


def test_current_plan_credit_and_release_tree_use_the_same_match(tmp_path):
    c = coord(tmp_path)
    assert "odb:" + BAD in C.stop_rows(c)[1] and "odb:" + GOOD not in C.stop_rows(c)[1]
    recs = [dict(name=n, top="hd_host_e", generated=n, scan_host="intel1", path="/p/" + n, odb_sha=o, store_id=i)
            for n, o, i in (("bad", BAD, RBAD), ("good", GOOD, RGOOD))]
    kept, held = R.split_dnc(recs, R.dnc_rows(c / "lanes" / "COUNT-DO-NOT-COUNT.tsv"))
    assert [r["name"] for r in kept] == ["good"] and [r["name"] for r in held] == ["bad"]




def test_explorer_record_defects_marks_only_the_failing_record(tmp_path):
    spec = importlib.util.spec_from_file_location("record_defects", HERE.parent / "explorer" / "tools" / "record_defects.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    c = coord(tmp_path)
    (c / "signed-store").mkdir()
    got = m.defects(c, "\n".join(["head"] + index_lines()), C.dnc_held_units, set())
    assert [e["record"] for e in got.values()] == [RBAD]


@pytest.mark.parametrize("verdict", ["UNVERIFIABLE", "ERROR", None])
def test_only_a_measured_fail_is_held(tmp_path, verdict):
    c = coord(tmp_path)
    row = "\t".join([BAD, RBAD, "-", "s81_head", "hd_host_e", verdict or "", "x", "2026-12-01"]) + "\n"
    (c / "lanes" / "MERGED-DRC.tsv").write_text(row if verdict else "")
    assert C.dnc_held_units(c, index_lines(), ledger=tmp_path / "none") == set()
    assert C.stop_rows(c)[1] == [] or not [h for h in C.stop_rows(c)[1] if h.startswith("odb:")]
    recs = [dict(name="bad", top="hd_host_e", generated="g", scan_host="intel1", path="/p/bad", odb_sha=BAD, store_id=RBAD)]
    assert R.split_dnc(recs, R.dnc_rows(c / "lanes" / "COUNT-DO-NOT-COUNT.tsv"))[1] == []


@pytest.mark.parametrize("break_it", ["missing", "directory"])
def test_an_unreadable_ledger_counts_as_before(tmp_path, break_it):
    c = coord(tmp_path)
    ledger = c / "lanes" / "MERGED-DRC.tsv"
    ledger.unlink()
    if break_it == "directory":
        ledger.mkdir()
    assert C.merged_drc_gate.index_held(c / "lanes" / "COUNT-DO-NOT-COUNT.tsv", ledger) == set()
    assert C.dnc_held_units(c, index_lines(), ledger=tmp_path / "none") == set()
    assert not [h for h in C.stop_rows(c)[1] if h.startswith("odb:")]
    recs = [dict(name="bad", top="hd_host_e", generated="g", scan_host="intel1", path="/p/bad", odb_sha=BAD, store_id=RBAD)]
    assert R.split_dnc(recs, R.dnc_rows(c / "lanes" / "COUNT-DO-NOT-COUNT.tsv"))[1] == []
    spec = importlib.util.spec_from_file_location("record_defects", HERE.parent / "explorer" / "tools" / "record_defects.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    (c / "signed-store").mkdir()
    assert m.defects(c, "\n".join(["head"] + index_lines()), C.dnc_held_units, set()) == {}
