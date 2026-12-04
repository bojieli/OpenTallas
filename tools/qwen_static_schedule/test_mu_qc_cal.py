"""KV-CAL-B: the compute-die calendar of the KV image of record, its cross-die check and mutants."""
import importlib.util

import pytest

from tools.qwen_static_schedule import mu_calendar as M
from tools.qwen_static_schedule import mu_opcal as O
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


def _rtl_leaf_frame_times(cal, pb):
    """the RTL leaf's own contract (qfd_sys_face_mu_dhuser OPSEG): ROM time 0 = the latency user's first stage-1 h_start
    (the anchor edge), an entry starts on t_rom + 1; decoded from the ROM words, independent of how they were built"""
    anchor = min(S for S, u, stg, f, n, src, fl in pb["starts"] if src == "face" and stg == 1)
    words = O.rom_words(cal, O.leaf_list(cal, pb))
    n = (words[0] >> 22) & 0xFFF
    return sorted(((((w >> 19) & 0x3FFFFF) + 1 + anchor) % cal["H"], (w >> 41) & 3, (w >> 43) & 63) for w in words[1:n + 1])


@pytest.mark.parametrize("which", ["record", "candidate"])
def test_leaf_rom_is_anchored_on_the_latency_users_l0_start(data, which):
    cal = Q.build(data) if which == "record" else Q.successor(data)[0]
    pb = O.playback(cal)
    want = sorted((S % cal["H"], u, stg) for S, u, stg, f, n, src, fl in pb["starts"] if src == "leaf")
    assert _rtl_leaf_frame_times(cal, pb) == want


@pytest.mark.parametrize("which", ["record", "candidate"])
def test_rtl_bench_event_time_zero_is_the_leaf_anchor(data, which):
    """the bench calibration (K, C) = (0, C_CAL) needs the latency user's L0 start on event S0, the first start it plays"""
    spec = importlib.util.spec_from_file_location("mu_opseg_bench", Q.ROOT / "rtl/test/mu_qwen_seq/mu_opseg_bench.py")
    B = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(B)
    cal = Q.build(data) if which == "record" else Q.successor(data)[0]
    pb, L, face, starts, res = B.model(cal, 2, B.S0 + cal["H"] + 30000)
    assert (starts[0][0], starts[0][1], starts[0][2]) == (B.S0, 0, 1)
    assert face[0][0] == B.S0 and face[0][2] == 1
