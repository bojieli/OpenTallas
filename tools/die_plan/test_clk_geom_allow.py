import clk_geom_diff as C


def dump(tokens, pins="a/CLK b/Y"):
    return dict(nets={"ck": dict(sig="CLOCK", length=3, types="64", tokens=tokens)}, pins={"ck": pins}, insts={}, missing=set(), header="#")


def test_declared_seam_net_may_change_wire_only():
    assert C.diff(dump("x"), dump("y"))["verdict"] == "FAIL"
    r = C.diff(dump("x"), dump("y"), allow={"ck"})
    assert r["verdict"] == "PASS" and r["allowed_wire"] == ["ck"]
    assert C.diff(dump("x"), dump("y", pins="a/CLK c/Y"), allow={"ck"})["verdict"] == "FAIL"
    assert C.diff(dump("x"), dump(""), allow={"ck"})["verdict"] == "FAIL"
    assert C.diff(dump("x"), dump("y"), allow={"other"})["verdict"] == "FAIL"
