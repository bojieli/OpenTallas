"""KV-TAPS 11-29: ADV-XTAP-PAIR must never read as a pass when it judged nothing (core8n: 0 of 0 judged while cross-tap hold was -130..-371 ps)."""
import adv_xtap_pair as XP


RAW = {"partition_types": {"T": {"outline_um": [100.0, 100.0], "clock": {"tap_mode": "explicit", "taps": []}}}}


def test_empty_input_is_not_judged_not_pass():
    out = XP.findings(RAW, None, cache={})
    assert len(out) == 1 and "NOT JUDGED" in out[0] and "NOT a pass" in out[0]
    assert "0 types judged" in out[0] and "summary:" not in out[0]


def test_no_cache_at_all_is_not_judged(monkeypatch=None):
    out = XP.findings(RAW, None, cache=None)
    assert "NOT JUDGED" in out[-1]


def test_census_for_other_type_is_not_judged():
    out = XP.findings(RAW, None, cache={"xtap_pairs": {"OTHER": {"die_um": [1, 1], "pairs": []}}})
    assert "NOT JUDGED" in out[-1]
