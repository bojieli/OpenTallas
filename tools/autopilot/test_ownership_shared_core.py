import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ownership as O  # noqa: E402


def core(die, item="core_x", pins=()):
    return dict(die=die, item=item, kind="core", module="core_x", modules=["core_x"], pin_ids=set(pins))


CACHE = dict(provenance_rule=O.PROV_RULE, signed_records=[dict(name="core_x", path="h:/r/signoff.json", versioned=True,
                                                               src_commit="a" * 40, flow_tag="flow-x")])


def test_record_clears_a_core_shared_by_two_dies():
    got = O.signed_items([core("s81"), core("s81_head")], CACHE, {})
    assert sorted(got) == [("s81", "core_x"), ("s81_head", "core_x")]


def test_two_pin_tables_in_one_die_still_need_the_pin_id():
    items = [core("s81", "core_x_a", ["aaaaaaaaaaaa"]), core("s81", "core_x_b", ["bbbbbbbbbbbb"])]
    assert O.signed_items(items, CACHE, {}) == {}
