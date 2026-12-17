"""LAYER-DEFAULT 12-17: ot-run admission (ot_m12_hold.refusal) holds every ROUTING build of a kit whose effective signal ceiling (the lower of config.mk
MAX_ROUTING_LAYER and OT_CONS_SIGNAL_MAX) is below M9, with or without a stack_ceiling.json receipt, unless a low-stack reason is on record; a routing build whose kit
cannot be read is refused (HOLD-UNREADABLE); nothing exempts it.  ot-run is the one launcher of every path (autopilot submit, private chain, stage1_resume, lanes).
    python3 -m pytest -q tools/fleet/test_ot_low_stack_hold.py"""
import json
import os
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_m12_hold as H  # noqa: E402

REASON = "owner-accepted cap: fixture"
M8 = "export MAX_ROUTING_LAYER = M8\n"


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


def route(k, goal="route"):
    return ["bash", "run_kit.sh", k, goal]


@pytest.mark.parametrize("cfg", [M8, "export MAX_ROUTING_LAYER = M7\n", "export MAX_ROUTING_LAYER = M5\n",
                                 "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n",
                                 "export MAX_ROUTING_LAYER = M9\noverride export OT_CONS_SIGNAL_MAX = M8\n", "export MAX_ROUTING_LAYER = M8\nexport OT_CONS_SIGNAL_MAX = M9\n"])
def test_a_routing_build_below_m9_is_held_without_any_receipt(tmp_path, cfg):
    """431 of 431 existing kits have no stack_ceiling.json: config.mk is judged directly"""
    k = kit(tmp_path, cfg)
    why = H.refusal(k, route(k))
    assert why.startswith("HELD (LAYER-DEFAULT 12-17)") and "OT_ALLOW_LOW_STACK" in why, why


def test_the_hold_message_is_actionable(tmp_path):
    k = kit(tmp_path, M8)
    why = H.refusal(k, route(k))
    for needle in ("OT_ALLOW_LOW_STACK_REASON", "low_stack_reason", "stack_ceiling.json", "m9apply.py", "M1-M11", "stack_exception", "M10-M11-EXCEPTIONS.tsv"):
        assert needle in why, (needle, why)


@pytest.mark.parametrize("cfg", ["export MAX_ROUTING_LAYER = M9\n", "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M9\n", "override export MAX_ROUTING_LAYER = M9\n"])
def test_an_m9_kit_is_admitted(tmp_path, cfg):
    k = kit(tmp_path, cfg)
    assert H.refusal(k, route(k)) == ""


# D1: the goal is read the way run_kit.sh reads it: GOAL=${2:-route}
@pytest.mark.parametrize("argv", [
    ["bash", "run_kit.sh", "KIT"],                                   # no goal: run_kit.sh defaults to route
    ["bash", "run_kit.sh", "KIT", "16", "8"][:3],
    ["bash", "run_kit.sh", "KIT", "route", "16", "8"],
    ["bash", "run_kit.sh", "KIT", "Route"], ["bash", "run_kit.sh", "KIT", "ROUTE"], ["bash", "run_kit.sh", "KIT", "GRT"], ["bash", "run_kit.sh", "KIT", "Finish"],
    ["bash", "run_kit.sh", "KIT", "GOAL=route"], ["bash", "run_kit.sh", "KIT", "--goal=route"], ["bash", "run_kit.sh", "KIT", "--goal", "route"],
    ["bash", "run_kit.sh", "KIT", "place", "--goal", "route"], ["bash", "run_kit.sh", "KIT", "place", "--goal=ROUTE"],
    ["bash", "run_kit.sh", "KIT", "place", "GOAL=route"],           # an env-form route next to a place positional: run_kit.sh ignores it, a hold does not
    ["bash", "run_kit.sh", "KIT", "routee"], ["bash", "run_kit.sh", "KIT", "do-route"],      # a typo / an unknown goal is not a place goal
    ["/srv/w/gen/run_kit.sh", "KIT"], ["bash", "-c", "cd /x; bash /srv/w/gen/run_kit.sh KIT; echo done"],
    ["python3", "-c", "ADMISSION_BOOTSTRAP", "ENC", "--no-late-eco", "/srv/w/gen/run_kit.sh", "KIT", "route", "16", "8"],
    ["bash", "run_kit_kv.sh", "KIT", "route"],
    ["python3", "-I", "rt/tools/autopilot/stage1_resume.py", "KIT", "--stage", "2"], ["python3", "-I", "rt/tools/autopilot/stage1_fast.py", "KIT"], ["bash", "run_route.sh", "KIT"],
    ["bash", "-c", "bash run_kit.sh KIT place; bash run_kit.sh KIT"],     # the second runner routes
])
def test_every_way_to_route_is_held(tmp_path, argv):
    k = kit(tmp_path, M8)
    why = H.refusal(k, [k if a == "KIT" else a.replace("KIT", k) for a in argv])
    assert why.startswith("HELD (LAYER-DEFAULT"), (argv, why)


