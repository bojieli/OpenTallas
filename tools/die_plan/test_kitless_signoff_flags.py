"""A record signed on the declared FF insertion (policy.ff_vclk bound-ff; lep_pair 364.5, SIGN-S81 idx 592.8) is re-signed with the same FF reference:
kitless writes signoff_flags.json and signoff_cmd passes it.  Without it the auto mode picks the pin-flop mean and the std minima differ (idx 562.34 vs 592.8)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kitless as K  # noqa: E402
import hold_eco_internal_run as HR  # noqa: E402


def test_record_flags_bound_ff_only():
    assert K.record_signoff_flags({"policy": {"ff_vclk": "bound-ff", "ff_vclk_bound_ps": 592.8}}) == {"ff_vclk": "bound-ff", "ff_bound_ps": 592.8}
    assert K.record_signoff_flags({"policy": {"ff_vclk": "rebind", "ff_vclk_bound_ps": None}}) == {}
    assert K.record_signoff_flags({"policy": {"ff_vclk": "bound-ff"}}) == {}                      # no stated bound: nothing guessed
    assert K.record_signoff_flags({}) == {}


def _kit(tmp_path, flags):
    k = tmp_path / "kit"
    k.mkdir()
    for n in ("KITLESS.json", "record.json", "constraint.sdc"):
        (k / n).write_text("{}")
    if flags:
        (k / "signoff_flags.json").write_text(json.dumps(flags))
    return k


def test_signoff_cmd_passes_the_records_ff_reference(tmp_path):
    k = _kit(tmp_path, {"ff_vclk": "bound-ff", "ff_bound_ps": 592.8})
    cmd = HR.signoff_cmd(Path("/rt"), tmp_path / "base", k, "n", tmp_path / "so", "img")
    i = cmd.index("--ff-vclk")
    assert cmd[i + 1] == "bound-ff" and cmd[cmd.index("--ff-bound-ps") + 1] == "592.8"
    assert cmd[cmd.index("--ff-vclk-contract") + 1] == "declared core FF insertion %s" % (k / "sdc_lint.json")


def test_signoff_cmd_without_flags_file_is_unchanged(tmp_path):
    cmd = HR.signoff_cmd(Path("/rt"), tmp_path / "base", _kit(tmp_path, None), "n", tmp_path / "so", "img")
    assert "--ff-vclk" not in cmd and "--ff-bound-ps" not in cmd
