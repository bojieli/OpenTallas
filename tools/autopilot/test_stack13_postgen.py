"""STACK13-POSTGEN 12-16 (FORMG-GEN-PIN option (b)): a row that asked for stack13 (OT_GEN_STACK13=1, or unset and the plan's
layer_budget.stack_layers = 13) whose generator did not apply it (bind-pinned whole rt older than stack13) is patched after gen and checked,
or REFUSED with the kit restored; a row that did not ask is untouched.
The step runs the real stack13_postgen.py / stack13.py / kit_m9_cap_check.py / signoff.py from a copied rt (a stub schema.py gives the
plan's taps and layer budget), through bash, as the wave does.
    python3 -m pytest -q tools/autopilot/test_stack13_postgen.py"""
import importlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_wave as KW  # noqa: E402

REPO = HERE.parents[1]
COPY = ("stack13.py", "stack13_postgen.py", "kit_m9_cap_check.py", "signoff.py", "sdc_lint.py", "signoff_profile.py", "m11_exception.py")
SCHEMA_STUB = '''import json
from pathlib import Path
def load(p):
    return json.loads(Path(p).read_text())
class Plan:
    def __init__(self, d, path):
        self.d = d
        self.layer_budget = (d.get("die") or {}).get("layer_budget") or {}       # schema.Plan: raw["die"]["layer_budget"]
def tap_grid(P, tn):
    return [(i, x, y) for i, (x, y) in enumerate(P.d["taps"][tn])]
def core_taps(P, tn):
    return []
'''
PDN = ("add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}\n"
       "# M8 GRANT die reservation (type_m8_grant)\nset blk [ord::get_db_block]\n"
       "odb::dbObstruction_create $blk $lay 0 0 10 10\nodb::dbObstruction_create $blk $lay 0 20 10 30\n\nputs done\n")
SP_ON = {"gen_env": {"OT_GEN_STACK13": "1"}}


def rt(tmp_path):
    """an rt snapshot copy holding the post-gen tools (stack13 FILES resolve under it) and a stub schema"""
    r = tmp_path / "rt"
    dp = r / "tools" / "die_plan"
    dp.mkdir(parents=True)
    for n in COPY:
        shutil.copy(REPO / "tools" / "die_plan" / n, dp / n)
    (dp / "schema.py").write_text(SCHEMA_STUB)
    (r / "tools" / "fleet").mkdir()
    shutil.copy(REPO / "tools" / "fleet" / "ot_m12_hold.py", r / "tools" / "fleet" / "ot_m12_hold.py")   # P9: the reader of the exceptions file
    import socket
    hold = r / "tools" / "fleet" / "ot_m12_hold.py"                                                      # this machine plays the hub: a ledger at ~/coord is trusted only there
    hold.write_text(hold.read_text().replace('HUB_HOSTNAME = "tolerant-swine"', 'HUB_HOSTNAME = %r' % socket.gethostname()))
    (r / "physical" / "common_flow").mkdir(parents=True)
    (r / "physical" / "common_flow" / "stack13").symlink_to(REPO / "physical" / "common_flow" / "stack13")
    return r


def m8_kit(tmp_path, pins=True):
    """an M8-grant kit as the 12-03 generator writes it (formG): MAX_ROUTING_LAYER M8, the die M8 reservation, m8_grant.json"""
    k = tmp_path / "w" / "gen" / "kits" / "s81_t"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("export DIE_AREA = 0 0 100 100\nexport CORE_AREA = 1 1 99 99\nexport MAX_ROUTING_LAYER = M8\n")
    (k / "pdn.tcl").write_text(PDN)
    (k / "make_tracks.tcl").write_text("make_tracks M8 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n")
    (k / "setRC_rcx.tcl").write_text("set_layer_rc -layer M8 -resistance 1 -capacitance 1\n")
    (k / "m8_grant.json").write_text("{}")
    if pins:
        (k / "plan_pins.json").write_text(json.dumps({"pins": [{"name": "clk_t0", "layer": "M7", "x": 40.0, "y": 50.0},
                                                               {"name": "rst_n", "layer": "M7", "x": 20.0, "y": 30.0}]}))
    return k


def plan(tmp_path, **lb):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"taps": {"s81_t": [[10.0, 20.0]]}, "die": {"layer_budget": dict(lb)},
                             "partition_types": {"s81_t": {"stack_layers": "M3-M7"}}}))
    return p


def runner(tmp_path, fixlef=True):
    r = tmp_path / "w" / "gen" / "run_kit.sh"
    r.parent.mkdir(parents=True, exist_ok=True)
    r.write_text("make do-floorplan\n" + ("python3 -I /work/stack13.py fixlef --kit /work $L\n" if fixlef else ""))
    return str(r)


