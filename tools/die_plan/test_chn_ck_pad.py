from pathlib import Path

HERE = Path(__file__).resolve().parent


def test_hook_is_opt_in_last_and_staged():
    post = (HERE / "cts_post.tcl").read_text()
    assert post.index("chn_ck_pad.tcl") > post.index("rck_balance.tcl")
    assert post.index("chn_ck_pad.tcl") < post.index("ot_pg_connect_all cts_post")
    assert 'OT_S81_CHN_CK_PAD) ne "1"} { return }' in (HERE / "chn_ck_pad.tcl").read_text()
    gen = (HERE / "gen_phys.py").read_text()
    assert 'with_name("chn_ck_pad.tcl")' in gen and "export OT_S81_CHN_CK_PAD = 1" in gen
