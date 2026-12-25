import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mk_pa_patch as M  # noqa: E402
from test_kvpc_pa_strips import LEF  # noqa: E402

TOOL = str(Path(__file__).resolve().parent / "kvpc_pa_strips.py")


def test_patch_tcl_replaces_wide_obs(tmp_path):
    (tmp_path / "qkd_kvs_pcc.lef").write_text(LEF)     # qkd_kvs_pcf.lef absent: skipped
    out = tmp_path / "p.tcl"
    M.main(str(tmp_path), TOOL, str(out))
    t = out.read_text()
    assert "findMaster qkd_kvs_pcc" in t and "qkd_kvs_pcf" not in t
    assert "set _bad {{900 0 1200 300}}" in t              # the wide rect to destroy
    assert "{900 0 1200 100}" in t and "{900 200 1200 300}" in t   # replacement boxes
    assert "dbBox_destroy" in t and "dbBox_create" in t


def test_patch_tcl_no_change_without_wide_rect(tmp_path):
    (tmp_path / "qkd_kvs_pcc.lef").write_text(LEF.replace("0.900 0.000 1.200 0.300", "0.900 0.000 0.910 0.300").replace("5.000", "6.000"))
    out = tmp_path / "p.tcl"
    M.main(str(tmp_path), TOOL, str(out))
    assert "findMaster" not in out.read_text()
