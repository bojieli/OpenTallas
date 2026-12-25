"""a host whose paused jobs hold more than 300 GB takes no new job"""
import ot_fairshare as F


def test_paused_memory_holds_and_releases():
    c = dict(F.DEFAULTS)
    big = {"epyc9": dict(mem_avail_gb=200, paused_mem_gb=600, other_paused_mem_gb=100)}
    text = F.hold_lines("", big, c)
    assert text.startswith("epyc9 ") and "700 GB held by paused" in text
    assert "epyc9" in F.hold_lines(text, {"epyc9": dict(mem_avail_gb=200, paused_mem_gb=280)}, c)
    assert "epyc9" not in F.hold_lines(text, {"epyc9": dict(mem_avail_gb=200, paused_mem_gb=200)}, c)
    assert not F.hold_lines("", {"epyc9": dict(mem_avail_gb=200, paused_mem_gb=290)}, c)