def bash(calls):
    def run_cmd(c):
        calls.append(c)
        p = subprocess.run(["bash", "-c", c], capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr
    return run_cmd


def step(sp, k, p, root, calls=None, probes=None, run_sh=None):
    return KW.stack13_postgen_step(sp, str(k), str(p), "s81_t", str(root), bash([] if calls is None else calls),
                                   bash([] if probes is None else probes), runner=run_sh)


def snap(k):
    return {f.name: f.read_bytes() for f in sorted(k.iterdir())}


def restored(k, before):
    after = snap(k)
    after.pop("stack13_postgen.json", None)
    after.pop("stack_ceiling.json", None)
    return after == before and not (k / ".stack13_postgen_backup").exists()


def test_requested_and_missing_is_patched_and_checked(tmp_path):
    k, calls = m8_kit(tmp_path), []
    ok, line = step(SP_ON, k, plan(tmp_path), rt(tmp_path), calls, run_sh=runner(tmp_path))
    assert ok and line.startswith("STACK13_POSTGEN PATCHED"), line
    cfg = (k / "config.mk").read_text()
    assert "export MAX_ROUTING_LAYER = M9" in cfg and "override export TECH_LEF = /work/stack13.lef" in cfg
    pdn = (k / "pdn.tcl").read_text()
    assert "# M8 GRANT" not in pdn and "# STACK13 BEGIN" in pdn
    assert not (k / "m8_grant.json").exists() and (k / "m8_grant.json.pre_stack14").exists()
    rec = json.loads((k / "stack13_kit.json").read_text())
    assert rec["die_reservation_removed"] == {"M8": 2} and [10.0, 20.0] in rec["taps"] and [40.0, 50.0] in rec["taps"]
    got = json.loads((k / "stack13_postgen.json").read_text())
    assert got["verdict"] == "PATCHED" and got["m9_cap"] == "ok" and got["m9_reservation"]["verdict"] == "PASS"
    assert len(calls) == 1 and "--max-layer M9" in calls[0] and "--plan-opt-in" not in calls[0]
    assert not (k / ".stack13_postgen_backup").exists()


def test_requested_and_patch_fails_is_refused(tmp_path):
    k = m8_kit(tmp_path, pins=False)                 # no plan_pins.json: stack13.patch cannot list the pads
    before = snap(k)
    ok, line = step(SP_ON, k, plan(tmp_path), rt(tmp_path))
    assert not ok and line.startswith("STACK13_POSTGEN FAIL") and "no plan_pins.json" in line, line
    assert json.loads((k / "stack13_postgen.json").read_text())["verdict"] == "FAIL"
    assert restored(k, before)


def test_requested_max_layer_stack13_refuses_is_refused_and_restored(tmp_path):
    k = m8_kit(tmp_path)
    before = snap(k)
    ok, line = step({"gen_env": {"OT_GEN_STACK13": "1", "OT_GEN_STACK13_MAX": "M12"}}, k, plan(tmp_path), rt(tmp_path))
    assert not ok and "STACK13_POSTGEN FAIL" in line and "M12 or above" in line, line
    assert restored(k, before)


def test_cons_signal_max_fails_only_where_the_plan_requires_signal_m9(tmp_path):
    k = m8_kit(tmp_path / "a")
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export OT_CONS_SIGNAL_MAX = M8\n")
    before = snap(k)
    ok, line = step(SP_ON, k, plan(tmp_path / "a", require_signal_m9=True), rt(tmp_path / "a"))
    assert not ok and "OT_CONS_SIGNAL_MAX = M8" in line and "kit restored" in line, line
    assert restored(k, before)
    k = m8_kit(tmp_path / "b")
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export OT_CONS_SIGNAL_MAX = M8\n")
    ok, line = step(SP_ON, k, plan(tmp_path / "b"), rt(tmp_path / "b"))
    assert ok and "PATCHED" in line and "m9_cap_advisory" in line, line


def test_runner_without_the_fixlef_step_is_a_warning(tmp_path):
    k = m8_kit(tmp_path)
    ok, line = step(SP_ON, k, plan(tmp_path), rt(tmp_path), run_sh=runner(tmp_path, fixlef=False))
    assert ok and "PATCHED" in line and "runner_warning" in line and "stack13.py fixlef" in line, line
    assert "stack13.py fixlef" in json.loads((k / "stack13_postgen.json").read_text())["runner_warning"]


def cons_fail(k):
    """make the patched kit fail a check: OT_CONS_SIGNAL_MAX M8 under a plan that requires signal M9"""
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export OT_CONS_SIGNAL_MAX = M8\n")


def test_reservation_check_failure_is_refused_and_restored(tmp_path, monkeypatch):
    r = rt(tmp_path)
    monkeypatch.syspath_prepend(str(r / "tools" / "die_plan"))
    for m in ("signoff", "stack13", "stack13_postgen", "kit_m9_cap_check", "schema"):
        monkeypatch.delitem(sys.modules, m, raising=False)
    signoff = importlib.import_module("signoff")
    PG = importlib.import_module("stack13_postgen")
    monkeypatch.setattr(signoff, "m9_reservation_check", lambda kit: dict(verdict="FAIL", reason="no keepouts"))
    k = m8_kit(tmp_path)
    before = snap(k)
    got = PG.ensure(k, str(plan(tmp_path)), "s81_t")
    assert got["verdict"] == "FAIL" and "m9_reservation_check FAIL: no keepouts" in got["reason"], got
    assert restored(k, before)


def test_requested_without_the_tool_on_the_host_is_refused(tmp_path):
    k = m8_kit(tmp_path)
    before = snap(k)
    ok, line = step(SP_ON, k, plan(tmp_path), tmp_path / "old_rt")
    assert not ok and "no tools/die_plan/stack13_postgen.py" in line, line
    assert snap(k) == before
    (k / "stack13_kit.json").write_text("{}")                     # the generator applied stack13: an older rt without the tool keeps it
    ok, line = step(SP_ON, k, plan(tmp_path), tmp_path / "old_rt")
    assert ok and line.startswith("STACK13_POSTGEN PRESENT") and "unchecked" in line, line


def test_the_real_schema_reads_the_die_layer_budget():
    src = (REPO / "tools" / "die_plan" / "schema.py").read_text()
    i = src.index("class Plan:")
    assert 'd = raw["die"]' in src[i:i + 2000] and 'self.layer_budget = dict(DEFAULT_LAYER_BUDGET, **d.get("layer_budget", {}))' in src[i:i + 4000]


def test_a_dead_run_backup_is_restored_before_anything_else(tmp_path):
    r = rt(tmp_path)
    k = m8_kit(tmp_path)
    before = snap(k)
    (k / ".stack13_postgen_backup").mkdir()                     # run 1 backed up, stripped pdn.tcl, then died
    for n in ("config.mk", "pdn.tcl", "make_tracks.tcl", "setRC_rcx.tcl", "m8_grant.json"):
        (k / ".stack13_postgen_backup" / n).write_bytes((k / n).read_bytes())
    (k / "pdn.tcl").write_text("half patched\n")
    (k / "m8_grant.json").rename(k / "m8_grant.json.pre_stack14")
    cons_fail(k)
    (k / ".stack13_postgen_backup" / "config.mk").write_bytes((k / "config.mk").read_bytes())
    before["config.mk"] = (k / "config.mk").read_bytes()
    ok, line = step(SP_ON, k, plan(tmp_path, require_signal_m9=True), r)       # this run fails a check
    assert not ok and "kit restored" in line, line
    assert restored(k, before)


def _gen_applied(tmp_path, r):
    """what the current generator writes: the kit already patched (stack13_kit.json)"""
    k = m8_kit(tmp_path)
    p = subprocess.run([sys.executable, "-I", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import stack13; stack13.patch(sys.argv[2], [(10.0, 20.0)])",
                        str(r / "tools" / "die_plan"), str(k)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return k


def test_requested_and_present_is_left_alone(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)
    before = snap(k)
    ok, line = step(SP_ON, k, plan(tmp_path), r, run_sh=runner(tmp_path))
    assert ok and line.startswith("STACK13_POSTGEN PRESENT"), line
    assert restored(k, before)


def test_a_present_kit_that_fails_a_check_is_refused(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)
    (k / "config.mk").write_text((k / "config.mk").read_text().replace("MAX_ROUTING_LAYER = M9", "MAX_ROUTING_LAYER = M8"))
    ok, line = step(SP_ON, k, plan(tmp_path), r)
    assert not ok and "is not the stack13 record's M9" in line, line


@pytest.mark.parametrize("env", [{}, {"OT_GEN_STACK13": "yes"}])
def test_default_stack_without_env_is_patched(tmp_path, env):
    """LAYER-DEFAULT 12-17: a row that sets no OT_GEN_STACK13 (e.g. a die_gen_env carrying only OT_GEN_M8_GRANT) gets M9 + the stack13 files,
    whatever the plan says (the plan no longer opts in)"""
    k, calls = m8_kit(tmp_path), []
    ok, line = step({"gen_env": dict(env, OT_GEN_M8_GRANT="1")}, k, plan(tmp_path), rt(tmp_path), calls, run_sh=runner(tmp_path))
    assert ok and line.startswith("STACK13_POSTGEN PATCHED") and "default stack M1-M9" in line, line
    assert "--default-stack" in calls[0] and "--low-stack-reason" not in calls[0] and "MAX_ROUTING_LAYER = M9" in (k / "config.mk").read_text()
    assert json.loads((k / "stack_ceiling.json").read_text())["max_layer"] == "M9"


@pytest.mark.parametrize("value,hit", [('13', 0), ('"13"', 0), ('13.5', 1), ('130', 1), ('"13x"', 1), ('"M3-M7"', 1), ('9', 1)])
def test_the_plan_probe(tmp_path, value, hit):
    p = tmp_path / "p.json"
    p.write_text('{"die": {"layer_budget": {"stack_layers": %s, "x": 1}}}' % value)
    assert bash([])(KW.stack13_plan_probe_cmd(str(p)))[0] == hit
    assert bash([])(KW.stack13_plan_probe_cmd(str(tmp_path / "gone.json")))[0] == 0       # unreadable: not "does not ask"


@pytest.mark.parametrize("doc,rc", [({"die": {"layer_budget": {"stack_layers": 13}}}, 0), ({"die": {"layer_budget": {"stack_layers": "13"}}}, 0),
                                    ({"die": {}, "partition_types": {"t": {"stack_layers": 13}}}, 1),     # a type-level 13: the grep hits, the die does not ask
                                    ({"die": {"layer_budget": {"stack_layers": 9}}}, 1)])
def test_the_plan_wants_check_reads_the_die_layer_budget(tmp_path, doc, rc):
    p = tmp_path / "p.json"
    p.write_text(json.dumps(doc))
    assert bash([])(KW.stack13_plan_wants_cmd(str(p)))[0] == rc
    p.write_text('{"die": {"layer_budget": {"stack_layers": 13,')                              # grep hit, JSON broken: unknown
    assert bash([])(KW.stack13_plan_wants_cmd(str(p)))[0] == 2


LOWR = {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": "fixture: owner-listed low stack"}


@pytest.mark.parametrize("env", [{"OT_GEN_STACK13_MAX": "M8"}, {"OT_GEN_STACK13": "0"}, {"OT_GEN_STACK13": "1", "OT_GEN_STACK13_MAX": "M7"},
                                 {"OT_GEN_STACK13_MAX": "M8", "OT_ALLOW_LOW_STACK": "1"}, {"OT_GEN_STACK13_MAX": "M8", "OT_ALLOW_LOW_STACK_REASON": "x"}])
def test_a_low_ceiling_without_the_override_is_refused_and_the_kit_untouched(tmp_path, env):
    k, calls = m8_kit(tmp_path), []
    before = snap(k)
    ok, line = step({"gen_env": env}, k, plan(tmp_path), rt(tmp_path), calls)
    assert not ok and line.startswith("STACK13_POSTGEN FAIL") and "OT_ALLOW_LOW_STACK" in line, line
    assert calls == [] and snap(k) == before


def test_a_plan_asking_a_low_stack_is_refused_by_the_postgen_tool(tmp_path):
    k = m8_kit(tmp_path)
    before = snap(k)
    ok, line = step({"gen_env": {}}, k, plan(tmp_path, stack_layers=9), rt(tmp_path))
    assert not ok and "routing ceiling refused" in line and "stack_layers=9" in line and "OT_ALLOW_LOW_STACK" in line, line
    assert restored(k, before)


def test_the_documented_override_is_logged_and_lets_a_low_ceiling_through(tmp_path):
    k, calls = m8_kit(tmp_path / "a"), []
    before = snap(k)
    ok, line = step({"gen_env": dict(LOWR, OT_GEN_STACK13="0")}, k, plan(tmp_path / "a"), rt(tmp_path / "a"), calls)
    assert ok and "LOW-STACK" in line and LOWR["OT_ALLOW_LOW_STACK_REASON"] in line and calls == [] and snap(k) == before
    k, calls = m8_kit(tmp_path / "b"), []
    ok, line = step({"gen_env": dict(LOWR, OT_GEN_STACK13_MAX="M8")}, k, plan(tmp_path / "b"), rt(tmp_path / "b"), calls, run_sh=runner(tmp_path / "b"))
    assert ok and "PATCHED" in line and '"max_routing_layer": "M8"' in line, line
    assert f"--low-stack-reason" in calls[0]
    rec = json.loads((k / "stack_ceiling.json").read_text())
    assert rec["max_layer"] == "M8" and rec["low_stack_reason"] == LOWR["OT_ALLOW_LOW_STACK_REASON"]


EXC_HEADER = "# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"


def exc_file(tmp_path, monkeypatch, *rows):
    """HOME -> tmp, with ~/coord/lanes/M10-M11-EXCEPTIONS.tsv holding ROWS (the hold's default path, which the tool reads on the build host)"""
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    f = tmp_path / "home" / "coord" / "lanes" / "M10-M11-EXCEPTIONS.tsv"
    f.parent.mkdir(parents=True)
    f.write_text(EXC_HEADER + "".join("\t".join(r) + "\n" for r in rows))
    return f


def with_placement(k, body=b"place_macro u0 1 2 R0\n"):
    """give the kit a fixed macro placement file (what m11_exception binds a row to) -> its sha256"""
    import hashlib
    (k / "macro_place.tcl").write_bytes(body)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export MACRO_PLACEMENT_TCL = /work/macro_place.tcl\n")
    return hashlib.sha256(body).hexdigest()


def prov_row(k, sha, unit="s81_t", layer="M11", counted="arm (not counted; basis=PROVISIONAL)", expires=None, bind=True):
    import time
    exp = expires or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 3600))
    b = " [bind kit=%s host=h sha=%s expires=%s]" % (k, sha, exp) if bind else ""
    return (unit, layer, "basis=PROVISIONAL ref=OWNER 12-18; M9 kit x" + b, "S81", counted, "S81", "-")


def test_a_provisional_exceptions_row_stands_in_for_the_plans_stack_exception(tmp_path, monkeypatch):
    """P9 12-18: the plan lists no stack_exception; the exceptions file's BOUND arm row for this very kit admits M11 here, as it does at the hold"""
    k = m8_kit(tmp_path)
    sha = with_placement(k)
    f = exc_file(tmp_path, monkeypatch, prov_row(k, sha))
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, plan(tmp_path), rt(tmp_path))
    assert ok and '"max_routing_layer": "M11"' in line and '"exception_row"' in line and "PROVISIONAL" in line, line
    rec = json.loads((k / "stack13_postgen.json").read_text())["exception_row"]
    assert rec["unit"] == "s81_t" and rec["file"] == str(f) and len(rec["file_sha256"]) == 64 and rec["bind"]["kit"] == str(k)     # the receipt names its source
    import hashlib
    assert rec["file_sha256"] == hashlib.sha256(f.read_bytes()).hexdigest()
    ceil = json.loads((k / "stack_ceiling.json").read_text())
    assert ceil["max_layer"] == "M11" and "exceptions file" in json.dumps(ceil)
    # each way the row stops granting, one at a time: the kit is refused and untouched
    import time
    past = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 60))
    cases = (("struck", lambda k, s: prov_row(k, s, counted="struck (not counted; basis=PROVISIONAL-STRUCK)")),
             ("other unit bound elsewhere", lambda k, s: prov_row("/elsewhere/gen/x", s)),
             ("layer M10", lambda k, s: prov_row(k, s, layer="M10")),
             ("old stack row", lambda k, s: prov_row(k, s, counted="counted")),
             ("expired", lambda k, s: prov_row(k, s, expires=past)),
             ("no bind (an old unit-name row)", lambda k, s: prov_row(k, s, bind=False, counted="arm (not counted)")),
             ("other placement", lambda k, s: prov_row(k, "0" * 64)))
    for name, mk in cases:
        d = tmp_path / name.replace(" ", "_")
        k = m8_kit(d)
        s = with_placement(k)
        f.write_text(EXC_HEADER + "\t".join(mk(k, s)) + "\n")
        ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, plan(d), rt(d))
        assert ok and '"exception_row_pending"' in line and ("no bound arm row" in line or "bound to macro_place" in line), (name, line)     # generated, row still pending
        assert "exception_row\"" not in line.replace("exception_row_pending", "")                                                          # and no row is recorded as granting


