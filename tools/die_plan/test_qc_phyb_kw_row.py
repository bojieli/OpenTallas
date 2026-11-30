"""row PHYB-KW: wrapper identity + port chain + reset tap on phy_serdes_b only; the chain hook is opt-in."""
import copy

import pytest

import gen_phys as GP
import qc_phyb_kw_row as R


def _plan():
    mod = "ot_qfd_serdes_112g_x12_phy_s597"
    t = {"module": mod, "outline_um": [1563.84, 2324.16], "contents": [{"inst": "u_io_serdes_2", "module": mod}],
         "buses": [{"name": "tx_v", "window_um": [2314.912, 2315.312]}], "reset": {"tap_um": [1555.2, 2039.04]}}
    return {"partition_types": {R.TYPE: t, "phy_serdes": copy.deepcopy(t)}, "budgets": {}}


def test_row_edits_only_phy_serdes_b():
    q = _plan()
    other = copy.deepcopy(q["partition_types"]["phy_serdes"])
    R.apply(q)
    t = q["partition_types"][R.TYPE]
    c = t["contents"][0]
    assert t["module"] == c["module"] + "_kw"
    assert GP.content_physical_identity(c) == ("u_bound.u_core", c["module"])
    assert t["reset"]["tap_um"] == [1555.2, 2315.52]
    assert q["budgets"]["dpl_legalizer_types"] == [R.TYPE]
    assert GP.macro_rows_halo_cfg({}) == []
    assert GP.macro_rows_halo_cfg(t) == ["export MACRO_ROWS_HALO_X = 2", "export MACRO_ROWS_HALO_Y = 0.27"]
    assert q["partition_types"]["phy_serdes"] == other
    with pytest.raises(AssertionError):
        R.apply(q)


def test_chain_hook_opt_in(tmp_path):
    (tmp_path / "face_flops.tcl").write_text("# base\n")
    (tmp_path / "face_flops_release.tcl").write_text("# base\n")
    assert not GP.macro_port_chain_place(tmp_path, {}, [1])
    assert (tmp_path / "face_flops.tcl").read_text() == "# base\n"
    assert GP.macro_port_chain_place(tmp_path, {"macro_port_chain": R.CHAIN}, [1])
    text = (tmp_path / "face_flops.tcl").read_text()
    assert "set ::mpc_cfg_cell BUFx6f_ASAP7_75t_L" in text and "set ::mpc_cfg_pitch_um 110" in text
    assert (tmp_path / "macro_port_chain.tcl").is_file()
    assert "macro_port_chain_reseat.tcl" in (tmp_path / "face_flops_release.tcl").read_text()
    with pytest.raises(ValueError):
        GP.macro_port_chain_place(tmp_path, {"macro_port_chain": R.CHAIN}, [])