@pytest.mark.parametrize("argv", [
    ["bash", "run_kit.sh", "KIT", "place"], ["bash", "run_kit.sh", "KIT", "Place", "16", "8"], ["bash", "run_kit.sh", "KIT", "cts"], ["bash", "run_kit.sh", "KIT", "geom"],
    ["bash", "run_kit.sh", "KIT", "synth"], ["bash", "run_kit.sh", "KIT", "floorplan"],
    ["make", "-C", "KIT", "do-floorplan"], ["python3", "export_merged.py", "KIT"],
])
def test_place_geom_cts_synth_and_non_builds_are_not_held(tmp_path, argv):
    k = kit(tmp_path, M8)
    assert H.refusal(k, [k if a == "KIT" else a for a in argv]) == ""


def test_a_runner_named_as_an_option_value_is_not_an_invocation(tmp_path):
    """stage 2 ECO (stage1_resume.stage2_eco_inner): `eco_loop.py run --kit K --runner .../run_kit_stage1.sh --mem 64` names the runner for eco_loop; it starts no route"""
    k = kit(tmp_path, M8)
    eco = ["bash", "-c", "export OT_STAGE=2; python3 -I eco_loop.py run --kit %s --signoff s.json --runner /srv/w/run_kit_stage1.sh --mem 64 --cpus 16 --owner-override" % k]
    assert H.route_runs(eco) == [] and H.refusal(k, eco) == ""
    assert H.route_runs(["bash", "-c", "x; bash /srv/w/run_kit_stage1.sh %s route 64 16" % k]) == [(k, True)]


def test_the_real_stage1_resume_plan_is_held_and_the_stage2_eco_plan_is_not(tmp_path):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot"))
    import stage1_resume as S
    k = kit(tmp_path, M8)
    _, c1 = S.plan(k, stage=1)
    assert H.refusal(k, c1[c1.index("--") + 1:]).startswith("HELD (LAYER-DEFAULT")
    _, c2 = S.plan(k, stage=2, mode="eco")
    assert H.refusal(k, c2[c2.index("--") + 1:]) == ""


def test_the_explain_cli_prints_the_verdict_and_the_exit_code(tmp_path):
    k = kit(tmp_path, M8)
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot_m12_hold.py")
    p = subprocess.run([sys.executable, tool, "--dir", k, "--", "bash", "run_kit.sh", k], capture_output=True, text=True)
    assert p.returncode == 3 and p.stdout.startswith("HELD (LAYER-DEFAULT 12-17)")
    p = subprocess.run([sys.executable, tool, "--dir", k, "--env", "OT_ALLOW_LOW_STACK=1", "--env", "OT_ALLOW_LOW_STACK_REASON=because", "--", "bash", "run_kit.sh", k],
                       capture_output=True, text=True)
    assert p.returncode == 0 and p.stdout.strip() == "ADMITTED"
    p = subprocess.run([sys.executable, tool, "--dir", k, "--", "bash", "run_kit.sh", k, "place"], capture_output=True, text=True)
    assert p.returncode == 0


