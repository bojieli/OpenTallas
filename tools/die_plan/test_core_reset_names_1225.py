"""RESET-FIVE-CORES 12-25 (DIE-S81): five service cores name their active-low asynchronous reset `rst` / `rst_in`; they got no reset relay."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_tree as RT  # noqa: E402
import schema  # noqa: E402

FIVE = [("dsdv_svc_sx_hrow", "rst"), ("ot_s81_su_smc", "rst_in"), ("ot_s81_su_smr", "rst_in"),
        ("ot_s81_su_smd_fold2", "rst_in"), ("ot_s81_su_sml_fold2", "rst_in")]


def targets(tmp_path, monkeypatch, module, *pins):
    raw = json.loads((HERE / "examples" / "tiny_plan.json").read_text())
    raw.setdefault("reset", {}).update(release="wavefront")
    raw["partition_types"]["src"]["hard_cores"] = [dict(inst="u_c", module=module, origin_um=[50, 50], outline_um=[200, 300], pins_file="pins/p.json")]
    d = tmp_path / "physical" / "die_plan" / "die" / "pins"
    d.mkdir(parents=True)
    (tmp_path / "tools" / "die_plan").mkdir(parents=True)
    (d / "p.json").write_text(json.dumps(dict(module=module, pins=[dict(name=p, layer="M4", x=0, y=100 + 10 * i) for i, p in enumerate(pins)])))
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(RT, "HERE", tmp_path / "tools" / "die_plan")
    return [x["pin"] for x in RT.core_reset_targets(schema.Plan(copy.deepcopy(raw)), "src")]


@pytest.mark.parametrize("module,pin", FIVE)
def test_the_five_cores_get_a_reset_relay(tmp_path, monkeypatch, module, pin):
    assert targets(tmp_path, monkeypatch, module, "ck", pin, "d_in") == [pin]


@pytest.mark.parametrize("module,pin", [("some_other_core", "rst"), ("some_other_core", "rst_in"), ("dsdv_svc_sx_hrow", "rst_in"), ("ot_s81_su_smc", "rst")])
def test_no_other_core_and_no_other_pin(tmp_path, monkeypatch, module, pin):
    assert targets(tmp_path, monkeypatch, module, pin) == []


@pytest.mark.parametrize("pin", ["rst_n", "arst_n", "reset_n"])
def test_the_three_common_names_are_unchanged(tmp_path, monkeypatch, pin):
    assert targets(tmp_path, monkeypatch, "some_other_core", pin) == [pin]
    assert RT.is_core_reset(None, pin)


@pytest.mark.parametrize("pin", ["rst_n[0]", "arst_n[0]", "reset_n[0]"])
def test_bit_0_of_a_one_bit_vector_reset_is_the_reset(tmp_path, monkeypatch, pin):
    """RESET-PIN0 12-26: the pin keeps its real name (the netlist instance terminal) and gets a relay"""
    assert targets(tmp_path, monkeypatch, "qkd_ectlk_q0", "clk", pin, "d_in[0]") == [pin]


def test_other_bits_and_other_vectors_are_not_taken():
    for pin in ("rst_n[1]", "rst[0]", "rst_nx[0]", "d_rst_n[0]", "rst_n[0]_q"):
        assert not RT.is_core_reset("some_other_core", pin)
