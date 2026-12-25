"""SVC-KIT 12-05: the three S81 svc kit classes (svc_lo t3 MPL-0020, svc_hi t3 CLAND band, svc_hi t1/t6 row plan missing)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "autopilot"))
import gen_phys as G  # noqa: E402
import kit_preflight as KP  # noqa: E402
import kit_wave as KW  # noqa: E402


def test_native_sram_paths_default_for_svc_lo_types_only():
    assert G.native_sram_paths_on("svc_lo_dsdv_svc_rs__t3", {})
    assert not G.native_sram_paths_on("ot_s81sl_leaf__t24", {})
    assert not G.native_sram_paths_on("svc_hi_dsdv_svc_rs__t3", {})
    assert not G.native_sram_paths_on("svc_lo_dsdv_svc_rs__t3", {"OT_NATIVE_SRAM_PATHS": "0"})
    assert G.native_sram_paths_on("ot_s81sl_leaf__t24", {"OT_NATIVE_SRAM_PATHS": "1"})


def _kit(tmp_path, rects):
    kit = tmp_path / "svc_hi_dsdv_svc_rs__t3"
    kit.mkdir()
    (kit / "landing_placement.tcl").write_text("set cland_groups {\n" + "".join(
        "  {u_cland_attnh_i0 {%s} ring:attnh_i0+ff}\n" % r for r in rects) + "}\n")
    return kit


def test_cland_measured_need_refuses_the_undersized_band(tmp_path):
    err = KP.cland_measured_need(_kit(tmp_path, ["384.48000 17.28000 495.72000 30.24000", "479.41200 171.39600 543.24000 211.68000"]))
    assert len(err) == 1 and "4012.9" in err[0]


def test_cland_measured_need_passes_the_grown_band(tmp_path):
    assert KP.cland_measured_need(_kit(tmp_path, ["341.28 17.28 538.92 52.92", "479.412 171.396 543.24 211.68"])) == []


def _sh(host, cmd):
    import subprocess
    p = subprocess.run(["bash", "-c", cmd], stdout=subprocess.PIPE, text=True)
    return p.returncode, p.stdout


def test_missing_row_plan_is_refused_by_name(tmp_path):
    present = tmp_path / "asbuilt.json"
    present.write_text("{}")
    gone = tmp_path / "band4" / "plan_row_S81-SVC.json"
    sp = {"private": {"lane": "x"}, "gen_host": "localhost", "plan": str(gone), "kit_rtl": {"asbuilt": str(present)},
          "gen_args": ["--clock-landing", str(tmp_path / "land.json")]}
    why = KW.spec_inputs_refusal(sp, _sh)
    assert "plan_row_S81-SVC.json" in why and "land.json" in why and "asbuilt.json" not in why
    assert KW.spec_inputs_refusal(dict(sp, private=None), _sh) is None
    assert KW.spec_inputs_refusal(sp, lambda h, c: (255, "ssh: no route")) is None
    gone.parent.mkdir()
    gone.write_text("{}")
    (tmp_path / "land.json").write_text("{}")
    assert KW.spec_inputs_refusal(sp, _sh) is None
