"""LAYER-DEFAULT 12-17: ot-run admission (ot_m12_hold.refusal) holds every ROUTING build of a kit whose effective signal ceiling (the lower of config.mk
MAX_ROUTING_LAYER and OT_CONS_SIGNAL_MAX) is below M9, with or without a stack_ceiling.json receipt, unless a low-stack reason is on record; a routing build whose kit
cannot be read is refused (HOLD-UNREADABLE); nothing exempts it.  ot-run is the one launcher of every path (autopilot submit, private chain, stage1_resume, lanes).
    python3 -m pytest -q tools/fleet/test_ot_low_stack_hold.py"""
import json
import os
import shlex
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


# COORD ruling 12-17 + round 5: the ECO allow-list.  The hold judges the EXECUTABLE of every simple command of a chain.  An allow-listed ECO executable starts no route
# itself (its docker job is submitted through ot-run and judged on its own command), so it is admitted; a route-class command is held WHATEVER ECO name sits next to it
# (argument, option value, comment, echo text, another command of the chain, container name): those names are data.
def routed(tmp_path, cfg=M8, name="routed_kit"):
    k = kit(tmp_path, cfg, name=name)
    d = os.path.join(k, "run", "results", "asap7", "x", "base")
    os.makedirs(d)
    open(os.path.join(d, "6_final.odb"), "w").write("odb")
    return k


ECO_ENTRIES = ["python3 -I tools/die_plan/eco_loop.py run --kit KIT", "python3 -I tools/die_plan/hold_eco_internal_run.py KIT --name x", "python3 capskew_eco_run.py KIT",
               "python3 tools/die_plan/eco2/eco2.py run KIT", "bash tools/die_plan/eco2/eco2_run.sh KIT OUT", "python3 -I tools/die_plan/stage2_close.py run KIT",
               "python3 -I tools/die_plan/pg_connectivity.py KIT", "bash tools/closure_loop/hold_eco.sh KIT",
               "python3 -I eco_loop.py run --kit KIT --runner /srv/w/run_kit_stage1.sh --mem 64",
               "docker run --name prd-s2eco-sle_fw_v3-4242 img", "docker run --name so_4242_ff_sle_fw_v3 img", "docker run --name so_77_pg_ab12cd34ef img"]


@pytest.mark.parametrize("entry", ECO_ENTRIES)
def test_an_eco_executable_on_a_routed_kit_is_admitted_and_the_route_goal_is_not(tmp_path, entry):
    k = routed(tmp_path)
    assert H.route_runs(["bash", "-c", entry.replace("KIT", k)]) == [], entry                              # not a route-class command at all
    assert H.refusal(k, ["bash", "-c", entry.replace("KIT", k)]) == "", entry
    assert H.refusal(k, ["bash", "run_kit.sh", k, "route"]).startswith("HELD (LAYER-DEFAULT")              # a route goal on the same routed kit
    assert H.refusal(k, ["bash", "run_kit.sh", k]).startswith("HELD (LAYER-DEFAULT")