# COORD ruling 12-17: the explicit ECO allow-list (stage-2 ECO / sign-off repair of an ALREADY-ROUTED counted kit)
def routed(tmp_path, cfg=M8, name="routed_kit"):
    k = kit(tmp_path, cfg, name=name)
    d = os.path.join(k, "run", "results", "asap7", "x", "base")
    os.makedirs(d)
    open(os.path.join(d, "6_final.odb"), "w").write("odb")
    return k


def eco_cmd(k, entry):
    """an ECO job whose payload also names a route-class runner (the case the allow-list exists for)"""
    return ["bash", "-c", "%s; bash /srv/w/gen/run_kit.sh %s route 64 16" % (entry, k)]


ECO_ENTRIES = ["python3 -I tools/die_plan/eco_loop.py run --kit KIT", "python3 -I tools/die_plan/hold_eco_internal_run.py KIT --name x", "python3 capskew_eco_run.py KIT",
               "python3 tools/die_plan/eco2/eco2.py run KIT", "bash tools/die_plan/eco2/eco2_run.sh KIT OUT", "python3 -I tools/die_plan/stage2_close.py run KIT",
               "python3 -I tools/die_plan/pg_connectivity.py KIT", "bash tools/closure_loop/hold_eco.sh KIT",
               "docker run --name prd-s2eco-sle_fw_v3-4242 img", "docker run --name so_4242_ff_sle_fw_v3 img", "docker run --name so_77_pg_ab12cd34ef img"]


@pytest.mark.parametrize("entry", ECO_ENTRIES)
def test_an_allow_listed_eco_entry_on_a_routed_kit_is_admitted_and_the_route_goal_is_not(tmp_path, entry):
    k = routed(tmp_path)
    assert H.refusal(k, eco_cmd(k, entry.replace("KIT", k))) == "", entry                                  # the ECO on the routed M8 kit
    assert H.refusal(k, ["bash", "run_kit.sh", k, "route"]).startswith("HELD (LAYER-DEFAULT")              # a route goal on the same kit
    assert H.refusal(k, ["bash", "run_kit.sh", k]).startswith("HELD (LAYER-DEFAULT")


@pytest.mark.parametrize("entry", ECO_ENTRIES[:3] + ECO_ENTRIES[8:9])
def test_an_eco_entry_on_a_kit_without_a_routed_database_is_held(tmp_path, entry):
    k = kit(tmp_path, M8)
    assert H.refusal(k, eco_cmd(k, entry.replace("KIT", k))).startswith("HELD (LAYER-DEFAULT"), entry


@pytest.mark.parametrize("entry", [
    "python3 eco_loop.py.bak run KIT", "python3 my_eco_loop.py KIT", "python3 eco_loops.py KIT", "python3 neco2.py KIT", "bash eco2_run.sh.old KIT",
    "python3 tool.py --runner eco_loop.py KIT", "python3 tool.py --kit eco_loop.py",
    "docker run --name prd-s2eco-x img", "docker run --name prd-s2eco-x-12a img", "docker run --name xprd-s2eco-x-12 img", "docker run --name prd-s2ecoX-x-12 img",
    "docker run --name so_abc_ff_x img", "docker run --name so_12_xx_tag img", "docker run --name so_12_ff_ img", "docker run --name my_so_12_ff_x img", "docker run --name so-12-ff-x img",
])
def test_a_name_that_merely_resembles_an_eco_name_is_held(tmp_path, entry):
    k = routed(tmp_path)
    assert H.eco_entry(["bash", "-c", entry]) == "" and H.refusal(k, eco_cmd(k, entry)).startswith("HELD (LAYER-DEFAULT"), entry


@pytest.mark.parametrize("fresh", ["python3 -I rt/tools/autopilot/stage1_resume.py KIT --from cts --launch", "python3 -I rt/tools/autopilot/stage1_fast.py apply KIT", "bash run_route.sh KIT"])
def test_a_fresh_restart_is_held_even_next_to_an_eco_name(tmp_path, fresh):
    k = routed(tmp_path)
    cmd = ["bash", "-c", "python3 -I tools/die_plan/eco_loop.py run --kit %s; %s" % (k, fresh.replace("KIT", k))]
    assert H.eco_entry(cmd) == "eco_loop.py" and H.fresh_restart_step(cmd)
    assert H.refusal(k, cmd).startswith("HELD (LAYER-DEFAULT"), fresh