def test_the_exceptions_row_never_admits_what_it_does_not_name(tmp_path, monkeypatch):
    k = m8_kit(tmp_path)
    sha = with_placement(k)
    exc_file(tmp_path, monkeypatch, prov_row(k, sha))
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M12"}}, k, plan(tmp_path), rt(tmp_path))     # M12 is never a block layer
    assert not ok and "M12" in line, line
    k = m8_kit(tmp_path / "x")
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, plan(tmp_path / "x", stack_exception={"max": "M10", "reason": "listed"}), rt(tmp_path / "x"))
    assert not ok, line                                       # a plan that lists a DIFFERENT exception is not overridden by the file


def test_the_exceptions_cli_argument_reaches_ensure(tmp_path, monkeypatch):
    """--exceptions FILE (P9): run the tool itself with a file that is not ~/coord's"""
    k = m8_kit(tmp_path)
    sha = with_placement(k)
    monkeypatch.setenv("HOME", str(tmp_path / "emptyhome"))
    f = tmp_path / "my.tsv"
    f.write_text(EXC_HEADER + "\t".join(prov_row(k, sha)) + "\n")
    r = rt(tmp_path)
    cmd = ["python3", "-I", str(r / "tools/die_plan/stack13_postgen.py"), str(k), "--plan", str(plan(tmp_path)), "--type", "s81_t", "--max-layer", "M11"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    assert p.returncode == 3 and "STACK13_POSTGEN FAIL" in p.stdout, p.stdout                          # ~/coord has no file: refused
    p = subprocess.run(cmd + ["--exceptions", str(f)], capture_output=True, text=True)
    assert p.returncode == 0 and "STACK13_POSTGEN PATCHED" in p.stdout and "exception_row" in p.stdout, p.stdout + p.stderr


def test_a_present_kit_records_the_row_in_its_receipt_too(tmp_path, monkeypatch):
    """the generator applied stack13 itself (PRESENT path): the receipt still names the row the ceiling came from"""
    k = m8_kit(tmp_path)
    sha = with_placement(k)
    exc_file(tmp_path, monkeypatch, prov_row(k, sha))
    rtp, pl = rt(tmp_path), plan(tmp_path)
    ok, _ = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, pl, rtp)
    assert ok
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, pl, rtp)      # second pass: the kit is already stack13 -> PRESENT
    assert ok and "PRESENT" in line and '"exception_row"' in line, line
    assert json.loads((k / "stack13_postgen.json").read_text())["exception_row"]["unit"] == "s81_t"


