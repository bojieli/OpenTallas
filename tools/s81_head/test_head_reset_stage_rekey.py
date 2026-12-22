"""head_reset_stage_rekey: stage / local reset names follow the physical relay through a reset tree re-solve."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import head_reset_stage_rekey as K  # noqa: E402


def R(xy, depth, kind="pad"):
    return dict(xy=tuple(xy), depth=depth, kind=kind)


OLD = {"rst_rl_10": R((100, 100), 5), "rst_rl_11": R((200, 100), 5), "rst_rl_12": R((300, 100), 6, "tap"),
       "rst_rl_13": R((400, 100), 6)}
# re-solve: 10 and 11 swap index, 12 becomes 20, 13 is gone; 21/22 are the depth-6 pad candidates near its old site
NEW = {"rst_rl_10": R((200, 100), 5), "rst_rl_11": R((100, 100), 5), "rst_rl_20": R((300, 100), 6, "tap"),
       "rst_rl_12": R((900, 900), 4), "rst_rl_21": R((410, 100), 6), "rst_rl_22": R((405, 100), 6),
       "rst_rl_23": R((401, 100), 5)}


def clock():
    return {"landing_reader_start": {"branches": {"a_i": {"stages": [dict(xy_um=[90, 90], raw_reset="rst_rl_10")]}}},
            "landing_writer_start": {"branches": {"b_o": {"stages": [dict(xy_um=[1, 1], raw_reset="rst_rl_11"),
                                                                     dict(xy_um=[2, 2], raw_reset="rst_rl_12")]}}},
            "landing_status_input_stages": {"agg": {"r0": [dict(xy_um=[3, 3], raw_reset="rst_rl_13"), dict(xy_um=[4, 4])]}},
            "landing_local_resets": [dict(name="k0", raw="rst_rl_12", xy_um=[5, 5], consumers=["u"])]}


def names(c):
    return [s[k] for _, s, k in K.rows(c)]


def test_same_relay_gets_its_new_name_even_when_the_old_name_still_exists():
    c = clock()
    ch = K.rekey(c, set(), OLD, NEW)
    # rst_rl_10 / _11 / _12 all still exist in NEW, at another site or depth: a name test alone would keep them
    assert names(c) == ["rst_rl_11", "rst_rl_10", "rst_rl_20", "rst_rl_22", "rst_rl_20"]
    assert [r[3] for r in ch] == ["same relay"] * 3 + ["other relay", "same relay"]


def test_every_row_keeps_site_or_at_least_depth_and_kind():
    c0, c = clock(), clock()
    K.rekey(c, set(), OLD, NEW)
    for a, b in zip(names(c0), names(c)):
        assert (OLD[a]["depth"], OLD[a]["kind"]) == (NEW[b]["depth"], NEW[b]["kind"])


def test_fallback_skips_exported_relays_and_never_changes_depth():
    c = clock()
    ch = K.rekey(c, {"rst_rl_22"}, OLD, NEW)
    assert names(c)[3] == "rst_rl_21"          # 22 is nearer but exported; 23 is nearest but depth 5
    assert [r for r in ch if r[3] == "other relay"][0][4] == 10.0


def test_unchanged_tree_is_a_no_op():
    c = clock()
    assert K.rekey(c, set(), OLD, copy.deepcopy(OLD)) == [] and c == clock()


def test_second_run_is_a_no_op():
    c = clock()
    K.rekey(c, set(), OLD, NEW)
    d = copy.deepcopy(c)
    assert K.rekey(d, set(), NEW, NEW) == [] and d == c


def test_wrong_old_plan_and_missing_depth_fail_closed():
    c = clock()
    c["landing_local_resets"][0]["raw"] = "rst_rl_99"
    with pytest.raises(ValueError, match="not a relay of the OLD tree"):
        K.rekey(c, set(), OLD, NEW)
    with pytest.raises(ValueError, match="no relay of depth 6"):
        K.rekey(clock(), set(), OLD, {k: v for k, v in NEW.items() if not (v["depth"] == 6 and v["kind"] == "pad")})


def test_cli_refuses_to_overwrite_an_input(tmp_path):
    p = tmp_path / "a.json"
    p.write_text("{}")
    with pytest.raises(SystemExit):
        K.main([str(p), str(p), "t", "--out", str(p)])


def test_same_site_at_another_depth_or_kind_is_not_the_same_relay():
    """PR-REVIEW 12-22: "same relay" = site AND depth AND kind.  A relay of the new tree on the old site but one level
    deeper, or of the tap kind, is another relay: the row goes to the nearest one of its own depth and kind."""
    for other in R((100, 100), 6), R((100, 100), 5, "tap"):
        old = {"rst_rl_1": R((100, 100), 5)}
        new = {"rst_rl_7": other, "rst_rl_8": R((150, 100), 5)}
        c = {"landing_local_resets": [dict(name="k0", raw="rst_rl_1", xy_um=[5, 5], consumers=["u"])]}
        ch = K.rekey(c, set(), old, new)
        assert names(c) == ["rst_rl_8"] and ch[0][3] == "other relay" and ch[0][4] == 50.0
