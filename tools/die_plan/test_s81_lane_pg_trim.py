"""lane_pg_trim_install: hook only kits that place the hcpost lane macro, once."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gen_phys


def _kit(tmp_path, cfg):
    (tmp_path / "config.mk").write_text(cfg)
    (tmp_path / "grt_pre.tcl").write_text("# base\n")
    return tmp_path


def test_lane_kit_hooked_once(tmp_path):
    kd = _kit(tmp_path, "export ADDITIONAL_LEFS = /work/macros/ot_dsrom_su_hcpost_lane_pr.lef\n")
    assert gen_phys.lane_pg_trim_install(kd)
    assert gen_phys.lane_pg_trim_install(kd)
    assert (kd / "grt_pre.tcl").read_text().count("source [file join") == 1
    assert "s81d_lane_pg_trim" in (kd / "s81_lane_pg_trim.tcl").read_text()


def test_other_kit_untouched(tmp_path):
    kd = _kit(tmp_path, "export ADDITIONAL_LEFS = /work/macros/ot_sram.lef\n")
    assert not gen_phys.lane_pg_trim_install(kd)
    assert (kd / "grt_pre.tcl").read_text() == "# base\n"