def test_m10_m11_need_the_plans_listed_exception(tmp_path, monkeypatch):
    exc_file(tmp_path, monkeypatch)                           # no row: hermetic against the real hub file
    k = m8_kit(tmp_path / "a")
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, plan(tmp_path / "a"), rt(tmp_path / "a"))
    assert ok and '"exception_row_pending"' in line, line      # COORD 12-23: the kit is generated; the admission hold refuses its first launch (test below)
    k = m8_kit(tmp_path / "b")
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, plan(tmp_path / "b", stack_exception={"max": "M11", "reason": "listed"}),
                    rt(tmp_path / "b"))
    assert ok and '"max_routing_layer": "M11"' in line, line


def test_a_failed_patch_restores_files_the_patch_renames_over(tmp_path):
    k = m8_kit(tmp_path)
    (k / "m8_grant.json").rename(k / "m8_grant.json.pre_stack14")       # an earlier stack14 kit: the grant was moved aside already
    (k / "stack14_kit.json").write_text('{"v": 14}')
    cons_fail(k)
    before = snap(k)
    ok, line = step(SP_ON, k, plan(tmp_path, require_signal_m9=True), rt(tmp_path))
    assert not ok and "kit restored" in line, line
    assert restored(k, before)


def test_an_override_max_routing_layer_the_patch_misses_is_refused(tmp_path):
    k = m8_kit(tmp_path)
    (k / "config.mk").write_text("override export MAX_ROUTING_LAYER = M8\n" + (k / "config.mk").read_text())
    before = snap(k)
    ok, line = step(SP_ON, k, plan(tmp_path), rt(tmp_path))
    assert not ok and "M8 / M9" in line and "kit restored" in line, line
    assert restored(k, before)


