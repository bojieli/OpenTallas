"""Pin boxes must have a width of the tech LEF table (M5.W.3: a 0.048 clock pin was in 58 signed cores)."""
import re
from pathlib import Path

import kit_contract as KC
import pin_width as PW
import pytest
from test_kit_contract import _sub, kit  # noqa: F401  (fixture)

HERE = Path(__file__).resolve().parent
LEFS = [p for p in (Path("/OpenROAD-flow-scripts/flow/platforms/asap7/lef") / PW.LEF, HERE / PW.LEF) if p.is_file()]


def test_red_and_green_widths():
    assert not PW.legal("M5", 0.048, 0.48) and "M5 pin 0.048x0.48" in PW.error("M5", 0.048, 0.48)
    assert PW.legal("M5", 0.024, 0.48) and PW.legal("M5", 0.12, 0.48)
    assert PW.legal("M4", 0.48, 0.024) and not PW.legal("M4", 0.48, 0.048)       # M4 runs horizontally
    assert PW.legal("M9", 0.04, 0.32)                                            # no table in the LEF


def test_constants_are_legal():
    import core_infra, master_slice                                              # noqa: E401, F401
    assert PW.legal("M5", *master_slice.CLOCK_PIN_SIZE) and PW.legal("M5", *KC.CLOCK_PIN_MIN)


def test_no_generator_draws_the_retired_width():
    root = HERE.parents[1]
    bad = []
    for f in [*HERE.glob("*.py"), *HERE.glob("*.tcl"), *(root / "tools/s81_head").glob("*.py"),
              *(root / "physical/die_plan/qwen_kvsys/cores/harden").glob("*.py")]:
        if not f.name.startswith("test_"):
            bad += [f"{f.name}: {m}" for m in re.findall(r"pin_size \{+0\.0480? 0\.480?0?\}|\[0\.048, 0\.48\]|= 0\.048, 0\.48", f.read_text())]
    assert not [b for b in bad if not b.startswith("rf1_stage_child")]


def test_parse_lef_forms():
    txt = 'LAYER M4\n PROPERTY LEF58_WIDTHTABLE\n " WIDTHTABLE 0.024 0.12 ; " ;\nLAYER M5\n WIDTHTABLE 0.024 0.12 0.216 ;\n'
    assert PW.parse_lef(txt) == dict(M4=(24, 120), M5=(24, 120, 216))


@pytest.mark.skipif(not LEFS, reason="tech LEF only in the OpenROAD image")
def test_table_equals_lef():
    assert PW.parse_lef(LEFS[0].read_text()) == PW.WIDTHS_NM


def test_old_kit_warns_and_new_kit_is_silent(kit, capsys):                       # noqa: F811
    err, info = KC.clock_pin_geometry(kit)
    assert not err and not info["pin_width_warnings"]
    _sub(kit / "io.tcl", "{0.0240 0.4800}", "{0.0480 0.4800}")
    err, info = KC.clock_pin_geometry(kit)
    assert not err and any("before detailed route" in w for w in info["pin_width_warnings"])
    KC.run_all(kit)
    assert "WARNING clock_pin_geometry" in capsys.readouterr().err