# every label the round-5 reviewer reproduced: each is a route-class command on a routed M8 kit, held exactly like the same command without the ECO word
BYPASS = [
    "bash run_kit.sh KIT route so_1_ff_x",                              # a unit name as an argument
    "bash run_kit.sh KIT route --name so_1_ff_x",                       # ... as an option value
    "bash run_kit.sh KIT route prd-s2eco-x-1",
    "bash run_kit.sh KIT route /tmp/eco_loop.py",                       # a tool path as an argument
    "bash run_kit.sh KIT route eco2.py",
    "bash run_kit.sh KIT route # eco2.py",                              # in a comment
    "bash run_kit.sh KIT route ; echo hold_eco.sh",                     # in echo text
    "echo hold_eco.sh; bash run_kit.sh KIT route",
    "python3 -I stage2_close.py KIT; bash run_kit.sh KIT route",        # next to a real ECO executable
    "python3 eco_loop.py run --kit KIT && bash run_kit.sh KIT route",
    "bash run_kit.sh KIT route | tee eco_loop.py",
    "(python3 hold_eco_internal_run.py KIT; bash run_kit.sh KIT route)",
    "docker run --name prd-s2eco-x-1 img bash run_kit.sh KIT route",    # a container name chosen by the launcher
    "docker run --name so_1_pg_x img bash -c 'bash run_kit.sh KIT route'",
    "env OT_X=eco_loop.py bash run_kit.sh KIT route",
    "OT_NAME=so_1_ff_x bash run_kit.sh KIT route",
    "timeout 3h nohup bash run_kit.sh KIT route",
    "x=$(bash run_kit.sh KIT route)",
    "echo \"$(bash run_kit.sh KIT route)\" eco2.py",
    "echo `bash run_kit.sh KIT route`",
    "ssh h1 'cd /x && eco_loop.py; bash run_kit.sh KIT route'",
    "python3 -c BOOT ENC eco_loop.py run_kit.sh KIT route",
    "make -C KIT route",                                                # make is a launch path too
    "make -C KIT do-5_2_route",
    "make --directory=KIT grt",
    "bash -c 'bash -c \"bash run_kit.sh KIT route\"' eco2.py",
    "ssh h1 eco2.py bash run_kit.sh KIT route",                         # an ECO tool name among the arguments of an opaque executable
    "docker run img eco_loop.py bash run_kit.sh KIT route",
    # a command word that holds white space is a command line (round 6)
    "python3 -c 'import os; os.system(\"bash run_kit.sh KIT route\")'",
    "python3 -I -c 'import subprocess; subprocess.run(\"bash run_kit.sh KIT route\", shell=True)'",
    "python3 -c 'import subprocess; subprocess.run([\"bash\", \"run_kit.sh\", \"KIT\", \"route\"])'",
    "python3 -c 'import subprocess as s; s.run([\"bash\", \"run_kit.sh\", \"KIT\", \"route\"])' eco2.py",
    "env -S 'bash run_kit.sh KIT route'",
    "env -i -S 'OT_X=1 bash run_kit.sh KIT route'",
    "bash <<< 'bash run_kit.sh KIT route'",
    "perl -e 'system(\"bash run_kit.sh KIT route\")'",
    "ruby -e 'system \"bash run_kit.sh KIT route\"'",
    "node -e 'require(\"child_process\").execSync(\"bash run_kit.sh KIT route\")'",
    "bash <<EOF\nbash run_kit.sh KIT route\nEOF",
    # inline code with no white space inside (only the code scan can see these)
    "perl -e 'system(\"bash\",\"run_kit.sh\",\"KIT\",\"route\")'",
    "ruby -e 'system(\"bash\",\"run_kit.sh\",\"KIT\",\"route\")'",
    "node -e 'require(\"child_process\").execFileSync(\"bash\",[\"run_kit.sh\",\"KIT\",\"route\"])'",
    "python3 -c 'import subprocess;subprocess.run([\"bash\",\"run_kit.sh\",\"KIT\",\"route\"])'",
]


@pytest.mark.parametrize("cmd", BYPASS)
def test_an_eco_word_next_to_a_route_command_never_admits_it(tmp_path, cmd):
    k = routed(tmp_path)
    c = ["bash", "-c", cmd.replace("KIT", k)]
    assert H.route_runs(c), cmd
    assert H.refusal(k, c).startswith("HELD (LAYER-DEFAULT"), cmd
    assert H.refusal(kit(tmp_path, "export MAX_ROUTING_LAYER = M9\n", name="m9"), ["bash", "-c", cmd.replace("KIT", str(tmp_path / "m9"))]) == ""    # an M9 kit is still free


@pytest.mark.parametrize("cmd", [
    "bash run_kit.sh KIT place # bash run_kit.sh KIT route", "echo bash run_kit.sh KIT route", "printf '%s' 'run_kit.sh KIT route'", "bash run_kit.sh KIT cts; echo route",
    "python3 tool.py KIT # bash run_kit.sh KIT route", "make -C KIT do-floorplan", "make -C KIT", "python3 tool.py --runner /srv/w/run_kit_stage1.sh --kit KIT", "bash run_kit.sh KIT place 2>&1 | tee place.log",
])
def test_text_that_only_mentions_a_route_is_not_a_route(tmp_path, cmd):
    k = routed(tmp_path)
    assert H.refusal(k, ["bash", "-c", cmd.replace("KIT", k)]) == "", cmd


