"""OWNER 12-07: tile-composed types leave the signed total; they are listed on a separate provisional line."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count_hourly as CH


def cache():
    return {"plans": {"s": {"die": "s81", "plan_types": {"col_a__cl1": "m1", "col_b__cl2": "m2"},
                            "signed_types": {"col_a__cl1": ["h:/a/signoff.json ABUTMENT t"], "col_b__cl2": ["h:/b/signoff.json"]},
                            "signed_designs": {}, "abutment_credited": {"col_a__cl1": ["t"]}}}}


def test_composed_is_outside_the_total_and_on_its_own_line():
    row = CH.rate_row(cache(), "2026-12-07 08:00")
    assert row.startswith("2026-12-07 08:00 1 s81=0+1t ") and " any=1 " in row and " provisional=s81:1" in row
    assert CH.headline(row) == ("signed 1 (current plan; no any-plan total is published, R55 F6) | deferred re-sign 0 | retired-plan 0 "
                                "| provisional tile-composed 1 (s81 1), not counted")


def test_census_lists_it_apart():
    c = CH.explorer_census(cache(), [])
    die = c["dies"]["s81"]
    assert [x["name"] for x in die["current"]] == ["col_b__cl2"] and [x["name"] for x in die["provisional"]] == ["col_a__cl1"]
    assert (c["summary"]["current"], c["summary"]["any"], c["summary"]["tile_composed"]) == (1, 1, 1)


def test_a_record_of_its_own_ends_the_provisional_state():
    u = dict(die="s81", element="col_a__cl1", kind="t", odb_sha="o", src="AUTO-EXPORT h:/p/signoff/signoff.json")
    got, credited = CH.credit_archived(cache(), [u], {}, [], [], alias={})
    if CH.DIGEST_NAME.search("col_a__cl1"):
        assert [t for _, t, _ in credited] == ["col_a__cl1"] and CH.composed_by_die(got) == {}