def test_the_eco_admission_never_covers_an_unreadable_kit_or_other_kits(tmp_path):
    k, other = routed(tmp_path), kit(tmp_path, M8, name="other_unrouted")
    cmd = ["bash", "-c", "python3 -I tools/die_plan/eco_loop.py run --kit %s; bash run_kit.sh %s route" % (k, other)]
    assert H.refusal(k, cmd).startswith("HELD (LAYER-DEFAULT") and other in H.refusal(k, cmd)          # the unrouted second kit is still held
    assert "HOLD-UNREADABLE" in H.refusal(str(tmp_path / "gone"), eco_cmd(str(tmp_path / "gone"), "python3 eco_loop.py run"))


def test_the_routed_database_check_reads_a_remote_kit(tmp_path):
    def run(argv, **kw):
        c = argv[-1]
        out = M8 if "config.mk" in c else ("ROUTED\n" if "6_final.odb" in c else "")
        return subprocess.CompletedProcess(argv, 0, out, "")
    cmd = ["bash", "-c", "python3 -I eco_loop.py run --kit /srv/x/kit; bash run_kit.sh /srv/x/kit route"]
    assert H.refusal("/srv/x/kit", cmd, hosts=["intel1"], run=run) == ""

    def run2(argv, **kw):
        return subprocess.CompletedProcess(argv, 0, M8 if "config.mk" in argv[-1] else "", "")
    assert H.refusal("/srv/x/kit", cmd, hosts=["intel1"], run=run2).startswith("HELD (LAYER-DEFAULT")


def test_the_kit_named_in_the_command_is_judged_even_when_dir_is_another(tmp_path):
    other, k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\n", name="lane"), kit(tmp_path, M8, name="unit_b")
    assert H.refusal(other, route(k)).startswith("HELD (LAYER-DEFAULT")


def test_a_recorded_reason_admits_the_kit(tmp_path):
    cfg = "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n"
    a = kit(tmp_path, cfg, {"low_stack_reason": REASON}, "a")
    assert H.refusal(a, route(a)) == ""                                                                      # the kit's receipt
    b = kit(tmp_path, cfg, {"low_stack_reason": "  "}, "b")
    assert H.refusal(b, route(b)) != ""                                                                       # blank is no reason
    c = kit(tmp_path, cfg, {"low_stack_reason": None}, "c")
    assert H.refusal(c, route(c)) != ""
    k = kit(tmp_path, cfg, None, "d")
    os.makedirs(os.path.join(k, "gen", "run1"))
    with open(os.path.join(k, "gen", "run1", "stack_ceiling.json"), "w") as f:                                # a receipt under gen/<run>/
        json.dump({"low_stack_reason": REASON}, f)
    assert H.refusal(k, route(k)) == ""
    k = kit(tmp_path, cfg, None, "e")
    assert H.refusal(k, route(k), env={"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": REASON}) == ""   # the launching environment
    assert H.refusal(k, route(k), env={"OT_ALLOW_LOW_STACK": "1"}) != ""                                      # flag without reason
    assert H.refusal(k, route(k), env={"OT_ALLOW_LOW_STACK_REASON": REASON}) != ""                            # reason without flag
    assert H.refusal(k, route(k), env={"OT_LAYER_PROBE": "1"}) != ""                                          # a layer probe is no low-stack reason


# D3: no exemption, a missing MAX_ROUTING_LAYER is not a pass
def test_a_kit_with_no_max_routing_layer_line_is_held_as_the_platform_default(tmp_path):
    k = kit(tmp_path, "export DIE_AREA = 0 0 1 1\n")
    why = H.refusal(k, route(k))
    assert why.startswith("HELD (LAYER-DEFAULT 12-17)") and "effective signal ceiling M7" in why and "unset (platform default M7)" in why, why
    assert H.refusal(k, route(k), env={"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": REASON}) == ""