def test_a_route_nested_too_deep_to_read_is_held_not_admitted(tmp_path):
    k = routed(tmp_path)
    cmd = "bash run_kit.sh %s route" % k
    for _ in range(9):
        cmd = "bash -c " + shlex.quote(cmd)
    assert H.refusal(k, ["bash", "-c", cmd]).startswith("HELD (LAYER-DEFAULT")


@pytest.mark.parametrize("cmd", [
    "python3 -c 'print(1)'", "python3 -c 'import os; os.system(\"echo hi\")'", "perl -e 'print 1'", "node -e 'console.log(1)'",
])
def test_inline_code_that_names_no_runner_is_not_a_route(tmp_path, cmd):
    k = routed(tmp_path)
    assert H.refusal(k, ["bash", "-c", cmd], env={}) == "", cmd


def test_inline_code_gives_its_first_absolute_path_as_the_kit(tmp_path):
    k = kit(tmp_path, M8)
    runs = H.route_runs(["python3", "-c", "import subprocess; subprocess.run(['bash', 'run_kit.sh', %r, 'route'])" % k])
    assert runs == [(k, True)] or (k, True) in runs
    assert H.refusal(None, ["python3", "-c", "subprocess.run(['bash', 'run_kit.sh', 'x', 'route'])"]).find("HOLD-UNREADABLE") >= 0     # no kit to read: refused


def test_stage2_flag_is_set_only_for_the_stage2_runner_with_ot_stage_2():
    f = H.route_runs_ex
    assert f(["bash", "-c", "OT_STAGE=2 bash /g/run_kit_stage1.sh /k route 64 16; rc=$?"]) == [("/k", True, True)]
    assert f(["env", "OT_STAGE=2", "bash", "/g/run_kit_stage1.sh", "/k", "route"]) == [("/k", True, True)]
    # the LAST OT_STAGE assignment decides, whichever way it is written
    assert f(["bash", "-c", "OT_STAGE=1 OT_STAGE=2 bash /g/run_kit_stage1.sh /k route"]) == [("/k", True, True)]
    assert f(["bash", "-c", "env OT_STAGE=1 OT_STAGE=2 bash /g/run_kit_stage1.sh /k route"]) == [("/k", True, True)]
    assert f(["bash", "-c", "OT_STAGE=1 env OT_STAGE=2 bash /g/run_kit_stage1.sh /k route"]) == [("/k", True, True)]
    for c in (["bash", "-c", "OT_STAGE=2 OT_STAGE=1 bash /g/run_kit_stage1.sh /k route"], ["bash", "-c", "OT_STAGE=2 OT_STAGE= bash /g/run_kit_stage1.sh /k route"],
              ["bash", "-c", "env OT_STAGE=2 OT_STAGE=1 bash /g/run_kit_stage1.sh /k route"], ["bash", "-c", "OT_STAGE=2 env OT_STAGE=1 bash /g/run_kit_stage1.sh /k route"],
              ["bash", "-c", "OT_STAGE=2 OT_STAGE=3 bash /g/run_kit_stage1.sh /k route"],
              ["bash", "/g/run_kit_stage1.sh", "/k", "route"], ["bash", "-c", "OT_STAGE=1 bash /g/run_kit_stage1.sh /k route"],
              ["bash", "-c", "OT_STAGE=2 bash /g/run_kit.sh /k route"], ["bash", "-c", "OT_STAGE=2 python3 stage1_resume.py /k"]):
        assert all(not s2 for _, _, s2 in f(c)), c