def test_a_core_kit_is_checked_never_patched_and_only_warned(tmp_path):
    k, calls, r = m8_kit(tmp_path), [], str(rt(tmp_path))
    before = snap(k)
    ok, line = KW.stack13_postgen_step(SP_ON, str(k), str(plan(tmp_path)), "core__v0123", r, bash(calls), bash([]), core=True)
    assert ok and "CORE-NOT-STACK13" in line and "NOT a stack13 kit" in line and calls == [] and snap(k) == before
    ok, line = KW.stack13_postgen_step({"gen_env": {}}, str(k), str(plan(tmp_path, stack_layers=13)), "core__v0123", r, bash(calls), bash([]), core=True)
    assert (ok, line) == (True, "")                     # the default stack never patches (nor warns about) a hardened core kit: it keeps its own ceiling
    (k / "stack13_kit.json").write_text("{}")
    ok, line = KW.stack13_postgen_step(SP_ON, str(k), str(plan(tmp_path)), "core__v0123", r, bash(calls), bash([]), core=True)
    assert ok and "PRESENT" in line and calls == []
    (k / "stack13_kit.json").unlink()
    assert KW.stack13_postgen_step({"gen_env": {}}, str(k), str(plan(tmp_path)), "core__v0123", r, bash(calls), bash([]),
                                   core=True) == (True, "")


def test_a_resumed_kit_must_already_be_a_stack13_kit(tmp_path):
    k = m8_kit(tmp_path)
    run = bash([])
    rc, txt = run(KW.stack13_resume_cmd(str(k)))
    assert rc == 3 and "STACK13_RESUME_MISSING" in txt
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    asks, never = plan(tmp_path / "a", stack_layers=13), plan(tmp_path / "b")
    rc, txt = run(KW.stack13_resume_cmd(str(k), str(asks)))
    assert rc == 3 and "STACK13_RESUME_MISSING" in txt
    rc, txt = run(KW.stack13_resume_cmd(str(k), str(never)))
    assert rc == 0 and "STACK13_RESUME_NOTREQ" in txt
    rc, txt = run(KW.stack13_resume_cmd(str(k), str(tmp_path / "pruned.json")))
    assert rc == 0 and "STACK13_RESUME_UNKNOWN" in txt
    (k / "stack13_kit.json").write_text("{}")
    (k / "stack13_postgen.json").write_text(json.dumps({"verdict": "PATCHED", "reason": "x"}, indent=1))     # the post-gen step passed
    for p in (None, str(asks)):
        rc, txt = run(KW.stack13_resume_cmd(str(k), p))
        assert rc == 0 and "STACK13_RESUME_OK" in txt


def test_run_item_runs_the_guard_after_each_gen_flow_refresh_and_on_resume():
    src = Path(KW.__file__).read_text()
    guard = src.index("    def stack13_guard(K, plan, runner, core=False):")
    assert 'return fail("stack13_postgen"' in src[guard:src.index("    def resume_release(kit):", guard)]
    core = src.index("GEN_NO_KIT: core generator exit 0")
    assert (src.index('flow_refresh("gen")', core) < src.index("stack13_guard(K, plan, runner.format(kit=K, work=W), core=True)", core)
            < src.index("    elif reuse_applied:", core))
    typ = src.index("GEN_NO_KIT: gen.py exit 0 but wrote no kit")
    assert (src.index('flow_refresh("gen")', typ) < src.index('stack13_guard(K, plan_ov, f"{W}/gen/run_kit.sh")', typ)
            < src.index('if sp.get("prov_views"):', typ))
    res = src.index("    if (resume_from or resume_reviewed) and _s13mode:")
    blk = src[res:src.index("    if resume_from:\n        kh_, _, K_", res)]
    assert "stack13_resume_cmd(K_, _pl, m9_config_ok=" in blk and 'res.get("stack13_plan")' in blk
    assert 'if "STACK13_RESUME_MISSING" in (_txt or ""):' in blk and 'return fail("stack13_resume", f"INFRA:' in blk     # no answer is not a stack13 refusal
    assert 'res["stack13_plan"] = str(plan)' in src[guard:guard + 1500]


def _resume(k, plan=None):
    return bash([])(KW.stack13_resume_cmd(str(k), plan))


