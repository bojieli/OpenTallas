"""KV-HUB 11-30: stale sidecar collector sources get no status seat; a face-pin START window may grow."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys

TCL = Path(__file__).with_name("landing_placement.tcl").read_text()
needs_tcl = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
SRC = [dict(name="ft0_i"), dict(name="ft50_i")]
PLAN = dict(collector_local_sources=[dict(name="ft0_i")])


def _rtl(tmp_path, *names):
    f = tmp_path / "w.sv"
    f.write_text("".join(f"wire landing_ready_{n}, landing_fault_{n};\n" for n in names))
    return [str(f)]


def test_stale_source_is_dropped(tmp_path):
    out = gen_phys._live_local_sources("T", SRC, PLAN, _rtl(tmp_path, "ft0_i"))
    assert [s["name"] for s in out] == ["ft0_i"]


def test_source_the_rtl_still_holds_is_kept(tmp_path):
    assert gen_phys._live_local_sources("T", SRC, PLAN, _rtl(tmp_path, "ft0_i", "ft50_i")) == SRC


def test_no_plan_rows_or_no_status_rtl_keeps_all(tmp_path):
    assert gen_phys._live_local_sources("T", SRC, {}, _rtl(tmp_path, "ft0_i")) == SRC
    assert gen_phys._live_local_sources("T", SRC, PLAN, _rtl(tmp_path)) == SRC


@needs_tcl
@pytest.mark.parametrize("rect,want", [("958.292 0.496 962.612 4.816", "grow"), ("958.292 -9.0 962.612 -4.7", "put")])
def test_start_window_touching_the_core_grows(rect, want):
    proc = re.search(r"proc cland_put_start \{i rect tag\} \{\n.*?\n\}\n", TCL, re.S).group(0)
    script = ("set ff_x0 4320; set ff_y0 4320; set ff_x1 1075680; set ff_y1 1516320; set ff_dbu 1000\n"
              "proc cland_put_grow {args} { puts grow }; proc cland_put {args} { puts put }\n"
              + proc + "cland_put_start i {" + rect + "} writer-start:b\n")
    out = subprocess.run(["tclsh"], input=script, capture_output=True, text=True)
    assert out.stdout.strip() == want, out.stderr


def test_pad_ram_macro_stays_off_landing_bands():
    import kit_dly_ram as K
    cfg = dict(grid_um=4.32, edge_um=10.0, clear_um=10.0)
    mw, mh = K.MACRO_UM
    t = dict(outline_um=[600.0, 600.0])
    free = K.site(K.type_geom(t), (150.0, 130.0), [], cfg)
    band = [free[0] + 5, free[1] + 1, free[0] + 25, free[1] + 9]
    t["clock"] = dict(landing_contract=dict(bands=dict(monitor_0=dict(rect_um=band))))
    x, y = K.site(K.type_geom(t), (150.0, 130.0), [], cfg)
    assert x >= band[2] + 2.16 or x + mw <= band[0] - 2.16 or y >= band[3] + 2.16 or y + mh <= band[1] - 2.16
    # a band clear of the old site, and a hard-child band, change nothing
    t["clock"]["landing_contract"]["bands"] = dict(far=dict(rect_um=[500, 500, 520, 510]),
                                                   hard=dict(rect_um=band, hard_core=True))
    assert K.site(K.type_geom(t), (150.0, 130.0), [], cfg) == free