def test_make_on_a_route_target_is_a_route_command(tmp_path):
    k = kit(tmp_path, M8)
    assert H.route_runs(["make", "-C", k, "route"]) == [(k, True)] and H.route_runs(["make", "-C", k, "grt"]) == [(k, True)]
    assert H.route_runs(["make", "-C", k, "do-floorplan"]) == [] and H.refusal(k, ["make", "-C", k, "do-floorplan"]) == ""


def test_the_stage2_cts_fork_is_held_when_it_routes_and_admitted_at_goal_cts(tmp_path):
    """stage2_close.py launches `stage1_resume.py FORK --stage 2 --mode cts --from cts` on an UNROUTED fork (4_ / 5_ / 6_ files removed).  stage1_resume is only a
    client: the job it queues through ot-run is `OT_STAGE=2 bash run_kit_stage1.sh FORK <goal> ...` with the client's --goal (default route), so the fork's job IS a
    fresh route of a kit on the M8 stack and is held like any other (a reason on record, or the fork converted, lets it through); the same fork at --goal cts is not a
    routing build and is admitted"""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot"))
    import stage1_resume as S
    k = kit(tmp_path, M8, name="fork")
    _, c = S.plan(k, stage=2, mode="cts")
    job = c[c.index("--") + 1:]
    assert "OT_STAGE=2 bash" in job[-1] and " route " in job[-1]
    assert H.refusal(k, job).startswith("HELD (LAYER-DEFAULT"), job
    assert H.refusal(k, job, env={"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": REASON}) == ""
    _, c = S.plan(k, goal="cts", stage=2, mode="cts")
    assert H.refusal(k, c[c.index("--") + 1:]) == ""


def test_a_remote_kit_is_read_over_ssh_and_judged_by_the_same_rule(tmp_path):
    def run(argv, **kw):
        return subprocess.CompletedProcess(argv, 0, M8 if "config.mk" in argv[-1] else "", "")
    cmd = ["bash", "-c", "python3 -I eco_loop.py run --kit /srv/x/kit; bash run_kit.sh /srv/x/kit route"]
    assert H.refusal("/srv/x/kit", cmd, hosts=["intel1"], run=run).startswith("HELD (LAYER-DEFAULT")
    assert H.refusal("/srv/x/kit", ["bash", "-c", "python3 -I eco_loop.py run --kit /srv/x/kit"], hosts=["intel1"], run=run) == ""


@pytest.mark.parametrize("receipt", ["{", "", "[]", "\"low_stack_reason\"", "null", "{\"low_stack_reason\": null}", "{\"low_stack_reason\": \"  \"}",
                                     "{\"low_stack_reason\": [\"x\"]}", "{\"low_stack_reason\": 7}", "{\"low_stack_reason\": true}", "{\"low_stack_reason\": {\"a\": 1}}"])
def test_a_corrupt_or_empty_stack_ceiling_json_is_no_recorded_reason(tmp_path, receipt):
    k = kit(tmp_path, M8)
    open(os.path.join(k, "stack_ceiling.json"), "w").write(receipt)
    assert H.low_stack_reason(k, "local") == "", receipt
    assert H.refusal(k, route(k)).startswith("HELD (LAYER-DEFAULT"), receipt
    open(os.path.join(k, "stack_ceiling.json"), "w").write(json.dumps({"low_stack_reason": REASON}))
    assert H.refusal(k, route(k)) == ""                                                                    # the same file, well formed, is a reason


def test_an_unreadable_remote_receipt_or_config_is_no_reason_and_no_kit(tmp_path):
    def boom(argv, **kw):
        raise subprocess.SubprocessError("ssh down")
    assert H.low_stack_reason("/srv/x/kit", "intel1", run=boom) == ""
    assert "HOLD-UNREADABLE" in H.refusal("/srv/x/kit", route("/srv/x/kit"), hosts=["intel1"], run=boom)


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