def test_a_resume_needs_a_passing_receipt_not_just_the_record(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)                                          # the generator applied stack13: stack13_kit.json present
    rc, txt = _resume(k)
    assert rc == 0 and "STACK13_RESUME_NORECEIPT" in txt                 # no receipt: run-item writes one (auto-receipt), see below
    (k / "config.mk").write_text((k / "config.mk").read_text().replace("MAX_ROUTING_LAYER = M9", "MAX_ROUTING_LAYER = M8"))
    ok, line = step(SP_ON, k, plan(tmp_path), r)                          # (a) the post-gen checks FAIL; the record stays
    assert not ok and (k / "stack13_kit.json").is_file()
    assert json.loads((k / "stack13_postgen.json").read_text())["verdict"] == "FAIL"
    for p in (None, str(plan(tmp_path, stack_layers=13)), str(plan(tmp_path))):
        rc, txt = _resume(k, p)
        assert rc == 3 and "STACK13_RESUME_INVALID" in txt, (p, txt)       # refused whatever the plan says


def test_a_resume_of_a_run_killed_between_the_record_and_the_checks_is_refused(tmp_path):
    k = m8_kit(tmp_path)
    ok, line = step(SP_ON, k, plan(tmp_path), rt(tmp_path), run_sh=runner(tmp_path))
    assert ok and "PATCHED" in line
    rc, txt = _resume(k)
    assert rc == 0 and "STACK13_RESUME_OK" in txt                        # a PATCHED kit resumes
    (k / ".stack13_postgen_backup").mkdir()                                # (b) killed after stack13.patch wrote the record, before the checks
    rc, txt = _resume(k)
    assert rc == 3 and "STACK13_RESUME_INVALID backup dir" in txt
    (k / ".stack13_postgen_backup").rmdir()
    (k / "stack13_postgen.json").unlink()                                  # no receipt, no backup: the auto-receipt path
    rc, txt = _resume(k)
    assert rc == 0 and "STACK13_RESUME_NORECEIPT" in txt


def test_a_present_receipt_resumes_and_a_core_kit_needs_only_the_record(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)
    ok, line = step(SP_ON, k, plan(tmp_path), r, run_sh=runner(tmp_path))
    assert ok and "PRESENT" in line
    assert _resume(k)[0] == 0
    c = m8_kit(tmp_path / "core")
    (c / "stack13_kit.json").write_text("{}")
    rc, txt = bash([])(KW.stack13_resume_cmd(str(c), receipt=False))
    assert rc == 0 and "STACK13_RESUME_OK" in txt


def test_run_item_refuses_an_invalid_resumed_kit():
    src = Path(KW.__file__).read_text()
    res = src.index("    if (resume_from or resume_reviewed) and _s13mode:")
    blk = src[res:src.index("    if resume_from:\n        kh_, _, K_", res)]
    assert blk.index('if "STACK13_RESUME_INVALID" in (_txt or ""):') < blk.index('if "STACK13_RESUME_MISSING" in (_txt or ""):')
    assert "stack13_resume_cmd(kit, receipt=False)" in src


def _receipt(r, k, p=None, run_sh=None):
    return KW.stack13_postgen_verdict(*bash([])(KW.stack13_receipt_cmd(str(r), str(k), p, run_sh)))


def test_auto_receipt_checks_an_old_stack13_kit_and_never_patches(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)                                          # a stack13 kit made before STACK13-POSTGEN: no receipt
    before = snap(k)
    ok, line = _receipt(r, k, str(plan(tmp_path)), runner(tmp_path, fixlef=False))
    assert ok and line.startswith("STACK13_POSTGEN PRESENT") and "check-only" in line and "runner_warning" in line, line
    after = snap(k)
    rec = json.loads(after.pop("stack13_postgen.json"))
    assert after == before and rec["verdict"] == "PRESENT"               # only the receipt was written
    assert _resume(k) == (0, "STACK13_RESUME_OK\n")                      # the next resume needs no check


def test_auto_receipt_refuses_a_failing_kit_and_never_touches_an_m8_kit(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)
    (k / "config.mk").write_text((k / "config.mk").read_text().replace("MAX_ROUTING_LAYER = M9", "MAX_ROUTING_LAYER = M8"))
    ok, line = _receipt(r, k)                                              # no plan: still checked
    assert not ok and "is not the stack13 record's M9" in line, line
    assert json.loads((k / "stack13_postgen.json").read_text())["verdict"] == "FAIL"
    assert _resume(k)[0] == 3                                              # a FAIL receipt keeps refusing
    m8 = m8_kit(tmp_path / "m8")
    before = snap(m8)
    ok, line = _receipt(r, m8, str(plan(tmp_path)))
    assert not ok and "STACK13_POSTGEN ERROR" in line and "never patches" in line
    assert snap(m8) == before                                              # untouched, and no receipt (ERROR is never written)
    b = _gen_applied(tmp_path / "bk", r)
    (b / ".stack13_postgen_backup").mkdir()
    ok, line = _receipt(r, b)
    assert not ok and "never restores" in line and (b / ".stack13_postgen_backup").is_dir()
    assert not (b / "stack13_postgen.json").exists() and _resume(b)[0] == 3       # the backup dir itself keeps refusing


def test_a_transient_check_error_writes_no_receipt_and_the_next_resume_retries(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)
    good = (k / "stack13_kit.json").read_bytes()
    (k / "stack13_kit.json").write_text("{not json")                     # unreadable input: the check cannot run
    ok, line = _receipt(r, k)
    assert not ok and line.startswith("STACK13_POSTGEN ERROR") and "could not run" in line, line
    assert not (k / "stack13_postgen.json").exists()
    assert _resume(k) == (0, "STACK13_RESUME_NORECEIPT\n")                 # the next resume runs the check again
    (k / "stack13_kit.json").write_bytes(good)
    ok, line = _receipt(r, k)
    assert ok and "PRESENT" in line
    rcp = r / "tools" / "die_plan"                                         # an exception inside a check (signoff raises): ERROR, nothing written
    (k / "stack13_postgen.json").unlink()
    (rcp / "signoff.py").write_text((rcp / "signoff.py").read_text() + "\ndef m9_reservation_check(kit):\n    raise RuntimeError('nfs hiccup')\n")
    ok, line = _receipt(r, k)
    assert not ok and "ERROR" in line and "nfs hiccup" in line and not (k / "stack13_postgen.json").exists()


