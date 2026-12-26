"""set_sender.py: two lines change, everything else is refused."""
import hashlib
import importlib.util
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ss, sr = load("set_sender"), load("set_receiver")
REAL = HERE.parents[2] / "physical/die_plan/s81/bind/asbuilt/die_j6_h8_gp1076.v"
WIRE = "  wire [275:0] w_hbc_reverse_l0_src;"
SEQ = ("  dsdv_hostb_seqhost_mux #(.HOSTB_ENABLE(0), .STATIC_KS6(0)) u_seqhost (.select_hbe(1'b0), .t_host({w_ht_7N_src[76:0]}), "
       ".t_kd({w_ht_7N_src[130:77]}), .hb_starter_armed({w_hbc_reverse_l0_src[131:131]}));")
RET = "  relay st_hbc_reverse_l0_0 (.i({144'd0, w_hbc_reverse_l0_src[131:131], w_ht_7N_src[130:77], w_ht_7N_src[76:0]}), .o(r));"
N7 = "  relay st_ht_7N_0 (.i({100'd0, w_ht_7N_src[175:0]}), .o(q));"
GOOD = [WIRE, SEQ, RET, N7]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def test_two_lines_change():
    out = ss.switch("\n".join(GOOD)).split("\n")
    assert [i for i, (a, b) in enumerate(zip(GOOD, out)) if a != b] == [1, 2] and len(out) == 4
    assert ".HOSTB_ENABLE(1)" in out[1] and ".select_hbe(1'b1)" in out[1]
    assert ".r_host({w_hbc_reverse_l0_src[76:0]})" in out[1] and ".r_kd({w_hbc_reverse_l0_src[130:77]})" in out[1]
    assert ".t_host({w_ht_7N_src[76:0]})" in out[1]
    assert out[2].count("w_hbc_reverse_l0_src") == 3 and "w_ht_7N_src" not in out[2]


@pytest.mark.parametrize("lines", [
    [WIRE, RET], [WIRE, SEQ, SEQ, RET], [WIRE, SEQ], [WIRE, SEQ, RET, RET],
    [WIRE, SEQ.replace("ENABLE(0)", "ENABLE(1)"), RET], [WIRE, SEQ.replace("1'b0", "1'b1"), RET],
    [WIRE, SEQ.replace("u_seqhost (", "u_seqhost (.r_host(x), "), RET],
    [WIRE, SEQ, RET.replace("w_ht_7N_src[76:0]", "77'd0")],
    [WIRE, SEQ, RET, "  assign x = w_hbc_reverse_l0_src[5];"],
    [WIRE, SEQ.replace("[131:131]", "[130:130]"), RET],
])
def test_other_forms_are_refused(lines):
    with pytest.raises(ValueError):
        ss.switch("\n".join(lines))


def test_wrong_sha_and_existing_output(tmp_path):
    src, dst = tmp_path / "a.v", tmp_path / "b.v"
    src.write_text("\n".join(GOOD))
    with pytest.raises(ValueError, match="sha256"):
        ss.main(src, dst, "0" * 64)
    assert not dst.exists()
    dst.write_text("old")
    with pytest.raises(FileExistsError):
        ss.main(src, dst, sha(src.read_bytes()))
    assert dst.read_text() == "old"


@pytest.mark.skipif(not REAL.exists(), reason="sparse checkout")
def test_real_netlist_after_set_receiver(tmp_path):
    a, b = tmp_path / "a.v", tmp_path / "b.v"
    ss.main(a, b, sr.main(REAL, a))
    x, y = a.read_text().split("\n"), b.read_text().split("\n")
    assert len(x) == len(y) and [i + 1 for i, (p, q) in enumerate(zip(x, y)) if p != q] == [3712, 61068]
    # bits 0..130 of the return lane: driven once, by u_seqhost
    assert sum(len(re.findall(r"\.r_(?:host|kd)\(\{w_hbc_reverse_l0_src", l)) for l in y) == 2
