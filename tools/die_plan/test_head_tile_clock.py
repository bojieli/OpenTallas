"""Native A/B feeds in the generated hd_tile kit and on the linked DB."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import head_tile_clock as H


@pytest.fixture
def tile(tmp_path):
    macros = tmp_path / "macros"
    rtl = tmp_path / "rtl"
    macros.mkdir()
    rtl.mkdir()
    for name in (H.A, H.B):
        (macros / (name + ".lef")).write_text("  PIN ft_mstrap_i\n  END ft_mstrap_i\n")
        for corner in ("tt", "ff"):
            (macros / f"{name}_{corner}.lib").write_text('pin("ft_mstrap_i") { direction : input; clock : true; }')
    src = ROOT / "rtl/dsrom_sys/s81_head"
    for name in ["ot_s81hd_elem_cv_bb_native.v", "ot_s81hd_bundle_native.sv"]:
        shutil.copyfile(src / name, rtl / name)
    (tmp_path / "pre_cts.tcl").write_text("source /work/clock_taps.tcl\n")
    cores = [dict(inst=i, module=m, lef=m + ".lef", lib=m + "_tt.lib") for i, m in H.CORES.items()]
    logical = dict(hard_cores=cores, contents=[dict(inst="u_core", module="ot_s81hd_tile", bind={"ck": "clk"})],
                   sources=["ot_s81hd_tile.sv", "ot_s81hd_bundle.sv", "ot_s81hd_elem_cv_bb.v"],
                   clock=dict(taps=[dict(name=i + ".ft_mstrap_i", kind="core") for i in H.CORES]))
    plan, out = tmp_path / "plan.json", tmp_path / "native.json"
    plan.write_text(json.dumps(dict(partition_types=dict(hd_tile=logical))))
    subprocess.run([sys.executable, "-IB", str(HERE.parent / "s81_head/head_landed_ft_adapter.py"),
                    str(plan), "--out", str(out), "--keep-views"], check=True)
    native = json.loads(out.read_text())["partition_types"]["hd_tile"]
    assert native["hard_cores"] == cores and native["clock"] == logical["clock"]
    assert len(native["ft_spare_outputs"]) == 20
    return logical, native


def test_refuse_old_leaf_only_on_new_views(tmp_path, tile):
    old, _ = tile
    with pytest.raises(ValueError, match="cannot drive"):
        H.install(old, tmp_path)
    for lef in (tmp_path / "macros").glob("*.lef"):
        lef.write_text("  PIN clk\n  END clk\n")
    H.install(old, tmp_path)
    assert (tmp_path / "pre_cts.tcl").read_text() == "source /work/clock_taps.tcl\n"


@pytest.mark.parametrize("fault", ["bundle", "bb", "ff", "duplicate", "root"])
def test_refuse_missing_feed(tmp_path, tile, fault):
    _, native = tile
    if fault == "root":
        native["contents"][0]["bind"]["ck"] = "rst_n"
    elif fault == "duplicate":
        native["clock"]["taps"][4] = native["clock"]["taps"][0]
    else:
        f = tmp_path / {"bundle": "rtl/ot_s81hd_bundle_native.sv", "bb": "rtl/ot_s81hd_elem_cv_bb_native.v",
                        "ff": "macros/ot_s81hd_elemA_cv_ff.lib"}[fault]
        f.write_text(f.read_text().replace("ft_mstrap_i", "ft_ck0_i", 1))
    with pytest.raises(ValueError, match="ft_mstrap_i|u_core.ck"):
        H.install(native, tmp_path)


@pytest.mark.parametrize("mode", ["internal", "early"])
def test_linked_clock_inventory(tmp_path, tile, mode):
    _, native = tile
    native["clock"]["core_taps"] = mode
    H.install(native, tmp_path)
    hook = (tmp_path / "pre_cts.tcl").read_text().split("source /work/clock_taps.tcl\n")[1]
    script = tmp_path / "check.tcl"
    script.write_text("""
namespace eval ord {proc get_db_block {} {return block}}
proc block {op name} {incr ::k; return inst}
proc inst {op name} {return pin}
proc pin {op} {
  if {$op eq "isInputSignal"} {return 1}
  if {$::k == 4 && $::fault eq "open"} {return NULL}
  return net
}
proc net {op} {if {$op eq "getSigType"} {return CLOCK}; return bt}
proc bt {op} {
  if {$::k == 3 && $::fault eq "wrong"} {return rst_n}
  return $::prefix$::k
}
lassign $argv prefix fault
set k -1
""" + hook)
    for fault in ["none", "open", "wrong"]:
        p = subprocess.run(["tclsh", script, "clk_c" if mode == "early" else "clk_t", fault],
                           capture_output=True, text=True)
        if fault == "none":
            assert p.returncode == 0 and p.stdout.count("OT_HEAD_CLOCK ") == 5, p.stderr
        else:
            assert p.returncode != 0 and "HEAD tile" in p.stderr
