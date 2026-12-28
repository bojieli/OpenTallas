"""set_receiver.py: one instance changes, everything else is refused."""
import hashlib
import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("set_receiver", HERE / "set_receiver.py")
sr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sr)
REAL = HERE.parents[2] / "physical/die_plan/s81/bind/asbuilt/die_j6_h8_gp1076.v"

LINE = f"  {sr.MODULE} #(.A(1), .HBC_ENABLE(0), .B(2)) u_s_0N (.ck(ck));"
OTHER = "  dsdv_hostb_seqhost_mux #(.HOSTB_ENABLE(0)) u_seqhost (.ck(ck));"


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def test_one_instance_changes():
    out = sr.switch("\n".join(["module dv_die;", LINE, OTHER, "endmodule", ""]))
    assert out == "\n".join(["module dv_die;", LINE.replace(sr.OLD, sr.NEW), OTHER, "endmodule", ""])


@pytest.mark.parametrize("lines", [[OTHER], [LINE, LINE], [LINE.replace("(0)", "(1)")], [LINE.replace("u_s_0N", "u_s_1N")],
                                   [LINE.replace(".B(2)", ".HBC_ID_RECORD(0)")]])
def test_zero_twice_or_other_instance_is_refused(tmp_path, lines):
    src, dst = tmp_path / "a.v", tmp_path / "b.v"
    src.write_text("\n".join(lines))
    with pytest.raises(ValueError):
        sr.main(src, dst, sha(src.read_text()))
    assert not dst.exists()


def test_wrong_input_sha_is_refused(tmp_path):
    src, dst = tmp_path / "a.v", tmp_path / "b.v"
    src.write_text(LINE)
    with pytest.raises(ValueError, match="sha256"):
        sr.main(src, dst)
    assert not dst.exists()


def test_existing_output_is_kept(tmp_path):
    src, dst = tmp_path / "a.v", tmp_path / "b.v"
    src.write_text(LINE)
    dst.write_text("old")
    with pytest.raises(FileExistsError):
        sr.main(src, dst, sha(LINE))
    assert dst.read_text() == "old"


@pytest.mark.skipif(not REAL.exists(), reason="sparse checkout")
def test_real_netlist(tmp_path):
    dst = tmp_path / "b.v"
    got = sr.main(REAL, dst)
    a, b = REAL.read_text().split("\n"), dst.read_text().split("\n")
    assert len(a) == len(b) and [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y] == [3571]
    assert got == "66673beb09164f24ea4abc0939b5b065c1117264779dcb2a809ac139919e6651"
