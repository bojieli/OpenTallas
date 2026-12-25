"""R73 follow-up (12-16): a sign-off that exits normally but leaves an unreadable or partial signoff.json is a measurement gap, so its
clean timing tables can never reach finish(0, "PASS").  These tests fail on main before the fix (measurement_gap returned '')."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage2_close as S2  # noqa: E402


def _tables(so):
    (so / "tt").mkdir(parents=True)
    (so / "ff").mkdir()
    (so / "tt" / "ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\na/D\t120.0\n")
    (so / "ff" / "ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n")


def test_truncated_record_is_a_gap(tmp_path):
    _tables(tmp_path)
    (tmp_path / "signoff.json").write_text('{"verdict": "SIGNED", "checks": {"short_scan": {"verd')
    assert "unreadable" in S2.measurement_gap(tmp_path)
    assert S2.short_fail(tmp_path) == 0                                             # no crash; the gap is what blocks


def test_non_object_record_is_a_gap(tmp_path):
    _tables(tmp_path)
    (tmp_path / "signoff.json").write_text("[]")
    assert "not a record" in S2.measurement_gap(tmp_path)
    assert S2.short_fail(tmp_path) == 0


def test_record_path_that_cannot_be_read_is_a_gap(tmp_path):
    _tables(tmp_path)
    (tmp_path / "signoff.json").mkdir()
    assert "unreadable" in S2.measurement_gap(tmp_path)


def test_timing_tables_without_a_record_are_a_gap(tmp_path):
    _tables(tmp_path)
    assert "never written" in S2.measurement_gap(tmp_path)


def test_clean_tables_read_as_passing_so_only_the_gap_blocks(tmp_path):
    _tables(tmp_path)
    ff, tt = S2.read_signoff(tmp_path)
    assert S2.classify(ff, tt)["passed"]                                            # the tables alone would PASS ...
    (tmp_path / "signoff.json").write_text("{not json")
    assert S2.measurement_gap(tmp_path, 0) != ""                                    # ... the final check now refuses it


def test_a_full_record_and_no_signoff_at_all_are_unchanged(tmp_path):
    _tables(tmp_path)
    (tmp_path / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "checks": {"short_scan": {"verdict": "PASS"}},
                                                       "internal_hold": {"complete": True, "violators": 0}}))
    assert S2.measurement_gap(tmp_path, 0) == ""
    assert S2.measurement_gap(tmp_path / "none") == ""                             # no sign-off of its own at all: nothing to judge


def test_nested_non_objects_are_gaps_not_crashes(tmp_path):
    for rec, word in (({"checks": []}, "checks"), ({"internal_hold": "incomplete"}, "internal_hold"),
                      ({"checks": {"short_scan": "PASS"}}, "short_scan")):
        (tmp_path / "signoff.json").write_text(json.dumps(rec))
        assert word in S2.measurement_gap(tmp_path, 0)
    (tmp_path / "signoff.json").write_text(json.dumps({"checks": {"short_scan": {"verdict": "FAIL", "shorts": "many"}}}))
    assert S2.short_fail(tmp_path) == 1                                             # a FAIL with an unreadable count is still a FAIL


def test_dangling_link_and_unsearchable_dir_are_gaps(tmp_path):
    (tmp_path / "signoff.json").symlink_to(tmp_path / "gone.json")
    assert "unreadable" in S2.measurement_gap(tmp_path)
    so = tmp_path / "so"
    _tables(so)
    (so / "signoff.json").write_text("{}")
    so.chmod(0)
    try:
        assert S2.measurement_gap(so) != ""                                         # a root-owned 0700 container output
    finally:
        so.chmod(0o755)


def test_other_readers_tolerate_a_non_object_record(tmp_path):
    (tmp_path / "signoff.json").write_text("[]")
    assert S2.verdict_of(tmp_path) is None
    assert S2.killed_signoff(tmp_path, 137) == ""                                    # a gap for measurement_gap, not a kill and not a crash
    (tmp_path / "tt").mkdir()
    (tmp_path / "ff").mkdir()
    (tmp_path / "tt" / "ep_tt.tsv").write_text("")
    (tmp_path / "ff" / "ep_ff.tsv").write_text("")
    assert S2.matching_signoff(tmp_path, tmp_path / "x.odb", given=tmp_path) is None


def test_sign_off_log_without_a_record_is_a_gap(tmp_path):
    (tmp_path / "tt").mkdir()
    (tmp_path / "tt" / "sta.log").write_text("killed\n")
    assert "never written" in S2.measurement_gap(tmp_path)