def test_a_definite_failed_check_is_written_as_fail(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)
    (k / "config.mk").write_text((k / "config.mk").read_text().replace("MAX_ROUTING_LAYER = M9", "MAX_ROUTING_LAYER = M11"))
    ok, line = _receipt(r, k)                                              # the epyc13 mus.m11 shape: config M11 over a record of M9
    assert not ok and line.startswith("STACK13_POSTGEN FAIL") and "M11 is not the stack13 record's M9" in line
    assert json.loads((k / "stack13_postgen.json").read_text())["verdict"] == "FAIL"
    assert _resume(k)[0] == 3


def test_the_receipt_is_written_atomically(tmp_path, monkeypatch):
    r = rt(tmp_path)
    monkeypatch.syspath_prepend(str(r / "tools" / "die_plan"))
    for m in ("signoff", "stack13", "stack13_postgen", "kit_m9_cap_check", "schema"):
        monkeypatch.delitem(sys.modules, m, raising=False)
    PG = importlib.import_module("stack13_postgen")
    k = m8_kit(tmp_path)
    PG._write(k, {"verdict": "PRESENT", "reason": "old"})
    import os

    def boom(a, b):
        raise OSError(28, "No space left on device")
    monkeypatch.setattr(os, "replace", boom)
    PG._write(k, {"verdict": "FAIL", "reason": "new"})
    assert json.loads((k / "stack13_postgen.json").read_text())["reason"] == "old"          # the old receipt stays whole
    assert not [p for p in k.iterdir() if p.name.startswith(".stack13_postgen.json.")]       # no temp file left
    monkeypatch.undo()
    j = m8_kit(tmp_path / "j")
    monkeypatch.setattr(json, "dumps", lambda *a, **kw: (_ for _ in ()).throw(OSError("disk full mid-write")))
    PG._write(j, {"verdict": "FAIL"})
    assert not (j / "stack13_postgen.json").exists() and not [p for p in j.iterdir() if p.name.startswith(".stack13_postgen")]


def test_auto_receipt_with_an_unreadable_plan_is_checked_with_cons_advisory(tmp_path):
    r = rt(tmp_path)
    k = _gen_applied(tmp_path, r)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export OT_CONS_SIGNAL_MAX = M8\n")
    ok, line = _receipt(r, k, str(tmp_path / "pruned_plan.json"))
    assert ok and "PRESENT" in line and "plan_note" in line, line


def test_run_item_auto_receipt_on_resume():
    src = Path(KW.__file__).read_text()
    res = src.index("    if (resume_from or resume_reviewed) and _s13mode:")
    blk = src[res:src.index("    if resume_from:\n        kh_, _, K_", res)]
    i = blk.index('if "STACK13_RESUME_NORECEIPT" in (_txt or ""):')
    assert i < blk.index('if "STACK13_RESUME_INVALID" in (_txt or ""):') < blk.index('if "STACK13_RESUME_MISSING" in (_txt or ""):')
    assert "stack13_receipt_cmd(flow_refresh_root(sp, None)[0], K_" in blk and "if not _aok:" in blk


@pytest.mark.parametrize("mode", ["lift", "rollback", "no-request", "check-only"])
def test_generator_already_applied_stack_but_cons_signal_cap_lags(tmp_path, monkeypatch, mode):
    r = rt(tmp_path)
    monkeypatch.syspath_prepend(str(r / "tools" / "die_plan"))
    for m in ("signoff", "stack13", "stack13_postgen", "kit_m9_cap_check", "schema"):
        monkeypatch.delitem(sys.modules, m, raising=False)
    pg = importlib.import_module("stack13_postgen")
    k = m8_kit(tmp_path)
    p = str(plan(tmp_path))
    assert pg.ensure(k, p, "s81_t")["verdict"] == "PATCHED"
    cfg = k / "config.mk"
    cfg.write_text(cfg.read_text() + "export OT_CONS_SIGNAL_MAX = M8\n")
    meta = k / "cons_kit.json"
    meta.write_text('{"signal_max_layer":{"signal_max":"M8"}}')
    for f in (cfg, meta):
        (tmp_path / f.name).hardlink_to(f)
    if mode == "rollback":
        monkeypatch.setattr(pg, "checks", lambda *a: (["forced rejection"], {}))
    if mode == "check-only":
        got = pg.check_only(k, p)
    else:
        got = pg.ensure(k, p, "s81_t", cons_request=None if mode == "no-request" else "M9")
    assert "OT_CONS_SIGNAL_MAX = M8" in (tmp_path / cfg.name).read_text()
    assert "M8" in (tmp_path / meta.name).read_text()
    if mode == "lift":
        assert got["verdict"] == "PATCHED", got
        receipt = json.loads((k / "stack_ceiling.json").read_text())
        assert not receipt["pending_m9apply"] and receipt["effective_signal_max"] == "M9"
        assert json.loads(meta.read_text())["signal_max_layer"]["signal_max"] == "M9"
        assert pg.ensure(k, p, "s81_t", cons_request="M9")["verdict"] == "PRESENT"
    else:
        assert got["verdict"] == ("FAIL" if mode == "rollback" else "PRESENT"), got
        for f in (cfg, meta):
            assert f.read_bytes() == (tmp_path / f.name).read_bytes()


def test_partial_save_and_repeated_restore(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(HERE.parent / "die_plan"))
    import stack13_postgen as pg
    k = m8_kit(tmp_path)
    before = snap(k)
    original = pg.shutil.copy2
    def fail(src, dst):
        if src.name == "make_tracks.tcl":
            raise OSError("no space")
        return original(src, dst)
    with monkeypatch.context() as m:
        m.setattr(pg.shutil, "copy2", fail)
        with pytest.raises(OSError):
            pg._backup(k, pg.PATCH_FILES)
    assert restored(k, before)
    had = pg._backup(k, pg.PATCH_FILES)
    (k / "config.mk").write_text("partial")
    with monkeypatch.context() as m:
        m.setattr(pg.shutil, "copy2", fail)
        with pytest.raises(OSError):
            pg._restore(k, pg.PATCH_FILES, had)
    pg._restore(k, pg.PATCH_FILES, had)
    assert restored(k, before)


