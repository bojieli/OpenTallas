"""KV-CAL-B: the compute-die calendar of the KV image of record, its cross-die check and mutants."""
import pytest

from tools.qwen_static_schedule import mu_calendar as M
from tools.qwen_static_schedule import mu_qc_cal as Q


@pytest.fixture(autouse=True)
def _restore_phase():
    ph, end = dict(M.KV_PHASE), M.KV_ATT_END
    yield
    M.KV_PHASE.clear()
    M.KV_PHASE.update(ph)
    M.KV_ATT_END = end


@pytest.fixture
def data():
    return Q.load()


def test_calendar_plays_the_kv_image_frame(data):
    cal = Q.build(data)
    fails, rec = Q.check(cal, data)
    assert fails == []
    assert (cal["frame_tokens"], cal["H"], cal["T"]) == (5, 1467195, 293439)
    assert rec["filler_first_starts"] == [286734, 873612, 1460490]
    assert rec["gap_words_equal"] == 144 and rec["layer_commands_checked"] == 288 * 14
    assert any("unit collision on su" in x for x in Q.check_unit_windows(cal, 1627))     # recorded FAIL of the frame of record


@pytest.mark.parametrize("name", sorted(Q.MUTANTS))
def test_mutant_refused(data, name):
    fails, _ = Q.mutant(name, data)
    assert any(Q.MUTANTS[name] in f for f in fails), fails


def test_frame_of_record_attention_window_disagrees_with_the_link_calendar(data):
    fails, rec = Q.check_link(Q.build(data), data)
    assert rec["o_proj_issue"] < rec["kv_result_visible"] and fails


def test_candidate_link_frame(data):
    cal, d2 = Q.successor(data)
    assert Q.full_check(cal, d2)[0] == [] and Q.check_link(cal, d2)[0] == []
    assert (cal["frame_tokens"], cal["H"], cal["T"]) == (5, 1467195, 293439)
    assert d2["gaps"] != data["gaps"]