def test_no_exemption_by_die_flag_or_die_lane_path(tmp_path):
    """OT_HEAVY_PRIO=die|plan (the die flag of ot-run) and a /claude/DIE-*/ path exempt the M10+ rules only, never the low-stack rule"""
    k = kit(tmp_path, M8)
    assert H.refusal(k, route(k), die=True).startswith("HELD (LAYER-DEFAULT")
    d = tmp_path / "claude" / "DIE-QC"
    d.mkdir(parents=True)
    kk = d / "unit"
    kk.mkdir()
    (kk / "config.mk").write_text(M8)
    assert H.die_chain(str(kk), route(str(kk))) and H.refusal(str(kk), route(str(kk))).startswith("HELD (LAYER-DEFAULT")


# D2: fail loud
def test_a_missing_or_unreadable_kit_is_refused_not_admitted(tmp_path):
    for k in (kit(tmp_path, None, name="empty"), str(tmp_path / "gone")):
        why = H.refusal(k, route(k))
        assert "HOLD-UNREADABLE" in why and k in why, why
    k = kit(tmp_path, "", name="blank")
    assert "HOLD-UNREADABLE" in H.refusal(k, route(k))
    assert "HOLD-UNREADABLE" in H.refusal(None, ["bash", "run_kit.sh"])                       # no kit directory at all


def test_hosts_are_all_tried_and_unreachable_hosts_refuse(tmp_path):
    tried = []

    def run(argv, **kw):
        tried.append(argv[-2] if argv[0] == "ssh" else argv)
        host = [a for a in argv if a in ("h1", "h2", "h3", "h4")][0]
        if host != "h4":
            raise subprocess.SubprocessError("unreachable")                               # h1..h3 unreachable
        return subprocess.CompletedProcess(argv, 0, M8 if "config.mk" in argv[-1] else "", "")

    cmd = ["bash", "run_kit.sh", "/srv/x/kit", "route"]
    assert H.refusal("/srv/x/kit", cmd, hosts=["h1", "h2", "h3", "h4"], run=run).startswith("HELD (LAYER-DEFAULT 12-17): the kit would route")   # the 4th host answered
    assert len([t for t in tried if t]) >= 4

    def dead(argv, **kw):
        raise OSError("no route to host")
    why = H.refusal("/srv/x/kit", cmd, hosts=["h1", "h2", "h3"], run=dead)
    assert "HOLD-UNREADABLE" in why and "h1, h2, h3" in why
    why = H.refusal("/srv/x/kit", cmd, hosts=[], run=dead)
    assert "HOLD-UNREADABLE" in why and "none passed to ot-run" in why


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
        return subprocess.CompletedProcess(argv, 0, M8 if "config.mk" in argv[-1] else "", "")
    assert H.refusal("/srv/x/kit", ["bash", "run_kit.sh", "/srv/x/kit", "route"], hosts=["intel1"], run=run2).startswith("HELD (LAYER-DEFAULT")


def test_the_launcher_refuses_when_the_hold_raises_for_a_runner_and_says_so():
    """ot-run: the blanket `except Exception: _mw = ""` is gone; an exception in the hold refuses a runner / route command and prints HOLD-ERROR otherwise"""
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-run")).read()
    i = src.index("import ot_m12_hold as _M12")
    blk = src[i:i + 2600]
    assert "_M12.refusal(d, cmd" in blk and 'low_hosts=[h for h in hosts if h != "localhost"]' in blk and "except Exception as _he:" in blk
    assert "HOLD-ERROR" in blk and "_mw = \"HELD (LAYER-DEFAULT 12-17: HOLD-ERROR)" in blk and "not_run(_mw)" in src[i:i + 3200]
    assert "except Exception:\n        _mw = \"\"" not in blk


def test_existing_m10_m11_rules_are_unchanged(tmp_path):
    k = tmp_path / "u"
    k.mkdir()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /work/stack13.lef\n")
    why = H.refusal(str(k), route(str(k)))
    assert "needs the unit" in why or "M10-M11-EXCEPTIONS" in why
