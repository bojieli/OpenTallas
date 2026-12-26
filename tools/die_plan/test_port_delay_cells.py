"""OT_GEN_PORT_DELAY_CELLS (S81-STREET 12-25): hold cells by construction at street ports, opt-in; every stop of install has a red case."""
import json
from pathlib import Path

import pytest

import port_delay_cells as D

TN, MOD = "street_stn__a__b", "s81p_street_stn__a__b"
RTL = f"""module {MOD} (
    input  wire clk,  // clock entry
    input  wire arst_n,
    input  wire [4:0] ft0_i,  // slot (E -> W, 2 station(s));
    output wire [4:0] ft0_o,
    input  wire cland_fstart_in_ft0_i,
    output wire fclk_out_ft0_o
);
endmodule
"""


def kit(tmp_path, rows="ft0_i[4]\tHB4+HB1\ncland_fstart_in_ft0_i\tHB2\nft0_o[0]\tHB1\n", tn=TN):
    kd, src = tmp_path / "kit", tmp_path / "lists"
    (kd / "rtl").mkdir(parents=True)
    src.mkdir()
    (kd / "rtl" / f"{MOD}.sv").write_text(RTL)
    (kd / "config.mk").write_text("export DESIGN_NAME = d\n")
    (kd / D.HOOK).write_text("# hook\n")
    if rows is not None:
        (src / f"{tn}.tsv").write_text("# list\n" + rows)
    return kd, src


def snap(kd):
    return {str(p.relative_to(kd)): p.read_bytes() for p in kd.rglob("*") if p.is_file()}


@pytest.mark.parametrize("tn", [TN, "slice_station__t1"])
def test_unset_leaves_the_kit_byte_equal(tmp_path, tn):
    kd, _ = kit(tmp_path)
    before = snap(kd)
    assert D.install(kd, tn, MOD, None) is None
    assert snap(kd) == before


def test_installed_files_hook_and_numbers(tmp_path):
    kd, src = kit(tmp_path)
    rec = D.install(kd, TN, MOD, str(src))
    assert (rec["ports"], rec["cells"]) == (3, 4)
    assert (kd / D.HOOK).read_text() == "# hook\n" + D.LINE
    assert (kd / "config.mk").read_text().endswith(f"export {D.KEY} = 3:4\n")
    assert (kd / D.TABLE).read_bytes() == (src / f"{TN}.tsv").read_bytes()
    assert json.loads((kd / D.RECORD).read_text()) == rec


def test_a_list_with_comments_only_is_allowed(tmp_path):
    kd, src = kit(tmp_path, rows="")
    assert D.install(kd, TN, MOD, str(src))["ports"] == 0


@pytest.mark.parametrize("row", ["ft0_i[5]\tHB1", "ft0_i\tHB1", "ft9_i[0]\tHB1", "cland_fstart_in_ft0_i[0]\tHB1", "ft0_i[0] HB1", "clk\tHB1", "arst_n\tHB1",
                                 "fclk_out_ft0_o\tHB1", "ft0_i[0]\tHB5", "ft0_i[0]\t", "ft0_i[0]\t" + "+".join(["HB1"] * 9), "ft0_i[0]\tHB1\nft0_i[0]\tHB2"])
def test_bad_rows_stop_and_write_nothing(tmp_path, row):
    kd, src = kit(tmp_path, rows=row + "\n")
    before = snap(kd)
    with pytest.raises(SystemExit, match=D.KEY):
        D.install(kd, TN, MOD, str(src))
    assert snap(kd) == before


def test_other_type_missing_list_and_second_install_stop(tmp_path):
    kd, src = kit(tmp_path)
    with pytest.raises(SystemExit, match="not a street"):
        D.install(kd, "slice_station__t1", MOD, str(src))
    with pytest.raises(SystemExit, match="no list"):
        D.install(kd, "street_stn__c__d", MOD, str(src))
    D.install(kd, TN, MOD, str(src))
    with pytest.raises(SystemExit, match="already"):
        D.install(kd, TN, MOD, str(src))


def test_registry_and_generator_call():
    import kit_flags
    assert kit_flags.KIT_FLAGS[D.KEY]["consumer"] == D.SCRIPT
    here = Path(__file__).resolve().parent
    assert "PORT_DELAY.install(kd, tn, t[\"module\"], os.environ.get(\"OT_GEN_PORT_DELAY_CELLS\"))" in (here / "gen_phys.py").read_text()
    body = (here / D.SCRIPT).read_text()
    assert "setDoNotTouch 1" in body and 'ne "$::ot_pdc_ports:$::ot_pdc_cells"' in body
