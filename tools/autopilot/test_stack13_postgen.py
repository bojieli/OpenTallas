"""STACK13-POSTGEN 12-16 (FORMG-GEN-PIN option (b)): a row that asked for stack13 (OT_GEN_STACK13=1) and whose generator did not apply it
(bind-pinned whole rt older than stack13) is patched after gen and checked, or REFUSED; a row that did not ask is untouched.
The step runs the real stack13_postgen.py / stack13.py / kit_m9_cap_check.py / signoff.py from a copied rt (a stub schema.py gives the
plan's taps), through bash, as the wave does.
    python3 -m pytest -q tools/autopilot/test_stack13_postgen.py"""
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
COPY = ("stack13.py", "stack13_postgen.py", "kit_m9_cap_check.py", "signoff.py", "sdc_lint.py", "signoff_profile.py")
SCHEMA_STUB = '''import json
from pathlib import Path
def load(p):
    return json.loads(Path(p).read_text())
class Plan:
    def __init__(self, d, path):
        self.d = d
def tap_grid(P, tn):
    return [(i, x, y) for i, (x, y) in enumerate(P.d["taps"][tn])]
def core_taps(P, tn):
    return []
'''
PDN = ("add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}\n"
       "# M8 GRANT die reservation (type_m8_grant)\nset blk [ord::get_db_block]\n"
       "odb::dbObstruction_create $blk $lay 0 0 10 10\nodb::dbObstruction_create $blk $lay 0 20 10 30\n\nputs done\n")


def rt(tmp_path):
    """an rt snapshot copy holding the post-gen tools (stack13 FILES resolve under it) and a stub schema"""
    r = tmp_path / "rt"
    dp = r / "tools" / "die_plan"
    dp.mkdir(parents=True)
    for n in COPY:
        shutil.copy(REPO / "tools" / "die_plan" / n, dp / n)
    (dp / "schema.py").write_text(SCHEMA_STUB)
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


def plan(tmp_path):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"taps": {"s81_t": [[10.0, 20.0]]}}))
    return p


def bash(calls):
    def run_cmd(c):
        calls.append(c)
        p = subprocess.run(["bash", "-c", c], capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr
    return run_cmd


def snap(k):
    return {f.name: f.read_bytes() for f in sorted(k.iterdir())}


SP_ON = {"gen_env": {"OT_GEN_STACK13": "1"}}


def test_requested_and_missing_is_patched_and_checked(tmp_path):
    k, calls = m8_kit(tmp_path), []
    ok, line = KW.stack13_postgen_step(SP_ON, str(k), str(plan(tmp_path)), "s81_t", str(rt(tmp_path)), bash(calls))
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
    assert len(calls) == 1 and "--max-layer M9" in calls[0]


def test_requested_and_patch_fails_is_refused(tmp_path):
    k, calls = m8_kit(tmp_path, pins=False), []     # no plan_pins.json: stack13.patch cannot list the pads
    ok, line = KW.stack13_postgen_step(SP_ON, str(k), str(plan(tmp_path)), "s81_t", str(rt(tmp_path)), bash(calls))
    assert not ok and line.startswith("STACK13_POSTGEN FAIL") and "no plan_pins.json" in line, line
    assert not (k / "stack13_kit.json").exists()
    assert json.loads((k / "stack13_postgen.json").read_text())["verdict"] == "FAIL"


def test_requested_and_a_check_fails_is_refused(tmp_path):
    k = m8_kit(tmp_path)
    ok, line = KW.stack13_postgen_step({"gen_env": {"OT_GEN_STACK13": "1", "OT_GEN_STACK13_MAX": "M8"}}, str(k), str(plan(tmp_path)),
                                       "s81_t", str(rt(tmp_path)), bash([]))
    assert not ok and "STACK13_POSTGEN FAIL" in line and "M8" in line, line
    assert "MAX_ROUTING_LAYER = M8" in (k / "config.mk").read_text()


def test_requested_without_the_tool_on_the_host_is_refused(tmp_path):
    k = m8_kit(tmp_path)
    before = snap(k)
    ok, line = KW.stack13_postgen_step(SP_ON, str(k), str(plan(tmp_path)), "s81_t", str(tmp_path / "old_rt"), bash([]))
    assert not ok and "no tools/die_plan/stack13_postgen.py" in line, line
    assert snap(k) == before


def test_requested_and_present_is_left_alone(tmp_path):
    k = m8_kit(tmp_path)
    (k / "stack13_kit.json").write_text('{"version": "stack13.v1"}')
    before = {n: b for n, b in snap(k).items()}
    ok, line = KW.stack13_postgen_step(SP_ON, str(k), str(plan(tmp_path)), "s81_t", str(rt(tmp_path)), bash([]))
    assert ok and line.startswith("STACK13_POSTGEN PRESENT"), line
    after = snap(k)
    after.pop("stack13_postgen.json")
    assert after == before


@pytest.mark.parametrize("env", [{}, {"OT_GEN_STACK13": "0"}, {"OT_GEN_STACK13": ""}, {"OT_GEN_STACK13_MAX": "M9"}])
def test_not_requested_is_unchanged(tmp_path, env):
    k, calls = m8_kit(tmp_path), []
    before = snap(k)
    assert KW.stack13_postgen_step({"gen_env": env}, str(k), str(plan(tmp_path)), "s81_t", str(rt(tmp_path)), bash(calls)) == (True, "")
    assert calls == [] and snap(k) == before


def test_no_verdict_line_or_nonzero_rc_is_a_refusal():
    assert KW.stack13_postgen_verdict(0, "something else\n")[0] is False
    assert KW.stack13_postgen_verdict(1, "STACK13_POSTGEN PATCHED k: ok\n")[0] is False
    assert KW.stack13_postgen_verdict(0, "x\nSTACK13_POSTGEN PATCHED k: ok\n") == (True, "STACK13_POSTGEN PATCHED k: ok")


def test_run_item_runs_the_step_right_after_the_gen_flow_refresh_and_refuses():
    src = Path(KW.__file__).read_text()
    gen = src.index('flow_refresh("gen")\n        # STACK13-POSTGEN')
    step = src.index("stack13_postgen_step(sp, K, plan_ov, T, flow_refresh_root(sp, tsrc)[0]", gen)
    refuse = src.index('return fail("stack13_postgen"', step)
    assert gen < step < refuse < src.index('if sp.get("prov_views"):\n        # KW-PROV-1 marker', refuse)
