import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_signoff_bind as KB
import merged_gds_drc as MG

LEF = "VERSION 5.8 ;\nMACRO %s\n  CLASS BLOCK ;\n  SIZE 10 BY 10 ;\nEND %s\nEND LIBRARY\n"


def mk(tmp, macros=(), ff=True, modules=True, design="dp_x", extra_cfg=""):
    k = Path(tmp)
    (k / "config.mk").write_text(f"export DESIGN_NAME = {design}\nexport OT_VCLK_FF = 202.5\n{extra_cfg}")
    (k / "sdc_lint.json").write_text(json.dumps(dict(time_unit_ps=1.0, insertion_ff_ps=202.5 if ff else None)))
    (k / "pins.json").write_text("{}")
    if macros:
        (k / "macros").mkdir()
        for m in macros:
            (k / "macros" / (m + ".lef")).write_text(LEF % (m, m))
        if modules:
            for n in KB.MDRC_MODULES:
                (k / n).write_text("# stub\n")
        (k / "run_kit.sh").write_text("python3 -I /work/merged_gds_drc.py kit --kit /work --local\n")
    return k


def issues(r):
    return " | ".join(r["issues"])


def test_clean_kit_passes(tmp_path):
    assert KB.check_kit(mk(tmp_path))["verdict"] == "PASS"


def test_missing_binding_files_fail(tmp_path):
    k = mk(tmp_path)
    (k / "sdc_lint.json").unlink()
    (k / "pins.json").unlink()
    r = KB.check_kit(k)
    assert r["verdict"] == "FAIL" and "sdc_lint.json" in issues(r) and "pins.json" in issues(r)


def test_core_kit_needs_core_json(tmp_path):
    k = mk(tmp_path)
    (k / "freeze.json").write_text(json.dumps(dict(schema="opentallas.core_freeze.v1")))
    assert "core.json" in issues(KB.check_kit(k))
    (k / "core.json").write_text("{}")
    assert KB.check_kit(k)["verdict"] == "PASS"


def test_no_insertion_ff_ps_fails(tmp_path):
    r = KB.check_kit(mk(tmp_path, ff=False))
    assert "ff_ref_missing" in issues(r)


def test_missing_merged_modules_fail(tmp_path):
    r = KB.check_kit(mk(tmp_path, macros=("ot_foo_core",), modules=False))
    assert "merged_gds_drc.py" in issues(r)


def test_finish_script_stripping_merged_drc_fails(tmp_path):
    k = mk(tmp_path)
    (k / "finish_arm.sh").write_text("rsync -a --exclude /run --exclude '/merged_gds_drc*' $SEED/ $K/\n")
    assert "strips merged-DRC" in issues(KB.check_kit(k))
    (k / "finish_arm.sh").write_text("rsync -a --exclude /run --exclude '/merged_gds_drc/' $SEED/ $K/\n")
    assert KB.check_kit(k)["verdict"] == "PASS"


def test_stale_pack_tag_and_expect(tmp_path):
    k = mk(tmp_path, macros=("ot_foo_core",))
    sha = KB.sha256(k / "macros" / "ot_foo_core.lef")[:12]
    (k / "chain.sh").write_text("cp ot_foo_core__deadbeef0000.gds x\n")
    assert "hard-coded ot_foo_core__deadbeef0000" in issues(KB.check_kit(k))
    (k / "chain.sh").write_text(f"cp ot_foo_core__{sha}.gds x\n")
    assert KB.check_kit(k, {"ot_foo_core": sha})["verdict"] == "PASS"
    assert "!= expected" in issues(KB.check_kit(k, {"ot_foo_core": "000000000000"}))
    assert "not bound" in issues(KB.check_kit(k, {"ot_bar": sha}))


def test_serdes_alias_step(tmp_path):
    k = mk(tmp_path, design="dp_serdes__t1")
    assert "output_net_identity" in issues(KB.check_kit(k))
    (k / "output_net_identity.tcl").write_text("#\n")
    (k / "serdes_final_bind.on").write_text("# marker\n")
    assert KB.check_kit(k)["verdict"] == "PASS"


