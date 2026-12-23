import json
import pathlib
import tempfile

import pytest

import check_pad_realised as C
import qc_pipe_pad_table as T
import r8

BASE = {"members": [{"id": "x[0:1]<-s@1", "sink": "u_t_0_0", "sink_port": "n_a", "pad": 12, "bound": 20, "landed": 20, "lane": "L"}]}


def test_row_adds_to_pad_only_and_records_provenance():
    o = T.build([BASE], [("u_t_0_0", "n_a", 2)], [dict(file="b", sha="abc")])
    m = o["members"][0]
    assert (m["pad"], m["bound"], m["landed"]) == (14, 20, 20)
    assert o["tool"] == T.TOOL and o["inputs"] == [dict(file="b", sha="abc")] and o["rows"][0]["add"] == 2


def test_own_output_is_refused_as_input():
    out = T.build([BASE], [("u_t_0_0", "n_a", 2)])
    with pytest.raises(ValueError, match="REFUSED_OWN_OUTPUT"):
        T.build([out], [("u_t_0_0", "n_a", 2)])   # 14 would become 16


def _setup(tmp, pad, rtl_mods, width=3, members=None):
    tab = tmp / "tab.json"
    tab.write_text(json.dumps({"members": members if members is not None else [dict(BASE["members"][0], pad=pad)]}))
    lat = tmp / "lat.json"
    lat.write_text(json.dumps({"buses": [{"lane": "L", "bus_in": "na_i00", "width": width}]}))
    rtl = tmp / "rtl"
    rtl.mkdir(exist_ok=True)
    txt = ""
    for name, depth, bits in rtl_mods:
        txt += f"module {name}(input wire na_i00);\n" + "\n".join(
            f"    ot_dp_dly #(.W(1), .D({depth})) u_pd{depth}_na_i00_{i} (.clk(clk), .d(a), .q(b));" for i in bits) + "\nendmodule\n"
    (rtl / "t.sv").write_text(txt)
    return tab, lat, rtl


def run(pad, mods, **kw):
    with tempfile.TemporaryDirectory() as d:
        return C.check(*[str(x) for x in _setup(pathlib.Path(d), pad, mods, **kw)])


def test_realised_passes():
    assert run(14, [("m", 14, range(3))]) == []


def test_depth_off_by_one_or_three_fails_by_name():
    assert any(x.startswith("DEPTH") for x in run(14, [("m", 13, range(3))]))
    assert any(x.startswith("DEPTH") for x in run(14, [("m", 15, range(3))]))
    assert any(x.startswith("DEPTH") for x in run(15, [("m", 14, range(3))]))
    assert any(x.startswith("DEPTH") for x in run(17, [("m", 14, range(3))]))


def test_missing_bit_duplicate_and_extra_bit_fail():
    assert any(x.startswith("BIT_SET") for x in run(14, [("m", 14, [0, 1])]))
    assert any(x.startswith("BIT_SET") for x in run(14, [("m", 14, [0, 1, 1, 2])]))
    assert any(x.startswith("BIT_SET") for x in run(14, [("m", 14, [0, 1, 2, 3])]))


def test_union_over_modules_does_not_hide_a_short_module():
    # module a has bits 0,1 and module b has bit 2: the union would be complete, each module alone is not
    assert any(x.startswith("BIT_SET") for x in run(14, [("a", 14, [0, 1]), ("b", 14, [2])]))


def test_missing_landing_and_empty_table_fail_by_name():
    assert any(x.startswith("MISSING_LANDING") for x in run(14, []))
    assert run(14, [("m", 14, range(3))], members=[]) == ["EMPTY_TABLE: the pad table lists no member (nothing is proved)"]


def test_r8_overlay_extra_is_authoritative_and_guard_names_missing_extra():
    js = {"members": [dict(BASE["members"][0])]}
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        x = d / "zz_extra.json"
        x.write_text(json.dumps({"members": [dict(BASE["members"][0], pad=14)]}))
        out, info = r8.overlay_extra(js, [str(x)])
        assert out["members"][0]["pad"] == 14 and info[0]["replaced"] == 1
        ab = d / "ab.json"
        ab.write_text(json.dumps({"land_r8_extra": ["rel/zz_extra.json"]}))
        with pytest.raises(ValueError, match="LAND_R8_EXTRA_NOT_APPLIED"):
            r8.require_extra_applied(str(ab), [], "t")
        r8.require_extra_applied(str(ab), [str(x)], "t")