# ---- the OT_STAGE=2 state (stage-2 scoped receipt): the effective value, exactly "2", as the shell that runs the runner has it
RUNNER2 = "/g/run_kit_stage1.sh /k route 64 16"
STAGE_TRUE = [
    "OT_STAGE=2 bash %s",
    "env OT_STAGE=2 bash %s",
    "OT_STAGE=2 bash -c 'bash %s'",                                   # the payload inherits the stage 2 of the shell that runs it
    "OT_STAGE=2 bash -c 'rc=1; bash %s'",                             # an unrelated assignment does not clear it
    "OT_STAGE=2 bash -c 'echo hi; bash %s; rc=$?'",
    "export OT_STAGE=2; bash %s",
    "OT_STAGE=1 bash -c 'OT_STAGE=2 bash %s'",                        # the inner assignment wins ... in both directions
    "OT_STAGE=1 OT_STAGE=2 bash %s",
    "env -i OT_STAGE=2 bash %s",                                      # an assignment AFTER env -i stands
    "env -u OT_STAGE OT_STAGE=2 bash %s",
    "OT_STAGE=2 env PATH=/x bash %s",
]
STAGE_FALSE = [
    "OT_STAGE=2 bash -c 'OT_STAGE=1 bash %s'",                        # an outer 2 overridden by the inner shell
    "OT_STAGE=2 bash -c 'OT_STAGE= bash %s'",
    "OT_STAGE=02 bash %s", "OT_STAGE=2x bash %s", "OT_STAGE=22 bash %s", "OT_STAGE=' 2' bash %s", "OT_STAGE=2.0 bash %s",     # not a prefix match
    "OT_STAGEX=2 bash %s", "XOT_STAGE=2 bash %s", "OT_STAGE_=2 bash %s", "MY_OT_STAGE=2 bash %s",                             # nor a prefix match of the NAME
    "bash %s", "OT_STAGE=1 bash %s", "OT_STAGE=3 bash %s",
    "env -u OT_STAGE bash %s", "OT_STAGE=2 env -u OT_STAGE bash %s", "OT_STAGE=2 env --unset=OT_STAGE bash %s", "OT_STAGE=2 env --unset OT_STAGE bash %s",
    "OT_STAGE=2 env -uOT_STAGE bash %s", "OT_STAGE=2 env -i bash %s", "OT_STAGE=2 env - bash %s", "OT_STAGE=2 env -i PATH=/x bash %s",
    "OT_STAGE=2 bash -c 'export OT_STAGE=1; bash %s'",                # residual gaps, fail closed: the payload changes the variable
    "OT_STAGE=2 bash -c 'unset OT_STAGE; bash %s'",
    "OT_STAGE=2 bash -c 'OT_STAGE=1; bash %s'",
    "OT_STAGE=2 bash -c 'export -n OT_STAGE; bash %s'",
    "OT_STAGE=2 bash -c 'declare OT_STAGE=1; bash %s'", "OT_STAGE=2 bash -c 'local OT_STAGE=1; bash %s'", "OT_STAGE=2 bash -c 'readonly OT_STAGE=1; bash %s'",
    "OT_STAGE=2 bash -c 'eval OT_STAGE=1; bash %s'",
    "export OT_STAGE=2; unset OT_STAGE; bash %s", "export OT_STAGE=2; export OT_STAGE=1; bash %s",
    "OT_STAGE=2 xargs bash %s",                                       # opaque wrappers: the environment may be anything
    "OT_STAGE=2 xargs -I{} bash %s",
    "OT_STAGE=2 ssh h1 'bash %s'", "OT_STAGE=2 docker run img bash %s", "OT_STAGE=2 setsid xargs bash %s",
    "OT_STAGE=2 bash -c 'xargs bash %s'",
]


@pytest.mark.parametrize("cmd", STAGE_TRUE)
def test_stage_2_is_the_effective_ot_stage(cmd):
    runs = H.route_runs_ex(["bash", "-c", cmd % RUNNER2])
    assert runs and all(r and s2 for _, r, s2 in runs), (cmd, runs)


@pytest.mark.parametrize("cmd", STAGE_FALSE)
def test_anything_else_is_not_stage_2(cmd):
    runs = H.route_runs_ex(["bash", "-c", cmd % RUNNER2])
    assert runs and all(r and not s2 for _, r, s2 in runs), (cmd, runs)
