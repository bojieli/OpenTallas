"""SVC-ARCH: apply_svcarch.py (OT_SVC_PP_OH packer select copies, OT_SVC_SOW_STG SO-bank write stage) on main's RTL."""
import importlib.util
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RS = ROOT / "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_rs.sv"
SOT = ROOT / "rtl/dsrom_sys/s81_dv/sm_target/dsdv_sm_so_target.sv"
spec = importlib.util.spec_from_file_location("apply_svcarch", HERE / "apply_svcarch.py"); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)


def knob_off(text, mark):
    """the text a preprocessor sees with `mark` undefined: drop every `ifdef mark ... `else arm, keep the `else body"""
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        if lines[i].strip() == "`ifdef " + mark:
            depth, i = 1, i + 1
            while not (depth == 1 and lines[i].strip() == "`else"):
                depth += lines[i].lstrip().startswith(("`ifdef", "`ifndef")) - (lines[i].strip() == "`endif"); i += 1
            i += 1
            while not (depth == 1 and lines[i].strip() == "`endif"):
                depth += lines[i].lstrip().startswith(("`ifdef", "`ifndef")) - (lines[i].strip() == "`endif")
                out.append(lines[i]); i += 1
            i += 1
        else:
            out.append(lines[i]); i += 1
    return "\n".join(out)


@pytest.mark.parametrize("path,mark", [(RS, "OT_SVC_PP_OH"), (SOT, "OT_SVC_SOW_STG")])
def test_patch_is_inert_with_the_knob_off(path, mark):
    src = path.read_text()
    if mark in src:
        pytest.skip("main already carries the knob")
    new, done = M.patch(src, path.name)
    assert done == [mark] and new != src
    assert knob_off(new, mark) == src


@pytest.mark.parametrize("path", [RS, SOT])
def test_second_pass_is_refused(path):
    src = path.read_text()
    new = src if any(m in src for m in (M.MARK_PP, M.MARK_SOW)) else M.patch(src, path.name)[0]
    with pytest.raises(M.Anchor, match="already patched"):
        M.patch(new, path.name)


def test_copies_are_kept_registers_with_the_original_reset():
    new = M.PP_HEAD_T % dict(HI="64*H-1", PW="64*H")
    assert new.count("ot_hdc_v41x_kreg") == 2 and new.count(".rst_n(rn)") == 2
    assert "pq_c[PQW*(PTAP-1) + PQW-1]" in new            # the D of the last tap stage's valid flop
    assert M.SOW_NEW.count("ot_hdc_v41x_kreg") == 3 and "sow_we" in M.SOW_NEW


def test_text_without_an_anchor_is_refused():
    with pytest.raises(M.Anchor, match="nothing to patch"):
        M.patch("module x; endmodule\n", "x.sv")
