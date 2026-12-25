import sys, pathlib
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import die_trial as DT

PLAN = {"partitions": [{"name": "host_w"}, {"name": "host_e"}, {"name": "host_nstrip"}, {"name": "ctl0"}]}
FEED = {"root": "host", "parent": {"host": None, "ctl": "host"}}


def rm(**kw):
    m = {"host_w": "host", "host_e": "host", "host_nstrip": "host", "ctl0": "ctl"}
    m.update(kw)
    return {"part_region": m}


def test_a_complete_input_passes_and_a_dme_only_region_is_accepted():
    DT.check_region_feed(PLAN, rm(), FEED)
    DT.check_region_feed(PLAN, rm(), FEED, ["ctl"])


def test_host_e_case_regions_missing_from_the_feed_tree_stop_the_kit():
    with pytest.raises(SystemExit) as e:                         # kit 2f: host_w, host_e, host_nstrip all map to 'host_e'; the feed has only 'host'
        DT.check_region_feed(PLAN, rm(host_w="host_e", host_e="host_e", host_nstrip="host_e"), FEED)
    assert "regions not in the feed tree: ['host_e']" in str(e.value)


def test_a_region_of_a_part_not_in_the_plan_is_not_checked_like_build_link_fishbone():
    m = rm()
    m["part_region"]["gone_part"] = "nowhere"                    # build_link_fishbone only boxes parts that are in the plan
    DT.check_region_feed(PLAN, m, FEED)


def test_a_part_without_a_region_stops_the_kit():
    m = rm()
    del m["part_region"]["ctl0"]
    with pytest.raises(SystemExit) as e:
        DT.check_region_feed(PLAN, m, FEED)
    assert "plan parts without a region: ['ctl0']" in str(e.value)


def test_a_dme_only_name_that_is_no_region_stops_the_kit():
    with pytest.raises(SystemExit) as e:
        DT.check_region_feed(PLAN, rm(), FEED, ["ctl", "ctl_typo"])
    assert "not regions: ['ctl_typo']" in str(e.value).replace("that are not regions", "not regions")


def test_only_five_names_are_shown_and_all_are_counted():
    plan = {"partitions": [{"name": "p%d" % i} for i in range(8)]}
    with pytest.raises(SystemExit) as e:
        DT.check_region_feed(plan, {"part_region": {"p%d" % i: "r%d" % i for i in range(8)}}, FEED)
    assert "(+3 more, 8 in all)" in str(e.value) and "r5" not in str(e.value)