def test_hard_core_detection_rule(tmp_path):
    k = mk(tmp_path, macros=("ot_s81_kp4_dchn", "ot_sram_1r1w_32x546_m1", "ot_s81_pma_rxm", "ot_qfd_serdes_112g_x6_phy_w1"))
    assert KB.hard_cores(k) == ["ot_s81_kp4_dchn"]


def test_merged_plan_requires_hard_logic_core(tmp_path, monkeypatch):
    monkeypatch.setattr(MG, "needs_gate", lambda lef: False)          # blanket view: not the exact-abstract splice
    k = mk(tmp_path, macros=("ot_s81_kp4_dchn", "ot_sram_1r1w_32x546_m1"))
    kp = MG.kit_plan(k)
    assert kp["required"] and [Path(g).name for g in kp["gated"]] == ["ot_s81_kp4_dchn.lef"]
    assert kp["no_core_gds"] == ["ot_s81_kp4_dchn.lef"]
    g = MG.gate_check(k)                                              # no core GDS: never judged as an empty cell, never absent
    assert g["verdict"] == "NOT RUN" and "no core GDS" in g["reason"]


def test_merged_plan_memory_only_kit_not_required(tmp_path, monkeypatch):
    monkeypatch.setattr(MG, "needs_gate", lambda lef: False)
    k = mk(tmp_path, macros=("ot_sram_1r1w_32x546_m1", "ot_s81_pma_txm"))
    assert MG.kit_plan(k)["required"] is False and MG.gate_check(k) is None


def test_check_record_classes():
    rec = dict(checks=dict(hold_ff=dict(verdict="FAIL", reason="ff_ref_missing"), sdc_lint=dict(verdict="PASS"),
                           merged_gds_drc=dict(verdict="NOT RUN", reason="x"), netlist_alias=dict(verdict="FAIL")))
    got = {c for c, _ in KB.check_record(rec)}
    assert {"ff_ref_missing", "merged_drc_not_run", "netlist_alias"} <= got


def test_kit_wave_layout_runner_beside_the_kit(tmp_path):
    """LEAF-REG 12-06: W/gen/<item> kit with the runner at W/gen/run_kit.sh (kit-wave / private-spec layout)"""
    k = tmp_path / "gen" / "item"
    k.mkdir(parents=True)
    mk(k, macros=("ot_foo_core",))
    (k / "run_kit.sh").unlink()
    assert "no staged script runs the merged DRC step" in issues(KB.check_kit(k))
    (k.parent / "run_kit.sh").write_text("echo place only\n")
    assert "no staged script runs the merged DRC step" in issues(KB.check_kit(k))          # a sibling runner without the step does not count
    (k.parent / "run_kit.sh").write_text("python3 -I /work/merged_gds_drc.py kit --kit /work --local\n")
    assert "merged DRC step" not in issues(KB.check_kit(k))


def test_property_definitions_macro_is_not_a_core(tmp_path):
    """KITBIND-FIX 12-06: ot_rom_*.lef PROPERTYDEFINITIONS lines (MACRO width INTEGER ;) are not macro names"""
    k = mk(tmp_path, macros=("ot_foo_core",))
    rom = LEF.replace("MACRO %s\n", "PROPERTYDEFINITIONS\n  MACRO width INTEGER ;\n  MACRO depth INTEGER ;\nEND PROPERTYDEFINITIONS\nMACRO %s\n")
    (k / "macros" / "ot_rom_4096x72_m8.lef").write_text(rom % ("ot_rom_4096x72_m8", "ot_rom_4096x72_m8"))
    assert KB.macro_name(k / "macros" / "ot_rom_4096x72_m8.lef") == "ot_rom_4096x72_m8"
    assert KB.hard_cores(k) == ["ot_foo_core"]                      # the ROM is a generated memory, "width" is nothing
    assert KB.check_kit(k)["verdict"] == "PASS"                     # the kit runner runs merged_gds_drc.py
    (k / "run_kit.sh").unlink()
    assert "no staged script runs the merged DRC step" in issues(KB.check_kit(k))   # a real hard core without the step still fails
    assert "width" not in issues(KB.check_kit(k))
