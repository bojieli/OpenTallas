"""TOOL-DEFAULTS 11-29: tool switches reach row_gate's in-process steps (--env, die bind env), and are off by default"""
import copy
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate as RG          # noqa: E402
import row_normalize as RN     # noqa: E402

SKIP = ("reprice", "legal", "tapname", "landremap", "retap")


def _plans():
    import wire_pipe as WP
    L = 4 * WP.reach_um(WP.load_calib())

    def plan(n):
        return {"partition_types": {"T": {"internal_stations": [
            {"from_um": [0, 0], "to_um": [n, 0], "regs_um": [[n / 2, 0]], "bits": 8, "launch": "core:u_a.x_d", "capture": "u_b.y",
             "conn": "core:u_a.x_d|core:u_b.y"}]}}}
    return plan(100.0), plan(L)


def _normalize():
    base, raw = _plans()
    keep = copy.deepcopy(raw)
    rep = RN.normalize_plan(base, raw, hooks=dict(resite=None, signed=set()), skip=SKIP)
    return "wirepipe" in rep["steps"], raw != keep, raw


def _run_gate(monkeypatch, tmp_path, env_args):
    seen = {}

    def fake_gate(a):
        seen["env"] = {k: v for k, v in os.environ.items() if k.startswith(RG.SWITCH_KNOBS)}
        seen["norm"] = _normalize()[:2]
        return 0
    monkeypatch.setattr(RG, "gate", fake_gate)
    monkeypatch.setattr(RG, "under_ot_run", lambda: True)
    argv = ["gate", "--die", "s81", "--src", str(tmp_path), "--base", "p.json", "--asbuilt", "a.json", "--out", str(tmp_path / "o"),
            "--row", "ops:x.json", "--types", "T", "--local", "--keep-tree"]
    for kv in env_args:
        argv += ["--env", kv]
    assert RG.main(argv) == 0
    return seen


def test_env_zero_beats_an_exported_one(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_WIREPIPE", "1")
    seen = _run_gate(monkeypatch, tmp_path, ["OT_WIREPIPE=0"])
    assert seen["env"]["OT_WIREPIPE"] == "0" and seen["norm"] == (False, False)
    assert os.environ["OT_WIREPIPE"] == "1"                      # restored


def test_env_one_opts_in_and_does_not_leak(monkeypatch, tmp_path):
    monkeypatch.delenv("OT_WIREPIPE", raising=False)
    seen = _run_gate(monkeypatch, tmp_path, ["OT_WIREPIPE=1", "OT_REGDUP=1", "OT_TAP_ASSIGN=apply"])
    assert seen["norm"] == (True, True)
    assert seen["env"] == {"OT_WIREPIPE": "1", "OT_REGDUP": "1", "OT_TAP_ASSIGN": "apply"}
    assert "OT_WIREPIPE" not in os.environ and "OT_REGDUP" not in os.environ


def test_die_env_switches_apply_in_process_and_env_wins(monkeypatch):
    monkeypatch.delenv("OT_WIREPIPE", raising=False)
    monkeypatch.delenv("OT_PGCAP", raising=False)
    monkeypatch.setenv("OT_REGDUP", "1")
    with RG.in_process_env([]):
        RG.apply_switch_knobs({"OT_WIREPIPE": "1", "OT_REGDUP": "0", "OT_PGCAP": "1"})
        assert os.environ["OT_WIREPIPE"] == "1" and os.environ["OT_REGDUP"] == "0" and "OT_PGCAP" not in os.environ
    assert "OT_WIREPIPE" not in os.environ and os.environ["OT_REGDUP"] == "1"


def test_every_switch_is_off_with_a_clean_env(monkeypatch, tmp_path):
    import gen_phys
    for k in [k for k in os.environ if k.startswith(RG.SWITCH_KNOBS)]:
        monkeypatch.delenv(k)
    ran, changed, raw = _normalize()
    assert (ran, changed) == (False, False)
    assert "gpl_td" not in raw and "regdup" not in raw["partition_types"]["T"]     # no automatic plan keys
    assert gen_phys.regdup_cfg({}) == ([], "")
    assert gen_phys.install_tap_assign(tmp_path) is False
