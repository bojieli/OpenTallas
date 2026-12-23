"""TOOLFIX 12-23 (COORD, KV-WIDE finding): OT_FIRM_RESIZE_FREEZE is ON by default for NEWLY generated kits; a kit that asked for it and has no lock file at 3_5
fails with a clear error; the sys_c pattern (INVx8 grown to CKINVDCx20 beside a FIRM cell by repair_design) is put back.  Existing kits keep their config.mk."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import gen_phys as G  # noqa: E402
import kit_flags  # noqa: E402
from test_firm_size_lock import MOCK, PROC, needs_tcl  # noqa: E402


def test_new_kits_export_the_freeze_by_default_and_zero_is_the_switch():
    on = G.firm_resize_freeze_cfg({})
    assert on[-1] == "export OT_FIRM_RESIZE_FREEZE = 1" and on[0].startswith("#")
    assert G.firm_resize_freeze_cfg({"OT_FIRM_RESIZE_FREEZE": "1"}) == on
    assert G.firm_resize_freeze_cfg({"OT_FIRM_RESIZE_FREEZE": ""}) == on
    assert G.firm_resize_freeze_cfg({"OT_FIRM_RESIZE_FREEZE": "0"}) == []           # opt-out: no line, kit as before
    for bad in ("2", "yes", "on"):
        with pytest.raises(ValueError):
            G.firm_resize_freeze_cfg({"OT_FIRM_RESIZE_FREEZE": bad})


def test_the_flag_is_registered_and_the_generator_calls_it_next_to_the_sparse_util_line():
    assert kit_flags.KIT_FLAGS["OT_FIRM_RESIZE_FREEZE"]["config"] == "OT_FIRM_RESIZE_FREEZE"
    src = Path(G.__file__).read_text()
    assert len(re.findall(r"^    cfg \+= firm_resize_freeze_cfg\(\)$", src, re.M)) == 1
    i = src.index("    cfg += firm_resize_freeze_cfg()")
    assert "cfg += gpl_sparse_util_cfg(P.name, tn, gpl_plain=gpl_plain)" in src[i - 400:i]


def _restore(tmp_path, env_lines, lock_rows, insts=None, masters="INVx8_ASAP7_75t_R CKINVDCx20_ASAP7_75t_R"):
    if lock_rows is not None:
        (tmp_path / "ot_firm_size_lock.txt").write_text("".join(f"{n}\t{m}\n" for n, m in lock_rows))
    body = MOCK.replace("set ::M {DFFHQNx1_ASAP7_75t_R DFFHQNx2_ASAP7_75t_R}", "set ::M {%s}" % masters) % dict(
        INSTS=" ".join("{" + " ".join(i) + "}" for i in (insts or [])))
    script = body + f"set ::env(RESULTS_DIR) {tmp_path}\n" + env_lines + PROC + "\nif {[catch {ot_firm_size_restore blk} e]} { puts \"ERROR:$e\" }\nputs FINAL:$::I\n"
    out = subprocess.run(["tclsh"], input=script, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr + out.stdout
    return out.stdout


@needs_tcl
def test_sys_c_pattern_inverter_grown_by_repair_design_is_put_back(tmp_path):
    # u_inv beside a FIRM neighbour: locked as INVx8 at 3_3, repair_design made it CKINVDCx20 -> restore swaps it back, the neighbour is untouched
    insts = [("u_inv", "CKINVDCx20_ASAP7_75t_R", "FIRM"), ("u_nb", "INVx8_ASAP7_75t_R", "FIRM")]
    out = _restore(tmp_path, "set ::env(OT_FIRM_RESIZE_FREEZE) 1\n", [("u_inv", "INVx8_ASAP7_75t_R"), ("u_nb", "INVx8_ASAP7_75t_R")], insts)
    assert "SWAP u_inv INVx8_ASAP7_75t_R" in out and out.count("SWAP") == 1 and "ERROR" not in out, out
    assert "restored 1 FIRM cells to their locked master (1 kept it, 0 missing" in out, out
    assert "FINAL:{u_inv INVx8_ASAP7_75t_R FIRM} {u_nb INVx8_ASAP7_75t_R FIRM}" in out, out


@needs_tcl
def test_missing_lock_file_with_the_freeze_on_is_a_clear_error(tmp_path):
    out = _restore(tmp_path, "set ::env(OT_FIRM_RESIZE_FREEZE) 1\n", None)
    assert "ERROR:OT_FIRM_SIZE_LOCK: OT_FIRM_RESIZE_FREEZE=1 but " in out and "ot_firm_size_lock.txt is missing" in out, out
    assert "OT_FIRM_RESIZE_FREEZE=0" in out and "SWAP" not in out, out


@needs_tcl
@pytest.mark.parametrize("env", ["", "set ::env(OT_FIRM_RESIZE_FREEZE) 0\n", "set ::env(OT_FIRM_RESIZE_FREEZE) 1; set ::env(OT_FIRM_RESIZE_RISK) 0\n"])
def test_missing_lock_file_without_the_freeze_keeps_no_file_no_change(tmp_path, env):
    out = _restore(tmp_path, env, None)
    assert "ERROR" not in out and "SWAP" not in out and "FINAL:" in out, out
