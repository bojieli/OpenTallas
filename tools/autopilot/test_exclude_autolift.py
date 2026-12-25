"""exclude_autolift: a row lifts only when a signed record of the unit sits on a database that was not signed when it was excluded."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exclude_autolift as X

ROWS = ["# h", "QC\ta\tstale AUTOLIFT:aaaaaaaaaaaa,bbbbbbbbbbbb", "QC\tb\tstale AUTOLIFT:cccccccccccc", "QC\tc\tno marker", "QC\td\tx AUTOLIFT:dddddddddddd"]


def test_lift_only_on_a_new_database():
    new, gone = X.lift(ROWS, {"a": {"aaaaaaaaaaaa"}, "b": {"cccccccccccc", "eeeeeeeeeeee"}, "c": {"ffffffffffff"}})
    assert gone == [("QC", "b")] and "QC\tb\tstale AUTOLIFT:cccccccccccc" not in new and len(new) == 4
    assert X.lift(ROWS, {})[1] == []


def test_lift_on_ok_needs_an_approved_signed_database():
    rows = ["QC\ta\tstale LIFT-ON-OK", "QC\tb\tstale LIFT-ON-OK"]
    ok = {("QC", "a"): {"aaaaaaaaaaaa"}}
    new, gone = X.lift(rows, {"a": {"bbbbbbbbbbbb"}, "b": {"cccccccccccc"}}, ok)
    assert gone == [] and len(new) == 2                                   # a signed record alone is not enough
    new, gone = X.lift(rows, {"a": {"aaaaaaaaaaaa"}, "b": {"cccccccccccc"}}, ok)
    assert gone == [("QC", "a")]


def test_a_unit_is_found_through_the_plan_refs_not_the_record_top():                    # 12-09: hd_spn / ot_s81hd_spn_strip
    c = {"signed_records": [{"top": "ot_s81hd_spn_strip", "odb_sha": "1bd3fd857837" + "0" * 52, "path": "/k/so_out/signoff.json"}],
         "plans": {"h": {"excluded_known_defect": {"hd_spn": ["epyc7:/k/so_out/signoff.json SIGNED-NO-TAG"]}}}}
    assert X.signed_dbs_by_unit(c)["hd_spn"] == {"1bd3fd857837"}


def test_a_kit_record_without_odb_sha_takes_its_database_from_record_db():
    c = {"signed_records": [{"top": "u1", "path": "/k/signoff.json", "store_id": "ab" * 32}]}
    assert X.signed_dbs_by_unit(c) == {}
    assert X.signed_dbs_by_unit(c, {"ab" * 6: "cd" * 32}) == {"u1": {"cd" * 6}}
