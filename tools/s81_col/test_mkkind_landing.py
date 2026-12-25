"""End-to-end: the spine cut of a clock-landing col_h10_r2 region (pvec003743) recomposes exactly, and broken landing glue is rejected."""
import gzip, json, os, pathlib, shutil, subprocess, sys
import pytest

HERE = pathlib.Path(__file__).resolve().parent
YOSYS = os.environ.get("OT_YOSYS") or os.path.expanduser("~/.local/opentallas-tools/yosys-0.68/bin/yosys")
FIX = HERE / "fixtures" / "col_h10_r2__t1__cl1f5d6c2a__pvec003743_bound.sv.gz"
pytestmark = pytest.mark.skipif(not os.path.exists(YOSYS), reason="yosys not installed on this host")


@pytest.fixture(scope="module")
def cut(tmp_path_factory):
    kd = tmp_path_factory.mktemp("kinds"); (kd / "L").mkdir()
    (kd / "L" / FIX.name[:-3]).write_bytes(gzip.decompress(FIX.read_bytes()))
    r = subprocess.run([sys.executable, "-I", str(HERE / "mkkind.py"), "ot_s81_spine_h10r2", str(kd), "L"], capture_output=True, text=True, timeout=1500)
    return kd / "L" / "work", r


def test_landing_region_cut_proof_passes(cut):
    work, r = cut
    assert "PROOF rc 0" in r.stdout and "MATCH" in r.stdout.splitlines()[-1], r.stdout[-800:] + r.stderr[-800:]
    j = json.loads((work / "proof" / "cut-equivalence.json").read_text())
    assert (j["cells"], j["nets"], j["terminal_bits"], j["recomposed_terminal_bits"]) == (1137, 38892, 84042, 84042)
    b = (work / "spine_rtl" / "ot_s81_spine_h10r2_bound.sv").read_text()
    assert "assign w_xp0 = (w_cland_dn_word_0[0] && w_cland_dn_trained_0[0] && (!w_cland_dn_guard_0[0]));" in b
    assert "i_xp0" not in b and "i_cland_dn_trained_0" not in b            # landing glue and the monitor outputs are not spine inputs
    assert "ot_dp_clk_landing #(.W(2)) u_cland_monitor_0" in b


@pytest.mark.parametrize("old,new", [("assign w_xp1 = (w_cland_dn_word_0[1] || ", "assign w_xp1 = (w_cland_dn_word_0[1] && "),
                                     ("assign w_xp0 = (w_cland_dn_word_0[0] ", "assign w_xp0 = (w_cland_dn_word_0[1] "),
                                     ("(!w_cland_dn_guard_0[0])", "(w_cland_dn_guard_0[0])")])
def test_broken_landing_glue_is_rejected(cut, tmp_path, old, new):
    work, _ = cut
    p = tmp_path / "proof"; shutil.copytree(work / "proof", p)
    f = p / "ot_s81_spine_h10r2_bound.sv"; t = f.read_text(); assert t.count(old) == 1; f.write_text(t.replace(old, new))
    assert subprocess.run([YOSYS, "-q", "-s", "recomposed.ys"], cwd=p, capture_output=True).returncode == 0
    assert subprocess.run([sys.executable, "-I", "check_cut_equivalence.py"], cwd=p, capture_output=True).returncode != 0
