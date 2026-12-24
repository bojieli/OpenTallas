"""SIGN-HEAD 12-23 (lep_pair control: bank SDC, FF bound-ff 364.5 reproduces, TT std min -209.85 vs the record's -101.68, exactly the
108 ps of TT vclk latency 450 (SDC) vs 558.17 (routed pin-flop mean)): an explicit --tt-vclk rebind must reach the TT session on ANY kit,
and a kitless record that states tt_vclk rebind must carry it into the sign-off command."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hold_eco_internal_run as H  # noqa: E402
import kitless  # noqa: E402
import signoff  # noqa: E402

HCL = dict(io_reference_ps=None, kind="hard_core_latency")


def test_explicit_rebind_on_a_non_core_kit():
    assert signoff.resolve_tt_vclk("rebind", None, "bound-ff") == "rebind"        # the lep_pair case: no core contract
    assert signoff.resolve_tt_vclk("auto", None, "bound-ff") == "sdc"             # unchanged default (the 108 ps case)
    assert signoff.resolve_tt_vclk("sdc", HCL, "bound-ff") == "sdc"


def test_auto_keeps_the_core_contract_rule():
    assert signoff.resolve_tt_vclk("auto", HCL, "bound-ff") == "rebind"
    assert signoff.resolve_tt_vclk("auto", dict(io_reference_ps=250.0), "bound-ff") == "sdc"
    assert signoff.resolve_tt_vclk("auto", HCL, "rebind") == "sdc"


def test_resolved_rebind_changes_the_tt_session_by_the_vclk_block():
    tt_sdc = signoff.session_tcl("tt", [], None, ff_vclk="bound-ff", ff_bound_ps=364.5, tt_vclk="sdc")
    tt_rb = signoff.session_tcl("tt", [], None, ff_vclk="bound-ff", ff_bound_ps=364.5,
                                tt_vclk=signoff.resolve_tt_vclk("rebind", None, "bound-ff"))
    assert "mode pin_flop_mean" in tt_rb and "mode pin_flop_mean" not in tt_sdc


def test_cli_requires_a_contract_for_explicit_rebind(tmp_path):
    with pytest.raises(SystemExit):
        signoff.main(["run", "--kit", str(tmp_path), "--base", str(tmp_path), "--out", str(tmp_path / "o"),
                      "--tt-vclk", "rebind"])


def test_flags_carry_tt_rebind_only_when_the_record_states_it():
    both = {"policy": {"ff_vclk": "bound-ff", "ff_vclk_bound_ps": 364.5, "tt_vclk": "rebind"}}
    assert kitless.record_signoff_flags(both) == {"ff_vclk": "bound-ff", "ff_bound_ps": 364.5, "tt_vclk": "rebind"}
    ff_only = {"policy": {"ff_vclk": "bound-ff", "ff_vclk_bound_ps": 364.5}}
    assert "tt_vclk" not in kitless.record_signoff_flags(ff_only)


def test_signoff_cmd_appends_the_tt_flag(tmp_path):
    kit = tmp_path / "kit"; kit.mkdir()
    for n in ("KITLESS.json", "record.json", "constraint.sdc"):
        (kit / n).write_text("{}")
    (kit / "signoff_flags.json").write_text(json.dumps({"ff_vclk": "bound-ff", "ff_bound_ps": 364.5, "tt_vclk": "rebind"}))
    cmd = H.signoff_cmd(Path("/rt"), tmp_path / "base", kit, "n", tmp_path / "so", "img")
    assert cmd[cmd.index("--tt-vclk") + 1] == "rebind" and "--tt-vclk-contract" in cmd
    (kit / "signoff_flags.json").write_text(json.dumps({"ff_vclk": "bound-ff", "ff_bound_ps": 364.5}))
    assert "--tt-vclk" not in H.signoff_cmd(Path("/rt"), tmp_path / "base", kit, "n", tmp_path / "so", "img")