def test_cons_override_does_not_silently_keep_m8(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(HERE.parent / "die_plan"))
    import stack13_postgen as pg
    k = m8_kit(tmp_path)
    with (k / "config.mk").open("a") as f:
        f.write("override export OT_CONS_SIGNAL_MAX := M8\nexport OT_CONS_SIGNAL_MAX = M9\n")
    (k / "stack13_kit.json").write_text("{}")
    got = pg.ensure(k, taps=[], layer_budget={}, cons_request="M9")
    assert got["verdict"] == "FAIL" and "ambiguous" in got["reason"]


def test_m11_kit_is_generated_without_a_row_and_the_hold_refuses_its_first_launch_1223(tmp_path, monkeypatch):
    """COORD 12-23 (circle): the row is bound to the generated kit's macro_place sha256, so generation must finish without it; the first launch step
    (the admission hold every place / route passes) refuses the kit until a bound row exists, then admits it"""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fleet"))
    import ot_m12_hold as H
    k = m8_kit(tmp_path)
    sha = with_placement(k)
    f = exc_file(tmp_path, monkeypatch)                                         # an exceptions file with no rows
    monkeypatch.setattr(H, "EXCEPTIONS", str(f))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, plan(tmp_path), rt(tmp_path))
    assert ok and "PATCHED" in line and '"exception_row_pending"' in line, line   # the kit exists, the row is pending
    assert 'MAX_ROUTING_LAYER = M11' in (k / "config.mk").read_text().replace(":=", "=") or "M11" in (k / "config.mk").read_text()
    cmd = ["bash", "run_kit.sh", "place"]
    assert H.refusal(str(k), cmd, env={}).startswith("HELD")                    # the first launch step refuses it
    assert H.refusal(str(k), ["bash", "run_kit.sh", "route"], env={}).startswith("HELD")
    f.write_text(EXC_HEADER + "\t".join(prov_row(k, sha)) + "\n")               # the row, bound to the generated kit's placement
    assert H.refusal(str(k), cmd, env={}) == ""                                 # now admitted
    # without the flag (default) the old refusal stands: the flag is only passed for an M10 / M11 request
    k2 = m8_kit(tmp_path / "y")
    f.write_text(EXC_HEADER)
    r = rt(tmp_path / "y")
    p = subprocess.run(["python3", "-I", str(r / "tools/die_plan/stack13_postgen.py"), str(k2), "--plan", str(plan(tmp_path / "y")), "--type", "s81_t", "--max-layer", "M11",
                        "--exceptions", str(f)], capture_output=True, text=True)
    assert p.returncode == 3 and "FAIL" in p.stdout, p.stdout
    # and the deferral never lifts M12
    k3 = m8_kit(tmp_path / "z")
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M12"}}, k3, plan(tmp_path / "z"), rt(tmp_path / "z"))
    assert not ok and "M12" in line


def test_only_an_m10_m11_request_defers_the_row_1223():
    assert "--defer-exception-row" in KW.stack13_postgen_cmd("/rt", "/k", "/p.json", "t", "M11", defer_row=True)
    assert "--defer-exception-row" not in KW.stack13_postgen_cmd("/rt", "/k", "/p.json", "t", "M9")
    seen = []
    KW.stack13_postgen_step({"gen_env": {"OT_GEN_STACK13_MAX": "M11", "OT_GEN_STACK13": "1"}}, "/k", "/p.json", "t", "/rt", lambda c: (seen.append(c) or (0, "STACK13_POSTGEN PATCHED /k: x")), lambda c: (0, ""))
    KW.stack13_postgen_step({"gen_env": {"OT_GEN_STACK13_MAX": "M9", "OT_GEN_STACK13": "1"}}, "/k", "/p.json", "t", "/rt", lambda c: (seen.append(c) or (0, "STACK13_POSTGEN PATCHED /k: x")), lambda c: (0, ""))
    assert "--defer-exception-row" in seen[0] and "--defer-exception-row" not in seen[1]


def test_the_hold_compares_the_kits_macro_placement_sha_with_the_row_1223(tmp_path, monkeypatch):
    """PR-REVIEW-2 on the deferred M11 row: bound_match compared only the kit dir, so a row with another sha, or a macro_place.tcl changed after the row was written, was
    admitted at launch.  The hold now requires the sha, names the expected one in the HELD text, and fails closed on an unreadable placement."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fleet"))
    import ot_m12_hold as H
    k = m8_kit(tmp_path)
    sha = with_placement(k)
    f = exc_file(tmp_path, monkeypatch)
    monkeypatch.setattr(H, "EXCEPTIONS", str(f))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)
    ok, line = step({"gen_env": {"OT_GEN_STACK13_MAX": "M11"}}, k, plan(tmp_path), rt(tmp_path))
    assert ok and "exception_row_pending" in line
    cmd = ["bash", "run_kit.sh", "place"]
    f.write_text(EXC_HEADER + "\t".join(prov_row(k, "0" * 64)) + "\n")                       # wrong sha
    why = H.refusal(str(k), cmd, env={})
    assert why.startswith("HELD") and "0" * 64 in why and sha in why, why                    # names the expected sha and the kit's
    f.write_text(EXC_HEADER + "\t".join(prov_row(k, sha)) + "\n")                            # right sha: admitted
    assert H.refusal(str(k), cmd, env={}) == ""
    (k / "macro_place.tcl").write_bytes(b"place_macro u0 9 9 R0\n")                          # placement changed afterwards
    assert H.refusal(str(k), cmd, env={}).startswith("HELD")
    (k / "macro_place.tcl").write_bytes(b"place_macro u0 1 2 R0\n")
    assert H.refusal(str(k), cmd, env={}) == ""                                              # restored: admitted again
    (k / "macro_place.tcl").unlink()                                                         # unreadable: fail closed
    assert H.refusal(str(k), cmd, env={}).startswith("HELD")


def test_a_make_expression_or_missing_placement_has_no_sha_1223(tmp_path):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fleet"))
    import ot_m12_hold as H
    (tmp_path / "m.tcl").write_bytes(b"x")
    assert H.macro_sha(tmp_path, "export MACRO_PLACEMENT_TCL = $(KIT)/m.tcl\n") is None
    assert H.macro_sha(tmp_path, "export MACRO_PLACEMENT_TCL = /work/m.tcl\n") is not None
    assert H.macro_sha(tmp_path, "export MACRO_PLACEMENT_TCL = /work/nope.tcl\n") is None
    assert H.macro_sha(tmp_path, "") is None
