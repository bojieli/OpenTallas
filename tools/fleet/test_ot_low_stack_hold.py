"""LAYER-DEFAULT 12-17: ot-run admission (ot_m12_hold.refusal) holds every ROUTING build of a kit whose effective signal ceiling (the lower of config.mk
MAX_ROUTING_LAYER and OT_CONS_SIGNAL_MAX) is below M9, with or without a stack_ceiling.json receipt, unless a low-stack reason is on record.  ot-run is the one
launcher of every path (autopilot submit, private chain, stage1_resume, a lane's own command).
    python3 -m pytest -q tools/fleet/test_ot_low_stack_hold.py"""
import json
import os
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_m12_hold as H  # noqa: E402

ROUTE = ["bash", "run_kit.sh", "KIT", "route"]
REASON = "owner-accepted cap: fixture"


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    for k in ("OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON", "OT_LAYER_PROBE"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(H, "EXCEPTIONS", "/nonexistent")


def kit(tmp_path, cfg, rec=None, name="unit_a"):
    k = tmp_path / name
    k.mkdir()
    if cfg is not None:
        (k / "config.mk").write_text(cfg)
    if rec is not None:
        (k / "stack_ceiling.json").write_text(json.dumps(rec))
    return str(k)


@pytest.mark.parametrize("cfg", ["export MAX_ROUTING_LAYER = M8\n", "export MAX_ROUTING_LAYER = M7\n", "export MAX_ROUTING_LAYER = M5\n",
                                 "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n",
                                 "export MAX_ROUTING_LAYER = M9\noverride export OT_CONS_SIGNAL_MAX = M8\n", "export MAX_ROUTING_LAYER = M8\nexport OT_CONS_SIGNAL_MAX = M9\n"])
def test_a_routing_build_below_m9_is_held_without_any_receipt(tmp_path, cfg):
    """431 of 431 existing kits have no stack_ceiling.json: config.mk is judged directly"""
    why = H.refusal(kit(tmp_path, cfg), ROUTE)
    assert why.startswith("HELD (LAYER-DEFAULT 12-17)") and "OT_ALLOW_LOW_STACK" in why, why


@pytest.mark.parametrize("cfg", ["export MAX_ROUTING_LAYER = M9\n", "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M9\n",
                                 "override export MAX_ROUTING_LAYER = M9\n"])
def test_an_m9_kit_is_admitted(tmp_path, cfg):
    assert H.refusal(kit(tmp_path, cfg), ROUTE) == ""


@pytest.mark.parametrize("cmd", [["bash", "run_kit.sh", "KIT", "route"], ["bash", "run_kit.sh", "KIT", "grt"], ["bash", "run_kit.sh", "KIT", "finish"],
                                 ["python3", "-I", "rt/tools/autopilot/stage1_resume.py", "KIT", "--stage", "2"], ["bash", "run_route.sh", "KIT"]])
def test_every_routing_command_is_held(tmp_path, cmd):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\n")
    assert H.refusal(k, [k if c == "KIT" else c for c in cmd]).startswith("HELD (LAYER-DEFAULT")


@pytest.mark.parametrize("cmd", [["bash", "run_kit.sh", "KIT", "place"], ["bash", "run_kit.sh", "KIT", "cts"], ["bash", "run_kit.sh", "KIT", "geom"],
                                 ["make", "-C", "KIT", "do-floorplan"], ["python3", "export_merged.py", "KIT"]])
def test_place_geom_cts_and_non_builds_are_not_held(tmp_path, cmd):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\n")
    assert H.refusal(k, [k if c == "KIT" else c for c in cmd]) == ""


def test_a_recorded_reason_admits_the_kit(tmp_path, monkeypatch):
    cfg = "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n"
    assert H.refusal(kit(tmp_path, cfg, {"low_stack_reason": REASON}, "a"), ROUTE) == ""                      # the kit's receipt
    assert H.refusal(kit(tmp_path, cfg, {"low_stack_reason": "  "}, "b"), ROUTE) != ""                        # blank is no reason
    assert H.refusal(kit(tmp_path, cfg, {"low_stack_reason": None}, "c"), ROUTE) != ""
    k = kit(tmp_path, cfg, None, "d")
    os.makedirs(os.path.join(k, "gen", "run1"))
    with open(os.path.join(k, "gen", "run1", "stack_ceiling.json"), "w") as f:                                # a receipt under gen/<run>/
        json.dump({"low_stack_reason": REASON}, f)
    assert H.refusal(k, ROUTE) == ""
    k = kit(tmp_path, cfg, None, "e")
    assert H.refusal(k, ROUTE, env={"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": REASON}) == ""   # the launching environment
    assert H.refusal(k, ROUTE, env={"OT_ALLOW_LOW_STACK": "1"}) != ""                                        # flag without reason
    assert H.refusal(k, ROUTE, env={"OT_ALLOW_LOW_STACK_REASON": REASON}) != ""                              # reason without flag
    assert H.refusal(k, ROUTE, env={"OT_LAYER_PROBE": "1"}) != ""                                            # a layer probe is no low-stack reason


def test_die_level_work_and_a_kit_without_config_are_not_held(tmp_path):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M7\n")
    assert H.refusal(k, ROUTE, die=True) == ""
    assert H.refusal(kit(tmp_path, None, name="empty"), ROUTE) == ""
    assert H.refusal(kit(tmp_path, "export DIE_AREA = 0 0 1 1\n", name="nolayer"), ROUTE) == ""     # no ceiling set: nothing to judge


def test_a_kit_on_a_remote_host_is_judged_through_ssh(tmp_path):
    seen = []

    def run(argv, **kw):
        seen.append(argv)
        cmd = argv[-1]
        out = "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n" if "config.mk" in cmd else (json.dumps({"low_stack_reason": REASON}) if "stack_ceiling" in cmd else "")
        return subprocess.CompletedProcess(argv, 0, out, "")

    assert H.refusal("/srv/x/kit", ["bash", "run_kit.sh", "/srv/x/kit", "route"], hosts=["intel1"], run=run) == ""          # the receipt on that host
    assert any("stack_ceiling.json" in a[-1] for a in seen)

    def run2(argv, **kw):
        return subprocess.CompletedProcess(argv, 0, "export MAX_ROUTING_LAYER = M8\n" if "config.mk" in argv[-1] else "", "")
    assert H.refusal("/srv/x/kit", ["bash", "run_kit.sh", "/srv/x/kit", "route"], hosts=["intel1"], run=run2).startswith("HELD (LAYER-DEFAULT")


def test_the_launcher_calls_the_hold_for_every_build():
    """ot-run itself asks ot_m12_hold.refusal before it admits a build (the one launcher of the autopilot submit, private chains and lanes)"""
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-run")).read()
    i = src.index("import ot_m12_hold as _M12")
    assert "_M12.refusal(d, cmd" in src[i:i + 400] and "not_run(_mw)" in src[i:i + 900]


def test_existing_m10_m11_rules_are_unchanged(tmp_path):
    k = tmp_path / "u"
    k.mkdir()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /work/stack13.lef\n")
    assert "M10-M11-EXCEPTIONS" in H.refusal(str(k), ROUTE) or "needs the unit" in H.refusal(str(k), ROUTE)
