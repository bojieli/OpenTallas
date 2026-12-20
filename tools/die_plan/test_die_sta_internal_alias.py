"""Internal SPEF name collision after scalar output correction."""
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_sta as D


V = """module child(input c, output x);
 wire ot_unique_internal_x;
 wire n;
 BUF head (.A(c), .Y(ot_unique_internal_x));
 BUF mid (.A(ot_unique_internal_x), .Y(t));
 BUF endbuf (.A(t), .Y(n));
 assign x = n;
endmodule
"""
S = """*SPEF "ieee 1481-1999"
*DESIGN "child"
*DIVIDER /
*DELIMITER :
*C_UNIT 1 PF
*R_UNIT 1 OHM
*NAME_MAP
*1 x
*2 n
*3 head
*4 mid
*5 endbuf
*PORTS
c I
x O
*D_NET *1 0.011
*CONN
*I *3:Y O *D BUF
*I *4:A I *D BUF
*CAP
1 *1:1 0.011
*RES
1 *3:Y *1:1 0.8
2 *1:1 *4:A 0.5
*END
*D_NET *2 0.001
*CONN
*P x O
*I *5:Y O *D BUF
*CAP
1 x 0.001
2 *2:2 *1:1 0
*RES
1 *5:Y x 1
*END
"""


def prepare(tmp_path, v=V, s=S):
    vn, sp = tmp_path / "child.v", tmp_path / "child.spef"
    vn.write_text(v)
    sp.write_text(s)
    return vn, sp


def test_exact_name_map_only_and_port_unchanged(tmp_path):
    v, s = prepare(tmp_path)
    mapped, proof = D.part_spef(v, s, tmp_path)
    assert proof["aliases"]["ot_unique_internal_x"]["driver"] == "n"
    assert Path(mapped).read_text() == S.replace("*1 x", "*1 ot_unique_internal_x")
    assert s.read_text() == S and v.read_text() == V
    twice, _ = D.part_spef(v, mapped, tmp_path)
    assert Path(twice).read_bytes() == Path(mapped).read_bytes()
    pn, st = D.spef_split(mapped, tmp_path / "core")
    assert list(pn) == ["x"]
    assert "*D_NET *1 0.011" in (tmp_path / "core").read_text()
    assert "*D_NET *2 " not in (tmp_path / "core").read_text()


def test_filter_before_split_and_reject_stale_cache(tmp_path, monkeypatch):
    monkeypatch.setattr(D, "read_liberty_cells", lambda _: {
        "BUF": dict(pins={"A": "input", "Y": "output"}, clock=set(), seq=False)})
    v, s = prepare(tmp_path)
    out = tmp_path / "ilm"
    D.make_ilm(v, s, out, [])
    st = json.loads((out / "ilm.json").read_text())
    assert st["spef_nets_kept"] == 2
    assert "*1 ot_unique_internal_x" in (out / "6_final.spef").read_text()
    D._check_alias_cache(v, s, out, st)
    with pytest.raises(ValueError, match="rebuild"):
        D._check_alias_cache(v, s, out, {})
    for path in (v, s, out / "6_final.spef", out / "6_final.v"):
        data = path.read_bytes()
        path.write_bytes(data + b"\n")
        with pytest.raises(ValueError, match="rebuild"):
            D._check_alias_cache(v, s, out, st)
        path.write_bytes(data)


@pytest.mark.parametrize("before,after", [
    ("*1:1", "x:1"), ("*1:1", "*01:1"), ("*1:1", "*1"), ("*1:1", "*2:1"),
    ("*D_NET *1", "*D_NET *01"), ("2 *2:2 *1:1", "2 *2:2 x:1"),
    ("*1 x", "*1 x\n*1 q"), ("*1 x", "*1 x\n*7 ot_unique_internal_x"),
    ("*1 x", "*1 x\n*7 x"), ("*DESIGN \"child\"", "*DESIGN \"wrong\""),
    ("*I *4:A", "*I *5:A"), ("*I *4:A I", "*I *4:A O"),
    ("*I *4:A I *D BUF", "*I *4:A I *D INV"), ("*3 head", "*3 other"),
    ("*I *5:Y", "*I *3:Y"), ("*D_NET *2", "*D_NET *1"),
    ("*I *3:Y", "*P x O\n*I *3:Y"), ("*CONN", ""),
    ("*P x O", "*P x I"), ("*P x O", "*P other O"), ("*P x O", "*P *1 O"),
    ("*P x O", "*P x O\n*P x O"), ("*I *4:A I *D BUF", ""),
    ("*I *4:A I *D BUF", "*I *4:A I *D BUF\n*I *4:A I *D BUF"),
    ("*END", ""), ("x O\n*D_NET", "x I\n*D_NET"),
    ("*D_NET *1", "*D_NET x"), ("*I *5:Y O *D BUF", "*I *5:Y O *D INV"),
])
def test_ambiguous_or_malformed_spef(tmp_path, before, after):
    assert before in S
    v, s = prepare(tmp_path, s=S.replace(before, after))
    with pytest.raises(ValueError, match="internal SPEF alias"):
        D.part_spef(v, s, tmp_path)
    assert not list(tmp_path.glob("internal_alias_*"))


@pytest.mark.parametrize("before,after", [
    ("output x", "input x"), ("assign x = n", "assign x = ot_unique_internal_x"),
    ("wire n;", "wire n; assign n = c;"), ("BUF mid", "BUF head"),
    ("BUF head", "INV head"), ("wire n;", "wire n; wire n;"),
    ("wire n;", "wire n; BUF extra (.A(ot_unique_internal_x), .Y(z));"),
])
def test_verilog_ambiguity(tmp_path, before, after):
    v, s = prepare(tmp_path, v=V.replace(before, after))
    with pytest.raises(ValueError, match="internal SPEF alias"):
        D.part_spef(v, s, tmp_path)


def test_regular_spef_passthrough(tmp_path):
    v, s = prepare(tmp_path, v=V.replace("ot_unique_internal_x", "signal"))
    assert D.part_spef(v, s, tmp_path) == (str(s), None)

def test_duplicate_module(tmp_path):
    v, s = prepare(tmp_path, v=V+V)
    with pytest.raises(ValueError, match="duplicate module"):
        D.part_spef(v, s, tmp_path)


def test_duplicate_mapped_net(tmp_path):
    v, s = prepare(tmp_path, s=S+"*D_NET *01 0.022\n*CONN\n*END\n")
    with pytest.raises(ValueError, match="internal SPEF alias"):
        D.part_spef(v, s, tmp_path)


@pytest.mark.parametrize("src,dst", [
    ("1 *3:Y *1:1", "1 *6:Y *1:1"),
    ("1 *3:Y *1:1", "1 other:Y *1:1"),
    ("2 *2:2 *1:1", "2 *6:Y *1:1"),
    ("1 *1:1 0.011", "1 *6:Y 0.011"),
])
def test_unrelated_rc(tmp_path, src, dst):
    s = S.replace("*5 endbuf", "*5 endbuf\n*6 other").replace(src, dst)
    v, sp = prepare(tmp_path, s=s)
    with pytest.raises(ValueError, match="internal SPEF alias"):
        D.part_spef(v, sp, tmp_path)
