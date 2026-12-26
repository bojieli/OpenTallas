"""lef_view_check: a kit without a macros folder passes only when its own records prove that its type never had cores (phy_bridge, 12-26)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lef_view_check as LVC  # noqa: E402

MK = """export DESIGN_NAME = s81p_phy_bridge__2
# export ADDITIONAL_LIBS = /work/macros/old.lib
export ADDITIONAL_LEFS += $(PLATFORM_DIR)/lef/asap7sc7p5t_28_L_1x_220121a.lef
export ADDITIONAL_GDS += $(PLATFORM_DIR)/gds/asap7sc7p5t_28_L_220121a.gds
"""


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "phy_bridge__2"
    k.mkdir()
    (k / "config.mk").write_text(MK)
    (k / "cap_budget.json").write_text(json.dumps(dict(type=k.name, macros=0)))
    (k / "kit_plan.json").write_text(json.dumps(dict(partition_types={k.name: dict(contents=[]), "other": dict(hard_cores=[dict(lef="x.lef")])})))
    return k


def run(k):
    return LVC.main([str(k)])


def plan(k, **t):
    (k / "kit_plan.json").write_text(json.dumps(dict(partition_types={k.name: t})))


def test_proven_coreless_kit_passes(kit, capsys):
    assert run(kit) == 0
    assert "NO CORES" in capsys.readouterr().out


@pytest.mark.parametrize("name", ["config.mk", "cap_budget.json", "kit_plan.json"])
def test_missing_record_stops(kit, name, capsys):
    (kit / name).unlink()
    assert run(kit) == 1
    assert "cannot tell" in capsys.readouterr().err


def test_lost_folder_stops_by_each_record_alone(kit):
    plan(kit, hard_cores=[dict(inst="u", lef="a.lef")])
    assert run(kit) == 1
    plan(kit, contents=[dict(inst="m", lef="ot_sram.lef")])
    assert run(kit) == 1
    plan(kit, contents=[dict(inst="soft")])
    assert run(kit) == 0
    for n in (3, None, "0", False):
        (kit / "cap_budget.json").write_text(json.dumps(dict(type=kit.name, macros=n)))
        assert run(kit) == 1, n
    (kit / "cap_budget.json").write_text(json.dumps(dict(type=kit.name)))
    assert run(kit) == 1


@pytest.mark.parametrize("line", ["export ADDITIONAL_LEFS = /work/macros/core.lef", "export ADDITIONAL_LIBS = /work/core_tt.lib",
                                  "export MACRO_PLACEMENT_TCL = /work/macro_place.tcl", "override export TC_LIB_FILES += /work/macros/core_tt.lib"])
def test_config_that_loads_a_core_stops(kit, line):
    (kit / "config.mk").write_text(MK + line + "\n")
    assert run(kit) == 1


@pytest.mark.parametrize("name", ["bound_macro_paths.json", "lef_override.json"])
def test_record_of_core_views_stops(kit, name):
    (kit / name).write_text("{}")
    assert run(kit) == 1


def test_other_type_or_wrong_plan_stops(kit):
    (kit / "cap_budget.json").write_text(json.dumps(dict(type="not_in_plan", macros=0)))
    assert run(kit) == 1


def test_coreless_does_not_hide_a_bad_kit_beside_it(kit, tmp_path):
    bad = tmp_path / "lost"
    bad.mkdir()
    assert LVC.main([str(kit), str(bad)]) == 1


def test_empty_macros_folder_is_still_exit_2(kit):
    (kit / "macros").mkdir()
    assert run(kit) == 2
