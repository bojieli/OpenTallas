"""TOOLFIX-RCX 12-24 (QC-SLW-PROOF 6c64414cf9d0): sign-off picks the RCX rules from the DATABASE's routing layers and refuses a kit that does not match
(no fallback to the 10-layer rcx_patterns.rules, which crashes OpenRCX on a 13-layer database); kitless derives the stack13 config from the same layers.
No OpenROAD: the layer list is stubbed.
    python3 -m pytest -q tools/die_plan/test_rcx_stack_match.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kitless as KL  # noqa: E402
import signoff as SO  # noqa: E402

L10 = ["M%d" % i for i in range(1, 10)] + ["Pad"]
L13 = ["M%d" % i for i in range(1, 14)] + ["Pad"]
L14 = ["M%d" % i for i in range(1, 15)] + ["Pad"]
TEXT = "source %s/setRC.tcl\nextract_parasitics -ext_model_file %s/rcx_patterns.rules\nwrite_spef /out/rcx.spef\n" % (SO.PLAT, SO.PLAT)


def kit(tmp_path, ver=None, kit_json=True, rules=True, name="kit"):
    k = tmp_path / name
    k.mkdir()
    if ver and kit_json:
        (k / (ver + "_kit.json")).write_text("{}")
    if ver and rules:
        (k / (ver + ".rcx.rules")).write_text("rules")
        (k / "setRC_rcx.tcl").write_text("# STACK13 BEGIN\nset_layer_rc -layer M13\n# STACK13 END\n")
    return k


def test_layers_pick_the_stack():
    assert SO.rcx_stack_for_layers(L10) == "stock" and SO.rcx_stack_for_layers(L13) == "stack13" and SO.rcx_stack_for_layers(L14) == "stack14"
    for bad in ([], ["Pad"], ["M%d" % i for i in range(1, 12)]):
        with pytest.raises(SO.RcxStackMismatch):
            SO.rcx_stack_for_layers(bad)


def test_ten_layer_db_with_plain_kit_keeps_the_stock_rules(tmp_path):
    assert SO.rcx_rules_decision(L10, str(kit(tmp_path))) == "stock"
    assert SO.rcx_rules_decision(L10, None) == "stock"
    od = tmp_path / "od"
    od.mkdir()
    assert SO.stack14_session(TEXT, str(kit(tmp_path, name="k2")), od, L10) == TEXT


def test_thirteen_layer_db_with_stack13_kit_uses_its_rules(tmp_path):
    k = kit(tmp_path, "stack13")
    od = tmp_path / "od"
    od.mkdir()
    out = SO.stack14_session(TEXT, str(k), od, L13)
    assert "-ext_model_file /out/stack13.rcx.rules" in out and "rcx_patterns" not in out and "set_layer_rc -layer M13" in out
    assert (od / "stack13.rcx.rules").is_file()


def test_thirteen_layer_db_with_ten_layer_kit_is_refused_not_downgraded(tmp_path):
    od = tmp_path / "od"
    od.mkdir()
    for k in (kit(tmp_path), None):
        with pytest.raises(SO.RcxStackMismatch, match="refused"):
            SO.stack14_session(TEXT, str(k) if k else None, od, L13)


def test_thirteen_layer_db_with_kit_lacking_stack13_kit_json_is_refused(tmp_path):
    k = kit(tmp_path, "stack13", kit_json=False)
    with pytest.raises(SO.RcxStackMismatch, match="stack13_kit.json"):
        SO.rcx_rules_decision(L13, str(k))


def test_thirteen_layer_db_with_kit_lacking_the_rules_is_refused(tmp_path):
    k = kit(tmp_path, "stack13", rules=False)
    with pytest.raises(SO.RcxStackMismatch, match="stack13.rcx.rules"):
        SO.rcx_rules_decision(L13, str(k))


def test_layers_and_kit_stack_must_match(tmp_path):
    with pytest.raises(SO.RcxStackMismatch):
        SO.rcx_rules_decision(L13, str(kit(tmp_path, "stack14")))
    with pytest.raises(SO.RcxStackMismatch):
        SO.rcx_rules_decision(L10, str(kit(tmp_path, "stack13", name="k2")))


def test_spef_session_is_untouched_whatever_the_layers(tmp_path):
    spef = "read_spef /out/x.spef\n"
    assert SO.stack14_session(spef, None, tmp_path, L13) == spef


def test_kitless_stack13_config_follows_the_database_layers():
    assert KL.stack13_cfg_for_layers(L13) is True and KL.stack13_cfg_for_layers(L10) is False
    assert KL.stack13_cfg_for_layers(L13, True) is True and KL.stack13_cfg_for_layers(L10, False) is False
    for layers, flag in ((L13, False), (L10, True), (L14, None), ([], None)):
        with pytest.raises(KL.KitlessError):
            KL.stack13_cfg_for_layers(layers, flag)


def test_kit_carrying_two_stacks_is_ambiguous_and_refused(tmp_path):
    k = kit(tmp_path, "stack13")
    (k / "stack14_kit.json").write_text("{}")
    with pytest.raises(SO.RcxStackMismatch, match="do not match"):
        SO.rcx_rules_decision(L13, str(k))
